"""Limits-ledger solo test for Heureka, Yang-Mills adjacent tasks.

Solo-addition ablation (per ABLATION-PLAN.md): does the honest-limit
map plus its attack plan, as the ONLY added component, beat the
baseline?

Arms:
- baseline: competent generic instruction only.
- limits: the same instruction plus the honest-limit map and attack
  plan condensed from YANG-MILLS-SYSTEM.md and YANG-MILLS-DESIGN.md
  (limits that can bite on these finite tasks, each paired with its
  counter procedure). No skill files, no discovery history, no
  sequences, no gap inventory.

Tasks: 18 fresh held-out tasks, seed ranges unused by any earlier
run or by the parallel gap-ledger test (spectral 9000s, estimation
10000s) and the beat-placebo run (spectral 6000s, estimation 5000s)
or the Handover set A (spectral 7000s, estimation 8000s).
- 10 spectral pattern tasks, seeds 11000-11009: 5 magnetic held at
  ratio 2.00 (exactly 1 solving form pair of 100), 5 electric held
  at 0.35 (25 of 100) or 0.45 (45 of 100). Verified offline by
  engine/ym_limitsledger_design.py.
- 8 cost-capped estimation tasks, seeds 12003, 12029, 12030, 12000,
  12001, 12004, 12009, 12014: cap-100 menu solver counts 1, 1, 1, 4,
  4, 4, 4, 4 of 8. Full 256-state space banned.

Up to 3 proposer calls per run: propose, inspect on visible data,
revise and commit. Equal across arms. Sequential. Hard cap 110
calls in this runner. Proposer: google/gemini-4-neon only.

Verdict rule, pre-registered: the limits ledger plus attack plan
beats the baseline if the limits arm solves at least 3 more tasks
than baseline out of 18. Margin 1 or 2 is no proven gain. A tie or
loss means the component shows no value on this test.

Grading: ym_checker.exact_spectrum, E0 rel err <= 0.05, gap rel
err <= 0.15. A 402 is infrastructure: pause and retry, never logged
as a proposer result.
"""

import json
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
from ym_full_runner import execute_method, execute_pattern, FORMS

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
HELPER = os.path.expanduser(
    "~/workspace/custom-connectors/custom.openrouter-chat/bin/or_chat.py")
MODEL = "google/gemini-4-neon"
MAX_TOKENS = 4000
MAX_CALLS = 110
MAX_CALLS_PER_RUN = 3
COST_CAP = 100
LOG_PATH = os.path.join(HERE, "ym_limitsledger_log.jsonl")
SUMMARY_PATH = os.path.join(HERE, "ym_limitsledger_run.txt")
RAW_PATH = os.path.join(HERE, "ym_limitsledger_raw.json")
INFRA_PATH = os.path.join(HERE, "ym_limitsledger_infra.jsonl")

CALLS = {"n": 0}
RAW = []

# ---------------------------------------------------------------- tasks

EST_SEEDS = [12003, 12029, 12030, 12000, 12001, 12004, 12009, 12014]


def est_tasks():
    return [make_task(s) for s in EST_SEEDS]


def spec_tasks():
    tasks = []
    for i in range(10):
        seed = 11000 + i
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
            rec = {"kind": "infrastructure_block",
                   "date": "2026-12-04", "model": MODEL,
                   "call_no": CALLS["n"], "note": blob.strip()[:300]}
            with open(INFRA_PATH, "a") as f:
                f.write(json.dumps(rec) + "\n")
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

LIMITS_MATERIAL = """HONEST LIMIT MAP AND ATTACK PLAN. The text below is a map of
the known limits of this problem class: each limit, where it bites
on tasks of this size, and the counter procedure paired with it.
Run the counters. They are procedures, not background reading.

LIMIT 1, the finite-stage trap. A method can look exact on a small
or visible system and still fail at the target couplings, and a
result earned at one scale is evidence about that scale only. It
bites everywhere, hardest when a truncation feels comfortable at
the visible couplings. COUNTER, rung tagging: before you commit,
name the rung your evidence sits on (the visible systems) and the
rung the target sits on, and never spend the first as proof about
the second. Let the inspection rank methods; do not let it certify
one.

LIMIT 2, the degenerate manifold in the magnetic regime. When K
dominates, the low states live on a manifold of 32 plaquette
satisfied configurations, and the true gap is a small collective
splitting inside that manifold, produced by processes that act
across the whole lattice. It is not the price of one local defect.
This bites on magnetic tasks (K greater than J): local methods and
truncations that cut the manifold price the gap wrong by
construction. COUNTER, pre-flight witness check: before you spend
a call on a candidate, test it against this witness. Does it keep
the full plaquette satisfied sector intact? Can it represent a
splitting inside that sector at all? A candidate that fails the
witness is rejected or repaired before it is proposed. Note the
menu arithmetic: the magnetic_z basis at keep 0 or 1 holds exactly
that 32 state sector at cost 32, and its next step jumps to 224,
over the cap, so on a magnetic task the manifold respecting choice
is a deliberate one, never a default.

LIMIT 3, the small-case mirage in fitting. A formula can fit the
three shown spectra closely and still miss the held-out coupling,
because a fit on shown points does not grade extrapolation. This
bites on spectral tasks, most sharply at held-out magnetic
couplings, where the gap changes character from a link-like
excitation to a collective one. COUNTER, probes as falsifiers
only: use the inspection residuals to kill forms, never to crown
one. Prefer a form whose structure matches the regime: in the
magnetic regime the gap is driven first by K with a correction in
J, in the electric regime the reverse. Distrust a form that fits
the shown points perfectly with terms that fight the regime.

LIMIT 4, scaling breaks. A truncation's error is not a constant:
it grows as the couplings move toward the regime where the sector
it cut away starts to matter. This bites on estimation tasks when
the visible calibration couplings sit in a safer regime than the
target. COUNTER, read the inspection as a scaling probe: your
method is executed at couplings scaled by 0.75 and by 1.25 around
the target. If its relative error grows sharply with scale, treat
the method as regime bound and switch sectors before committing,
even when its error at the nearer calibration point is small.

LIMIT 5, statement sensitivity. The ground energy and the gap are
different quantities with different sensitivities, and a choice
that is right for one is often wrong for the other. This bites on
every task. COUNTER: choose, inspect, and judge the method or form
for each quantity separately. A good ground energy never stands
in for the gap.

LIMIT 6, no checker at the top. Nothing grades your final answer
before you commit it. The only graded leaves available to you are
the visible calibration systems and the shown spectra. COUNTER,
the ladder of checkable subproblems: spend your inspection on
those graded leaves, and let a candidate that fails a leaf die
there, cheaply, instead of carrying it to the target unexamined.

THE ATTACK PLAN, in order, on every task: (1) name the branch and
which limits bite on it; (2) run the pre-flight witness check on
your first candidate; (3) propose; (4) read the inspection as a
falsifier, not as confirmation; (5) if a counter fires, switch
method or form once, deliberately, and say which limit fired;
(6) commit, and in your rationale name the limit that came closest
to killing your final choice."""


def material(arm):
    if arm == "baseline":
        return BASELINE_MATERIAL
    return BASELINE_MATERIAL + "\n\n" + LIMITS_MATERIAL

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
            % (material(arm), SYSTEM, task["J"],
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
            % (material(arm), SYSTEM, shown, task["J"],
               task["held_K"], forms))

# ------------------------------------------------------------- inspection

def inspect_est(spec, task):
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
            break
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
        "problem": "Z2 gauge theory, 2x2 periodic lattice, limits-"
                   "ledger %s family, J=%s K=%s, seed %s: estimate "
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
        "prompt_chars": len(prompt0),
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
        "skill_used": "llm-%s" % arm,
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
    return rec


def main():
    fams = {"spectral": spec_tasks(), "estimation": est_tasks()}
    records = []
    att = 5000
    with open(LOG_PATH, "w") as f:
        pass
    for family in ("spectral", "estimation"):
        for task in fams[family]:
            for arm in ("baseline", "limits"):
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
    lines.append("Limits-ledger solo test, Heureka Yang-Mills "
                 "adjacent tasks, 2026-12-04")
    lines.append("Proposer model (both arms): %s" % MODEL)
    lines.append("Total proposer calls: %d of cap %d"
                 % (CALLS["n"], MAX_CALLS))
    lines.append("Prompt lengths in characters, material only: "
                 "baseline %d; limits arm %d (baseline plus limits "
                 "ledger %d). Full first prompt: spectral baseline "
                 "%d, spectral limits %d, estimation baseline %d, "
                 "estimation limits %d."
                 % (len(BASELINE_MATERIAL),
                    len(material("limits")), len(LIMITS_MATERIAL),
                    len(prompt_spec("baseline", fams["spectral"][0])),
                    len(prompt_spec("limits", fams["spectral"][0])),
                    len(prompt_est("baseline", fams["estimation"][0])),
                    len(prompt_est("limits", fams["estimation"][0]))))
    lines.append("Tolerances: E0 rel err <= 0.05, gap rel err <= "
                 "0.15, exact diagonalization grading. Estimation "
                 "cost cap: %d states, full space banned." % COST_CAP)
    lines.append("")
    totals = {}
    for family in ("spectral", "estimation"):
        for arm in ("baseline", "limits"):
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
    for arm in ("baseline", "limits"):
        lines.append("TOTAL %-8s: solved %d of %d completed runs"
                     % (arm, totals[arm][0], totals[arm][1]))
    lines.append("")
    L, B = totals["limits"][0], totals["baseline"][0]
    lines.append("VERDICT RULE: the limits ledger plus attack plan "
                 "beats the baseline only if the limits arm solves "
                 "at least 3 more tasks than baseline out of 18.")
    lines.append("VERDICT: limits %d, baseline %d, margin %+d: %s"
                 % (L, B, L - B,
                    "beat the baseline: yes"
                    if L - B >= 3 else
                    "no proven gain (margin 1 or 2)"
                    if L - B in (1, 2) else
                    "the component shows no value on this test"))
    with open(SUMMARY_PATH, "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
