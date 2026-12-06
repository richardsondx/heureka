"""Build the confirmation set (stages c1a, c1b, c1m) for arms B and
H3N, register it, write briefs. Fresh seeds only."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness2 as hz

ARMS = ["B", "H3N"]

# estimation: fresh seeds 70000+
cands = hz.est_candidates(range(70000, 73000))
est = hz.pick_est(cands, [
    ("nb_hard", lambda r: 0.88 <= r["ratio"] <= 1.12 and r["n_solvers"] == 1
     and r["default_wins"], 28),
    ("nb_mixed", lambda r: 0.80 <= r["ratio"] < 0.90 and r["n_solvers"] == 4
     and r["default_wins"], 6),
    ("electric_tax", lambda r: 0.50 <= r["ratio"] < 0.80
     and r["default_wins"], 6),
])
est_a, est_b = [], []
for i, t in enumerate(est):
    (est_a if i % 2 == 0 else est_b).append(t)

# spectral: fresh seeds 71000+
spec_far, spec_std = [], []
seed = 71000
while len(spec_far) < 18 and seed < 72000:
    t = hz.spec_task(seed, (0.3, 1.0, 2.0), 2.3 if len(spec_far) % 2 == 0 else 2.5)
    if not t["default_wins"] and t["wired_wins"]:
        t["slice"] = "wide_far"
        spec_far.append(t)
    seed += 1
seed = 71100
while len(spec_std) < 18 and seed < 72000:
    hr = 2.0 if len(spec_std) % 2 == 0 else 0.45
    t = hz.spec_task(seed, (0.6, 1.0, 1.4), hr)
    if t["default_wins"]:
        t["slice"] = "std_held20" if hr == 2.0 else "std_held045"
        spec_std.append(t)
    seed += 1
assert len(spec_far) == 18 and len(spec_std) == 18
spec_all = spec_far + spec_std
spec_a, spec_b = [], []
for i, t in enumerate(spec_all):
    (spec_a if i % 2 == 0 else spec_b).append(t)

# graph: fresh seeds 820000+
graph = []
seed = 820000
need = {"unique": 20, "multi": 4}
while any(v > 0 for v in need.values()) and seed < 821000:
    p = hz.graph_task(seed)
    kind = "unique" if len(p["prop_fit"]) == 1 else "multi"
    if need[kind] > 0:
        p["slice"] = kind
        graph.append(p)
        need[kind] -= 1
    seed += 1
assert len(graph) == 24, len(graph)
graph.sort(key=lambda p: p["seed"])

# sequence: fresh seeds 830000+
seqs = []
for seed in range(830000, 830012):
    p = hz.seq_task(seed)
    p["slice"] = "standard"
    seqs.append(p)

stages = {
    "c1a": {"estimation": est_a, "spectral": spec_a},
    "c1b": {"estimation": est_b, "spectral": spec_b},
    "c1m": {"graph": graph, "sequence": seqs},
}
for stage, sets in stages.items():
    with open(os.path.join(HERE, "scans", "confirm_selection_%s.json" % stage), "w") as f:
        json.dump(sets, f, indent=1, default=str)
    for fam, tasks in sets.items():
        print(stage, fam, "n", len(tasks), "default_winning",
              sum(1 for t in tasks if t["default_wins"]),
              "slices", {s: sum(1 for t in tasks if t["slice"] == s)
                         for s in sorted(set(t["slice"] for t in tasks))})

for arm in ARMS:
    for stage, sets in stages.items():
        for fam, tasks in sets.items():
            if fam in ("graph", "sequence"):
                path, n = hz.build_math_brief(stage, arm, fam, tasks)
            else:
                path, n = hz.build_ym_brief(stage, arm, fam, tasks)
            print("brief", path, n)
