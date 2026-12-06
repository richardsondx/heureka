"""Grade one stage's replies from a selection file. Usage:
python3 grade_stage.py <stage> <selection.json> <arm1,arm2,...>"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness2 as hz

stage, selfile, arms_csv = sys.argv[1], sys.argv[2], sys.argv[3]
arms = arms_csv.split(",")
with open(selfile) as f:
    sets = json.load(f)

# brief prompt lengths, recomputed from the written brief files
def brief_len(arm, fam):
    p = os.path.join(HERE, "briefs", "%s_%s_%s.txt" % (stage, arm, fam))
    with open(p) as f:
        return len(f.read())

all_records = []
att = 0
tables = {}
for arm in arms:
    tables[arm] = {}
    for fam, tasks in sets.items():
        reply = os.path.join(HERE, "replies", "%s_%s_%s.txt" % (stage, arm, fam))
        if fam == "graph" or fam == "sequence":
            recs, att = hz.grade_math(stage, arm, fam, tasks, reply,
                                       brief_len(arm, fam), att)
        else:
            recs, att = hz.grade_ym(stage, arm, fam, tasks, reply,
                                    brief_len(arm, fam), att)
        all_records.extend(recs)
        tables[arm][fam] = recs

with open(os.path.join(HERE, "log.jsonl"), "a") as f:
    for r in all_records:
        f.write(json.dumps(r, default=str) + "\n")

def solved(recs):
    return sum(1 for r in recs if r["outcome"] == "worked")

base = {fam: {r["seed"]: r["outcome"] == "worked" for r in recs}
        for fam, recs in tables[arms[0]].items()} if arms[0] == "B" else None
print("stage", stage)
for arm in arms:
    tot = sum(solved(recs) for recs in tables[arm].values())
    line = ["%s total %d" % (arm, tot)]
    for fam, recs in tables[arm].items():
        line.append("%s %d/%d" % (fam, solved(recs), len(recs)))
    print(" | ".join(line))
    if arm != "B" and base is not None:
        losses = 0
        rawdw = 0
        for fam, recs in tables[arm].items():
            for r in recs:
                if r["default_winning"] and r["outcome"] != "worked":
                    rawdw += 1
                    if base[fam].get(r["seed"]):
                        losses += 1
        print("   margin vs B: %+d | losses on default-winning "
              "(baseline solved): %d | raw failures on default-winning: %d"
              % (tot - sum(solved(r) for r in tables["B"].values()),
                 losses, rawdw))
cont = [r for r in all_records if r["contamination"]]
print("contaminated records:", len(cont))
for r in all_records:
    if r["outcome"] != "worked":
        print("miss", r["arm"], r["family"], r["seed"], r["failure_type"],
              json.dumps(r["choice"], default=str)[:110])
