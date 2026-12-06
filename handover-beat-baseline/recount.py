"""Independent recount for the beat-the-baseline run.

Reads run-log.jsonl alone (no runner code, no proposer material) and
recounts solved per arm per set from the recorded solved flags and the
recorded exact and estimated values. A record counts as solved only
if its recorded errors are within the predicate tolerances (E0 5
percent, gap 15 percent); the stored solved flag must agree, and any
disagreement is printed as a mismatch.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

def recount(path):
    rows = [json.loads(l) for l in open(path) if l.strip()]
    sets = {}
    mismatches = []
    for r in rows:
        s = sets.setdefault(r["set"], {})
        a = s.setdefault(r["arm"], [0, 0])
        a[1] += 1
        derived = (r.get("err_e0") is not None and r.get("err_gap") is not None
                   and r["err_e0"] <= 0.05 and r["err_gap"] <= 0.15)
        if derived != bool(r.get("solved")):
            mismatches.append((r["attempt_id"], r.get("solved"), derived))
        if derived:
            a[0] += 1
    return sets, mismatches

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "run-log.jsonl")
    sets, mismatches = recount(path)
    for sname in sorted(sets):
        for arm in sorted(sets[sname]):
            s, n = sets[sname][arm]
            print("recount set %s arm %s: solved %d of %d" % (sname, arm, s, n))
    if mismatches:
        print("MISMATCHES (stored flag vs derived):", mismatches)
    else:
        print("recount: stored solved flags agree with derived counts on every record")
