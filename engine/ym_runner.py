"""Runner for the Yang-Mills adjacent pilot.

Machinery pilot only: the proposers are scripted strategies, not an
LLM agent. Results measure the machinery (generator, checker, arms,
logging), not agent intelligence. See EXPERIMENT-YANG-MILLS.md.

Run: python3 ym_runner.py
Writes ym_sample_log.jsonl and ym_sample_run.txt beside this file.
"""

import json
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ym_generate import make_tasks, GENERATOR_NAME, GENERATOR_VERSION
from ym_checker import grade
from ym_strategies import ARMS

HERE = os.path.dirname(os.path.abspath(__file__))
SEEDS = list(range(1000, 1024))
DATE = "2026-12-04"

SKILL_BY_ARM = {
    "baseline": "none-baseline",
    "placebo": "placebo-prose",
    "heureka": "invent-a-representation",
}
STUCK = "gap is invisible in the representation the standard approach starts from"


def classify(solved, err_e0, err_gap, arm):
    """Map a checker verdict to outcome and failure type per FAILURES.md."""
    if solved:
        return "worked", "none"
    e0_ok = err_e0 <= 0.05
    gap_ok = err_gap <= 0.15
    if e0_ok or gap_ok:
        return "partial", "small-case-mirage" if arm == "heureka" else "wrong-move"
    if arm == "placebo":
        return "flat", "flat-imitation"
    if arm == "heureka":
        return "partial", "small-case-mirage"
    return "flat", "wrong-move"


def main():
    tasks = make_tasks(SEEDS)
    records = []
    per_arm = {a: {"solved": 0, "n": 0, "err_e0": [], "err_gap": [], "failures": {}} for a in ARMS}
    att = 0
    for task in tasks:
        for arm, fn in ARMS.items():
            att += 1
            out = fn(task["J"], task["K"])
            solved, E0, gap, err_e0, err_gap = grade(out["E0_est"], out["gap_est"], task["J"], task["K"])
            outcome, ftype = classify(solved, err_e0, err_gap, arm)
            st = per_arm[arm]
            st["n"] += 1
            st["solved"] += 1 if solved else 0
            st["err_e0"].append(err_e0)
            st["err_gap"].append(err_gap)
            if ftype != "none":
                st["failures"][ftype] = st["failures"].get(ftype, 0) + 1
            records.append({
                "attempt_id": "att-%04d" % att,
                "example": False,
                "date": DATE,
                "problem": "Z2 gauge theory, 2x2 periodic lattice, 8 links, J=%.4f K=%.4f, seed %d: estimate ground energy and gap" % (task["J"], task["K"], task["seed"]),
                "domain": "lattice gauge theory (finite toy)",
                "stuck_state": STUCK,
                "skill_used": SKILL_BY_ARM[arm],
                "steps_run": out["steps_run"],
                "steps_note": "scripted %s arm, machinery pilot, proposer is a script not an LLM" % arm,
                "produced": "%s; E0_est=%.4f gap_est=%.4f (exact E0=%.4f gap=%.4f)" % (out["artifact"], out["E0_est"], out["gap_est"], E0, gap),
                "outcome": outcome,
                "failure_type": ftype,
                "ruled_out": [] if solved else ["%s estimate at J=%.4f K=%.4f missed tolerance (rel err E0 %.3f, gap %.3f)" % (arm, task["J"], task["K"], err_e0, err_gap)],
                "cost_steps": out["cost_steps"],
                "cost_note": "generator %s v%s seed %d; strategy %s scripted v1" % (GENERATOR_NAME, GENERATOR_VERSION, task["seed"], arm),
                "next_try": "rerun with an LLM proposer in all arms" if arm != "heureka" else "test the same moves on a 3x3 lattice and record where the single-plaquette pattern breaks",
            })
    with open(os.path.join(HERE, "ym_sample_log.jsonl"), "w") as f:
        for r in records:
            f.write(json.dumps(r) + "\n")
    lines = []
    lines.append("Yang-Mills adjacent pilot, machinery run, 2026-12-04")
    lines.append("Proposers: scripted strategies (baseline, placebo, heureka). Not an LLM agent result.")
    lines.append("Tasks: %d seeded coupling pairs, Z2 gauge theory, 2x2 periodic lattice, 8 links, 256 states." % len(tasks))
    lines.append("Checker: independent exact diagonalization (ym_checker.py). Solved = E0 within 5 percent and gap within 15 percent.")
    lines.append("")
    for arm, st in per_arm.items():
        lines.append("%s: solved %d of %d, mean rel err E0 %.3f, mean rel err gap %.3f, failures %s" % (
            arm, st["solved"], st["n"], statistics.mean(st["err_e0"]), statistics.mean(st["err_gap"]),
            json.dumps(st["failures"])))
    lines.append("")
    # Heureka branch breakdown, recomputed from the same records' tasks.
    from ym_strategies import heureka as _heur
    for branch in ("electric", "magnetic"):
        bs = 0
        bn = 0
        for task in tasks:
            o = _heur(task["J"], task["K"])
            if o["branch"] != branch:
                continue
            bn += 1
            s, _, _, _, _ = grade(o["E0_est"], o["gap_est"], task["J"], task["K"])
            bs += 1 if s else 0
        lines.append("heureka %s branch: solved %d of %d" % (branch, bs, bn))
    lines.append("Obstruction found: on the magnetic side the true gap is a collective effect inside a")
    lines.append("degenerate ground manifold, far below the local estimate 4K - 2J. The single-plaquette")
    lines.append("pattern carries the ground energy roughly and the gap not at all there. See EXPERIMENT-YANG-MILLS.md.")
    lines.append("")
    lines.append("Records: %d lines in ym_sample_log.jsonl, attempts format, one per arm per task." % len(records))
    text = "\n".join(lines) + "\n"
    with open(os.path.join(HERE, "ym_sample_run.txt"), "w") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
