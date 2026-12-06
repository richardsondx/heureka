"""Steward skill run harness: discovery variants vs baseline vs ladder.

Coordinator tooling only. Builds task sets with the checker and the
generators, writes proposer briefs, grades replies with
engine/ym_checker.py through the executors in engine/ym_full_runner.py
and the inspect feedback in handover-beat-baseline/runner_v2.py.
No proposer calls happen in this file.
"""
import itertools
import json
import os
import re
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ENGINE = os.path.join(ROOT, "engine")
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.join(ROOT, "handover-beat-baseline"))

import numpy as np
from ym_checker import exact_spectrum, PLAQUETTES
from ym_generate import make_task
from ym_full_runner import execute_method, execute_pattern, FORMS
import runner_v2 as rv2

DATE = "2026-12-05"
EST_CAP = 100

# ------------------------------------------------------------ static text

def _read(p):
    with open(p) as f:
        return f.read()

_spec_full = _read(os.path.join(ENGINE, "ll_briefs",
                                "ll_brief_baseline_spectral.txt"))
_est_full = _read(os.path.join(ENGINE, "ll_briefs",
                               "ll_brief_baseline_estimation.txt"))
RULES = _spec_full.split("You are an expert")[0]
SPEC_STATIC = _spec_full.split("Task seed 11000:")[0]
EST_STATIC = _est_full.split("Tasks (choose one method per task):")[0]

SPEC_REPLY = ('Reply format: a JSON list with one object per task, in '
              'seed order: [{"seed": <int>, "e0_form": "<form>", '
              '"gap_form": "<form>", "rationale": "<one line>"}] '
              'followed by the compliance line as the last line of '
              'your reply.')
EST_REPLY = ('Reply format: a JSON list with one object per task, in '
             'the order given: [{"seed": <int>, "basis": "...", '
             '"keep": <int or null>, "sp_branch": <"electric" or '
             '"magnetic" or null>, "rationale": "<one line>"}] '
             'followed by the compliance line as the last line of '
             'your reply.')

# ------------------------------------------------------------ materials

FP_LADDER = """REASONING PROCEDURE. Apply it to each task before you choose.

Step 1, name the decision. State in one line what you must decide for
this task and what follows from the decision.
Step 2, list what must be true. List the claims your leading choice
rests on. Mark each claim load-bearing or not. A claim is load-bearing
when the choice fails if the claim is false. For each claim, note the
conditions it depends on: the coupling regime, the size of the
system, the data type. A claim checked under other conditions is not
checked for this task.
Step 3, test each claim. For each load-bearing claim, name what in the
visible data supports it or breaks it. Reasoning alone is not a test:
a claim passes only on a number or a pattern in the visible data. A
claim with no support in the visible data stays assumed, and an
assumed claim cannot carry a choice.
Step 4, ask what would break it. State the strongest case against your
leading choice, and one observable fact that would prove that case.
If that fact is present in the visible data, change the choice.
Step 5, rebuild from what survived. List only the claims that passed
Step 3. Choose the method those claims support. If they support a
different method than your leading choice, take the different method.
Step 6, decide and record. Your rationale line names the load-bearing
claim your final choice rests on, and what would change your mind.

Work through the steps compactly. The reply format does not change."""

CARD = """CARD redescribe/1 (invent-a-representation), the one card under test.
Trigger: the pattern or the gap is suspected but cannot be seen in the current notation or basis; work in the starting basis is possible but blind.
Steps: 1. Name what the current representation hides (symmetry, locality, collective structure); pick one hidden thing to target. 2. List candidate encodings; for each, state in one line what it makes easy and what it makes hard. 3. Build the encoding for the smallest nontrivial example first. 4. Translate one known result into the new representation; if a known truth becomes false there, the encoding is wrong, not the result. 5. Run the encoding on the stuck case and record the first pattern that becomes visible. 6. Define the translation rules in both directions.
Artifact: one proposal per task in the required JSON format; the note must name the pattern the chosen representation makes visible.
Flat if: the proposal only renames the starting basis, or the note names no pattern the representation makes visible.
Sources: Descartes, coordinates, 1637. Euler, generating functions, 1748. Feynman, diagrams, 1948.
Apply the card's steps to each task below before choosing. In your note, name the hidden thing you targeted and the pattern the representation should make visible."""

INSPECT_EXPLAIN = """This is a two-step job. Step 1 (this reply): give a draft choice per task, in the reply format. A runner then executes your draft on visible systems only and shows you the errors. For an estimation draft you will see: your draft's basis rule run on a single plaquette at the task couplings, and your draft method run on the full 2 by 2 system at two visible coupling pairs, (J=1.2, K=0.5) and (J=0.7, K=1.3). For a spectral draft you will see: the residuals of your draft forms fitted on the shown couplings, and their prediction error at a visible validation coupling (ratio 1.2, not shown, not the held-out coupling). Step 2 (a later message): you see that feedback and commit your final choice per task. The visible systems are not the graded systems. A draft that passes the small size and fails the large one is a small-case mirage; treat that pattern as a warning about the draft, not as a detail."""

D2_PROC = """DISCOVERY PROCEDURE. It is required for every task. Run the moves in order, record each output in the reply fields named below, then choose.

Move 1, small cases first. Look at the smallest or most local version of this task that the visible data shows, and state the pattern it displays. Record it in the field "small_case".
Move 2, invent a representation. Name what the starting basis, or the raw numbers, hide at these couplings: a symmetry, a collective structure, the states the regime actually populates. Name the description that would make it visible. Record it in the field "hidden".
Move 3, invariance hunting. Name one quantity or structure that must stay fixed while the couplings move across this task's regime. Record it in the field "invariant".
Move 4, counter-check. State the strongest reason the choice the first three moves point to could fail on this task. Record it in the field "counter_check". If that reason holds in the visible data, change the choice before you commit it.

Then give your choice in the usual fields. A move output that could have been written without looking at this task's numbers does not count. Every field must name something specific to this task."""

D2_SPEC_REPLY = ('Reply format: a JSON list with one object per task, in '
                 'seed order: [{"seed": <int>, "small_case": "<one line>", '
                 '"hidden": "<one line>", "invariant": "<one line>", '
                 '"counter_check": "<one line>", "e0_form": "<form>", '
                 '"gap_form": "<form>", "rationale": "<one line>"}] '
                 'followed by the compliance line as the last line of '
                 'your reply.')
D2_EST_REPLY = ('Reply format: a JSON list with one object per task, in '
                'the order given: [{"seed": <int>, '
                '"small_case": "<one line>", "hidden": "<one line>", '
                '"invariant": "<one line>", '
                '"counter_check": "<one line>", "basis": "...", '
                '"keep": <int or null>, "sp_branch": <"electric" or '
                '"magnetic" or null>, "rationale": "<one line>"}] '
                'followed by the compliance line as the last line of '
                'your reply.')

D3_SPEC = """CHECKLIST, small cases and pattern hunting. Apply it before you choose.

1. Tabulate the trend in the shown points: how E0 and the gap move as K grows at fixed J. Steady, accelerating, or saturating.
2. Name the simplest formula shape that matches that trend's shape. Prefer the form with the fewest ingredients that matches the direction and the curvature.
3. Check the held-out point: it lies outside the shown range, so prefer the form whose shape stays sane when it is extended, over a form that only interpolates.
4. In your rationale, state the trend you read and the shape you matched."""

D3_EST = """CHECKLIST, invent a representation. Apply it before you choose.

1. Name what the starting basis hides at these couplings: which states the regime actually populates, and whether a truncation in the starting basis keeps them.
2. For each candidate method, state in one line what its representation makes easy and what it makes hard at these couplings.
3. When neither truncated basis clearly keeps the populated states, prefer the local method, which changes the representation instead of cutting the starting one.
4. In your rationale, state the pattern your chosen representation makes visible."""

H1_CORE = """REASONING CORE. Run it for every task, and record the outputs in the reply fields named below.

Step 1, generate claims with discovery moves. Run these three moves on this task, one line each.
Small cases: the pattern the smallest or most local visible case displays. Field "move_small_cases".
Invent a representation: an alternative description of this task, and the one thing it makes visible that the starting description hides. Field "move_representation".
Invariance hunting: one quantity or structure that must stay fixed across this task's regime. Field "move_invariant".
Step 2, test the claims. State your leading choice, and mark which move outputs it rests on. An output is load-bearing when the choice changes if that output is wrong. Field "load_bearing".
Step 3, counter-case. State the strongest case against the leading choice, and one fact in the visible data that would prove it. If that fact is present, the leading choice falls. Field "counter_case".
Step 4, commit only what survives. Your final choice must rest on move outputs that survived Step 3. If the leading choice fell, commit the choice the surviving outputs support. Give the choice in the usual fields."""

H1_SPEC_REPLY = ('Reply format: a JSON list with one object per task, in '
                 'seed order: [{"seed": <int>, '
                 '"move_small_cases": "<one line>", '
                 '"move_representation": "<one line>", '
                 '"move_invariant": "<one line>", '
                 '"load_bearing": "<one line>", '
                 '"counter_case": "<one line>", "e0_form": "<form>", '
                 '"gap_form": "<form>", "rationale": "<one line>"}] '
                 'followed by the compliance line as the last line of '
                 'your reply.')
H1_EST_REPLY = ('Reply format: a JSON list with one object per task, in '
                'the order given: [{"seed": <int>, '
                '"move_small_cases": "<one line>", '
                '"move_representation": "<one line>", '
                '"move_invariant": "<one line>", '
                '"load_bearing": "<one line>", '
                '"counter_case": "<one line>", "basis": "...", '
                '"keep": <int or null>, "sp_branch": <"electric" or '
                '"magnetic" or null>, "rationale": "<one line>"}] '
                'followed by the compliance line as the last line of '
                'your reply.')

H2_MAT = """SELECTIVE CHECK, two steps only. Each task below carries a mark, CHECK or DIRECT. The mark is mechanical: CHECK when the target coupling ratio (K over J for an estimation task, held-out K over J for a spectral task) lies between 0.8 and 1.25, DIRECT otherwise. The marks are already computed for you.

For DIRECT tasks: choose at once, from the baseline instruction alone. No procedure, no extra steps.
For CHECK tasks: run the two steps below before you choose, and apply the default-lock.

Step 1, load-bearing claims. List the claims your leading choice rests on, and mark the load-bearing ones. A claim is load-bearing when the choice fails if the claim is false. A load-bearing claim with no support in the visible data cannot carry the choice.
Step 2, counter-case. State the strongest case against the leading choice, and the one observable fact that would prove it. If that fact is present in the visible data, change the choice.
Default-lock. On a CHECK task, the simple local default stands unless a named quantitative criterion from the visible data fires against it. When you override the default, name that criterion in your rationale. The simple local default on these tasks: for estimation, the single_plaquette method with sp_branch electric; for spectral, the form pair that fits the shown trend with the fewest ingredients."""

D4_CHECK_INTRO = """CHECK PHASE. In an earlier step you committed one choice per task under the baseline instruction alone. Your committed choices are listed below, task by task. Now run the checklist that follows against each committed choice.

Switch rule. You may switch a choice only if you name a specific numbered checklist item that fires on this task, and state what it changes. If no item fires, the committed choice stands. For every task, reply with the final choice in the same format as before, plus one added field, "criterion": the number of the checklist item that fired, or "none"."""

MATERIALS = {
    "B": {"spectral": None, "estimation": None},
    "FP": {"spectral": FP_LADDER, "estimation": FP_LADDER},
    "D1": {"spectral": CARD + "\n\n" + INSPECT_EXPLAIN,
           "estimation": CARD + "\n\n" + INSPECT_EXPLAIN},
    "D2": {"spectral": D2_PROC, "estimation": D2_PROC},
    "D3": {"spectral": D3_SPEC, "estimation": D3_EST},
    "D4": {"spectral": None, "estimation": None},  # phase 1 = baseline
    "H1": {"spectral": H1_CORE, "estimation": H1_CORE},
    "H2": {"spectral": H2_MAT, "estimation": H2_MAT},
}
REPLY_OVERRIDE = {
    ("D2", "spectral"): D2_SPEC_REPLY, ("D2", "estimation"): D2_EST_REPLY,
    ("H1", "spectral"): H1_SPEC_REPLY, ("H1", "estimation"): H1_EST_REPLY,
}
FAMILY_OF_ARM = {"B": "control", "FP": "ladder",
                 "D1": "discovery", "D2": "discovery",
                 "D3": "discovery", "D4": "discovery",
                 "H1": "hybrid", "H2": "hybrid"}

# ------------------------------------------------------------ tasks

def spec_tasks(seeds):
    tasks = []
    for i, seed in enumerate(seeds):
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


def _defect(state):
    c = 0
    for p in PLAQUETTES:
        par = 0
        for l in p:
            par ^= (state >> l) & 1
        c += par
    return c


ELEC_STATES = {k: sum(comb(8, i) for i in range(k + 1)) for k in range(9)}
MAG_STATES = {k: sum(1 for s in range(256) if _defect(s) <= k)
              for k in range(5)}
ALL_METHODS = ([{"basis": "electric_x", "keep": k} for k in range(9)]
               + [{"basis": "magnetic_z", "keep": k} for k in range(5)]
               + [{"basis": "single_plaquette", "sp_branch": b}
                  for b in ("electric", "magnetic")])


def method_cost(spec):
    if spec["basis"] == "electric_x":
        return ELEC_STATES[spec["keep"]]
    if spec["basis"] == "magnetic_z":
        return MAG_STATES[spec["keep"]]
    return 16


MENU = [m for m in ALL_METHODS if method_cost(m) <= EST_CAP]


def method_label(m):
    if m["basis"] == "single_plaquette":
        return "single_plaquette/%s" % m["sp_branch"]
    return "%s keep %d" % (m["basis"], m["keep"])


def solves(spec, J, K):
    E0e, gape, _ = execute_method(spec, J, K)
    E0x, gapx = exact_spectrum(J, K)
    ee = abs(E0e - E0x) / abs(E0x)
    eg = abs(gape - gapx) / gapx if gapx > 1e-12 else float("inf")
    return (ee <= 0.05 and eg <= 0.15), ee, eg


def spec_solvers(task):
    cnt = 0
    default_ok = False
    names = list(FORMS)
    for e0f, gf in itertools.product(names, names):
        E0e, gape = execute_pattern({"e0_form": e0f, "gap_form": gf}, task)
        E0x, gapx = exact_spectrum(task["J"], task["held_K"])
        ok = (abs(E0e - E0x) / abs(E0x) <= 0.05
              and abs(gape - gapx) / gapx <= 0.15)
        if ok:
            cnt += 1
            if e0f == "aK2/J+b" and gf == "aK2/J+b":
                default_ok = True
    return cnt, default_ok


def est_scan(seeds):
    out = []
    for seed in seeds:
        t = make_task(seed)
        J, K = t["J"], t["K"]
        win = []
        for m in MENU:
            ok, _, _ = solves(m, J, K)
            if ok:
                win.append(method_label(m))
        ratio = K / J
        out.append({
            "seed": seed, "J": J, "K": K,
            "branch": "electric" if J >= K else "magnetic",
            "ratio": ratio,
            "near_balanced": 0.8 <= ratio <= 1.25,
            "solvers": win, "n_solvers": len(win),
            "default_wins": "single_plaquette/electric" in win,
        })
    return out


# ------------------------------------------------------------ set selection

def select_est(scan, n_hard_nb, n_default, n_rest):
    """Deterministic selection from a scan, in scan order. Tasks with
    0 solvers are never picked: no arm can solve them, so they carry
    no information about guidance.
    hard_nb: near-balanced with 1 or 2 solvers.
    default: default-winning, not near-balanced.
    rest: 1 to 5 solvers, not already picked.
    Each category counts only its own picks toward its quota."""
    picked, used = [], set()
    def take(pred, n):
        got = 0
        for row in scan:
            if got >= n:
                break
            if row["seed"] in used or not pred(row):
                continue
            picked.append(row)
            used.add(row["seed"])
            got += 1
    take(lambda r: r["near_balanced"] and 1 <= r["n_solvers"] <= 2,
         n_hard_nb)
    take(lambda r: r["default_wins"] and not r["near_balanced"]
         and r["n_solvers"] >= 1, n_default)
    take(lambda r: 1 <= r["n_solvers"] <= 5, n_rest)
    return picked


# ------------------------------------------------------------ briefs

def spec_block(tasks, mark_h2=False):
    lines = []
    for t in tasks:
        mark = ""
        if mark_h2:
            r = t["held_K"] / t["J"]
            mark = " [CHECK]" if 0.8 <= r <= 1.25 else " [DIRECT]"
        lines.append("Task seed %d:%s" % (t["seed"], mark))
        for d in t["shown"]:
            lines.append("J = %s, K = %s: E0 = %.4f, gap = %.4f"
                         % (d["J"], d["K"], d["E0"], d["gap"]))
        lines.append("Held-out coupling: J = %s, K = %s"
                     % (t["J"], t["held_K"]))
        lines.append("")
    return "\n".join(lines)


def est_block(tasks, mark_h2=False):
    lines = ["Tasks (choose one method per task):"]
    for t in tasks:
        mark = ""
        if mark_h2:
            r = t["K"] / t["J"]
            mark = " [CHECK]" if 0.8 <= r <= 1.25 else " [DIRECT]"
        lines.append("Task: J = %s, K = %s (seed %d).%s"
                     % (t["J"], t["K"], t["seed"], mark))
    return "\n".join(lines)


def insert_material(static, family, material):
    if material is None:
        return static
    marker = ("Spectral pattern tasks." if family == "spectral"
              else "Executable method menu.")
    head, tail = static.split(marker, 1)
    return head + material + "\n\n" + marker + tail


def build_brief(stage, arm, family, tasks):
    static = SPEC_STATIC if family == "spectral" else EST_STATIC
    material = MATERIALS[arm][family]
    text = insert_material(static, family, material)
    if family == "spectral":
        text += spec_block(tasks, mark_h2=(arm == "H2"))
        reply = REPLY_OVERRIDE.get((arm, family), SPEC_REPLY)
    else:
        text += est_block(tasks, mark_h2=(arm == "H2"))
        reply = REPLY_OVERRIDE.get((arm, family), EST_REPLY)
    text += "\n" + reply + "\n"
    path = os.path.join(HERE, "briefs",
                        "%s_%s_%s.txt" % (stage, arm, family))
    with open(path, "w") as f:
        f.write(text)
    return path, len(text)


def build_phase2_brief(stage, arm, family, tasks, phase1_choices):
    """D1 commit brief and D4 check brief."""
    lines = [RULES]
    if arm == "D1":
        lines.append("COMMIT STEP. In the previous step you gave a draft "
                     "choice per task, after applying the card "
                     "redescribe/1. A runner executed each draft on "
                     "visible systems only. The feedback is below, task "
                     "by task, with your draft repeated. Commit your "
                     "final choice per task in the same reply format as "
                     "the draft. You may keep or change each draft. The "
                     "visible systems are not the graded systems.\n")
        for t in tasks:
            c = phase1_choices[t["seed"]]
            if family == "spectral":
                fb = rv2.spec_feedback(c, t)
                lines.append("Task seed %d: draft e0_form=%s gap_form=%s. "
                             "Feedback: %s"
                             % (t["seed"], c["e0_form"], c["gap_form"], fb))
            else:
                fb = rv2.est_feedback(c, t)
                lines.append("Task seed %d: draft basis=%s keep=%s "
                             "sp_branch=%s. Feedback: %s"
                             % (t["seed"], c["basis"], c.get("keep"),
                                c.get("sp_branch"), fb))
        reply = SPEC_REPLY if family == "spectral" else EST_REPLY
    else:  # D4
        lines.append(D4_CHECK_INTRO + "\n")
        lines.append(D3_SPEC if family == "spectral" else D3_EST)
        lines.append("")
        for t in tasks:
            c = phase1_choices[t["seed"]]
            if family == "spectral":
                lines.append("Task seed %d: committed e0_form=%s "
                             "gap_form=%s."
                             % (t["seed"], c["e0_form"], c["gap_form"]))
            else:
                lines.append("Task seed %d: committed basis=%s keep=%s "
                             "sp_branch=%s."
                             % (t["seed"], c["basis"], c.get("keep"),
                                c.get("sp_branch")))
        if family == "spectral":
            reply = ('Reply format: a JSON list with one object per task, '
                     'in seed order: [{"seed": <int>, "e0_form": "<form>", '
                     '"gap_form": "<form>", "criterion": "<item number '
                     'or none>", "rationale": "<one line>"}] followed by '
                     'the compliance line as the last line of your reply.')
        else:
            reply = ('Reply format: a JSON list with one object per task, '
                     'in the order given: [{"seed": <int>, "basis": "...", '
                     '"keep": <int or null>, "sp_branch": <"electric" or '
                     '"magnetic" or null>, "criterion": "<item number or '
                     'none>", "rationale": "<one line>"}] followed by '
                     'the compliance line as the last line of your reply.')
    lines.append("")
    lines.append(reply)
    text = "\n".join(lines) + "\n"
    path = os.path.join(HERE, "briefs",
                        "%s_%s_%s_phase2.txt" % (stage, arm, family))
    with open(path, "w") as f:
        f.write(text)
    return path, len(text)


# ------------------------------------------------------------ grading

def parse_reply(path):
    with open(path) as f:
        text = f.read()
    compliance = ""
    for line in text.strip().splitlines()[::-1]:
        if line.strip().startswith("Tools used:"):
            compliance = line.strip()[len("Tools used:"):].strip()
            break
    m = re.search(r"\[.*\]", text, re.S)
    items = []
    if m:
        try:
            items = json.loads(m.group(0))
        except Exception:
            items = []
    by_seed = {}
    for it in items:
        if isinstance(it, dict) and "seed" in it:
            by_seed[it["seed"]] = it
    return by_seed, compliance


def failure_type(family, spec, branch, valid, solved):
    if solved:
        return "none"
    if not valid:
        return "missing-piece"
    if family == "spectral":
        return "small-case-mirage"
    basis = spec.get("basis")
    if basis == "electric_x" and branch == "magnetic":
        return "wrong-move"
    if basis == "magnetic_z" and branch == "electric":
        return "wrong-move"
    return "small-case-mirage"


def grade(stage, arm, family, tasks, reply_path, prompt_chars,
          att_start, default_wins_map):
    by_seed, compliance = parse_reply(reply_path)
    contaminated = bool(compliance) and compliance.lower() != "none"
    records = []
    att = att_start
    for t in tasks:
        att += 1
        seed = t["seed"]
        spec = by_seed.get(seed)
        if family == "spectral":
            J, K = t["J"], t["held_K"]
        else:
            J, K = t["J"], t["K"]
        branch = "electric" if J >= K else "magnetic"
        valid, why = (rv2.valid_spec(spec) if family == "spectral"
                      else rv2.valid_est(spec)) if spec else (False,
                                                               "no entry")
        if spec and valid:
            if family == "spectral":
                E0e, gape = execute_pattern(spec, t)
            else:
                E0e, gape, _ = execute_method(spec, J, K)
            E0x, gapx = exact_spectrum(J, K)
            ee = abs(E0e - E0x) / abs(E0x)
            eg = abs(gape - gapx) / gapx if gapx > 1e-12 else float("inf")
            solved = ee <= 0.05 and eg <= 0.15
        else:
            E0e = gape = E0x = gapx = ee = eg = None
            solved = False
        records.append({
            "attempt_id": "att-s%d" % att,
            "date": DATE, "stage": stage, "arm": arm,
            "arm_family": FAMILY_OF_ARM[arm],
            "family": family, "seed": seed, "branch": branch,
            "J": J, "K": K,
            "problem": ("Z2 gauge theory, 2x2 periodic lattice, %s, "
                        "seed %d" % (family, seed)),
            "choice": spec, "valid": bool(spec and valid),
            "valid_note": why if spec else "no entry for seed",
            "outcome": "worked" if solved else "flat",
            "failure_type": failure_type(family, spec or {}, branch,
                                         bool(spec and valid), solved),
            "err_e0": ee, "err_gap": eg,
            "exact": ({"E0": E0x, "gap": gapx}
                      if E0x is not None else None),
            "default_winning": default_wins_map.get(seed),
            "prompt_chars": prompt_chars,
            "proposer": "claude-subagent", "model_route": "no-openrouter",
            "compliance": compliance,
            "contamination": contaminated,
        })
    return records, att
