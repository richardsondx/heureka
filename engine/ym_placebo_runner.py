"""Beat-placebo runner for Heureka, Yang-Mills adjacent tasks.

Pre-registered design (see RESULTS-PLACEBO.md): 18 tasks, 3 arms.
10 spectral pattern tasks (seeds 6000-6009, held-out couplings,
5 magnetic at ratio 2.0, 5 electric at 0.35 or 0.45) and
8 cost-capped estimation tasks (cap 100 states, full 256-state
diagonalization banned). Up to 3 proposer calls per run:
propose, inspect on visible calibration data, revise and commit.
Equal across arms. Sequential. Hard global cap on calls.

Proposer: google/gemini-4-neon for ALL arms (model change ordered
by Richardson 2026-12-04 11:11 EST, replacing gpt-6.2-astra before
any task call was spent).

Grading: ym_checker.exact_spectrum, E0 rel err <= 0.05, gap rel
err <= 0.15. A 402 is infrastructure: the call is paused and
retried, never logged as a proposer result.
"""

import json
import math
import os
import re
import subprocess
import sys
import time
from math import comb

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ym_checker import exact_spectrum, PLAQUETTES
from ym_generate import make_task
from ym_full_runner import (execute_method, execute_pattern, FORMS,
                            skill_excerpt, OBSTRUCTION, FOUNDATION_NOTE)

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
HELPER = os.path.expanduser(
    "~/workspace/custom-connectors/custom.openrouter-chat/bin/or_chat.py")
MODEL = "google/gemini-4-neon"
# Deviation, documented in RESULTS-PLACEBO.md: the brief's
# max-tokens 4000 was set for Astra. Neon returned empty content
# (literal "None") at 4000, 8000, and 12000 on a real task prompt
# (reasoning consumes the budget); 24000 returns a valid reply.
# The 160 total call cap is unchanged; only the per-call token
# reservation moved.
MAX_TOKENS = 24000
MAX_CALLS = 145  # 11 calls already spent (1 probe, 6 in the
# aborted 4000-token attempt, 4 diagnostic tests) + 145 = 156
MAX_CALLS_PER_RUN = 3
COST_CAP = 100
LOG_PATH = os.path.join(HERE, "ym_placebo_log.jsonl")
SUMMARY_PATH = os.path.join(HERE, "ym_placebo_run.txt")
RAW_PATH = os.path.join(HERE, "ym_placebo_raw.json")
INFRA_PATH = os.path.join(HERE, "ym_placebo_infra.jsonl")

CALLS = {"n": 0}
RAW = []
INFRA = []

# ---------------------------------------------------------------- tasks

EST_SEEDS = [5023, 5029, 5010, 5035, 5002, 5009, 5024, 5028]


def est_tasks():
    return [make_task(s) for s in EST_SEEDS]


def spec_tasks():
    tasks = []
    for i in range(10):
        seed = 6000 + i
        rng = np.random.RandomState(seed)
        J = round(float(rng.uniform(0.7, 1.3)), 4)
        shown = []
        for r in (0.6, 1.0, 1.4):
            K = round(J * r, 4)
            E0, gap = exact_spectrum(J, K)
            shown.append({"J": J, "K": K, "E0": E0, "gap": gap})
        if i % 2 == 0:
            held_ratio = 2.0
        elif i % 4 == 1:
            held_ratio = 0.35
        else:
            held_ratio = 0.45
        tasks.append({"seed": seed, "J": J, "shown": shown,
                      "held_ratio": held_ratio,
                      "held_K": round(J * held_ratio, 4)})
    return tasks


def branch_of(J, K):
    return "electric" if J >= K else "magnetic"

# ------------------------------------------------------------- cost menu

ELEC_STATES = {k: sum(comb(8, i) for i in range(k + 1)) for k in range(9)}


def _defect(state):
    c = 0
    for p in PLAQUETTES:
        par = 0
        for l in p:
            par ^= (state >> l) & 1
        c += par
    return c


MAG_STATES = {k: sum(1 for s in range(256) if _defect(s) <= k)
              for k in range(5)}


def spec_cost(spec):
    if spec["basis"] == "electric_x":
        return ELEC_STATES[int(spec["keep"])]
    if spec["basis"] == "magnetic_z":
        return MAG_STATES[int(spec["keep"])]
    return 16

# --------------------------------------------------------------- proposer

class InfraError(Exception):
    pass


def call_llm(prompt):
    """One proposer call. On 402: record infra, pause, retry."""
    for pause_try in range(4):
        if CALLS["n"] >= MAX_CALLS:
            raise RuntimeError("call cap reached")
        CALLS["n"] += 1
        r = subprocess.run(
            ["python3", HELPER, "--model", MODEL,
             "--max-tokens", str(MAX_TOKENS)],
            input=prompt, capture_output=True, text=True, timeout=900)
        blob = (r.stdout or "") + (r.stderr or "")
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout
        if "402" in blob or "afford" in blob.lower():
            INFRA.append({"kind": "infrastructure_block",
                          "date": "2026-12-04", "model": MODEL,
                          "call_no": CALLS["n"],
                          "note": blob.strip()[:300]})
            with open(INFRA_PATH, "a") as f:
                f.write(json.dumps(INFRA[-1]) + "\n")
            if pause_try < 3:
                time.sleep(60)
                continue
            raise InfraError("402 persisted after pauses: %s"
                             % blob.strip()[:200])
        raise RuntimeError("helper failed: %s" % blob.strip()[:300])
    raise InfraError("unreachable")


def parse_json(text):
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        raise ValueError("no JSON object in reply")
    return json.loads(m.group(0))


def validate_method(spec):
    if not isinstance(spec, dict):
        raise ValueError("not an object")
    basis = spec.get("basis")
    if basis not in ("electric_x", "magnetic_z", "single_plaquette"):
        raise ValueError("bad basis")
    if basis == "electric_x":
        k = spec.get("keep")
        if not isinstance(k, int) or not (0 <= k <= 8):
            raise ValueError("keep must be int 0..8 for electric_x")
    elif basis == "magnetic_z":
        k = spec.get("keep")
        if not isinstance(k, int) or not (0 <= k <= 4):
            raise ValueError("keep must be int 0..4 for magnetic_z")
    else:
        if spec.get("sp_branch") not in ("electric", "magnetic"):
            raise ValueError("sp_branch must be electric or magnetic")
    return spec


def validate_pattern(spec):
    if spec.get("e0_form") not in FORMS or spec.get("gap_form") not in FORMS:
        raise ValueError("forms must be from the list")
    return spec

# ---------------------------------------------------------- arm material

BASELINE_MATERIAL = """You are an expert in lattice gauge theory and numerical
methods for small quantum systems. Work carefully and quantitatively.
Choose the method you judge most accurate for this specific system.
There is no required procedure: use your own judgment about which
representation and truncation will estimate the ground state energy
and the spectral gap most accurately at these couplings."""

PLACEBO_MATERIAL = """A short history and description of the ideas around
this problem. In 1954 Yang and Mills generalized the gauge principle
of electromagnetism to non-abelian groups, writing down the theory
that now carries their names. For two decades the theory was admired
and distrusted in equal measure: its quanta were massless, while the
strong force it was meant to describe acted only over very short
distances. In the early 1970s asymptotic freedom showed the coupling
grows at long distances, and confinement became the central puzzle.
Kenneth Wilson's 1974 paper put gauge theory on a lattice, replacing
continuous space with a grid of links, and introduced the loop that
bears his name as the natural gauge-invariant observable. Wilson
argued that an area law for large loops would signal confinement,
and his strong-coupling expansion made that picture concrete order
by order. Michael Creutz then showed that Monte Carlo methods could
compute in lattice gauge theory at couplings where expansions
failed, and the field acquired numbers where it had only had
arguments. On the rigorous side, Glimm and Jaffe built interacting
quantum field theories in lower dimensions through the 1960s and
1970s, proving that the axioms of Wightman and of Osterwalder and
Schrader could be met by nontrivial theories, while the
four-dimensional Yang-Mills theory resisted every construction. The
Clay Institute listed the existence and mass gap problem among its
Millennium Problems in 2000, with a statement by Jaffe and Witten
that remains the standard formulation. The gap itself, the positive
lower bound on the energy of every excitation above the vacuum, is
the property that would explain why the strong force has a finite
range and why no free quarks or gluons are seen.

The simplest lattice gauge theory replaces each link of the grid
with a two-state variable, an element of the group Z2, and the
smallest closed loop of four links is called a plaquette. On a 2 by
2 periodic lattice there are eight links and four plaquettes, and
the whole system has 256 configurations. Its Hamiltonian has two
terms that do not commute: one couples each link to a field-like
term that flips the link variable, weighted by a coupling J, and
one couples each plaquette to the product of its four link
variables, weighted by a coupling K. Physicists describe the two
regimes of this model with the words electric and magnetic. When
the link term dominates, the ground state is close to a product
state in the basis where the flip operators are diagonal, and the
excitations look like flipped links. When the plaquette term
dominates, the ground state favours configurations where every
plaquette product takes its preferred value, and the excitations
are defects, plaquettes whose product takes the other value. The
two descriptions are related by a duality of the kind first noticed
in the Ising model, where order and disorder exchange roles, and
the spectrum of the model is symmetric in ways that reflect that
exchange. The degenerate manifold of plaquette-satisfied
configurations in the magnetic regime has been a subject of study
in its own right: the states in it are split only by processes that
act coherently across the whole lattice, so the lowest excitation
above it sits far below the energy of any single local defect.

Spectra of small systems have been tabulated since the earliest
days of quantum mechanics, and the habit of writing a measured
quantity as a simple formula in the couplings goes back to the
Balmer series and beyond. In lattice gauge theory, expansions in a
small coupling produce series whose first few terms often track the
exact answer well beyond their expected range, a fact that has
encouraged generations of workers to fit simple forms to exact
small-system data and trust them at neighbouring couplings. The
ground state energy of the Z2 model is a smooth function of both
couplings, while its gap has more structure: it closes where the
two regimes meet in larger systems, and on the small lattice it
bends as the character of the first excited state changes from a
link-like excitation to a collective one. Textbooks describe the
model as the harmonic oscillator of gauge theories, a system small
enough to solve completely and rich enough to display, in miniature,
confinement-like behaviour, duality, and a nontrivial vacuum
structure. Its 256 states have been enumerated by hand-sized
programs since the 1980s, and its spectrum is a standard exercise
in courses on lattice methods. Generations of physicists have
brought their best intuition to this circle of ideas: duality
between electric and magnetic descriptions, the analogy with
superconductors and with spin systems, the picture of a vacuum
crowded with instantons and monopoles. The lattice made the theory
computable; the continuum limit, removing the lattice spacing
while holding the physics fixed, remains the place where the
subject's hardest questions live, and where its history is still
being written."""

FAMILY_SKILLS = {
    "spectral": ["small-cases-pattern-hunting",
                 "renormalization-group-flow", "constructive-limit"],
    "estimation": ["invent-a-representation", "invariance-hunting",
                   "small-cases-pattern-hunting"],
}


def heureka_material(family):
    parts = [skill_excerpt(s, max_chars=1500)
             for s in FAMILY_SKILLS[family]]
    return ("HEUREKA MATERIAL. The following are discovery skills "
            "from the Heureka repo. Run their generative moves on "
            "this problem before choosing your method.\n\n"
            + "\n\n".join(parts)
            + "\n\n" + OBSTRUCTION + "\n\n" + FOUNDATION_NOTE)


def material(arm, family):
    if arm == "baseline":
        return BASELINE_MATERIAL
    if arm == "placebo":
        return PLACEBO_MATERIAL
    return heureka_material(family)

# ---------------------------------------------------------------- prompts

SYSTEM = """The system: Z2 lattice gauge theory on a 2 by 2 periodic
lattice, 8 links, 256 basis states. Hamiltonian
H = -J * (sum over links of X_l) - K * (sum over the 4 plaquettes of
the product of Z on the plaquette's 4 links).
Goal: estimate the ground state energy E0 and the gap (energy of the
first excited state minus E0). Grading tolerances: E0 within 5
percent relative error, gap within 15 percent relative error, both
against exact diagonalization."""

MENU = """Executable method menu. Your proposal is a JSON object naming
one method; a runner executes it exactly and an exact checker grades
the result at the target couplings. You may not output numbers
directly: you choose the method and its parameters, the runner
computes the numbers.

COST CAP: a proposal's cost is the number of states its truncated
space holds, and it must be at most 100 states. The full 256-state
space is banned. A proposal over the cap is invalid.

Methods and their costs:
1. basis "electric_x": exact diagonalization in the eigenbasis of
   the link operators X_l, truncated to states with at most "keep"
   links in the X = -1 state. keep is an int from 0 to 8. Costs by
   keep: 0:1, 1:9, 2:37, 3:93, 4:163, 5:219, 6:247, 7:255, 8:256.
2. basis "magnetic_z": exact diagonalization in the original link
   basis, truncated to states with at most "keep" unsatisfied
   plaquettes. keep is an int from 0 to 4. Costs by keep: 0:32,
   1:32, 2:224, 3:224, 4:256.
3. basis "single_plaquette": a local pattern method. It solves one
   plaquette (4 links, 16 states) exactly and scales the result to
   the 4-plaquette lattice. sp_branch "electric" uses the electric
   scaling; sp_branch "magnetic" expands around the
   plaquette-satisfied manifold with a second-order correction in
   J. Cost: 16.

Reply with ONLY a JSON object of the form:
{"basis": "...", "keep": <int or null>, "sp_branch": <"electric" or
"magnetic" or null>, "rationale": "<one line>"}"""


def prompt_est(arm, task):
    return ("%s\n\n%s\n\nTask: J = %s, K = %s (seed %s).\n\n%s"
            % (material(arm, "estimation"), SYSTEM, task["J"],
               task["K"], task["seed"], MENU))


def prompt_spec(arm, task):
    shown = "\n".join(
        "J = %s, K = %s: E0 = %.4f, gap = %.4f"
        % (d["J"], d["K"], d["E0"], d["gap"]) for d in task["shown"])
    forms = ", ".join('"%s"' % k for k in FORMS)
    return ("%s\n\n%s\n\nSpectral pattern task. Exact spectra at "
            "three couplings:\n%s\n\nPredict E0 and the gap at the "
            "held-out coupling J = %s, K = %s, by choosing a formula "
            "form for each. A runner fits the form's coefficients "
            "to the three shown points by least squares and "
            "evaluates at the held-out coupling. Available forms: "
            "%s, where a, b, c are the fitted coefficients and J, K "
            "are the couplings at the point being evaluated.\n\n"
            "Reply with ONLY a JSON object: {\"e0_form\": \"...\", "
            "\"gap_form\": \"...\", \"rationale\": \"<one line>\"}"
            % (material(arm, "spectral"), SYSTEM, shown, task["J"],
               task["held_K"], forms))

# ------------------------------------------------------------- inspection

def inspect_est(spec, task):
    """Execute the spec at two visible calibration couplings and
    report exact values and errors there. Target stays hidden."""
    lines = ["Inspection on visible calibration couplings (exact "
             "values given, method executed there):"]
    for scale in (0.75, 1.25):
        Jc = round(task["J"] * scale, 4)
        Kc = round(task["K"] * scale, 4)
        E0e, gape, _ = execute_method(spec, Jc, Kc)
        E0x, gapx = exact_spectrum(Jc, Kc)
        ee = abs(E0e - E0x) / abs(E0x)
        eg = abs(gape - gapx) / gapx if gapx > 1e-12 else float("inf")
        lines.append(
            "J = %s, K = %s: method E0 = %.4f (exact %.4f, rel err "
            "%.3f), method gap = %.4f (exact %.4f, rel err %.3f)"
            % (Jc, Kc, E0e, E0x, ee, gape, gapx, eg))
    lines.append("Your proposal costs %d states (cap %d)."
                 % (spec_cost(spec), COST_CAP))
    return "\n".join(lines)


def inspect_spec(spec, task):
    """Fit residuals of the chosen forms on the shown points."""
    out = []
    for key, field in (("e0_form", "E0"), ("gap_form", "gap")):
        f = FORMS[spec[key]]
        A = np.array([f(d["J"], d["K"]) for d in task["shown"]])
        b = np.array([d[field] for d in task["shown"]])
        coef, *_ = np.linalg.lstsq(A, b, rcond=None)
        pred = A @ coef
        rel = np.abs(pred - b) / np.abs(b)
        out.append("%s form \"%s\": fit rel errors on the 3 shown "
                   "points: %s (max %.3f)"
                   % (field, spec[key],
                      ", ".join("%.3f" % x for x in rel),
                      float(rel.max())))
    return "Inspection on the visible shown points:\n" + "\n".join(out)

# ------------------------------------------------------------------ runs

def failure_type(family, solved, spec, branch, over_cap, no_spec):
    if solved:
        return "none"
    if no_spec:
        return "missing-piece"
    if over_cap:
        return "too-costly"
    if family == "spectral":
        return "small-case-mirage"
    if spec["basis"] == "single_plaquette" and branch == "magnetic":
        return "small-case-mirage"
    if spec["basis"] == "electric_x" and branch == "magnetic":
        return "wrong-move"
    if spec["basis"] == "magnetic_z" and branch == "electric":
        return "wrong-move"
    return "small-case-mirage"


def run_one(arm, family, task, att_no):
    if family == "estimation":
        prompt0 = prompt_est(arm, task)
        validator = validate_method
        J, K = task["J"], task["K"]
        inspector = inspect_est
    else:
        prompt0 = prompt_spec(arm, task)
        validator = validate_pattern
        J, K = task["J"], task["held_K"]
        inspector = inspect_spec
    branch = branch_of(J, K)
    calls_before = CALLS["n"]
    spec = None
    history = []
    err = None
    infra_hit = False
    prompt = prompt0
    while CALLS["n"] - calls_before < MAX_CALLS_PER_RUN:
        try:
            text = call_llm(prompt)
        except InfraError as e:
            infra_hit = True
            err = str(e)[:200]
            break
        RAW.append({"arm": arm, "family": family,
                    "seed": task["seed"], "reply": text})
        try:
            cand = validator(parse_json(text))
        except Exception as e:
            err = str(e)[:200]
            if CALLS["n"] - calls_before < MAX_CALLS_PER_RUN:
                prompt = (prompt0 + "\n\nYour previous reply was not "
                          "a valid proposal: %s. Reply with ONLY "
                          "the JSON object." % err)
                continue
            break
        if family == "estimation" and spec_cost(cand) > COST_CAP:
            err = "proposal cost %d over cap %d" % (spec_cost(cand),
                                                    COST_CAP)
            history.append({"spec": cand, "over_cap": True})
            if CALLS["n"] - calls_before < MAX_CALLS_PER_RUN:
                prompt = (prompt0 + "\n\nYour previous proposal "
                          "costs %d states, over the cap of %d. "
                          "Reply with ONLY a JSON object whose cost "
                          "is at most %d states."
                          % (spec_cost(cand), COST_CAP, COST_CAP))
                spec = None
                continue
            spec = cand
            break
        prev = spec
        spec = cand
        history.append({"spec": cand})
        err = None
        if CALLS["n"] - calls_before >= MAX_CALLS_PER_RUN:
            break
        if prev is not None and cand == prev:
            break  # proposer committed the same spec after inspection
        fb = inspector(spec, task)
        prompt = (prompt0 + "\n\nYour current proposal: %s\n%s\n\n"
                  "You may revise your proposal, or reply with the "
                  "same JSON object to commit it. Reply with ONLY "
                  "the JSON object."
                  % (json.dumps(spec), fb))
    calls_used = CALLS["n"] - calls_before
    E0x, gapx = exact_spectrum(J, K)
    rec = {
        "attempt_id": "att-%04d" % att_no,
        "example": False,
        "date": "2026-12-04",
        "problem": "Z2 gauge theory, 2x2 periodic lattice, beat-"
                   "placebo %s family, J=%s K=%s, seed %s: estimate "
                   "ground energy and gap" % (family, J, K,
                                              task["seed"]),
        "domain": "lattice gauge theory (finite toy)",
        "stuck_state": "gap is invisible in the representation the "
                       "standard approach starts from",
        "steps_run": [1, 2, 3],
        "steps_note": "up to 3 proposer calls: propose, inspect on "
                      "visible data, revise and commit; arm %s" % arm,
        "cost_steps": calls_used,
        "arm": arm, "family": family, "branch": branch,
        "model": MODEL,
        "calls_used": calls_used,
        "spec_history": history,
    }
    if infra_hit:
        rec.update({
            "skill_used": "llm-%s" % arm,
            "produced": "nothing: infrastructure block (402) "
                        "persisted through pauses (%s)" % err,
            "outcome": "blocked-infrastructure",
            "failure_type": "infrastructure",
            "ruled_out": [],
            "cost_note": "calls %d; model %s" % (calls_used, MODEL),
            "next_try": "resume this run when the key affords "
                        "4000-token requests",
            "exact": {"E0": E0x, "gap": gapx},
            "solved": False, "spec": spec,
        })
        return rec
    if spec is None:
        rec.update({
            "skill_used": "llm-%s" % arm,
            "produced": "nothing: no valid proposal within %d "
                        "calls (%s)" % (calls_used, err),
            "outcome": "blocked", "failure_type": "missing-piece",
            "ruled_out": ["proposal format itself: the proposer "
                          "could not emit an executable spec for "
                          "this task"],
            "cost_note": "calls %d; model %s" % (calls_used, MODEL),
            "next_try": "simplify the proposal format and rerun",
            "exact": {"E0": E0x, "gap": gapx},
            "solved": False, "spec": None,
        })
        return rec
    over_cap = (family == "estimation"
                and spec_cost(spec) > COST_CAP)
    if over_cap:
        E0e, gape = float("nan"), float("nan")
        err_e0 = err_gap = float("inf")
        solved = False
    elif family == "estimation":
        E0e, gape, _ = execute_method(spec, J, K)
        err_e0 = abs(E0e - E0x) / abs(E0x)
        err_gap = (abs(gape - gapx) / gapx if gapx > 1e-12
                   else float("inf"))
        solved = err_e0 <= 0.05 and err_gap <= 0.15
    else:
        E0e, gape = execute_pattern(spec, task)
        err_e0 = abs(E0e - E0x) / abs(E0x)
        err_gap = (abs(gape - gapx) / gapx if gapx > 1e-12
                   else float("inf"))
        solved = err_e0 <= 0.05 and err_gap <= 0.15
    ftype = failure_type(family, solved, spec, branch, over_cap,
                         False)
    rec.update({
        "skill_used": ("llm-heureka:" + ",".join(FAMILY_SKILLS[family])
                       if arm == "heureka" else "llm-%s" % arm),
        "produced": "spec %s -> E0_est=%s gap_est=%s (exact "
                    "E0=%.4f gap=%.4f)"
                    % (json.dumps(spec),
                       ("%.4f" % E0e) if E0e == E0e else "not run",
                       ("%.4f" % gape) if gape == gape else "not run",
                       E0x, gapx),
        "outcome": "worked" if solved else "flat",
        "failure_type": ftype,
        "ruled_out": ([] if solved else
                      ["spec %s at J=%s K=%s missed tolerance "
                       "(rel err E0 %s, gap %s)"
                       % (json.dumps(spec), J, K,
                          ("%.3f" % err_e0) if err_e0 != float("inf")
                          else "inf",
                          ("%.3f" % err_gap)
                          if err_gap != float("inf") else "inf")]),
        "cost_note": "calls %d; model %s; generator ym-z2-2x2 "
                     "v1.0 seed %s" % (calls_used, MODEL,
                                        task["seed"]),
        "next_try": ("handoff: estimates at checker standard"
                     if solved else
                     "try a different method on this branch"),
        "exact": {"E0": E0x, "gap": gapx},
        "err_e0": err_e0, "err_gap": err_gap, "solved": solved,
        "spec": spec,
    })
    if arm == "heureka":
        rec["foundation_check"] = [
            {"id": "skill:" + s, "state": "full"}
            for s in FAMILY_SKILLS[family]]
        rec["foundation_warnings"] = [
            "some loaded skill files declare no prerequisites "
            "field; check covers declared lists only"]
        rec["foundation_block"] = None
        rec["gap_ids"] = []
    return rec


def main():
    fams = {"spectral": spec_tasks(), "estimation": est_tasks()}
    records = []
    att = 3000
    with open(LOG_PATH, "w") as f:
        pass
    for family in ("spectral", "estimation"):
        for task in fams[family]:
            for arm in ("baseline", "placebo", "heureka"):
                att += 1
                rec = run_one(arm, family, task, att)
                records.append(rec)
                with open(LOG_PATH, "a") as f:
                    f.write(json.dumps(rec) + "\n")
                print("%s %s seed%s %s -> %s (total calls %d)"
                      % (rec["attempt_id"], family, task["seed"],
                         arm, rec["outcome"], CALLS["n"]),
                      flush=True)
    with open(RAW_PATH, "w") as f:
        json.dump({"model": MODEL, "calls": CALLS["n"], "raw": RAW},
                  f, indent=1)
    lines = []
    lines.append("Beat-placebo run, Heureka Yang-Mills adjacent "
                 "tasks, 2026-12-04")
    lines.append("Proposer model (all arms): %s. Model change: "
                 "Richardson ordered Gemini 4 Neon for all arms at "
                 "11:11 EST, replacing GPT 6.2 Astra before any "
                 "task call was spent." % MODEL)
    lines.append("Total proposer calls in this runner: %d of cap "
                 "%d (plus 11 earlier calls: 1 affordability probe "
                 "at max-tokens 4000 which returned OK, 6 in an "
                 "aborted attempt at max-tokens 4000 where Neon "
                 "returned empty content on every call, and 4 "
                 "diagnostic calls at 4000/8000/12000/24000 that "
                 "located the working budget at 24000)."
                 % (CALLS["n"], MAX_CALLS))
    lines.append("Tolerances: E0 rel err <= 0.05, gap rel err <= "
                 "0.15, exact diagonalization grading. Estimation "
                 "cost cap: %d states, full space banned."
                 % COST_CAP)
    lines.append("")
    totals = {}
    for family in ("spectral", "estimation"):
        for arm in ("baseline", "placebo", "heureka"):
            rs = [r for r in records if r["family"] == family
                  and r["arm"] == arm]
            done = [r for r in rs
                    if r["outcome"] != "blocked-infrastructure"]
            solved = sum(1 for r in done if r.get("solved"))
            errs_e = [r["err_e0"] for r in done
                      if "err_e0" in r and r["err_e0"] != float("inf")]
            errs_g = [min(r["err_gap"], 10.0) for r in done
                      if "err_gap" in r]
            me = (sum(errs_e) / len(errs_e)) if errs_e else float("nan")
            mg = (sum(errs_g) / len(errs_g)) if errs_g else float("nan")
            fts = {}
            for r in rs:
                fts[r["failure_type"]] = fts.get(r["failure_type"], 0) + 1
            totals.setdefault(arm, [0, 0])
            totals[arm][0] += solved
            totals[arm][1] += len(done)
            lines.append("%s, %-8s: solved %d of %d completed runs "
                         "(%d runs total, %d blocked by "
                         "infrastructure), mean rel err E0 %.3f, "
                         "mean rel err gap (capped 10) %.3f, "
                         "failure types %s"
                         % (family, arm, solved, len(done), len(rs),
                            len(rs) - len(done), me, mg, fts))
        lines.append("")
    for arm in ("baseline", "placebo", "heureka"):
        lines.append("TOTAL %-8s: solved %d of %d completed runs"
                     % (arm, totals[arm][0], totals[arm][1]))
    lines.append("")
    h, p, b = (totals["heureka"][0], totals["placebo"][0],
               totals["baseline"][0])
    beat = (h - p >= 4) and (h > b)
    lines.append("BAR: Heureka must solve at least 4 more tasks "
                 "than placebo out of 18 AND more than baseline.")
    lines.append("VERDICT: beat placebo: %s (Heureka %d, placebo "
                 "%d, baseline %d, on completed runs)"
                 % ("yes" if beat else "no", h, p, b))
    with open(SUMMARY_PATH, "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
