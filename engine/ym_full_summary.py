"""Rebuild ym_full_run.txt from the merged ym_full_log.jsonl.

Every log line carries its spec, so each completed run is re-executed
and re-graded here. Blocked lines carry no spec and are counted as
blocked (infrastructure), never as solved or failed proposals.
"""

import json
import os
import re

import ym_full_runner as R

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    recs = []
    for line in open(os.path.join(HERE, "ym_full_log.jsonl")):
        if not line.strip():
            continue
        r = json.loads(line)
        m = re.search(r"J=([\d.]+) K=([\d.]+), seed (\d+)", r["problem"])
        J, K, seed = float(m.group(1)), float(m.group(2)), int(m.group(3))
        fam = r["family"]
        entry = {"arm": r["arm"], "family": fam, "seed": seed,
                 "branch": r["branch"], "outcome": r["outcome"],
                 "failure_type": r["failure_type"], "solved": False,
                 "blocked": r["outcome"] == "blocked"}
        spec = r.get("spec")
        if spec and not entry["blocked"]:
            if fam in (1, 2):
                E0e, gape, changed = R.execute_method(spec, J, K)
                entry["used_full"] = (
                    (spec["basis"] == "electric_x"
                     and spec.get("keep") == 8)
                    or (spec["basis"] == "magnetic_z"
                        and spec.get("keep") == 4))
            else:
                task = {t["seed"]: t for t in R.fam3_tasks()}[seed]
                E0e, gape = R.execute_pattern(spec, task)
                entry["used_full"] = False
            E0x, gapx = R.exact_spectrum(J, K)
            entry["err_e0"] = abs(E0e - E0x) / abs(E0x)
            entry["err_gap"] = abs(gape - gapx) / gapx
            entry["solved"] = (entry["err_e0"] <= 0.05
                                and entry["err_gap"] <= 0.15)
        recs.append(entry)
    lines = []
    lines.append("Full Heureka Yang-Mills LLM run, 2026-12-04, "
                 "final merged summary")
    lines.append("Proposer model: openai/gpt-6.2-astra. Total "
                 "proposer calls for the experiment: 114 of the 120 "
                 "cap (1 credit check, 86 main run, 1 failed test at "
                 "max-tokens 1500, 1 test at max-tokens 800, 25 "
                 "salvage attempts).")
    lines.append("INFRASTRUCTURE: 25 of 60 runs never reached the "
                 "proposer. The OpenRouter key's per-request "
                 "affordability fell below the requested max-tokens "
                 "mid-run (HTTP 402), in the main run and again in "
                 "the salvage rerun (affordability 727 against an "
                 "800 request by then). Those runs are counted as "
                 "blocked-infrastructure everywhere below, never as "
                 "proposer failures.")
    lines.append("Tolerances: E0 rel err <= 0.05, gap rel err <= "
                 "0.15, exact diagonalization grading.")
    lines.append("")
    for fam in (1, 2, 3):
        for arm in ("baseline", "placebo", "heureka"):
            rs = [r for r in recs if r["family"] == fam
                  and r["arm"] == arm]
            done = [r for r in rs if not r["blocked"]]
            solved = sum(1 for r in done if r["solved"])
            blocked = sum(1 for r in rs if r["blocked"])
            if done and all("err_e0" in r for r in done):
                me = sum(r["err_e0"] for r in done) / len(done)
                mg = sum(min(r["err_gap"], 10.0)
                         for r in done) / len(done)
                errs = ", mean rel err E0 %.3f, gap %.3f" % (me, mg)
            else:
                errs = ""
            fts = {}
            for r in rs:
                fts[r["failure_type"]] = fts.get(r["failure_type"],
                                                 0) + 1
            lines.append("family %d, %-8s: solved %d of %d completed "
                         "runs (%d runs total, %d blocked by "
                         "infrastructure)%s, failure types %s"
                         % (fam, arm, solved, len(done), len(rs),
                            blocked, errs, fts))
        lines.append("")
    for arm in ("baseline", "placebo", "heureka"):
        rs = [r for r in recs if r["arm"] == arm]
        done = [r for r in rs if not r["blocked"]]
        solved = sum(1 for r in done if r["solved"])
        full = sum(1 for r in done if r["solved"]
                   and r.get("used_full"))
        lines.append("TOTAL %-8s: solved %d of %d completed runs "
                     "(%d blocked by infrastructure), of which via "
                     "the full untruncated space %d"
                     % (arm, solved, len(done),
                        sum(1 for r in rs if r["blocked"]), full))
    lines.append("")
    for branch in ("electric", "magnetic"):
        for arm in ("baseline", "placebo", "heureka"):
            rs = [r for r in recs if r["arm"] == arm
                  and r["branch"] == branch and r["family"] in (1, 2)]
            done = [r for r in rs if not r["blocked"]]
            if done:
                solved = sum(1 for r in done if r["solved"])
                lines.append("families 1-2, %s branch, %-8s: solved "
                             "%d of %d completed runs"
                             % (branch, arm, solved, len(done)))
    txt = "\n".join(lines) + "\n"
    with open(os.path.join(HERE, "ym_full_run.txt"), "w") as f:
        f.write(txt)
    print(txt)


if __name__ == "__main__":
    main()
