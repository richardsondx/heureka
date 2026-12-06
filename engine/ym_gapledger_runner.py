"""Gap-ledger vs baseline test for Heureka (solo-addition ablation).

Question: does the gap-mapping ledger material, added to a
competent baseline instruction and nothing else from Heureka, beat
the baseline alone?

Pre-registered (RESULTS-GAP-LEDGER.md holds the rule): Arm G beats
Arm B only if it solves at least 3 more tasks of 18. Margin 1 or 2
is no proven gain. Tie or loss is no value on this test.

Arms:
- baseline: the competent generic instruction used in earlier runs.
- gap-ledger: the SAME instruction plus the gap-mapping ledger
  material for this domain (foundations/gaps.md records, the pilot
  magnetic obstruction record, the exhaustive menu check record,
  and the readiness rows that touch these tasks). No skill files,
  no sequences, no hub material, no history prose.

Tasks: 18 fresh. Spectral seeds 9000-9009 (5 magnetic held ratio
2.0, 5 electric 0.35 or 0.45). Estimation seeds 10011, 10036,
10003, 10002, 10005, 10014, 10024, 10048 (cost cap 100 states,
full diagonalization banned), chosen from the offline scan in
ym_gapledger_design.py for varied solver counts.

Flow per run: up to 3 proposer calls (propose, inspect on visible
data, revise and commit), equal across arms, sequential.
Proposer: google/gemini-4-neon only. Max-tokens 4000.
Hard cap: 110 calls in total, probe included.
A 402 is infrastructure: pause and retry the same call, never log
it as a proposer result. Resume: (arm, seed) pairs already in the
log are skipped.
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
HELPER = os.path.expanduser(
    "~/workspace/custom-connectors/custom.openrouter-chat/bin/or_chat.py")
MODEL = "google/gemini-4-neon"
MAX_TOKENS = 4000
MAX_CALLS = 110
MAX_CALLS_PER_RUN = 3
COST_CAP = 100
LOG_PATH = os.path.join(HERE, "ym_gapledger_log.jsonl")
SUMMARY_PATH = os.path.join(HERE, "ym_gapledger_run.txt")
RAW_PATH = os.path.join(HERE, "ym_gapledger_raw.json")
INFRA_PATH = os.path.join(HERE, "ym_gapledger_infra.jsonl")

CALLS = {"n": 0}
RAW = []

# ---------------------------------------------------------------- tasks

EST_SEEDS = [10011, 10036, 10003, 10002, 10005, 10014, 10024, 10048]


def est_tasks():
    return [make_task(s) for s in EST_SEEDS]


def spec_tasks():
    tasks = []
    for i in range(10):
        seed = 9000 + i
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

GAP_LEDGER_MATERIAL = """

GAP LEDGER for this task domain. This is a map of what is missing
and what blocks progress, measured on this exact system family. It
states where the wall is. It contains no methods and no procedures.

What does not block: the finite system itself. Lattice gauge theory
on a finite lattice is full in the readiness map (row 18), and
spectral theory of the Hamiltonian is full (row 4). At finite size
the theory is defined and its spectrum is well posed.

Obstruction record 1 (pilot, checker-graded, seeds 1000 to 1023):
on the magnetic branch (K above J), the ground states form a
degenerate manifold (every plaquette satisfied), and the true gap
is a collective splitting inside that manifold, far below the local
single-plaquette estimate of 4K minus 2J. A scripted
single-plaquette strategy solved 14 of 14 electric-branch tasks and
0 of 10 magnetic-branch tasks. Local pattern estimates carry the
magnetic ground energy roughly and the magnetic gap not at all.

Obstruction record 2 (exhaustive menu check, first full run): no
truncated method in either basis solved any of the 7 magnetic tasks
in that run. In the magnetic basis the kept-state count jumps from
32 (at most 1 unsatisfied plaquette) to 224 (at most 2), with no
option in between, and even 224 states leaves the magnetic gap
about 20 percent off. The magnetic gap, within this method
vocabulary, lives only in the full 256-state space. At a cost cap
of 100 states, the estimation tasks found solvable in the earlier
seed ranges were electric branch.

Gap records from foundations/gaps.md and the readiness audit that
touch this domain: gap-rg-flow-skill (renormalization group flow,
state queued: the limit tool exists as a named move with no
runnable workflow), gap-constructive-limit-skill (state queued),
gap-constructive-limit-4d (state queued), gap-systematic-
renormalization-skill (state queued). Readiness rows in the same
weak group: row 14 renormalization group flow queued, row 21
constructive field theory method queued, row 22 constructive limit
existence in four dimensions queued.

Gap records that do NOT touch these finite tasks, recorded so the
map has no silent rows: gap-gauge-pde (nonlinear PDE for gauge
fields, state missing), gap-euclidean-measures (Gaussian measures
on distribution spaces, Minlos, state missing), gap-fiber-bundles
(connections on principal bundles, state queued),
gap-sobolev-math-entry (state mapped), gap-index-theorem-math-
entry (state mapped). Those gaps block continuum routes. They do
not block finite lattice estimates. The measured wall on these
tasks is the two obstruction records above."""


def material(arm):
    if arm == "baseline":
        return BASELINE_MATERIAL
    return BASELINE_MATERIAL + GAP_LEDGER_MATERIAL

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
        "problem": "Z2 gauge theory, 2x2 periodic lattice, gap-"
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
        err_e0 = err_gap = float("inf")
        solved = False
        E0e, gape = float("nan"), float("nan")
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
        "produced": "proposal %s -> E0_est=%s gap_est=%s (exact "
                    "E0=%s gap=%s)"
                    % (json.dumps(spec),
                       ("%.4f" % E0e) if E0e == E0e else "nan",
                       ("%.4f" % gape) if gape == gape else "nan",
                       "%.4f" % E0x, "%.4f" % gapx),
        "outcome": "worked" if solved else "failed",
        "failure_type": ftype,
        "ruled_out": [],
        "cost_note": "calls %d; model %s" % (calls_used, MODEL),
        "next_try": "see RESULTS-GAP-LEDGER.md",
        "exact": {"E0": E0x, "gap": gapx},
        "est": {"E0": None if E0e != E0e else E0e,
                "gap": None if gape != gape else gape},
        "rel_err": {"E0": err_e0, "gap": err_gap},
        "solved": solved, "spec": spec,
    })
    return rec


def done_pairs():
    done = set()
    if os.path.exists(LOG_PATH):
        for line in open(LOG_PATH):
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            if r.get("outcome") == "blocked-infrastructure":
                continue
            m = re.search(r"seed (\d+)", r.get("problem", ""))
            if m:
                done.add((r.get("arm"), int(m.group(1))))
    return done


def main():
    probe = call_llm("Reply with exactly: OK")
    print("affordability probe ok: %r (call %d)" % (probe[:40],
                                                   CALLS["n"]))
    done = done_pairs()
    plan = []
    for family, tasks in (("spectral", spec_tasks()),
                          ("estimation", est_tasks())):
        for t in tasks:
            for arm in ("baseline", "gap-ledger"):
                plan.append((arm, family, t))
    att_no = 5000
    records = []
    if os.path.exists(LOG_PATH):
        att_no += sum(1 for _ in open(LOG_PATH))
    for arm, family, task in plan:
        if (arm, task["seed"]) in done:
            continue
        att_no += 1
        rec = run_one(arm, family, task, att_no)
        records.append(rec)
        with open(LOG_PATH, "a") as f:
            f.write(json.dumps(rec) + "\n")
        print("%s %s seed %s: solved=%s calls=%d total=%d"
              % (arm, family, task["seed"], rec["solved"],
                 rec["calls_used"], CALLS["n"]))
        if rec["outcome"] == "blocked-infrastructure":
            print("INFRA STOP: aborting, resume later")
            break
    with open(RAW_PATH, "w") as f:
        json.dump(RAW, f)
    print("calls spent this process: %d" % CALLS["n"])


if __name__ == "__main__":
    main()
