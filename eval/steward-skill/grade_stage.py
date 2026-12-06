import sys, json, os
sys.path.insert(0, '.')
sys.path.insert(0, '../engine')
import harness as H
from ym_full_runner import execute_pattern
from ym_checker import exact_spectrum

CLEAN = {"", "none", "muse.read", "read"}

def fix_contamination(records):
    for r in records:
        comp = (r.get("compliance") or "").strip().lower()
        r["contamination"] = comp not in CLEAN
    return records

def spec_default_wins(tasks):
    out = {}
    for t in tasks:
        E0e, gape = execute_pattern({"e0_form": "aK2/J+b", "gap_form": "aK2/J+b"}, t)
        E0x, gapx = exact_spectrum(t["J"], t["held_K"])
        ee = abs(E0e - E0x) / abs(E0x)
        eg = abs(gape - gapx) / gapx if gapx > 1e-12 else float("inf")
        out[t["seed"]] = bool(ee <= 0.05 and eg <= 0.15)
    return out

def load_tasks(family):
    if family == "spectral":
        return H.spec_tasks(list(range(21000, 21010)))
    return json.load(open("stage1_est_selection.json"))

def grade_arm(arm, att, logf, stage="s1", reply_suffix="", chars_extra=0):
    totals = {}
    for family in ("spectral", "estimation"):
        tasks = load_tasks(family)
        if family == "spectral":
            dw = spec_default_wins(tasks)
        else:
            dw = {r["seed"]: r["default_wins"] for r in tasks}
        brief = f"briefs/{stage}_{arm}_{family}{reply_suffix}.txt"
        chars = len(open(brief).read()) + chars_extra
        reply = f"replies/{stage}_{arm}_{family}{reply_suffix}.txt"
        records, att = H.grade(stage, arm, family, tasks, reply, chars, att, dw)
        records = fix_contamination(records)
        for r in records:
            logf.write(json.dumps(r) + "\n")
        totals[family] = sum(1 for r in records if r["outcome"] == "worked")
    return totals, att

if __name__ == "__main__":
    arms = sys.argv[1:]
    att = 0
    if os.path.exists("log.jsonl"):
        att = sum(1 for _ in open("log.jsonl"))
    with open("log.jsonl", "a") as logf:
        for arm in arms:
            totals, att = grade_arm(arm, att, logf)
            print(arm, totals, "total", sum(totals.values()))
    print("attempts so far:", att)
