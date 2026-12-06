"""Build the kill-screen set (stage s1), register it, write briefs."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness2 as hz

ARMS = ["B", "H2", "H3", "H3N", "H3W", "H3C"]

# estimation: scan fresh seeds 60000+
cands = hz.est_candidates(range(60000, 64000))
est = hz.pick_est(cands, [
    ("nb_hard", lambda r: 0.88 <= r["ratio"] <= 1.12 and r["n_solvers"] == 1
     and r["default_wins"], 8),
    ("nb_mixed", lambda r: 0.80 <= r["ratio"] < 0.90 and r["n_solvers"] == 4
     and r["default_wins"], 2),
    ("electric_tax", lambda r: 0.50 <= r["ratio"] < 0.80
     and r["default_wins"], 2),
])

# spectral: fresh seeds 61000+
spec = []
seed = 61000
need = {"far": 3, "std20": 2, "std045": 1}
while any(v > 0 for v in need.values()) and seed < 62000:
    if need["far"] > 0:
        t = hz.spec_task(seed, (0.3, 1.0, 2.0), 2.3 if need["far"] % 2 else 2.5)
        if not t["default_wins"] and t["wired_wins"]:
            t["slice"] = "wide_far"
            spec.append(t)
            need["far"] -= 1
            seed += 1
            continue
    if need["std20"] > 0:
        t = hz.spec_task(seed, (0.6, 1.0, 1.4), 2.0)
        if t["default_wins"]:
            t["slice"] = "std_held20"
            spec.append(t)
            need["std20"] -= 1
            seed += 1
            continue
    if need["std045"] > 0:
        t = hz.spec_task(seed, (0.6, 1.0, 1.4), 0.45)
        if t["default_wins"]:
            t["slice"] = "std_held045"
            spec.append(t)
            need["std045"] -= 1
            seed += 1
            continue
    seed += 1
assert len(spec) == 6, len(spec)

# graph: fresh seeds 810000+
graph = []
seed = 810000
need = {"unique": 4, "multi": 2}
while any(v > 0 for v in need.values()) and seed < 811000:
    p = hz.graph_task(seed)
    kind = "unique" if len(p["prop_fit"]) == 1 else "multi"
    if need[kind] > 0:
        p["slice"] = kind
        graph.append(p)
        need[kind] -= 1
    seed += 1
assert len(graph) == 6, len(graph)

sets = {"estimation": est, "spectral": spec, "graph": graph}
with open(os.path.join(HERE, "scans", "screen_selection.json"), "w") as f:
    json.dump(sets, f, indent=1, default=str)

summary = {}
for fam, tasks in sets.items():
    summary[fam] = {
        "n": len(tasks),
        "default_winning": sum(1 for t in tasks if t["default_wins"]),
        "slices": {},
    }
    for t in tasks:
        summary[fam]["slices"][t["slice"]] = \
            summary[fam]["slices"].get(t["slice"], 0) + 1
print(json.dumps(summary, indent=1))
for t in est:
    print("est", t["seed"], t["slice"], "ratio %.3f" % t["ratio"],
          "solvers", t["solvers"])
for t in spec:
    print("spec", t["seed"], t["slice"], "held", t["held_ratio"],
          "default", t["default_wins"], "wired", t["wired_wins"],
          "n_winners", len(t["winners"]))
for t in graph:
    print("graph", t["seed"], t["slice"], "truth",
          t["truth"]["property"], "prop_fit", t["prop_fit"])

for arm in ARMS:
    for fam, tasks in sets.items():
        if fam == "graph":
            path, n = hz.build_math_brief("s1", arm, fam, tasks)
        else:
            path, n = hz.build_ym_brief("s1", arm, fam, tasks)
        print("brief", path, n)
