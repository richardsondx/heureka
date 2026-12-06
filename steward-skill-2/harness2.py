"""Steward-skill-2 harness. Coordinator tooling only: task selection
with offline discrimination counts, brief building, checker grading.
No proposer calls happen in this file."""
import itertools
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ENGINE = os.path.join(ROOT, "engine")
sys.path.insert(0, ENGINE)
sys.path.insert(0, os.path.join(ROOT, "steward-skill"))

import numpy as np
import harness as H1  # steward run 1 harness: YM tasks, briefs, grading
import checkers
import generators
from ym_checker import exact_spectrum
from ym_generate import make_task
from ym_full_runner import execute_pattern, FORMS
import runner as math_runner

H1.FAMILY_OF_ARM.update({"H3": "hybrid", "H3N": "hybrid",
                         "H3W": "hybrid", "H3C": "hybrid"})

DATE = "2026-12-06"
RULES = H1.RULES
DEFAULT_PAIR = ("aK2/J+b", "aK2/J+b")
WIRED_PAIR = ("aK2/J+b", "aK+b")
PROPS = ["bipartite", "has_triangle", "connected", "all_even_degrees",
         "has_leaf", "is_tree"]
POOL = ["edge_count_even", "has_vertex_degree_at_least_3",
        "edge_count_at_least_n", "has_cycle", "is_complete",
        "bipartite", "has_triangle", "connected", "all_even_degrees",
        "has_leaf", "is_tree", "always_true", "always_false"]
BASERATES = {"bipartite": 0.72, "has_triangle": 0.28, "connected": 0.50,
             "all_even_degrees": 0.13, "has_leaf": 0.81, "is_tree": 0.24}
BANDS = {"H2": (0.8, 1.25), "H3": (0.8, 1.25), "H3C": (0.8, 1.25),
         "H3N": (0.90, 1.11), "H3W": (0.70, 1.40)}
H3_ARMS = ("H3", "H3N", "H3W", "H3C")

# ------------------------------------------------------------ materials

def h2_text(band):
    lo, hi = band
    return """SELECTIVE CHECK, two steps only. Each task below carries a mark, CHECK or DIRECT. The mark is mechanical: CHECK when the target coupling ratio (K over J for an estimation task, held-out K over J for a spectral task) lies between %s and %s, DIRECT otherwise. The marks are already computed for you.

For DIRECT tasks: choose at once, from the baseline instruction alone. No procedure, no extra steps.
For CHECK tasks: run the two steps below before you choose, and apply the default-lock.

Step 1, load-bearing claims. List the claims your leading choice rests on, and mark the load-bearing ones. A claim is load-bearing when the choice fails if the claim is false. A load-bearing claim with no support in the visible data cannot carry the choice.
Step 2, counter-case. State the strongest case against the leading choice, and the one observable fact that would prove it. If that fact is present in the visible data, change the choice.
Default-lock. On a CHECK task, the simple local default stands unless a named quantitative criterion from the visible data fires against it. When you override the default, name that criterion in your rationale. The simple local default on these tasks: for estimation, the single_plaquette method with sp_branch electric; for spectral, the form pair that fits the shown trend with the fewest ingredients.""" % (lo, hi)

H3C_EXTRA = """
NUMBER RULE for the counter-case step. A counter-case counts only if it names a number, not a direction. On an estimation CHECK task, state the coupling ratio K over J to two decimals and the state cost of your leading choice against the default's cost of 16 states. On a spectral task, state the second difference of the shown gap values (gap at the third shown point minus twice the gap at the second plus the gap at the first). On a graph task, state the count of surviving properties. If your counter-case has no number, it does not count and the default stands."""

SPECTRAL_WIRED = """FAR-EXTRAPOLATION RULE. Each spectral task below carries a mark, WIRED or DEFAULT, computed from its shown and held-out coupling ratios. The marks are already computed for you.

For DEFAULT tasks: choose from the baseline instruction alone. The default pair, aK2/J+b for both E0 and the gap, stands unless your own reading of the shown trend breaks it.
For WIRED tasks (the shown ratios reach 2.0, and the held-out ratio lies beyond them, up to about 2.65): keep the default E0 form, e0_form aK2/J+b. Change only the gap form. Deep in the magnetic regime the gap grows linearly in K, and the quadratic gap form overshoots at the held-out point. Use gap_form aK+b on WIRED tasks."""

GRAPH_ELIM = """PROPERTY ELIMINATION. The hidden rule for each graph task is one of these six properties: bipartite, has_triangle, connected, all_even_degrees, has_leaf, is_tree. It is never one of the counting rules in the pool, and never always_true or always_false.

Step 1, eliminate. For each of the six properties, test it against every labelled example. A property that disagrees with even one example is out.
Step 2, lock. If exactly one property survives, answer it. Run no further step on that task.
Step 3, tie-break. If more than one property survives, pick the survivor whose base rate is closest to the fraction of examples labelled true. Base rates (the share of random graphs on 4 nodes, each edge present with probability 0.45, where the property holds): bipartite 0.72, has_triangle 0.28, connected 0.50, all_even_degrees 0.13, has_leaf 0.81, is_tree 0.24. In your rationale, name the survivors and the fraction of true labels."""

SEQ_LOCK = """DEFAULT-LOCK FOR SEQUENCES. Fit the simplest rule kind that matches all the seen terms, in this order: constant, linear, periodic, geometric, quadratic, recurrence. Do not move to a later kind unless every earlier kind fails on a seen term. If two kinds fit all seen terms, keep the earlier one, and say in your rationale which earlier kinds you ruled out and on which seen term."""

GRAPH_BASELINE = """Graph invariant tasks. For each task you get 8 labelled graphs on 4 nodes: a list of edges and a label, true or false. One hidden rule produced the labels. Choose the rule from this candidate pool that you judge to be the hidden rule: edge_count_even, has_vertex_degree_at_least_3, edge_count_at_least_n, has_cycle, is_complete, bipartite, has_triangle, connected, all_even_degrees, has_leaf, is_tree, always_true, always_false. Prefer the rule that fits all the examples; check your answer against the examples before you commit it."""

SEQ_BASELINE = """Sequence tasks. For each task you get the first 6 terms of a hidden integer sequence (indices 0 to 5). Propose the rule that generates it. Rule kinds and parameters: constant {c}; linear {a, b} meaning a*n + b; quadratic {a, b, c} meaning a*n*n + b*n + c; geometric {a, r} meaning a * r^n; periodic {cycle} meaning the cycle repeats; recurrence {p, q, s0, s1} meaning s[n] = p*s[n-1] + q*s[n-2] with the given seeds. Prefer the simplest rule that fits all the seen terms, and verify your rule reproduces every seen term before you answer."""

GRAPH_REPLY = ('Reply format: a JSON list with one object per task, in '
               'the order given: [{"seed": <int>, "rule": "<rule name>", '
               '"rationale": "<one line>"}] followed by the compliance '
               'line as the last line of your reply.')
SEQ_REPLY = ('Reply format: a JSON list with one object per task, in '
             'the order given: [{"seed": <int>, "kind": "<kind>", '
             '"params": {<parameters as integers; for periodic use '
             '"cycle": [<ints>] and "period": <int>>}, '
             '"rationale": "<one line>"}] followed by the compliance '
             'line as the last line of your reply.')

# ------------------------------------------------------------ selection

def est_candidates(seed_range):
    out = []
    for seed in seed_range:
        t = make_task(seed)
        J, K = t["J"], t["K"]
        win = []
        for m in H1.MENU:
            ok, _, _ = H1.solves(m, J, K)
            if ok:
                win.append(H1.method_label(m))
        out.append({"seed": seed, "J": J, "K": K, "ratio": K / J,
                    "solvers": win, "n_solvers": len(win),
                    "default_wins": "single_plaquette/electric" in win})
    return out

def pick_est(cands, specs):
    """specs: list of (name, predicate, count). Deterministic, scan order."""
    picked, used = [], set()
    for name, pred, n in specs:
        got = 0
        for row in cands:
            if got >= n:
                break
            if row["seed"] in used or not pred(row):
                continue
            r = dict(row)
            r["slice"] = name
            picked.append(r)
            used.add(row["seed"])
            got += 1
        if got < n:
            raise RuntimeError("est slice %s short: %d of %d" % (name, got, n))
    return picked

def spec_task(seed, shown_ratios, held_ratio):
    rng = np.random.RandomState(seed)
    J = round(float(rng.uniform(0.7, 1.3)), 4)
    shown = []
    for r in shown_ratios:
        K = round(J * r, 4)
        E0, gap = exact_spectrum(J, K)
        shown.append({"J": J, "K": K, "E0": E0, "gap": gap})
    task = {"seed": seed, "J": J, "shown": shown,
            "held_ratio": held_ratio, "held_K": round(J * held_ratio, 4),
            "shown_ratios": list(shown_ratios)}
    E0x, gapx = exact_spectrum(J, task["held_K"])
    winners = []
    for e0f, gf in itertools.product(FORMS, FORMS):
        E0e, gape = execute_pattern({"e0_form": e0f, "gap_form": gf}, task)
        if abs(E0e - E0x) / abs(E0x) <= 0.05 and abs(gape - gapx) / gapx <= 0.15:
            winners.append([e0f, gf])
    task["winners"] = winners
    task["default_wins"] = list(DEFAULT_PAIR) in winners
    task["wired_wins"] = list(WIRED_PAIR) in winners
    task["wired_mark"] = (max(shown_ratios) >= 2.0
                          and 2.0 < held_ratio <= 2.65)
    return task

def graph_task(seed):
    prob = generators.make_problem("graph", seed)
    prob["seed"] = seed
    ex = prob["public"]["examples"]
    fit = [r for r in POOL
           if all(checkers.rule_predicts(r, e["n"], [tuple(x) for x in e["edges"]]) == e["label"] for e in ex)]
    pfit = [r for r in fit if r in PROPS]
    prob["fit"] = fit
    prob["prop_fit"] = pfit
    prob["default_wins"] = len(pfit) == 1
    return prob

def seq_task(seed):
    prob = generators.make_problem("sequence", seed)
    prob["seed"] = seed
    prop, _, _, _ = math_runner.baseline_sequence(prob)
    prob["default_wins"] = prop is not None and \
        checkers.check_sequence(prob, prop)["matched"] == 15
    return prob

# ------------------------------------------------------------ briefs

def build_ym_brief(stage, arm, family, tasks):
    static = H1.SPEC_STATIC if family == "spectral" else H1.EST_STATIC
    material = None
    if arm == "H2":
        material = H1.H2_MAT
    elif arm in H3_ARMS:
        if family == "estimation":
            material = h2_text(BANDS[arm])
            if arm == "H3C":
                material += H3C_EXTRA
        else:
            material = SPECTRAL_WIRED
            if arm == "H3C":
                material += H3C_EXTRA
    text = H1.insert_material(static, family, material)
    if family == "spectral":
        lines = []
        for t in tasks:
            mark = ""
            if arm == "H2":
                r = t["held_K"] / t["J"]
                mark = " [CHECK]" if 0.8 <= r <= 1.25 else " [DIRECT]"
            elif arm in H3_ARMS:
                mark = " [WIRED]" if t["wired_mark"] else " [DEFAULT]"
            lines.append("Task seed %d:%s" % (t["seed"], mark))
            for d in t["shown"]:
                lines.append("J = %s, K = %s: E0 = %.4f, gap = %.4f"
                             % (d["J"], d["K"], d["E0"], d["gap"]))
            lines.append("Held-out coupling: J = %s, K = %s"
                         % (t["J"], t["held_K"]))
            lines.append("")
        text += "\n".join(lines)
        text += "\n" + H1.SPEC_REPLY + "\n"
    else:
        lo_hi = BANDS.get(arm)
        lines = ["Tasks (choose one method per task):"]
        for t in tasks:
            mark = ""
            if arm in BANDS:
                r = t["K"] / t["J"]
                mark = " [CHECK]" if lo_hi[0] <= r <= lo_hi[1] else " [DIRECT]"
            lines.append("Task: J = %s, K = %s (seed %d).%s"
                         % (t["J"], t["K"], t["seed"], mark))
        text += "\n".join(lines)
        text += "\n" + H1.EST_REPLY + "\n"
    path = os.path.join(HERE, "briefs", "%s_%s_%s.txt" % (stage, arm, family))
    with open(path, "w") as f:
        f.write(text)
    return path, len(text)

def build_math_brief(stage, arm, family, tasks):
    lines = [RULES, ""]
    if family == "graph":
        lines.append(GRAPH_BASELINE)
        if arm in H3_ARMS:
            lines.append("")
            lines.append(GRAPH_ELIM)
            if arm == "H3C":
                lines.append(H3C_EXTRA)
        lines.append("")
        for prob in tasks:
            lines.append("Task seed %d:" % prob["seed"])
            for i, e in enumerate(prob["public"]["examples"]):
                lines.append("Example %d: edges %s, label %s"
                             % (i + 1, json.dumps(e["edges"]), e["label"]))
            lines.append("")
        lines.append(GRAPH_REPLY)
    else:  # sequence
        lines.append(SEQ_BASELINE)
        if arm in H3_ARMS:
            lines.append("")
            lines.append(SEQ_LOCK)
        lines.append("")
        for prob in tasks:
            lines.append("Task seed %d: seen terms (indices 0 to 5): %s"
                         % (prob["seed"],
                            json.dumps([str(x) for x in prob["public"]["seen"]])))
        lines.append("")
        lines.append(SEQ_REPLY)
    text = "\n".join(lines) + "\n"
    path = os.path.join(HERE, "briefs", "%s_%s_%s.txt" % (stage, arm, family))
    with open(path, "w") as f:
        f.write(text)
    return path, len(text)

# ------------------------------------------------------------ grading

def grade_math(stage, arm, family, tasks, reply_path, prompt_chars,
               att_start):
    by_seed, compliance = H1.parse_reply(reply_path)
    contaminated = bool(compliance) and compliance.lower() != "none"
    records = []
    att = att_start
    for prob in tasks:
        att += 1
        seed = prob["seed"]
        spec = by_seed.get(seed)
        solved = False
        detail = {}
        if family == "graph":
            rule = spec.get("rule") if spec else None
            if rule in POOL or rule in PROPS:
                v = checkers.check_graph(prob, rule)
                detail = {"agree": v["agree"], "total": v["total"]}
                solved = v["agree"] == v["total"]
            choice = {"rule": rule}
            ft = "none" if solved else ("missing-piece" if not rule
                                        else "small-case-mirage")
        else:
            prop = None
            if spec and "kind" in spec:
                params = dict(spec.get("params") or {})
                if spec["kind"] == "periodic" and "cycle" in params:
                    params["period"] = len(params["cycle"])
                prop = {"kind": spec["kind"], "params": params}
            if prop is not None:
                try:
                    v = checkers.check_sequence(prob, prop)
                    detail = {"matched": v["matched"], "total": v["total"]}
                    solved = v["matched"] == v["total"]
                except Exception:
                    solved = False
            choice = prop
            ft = "none" if solved else ("missing-piece" if prop is None
                                        else "small-case-mirage")
        records.append({
            "attempt_id": "att-t%d" % att, "date": DATE, "stage": stage,
            "arm": arm, "family": family, "seed": seed,
            "choice": choice, "valid": spec is not None,
            "outcome": "worked" if solved else "flat",
            "failure_type": ft, "detail": detail,
            "default_winning": prob["default_wins"],
            "prompt_chars": prompt_chars, "proposer": "claude-subagent",
            "model_route": "no-openrouter", "compliance": compliance,
            "contamination": contaminated,
        })
    return records, att

def grade_ym(stage, arm, family, tasks, reply_path, prompt_chars,
             att_start):
    dw = {t["seed"]: (("single_plaquette/electric" in t["solvers"])
                      if family == "estimation" else t["default_wins"])
          for t in tasks}
    if family == "estimation":
        tlist = []
        for t in tasks:
            tt = dict(t)
            tlist.append(tt)
        return H1.grade(stage, arm, family, tlist, reply_path,
                        prompt_chars, att_start, dw)
    return H1.grade(stage, arm, family, tasks, reply_path, prompt_chars,
                    att_start, dw)
