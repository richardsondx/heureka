"""Scan 2: spectral shown-set designs where the default pair fails but
some pair solves; graph property-restricted tie-break analysis."""
import itertools, json, sys, os, random
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(os.path.dirname(os.path.dirname(HERE)), "engine")
sys.path.insert(0, ENGINE)
from ym_checker import exact_spectrum
from ym_full_runner import execute_pattern, FORMS
import checkers, generators

OUT = {}
DEFAULT = ("aK2/J+b", "aK2/J+b")

def spec_eval(J, shown_ratios, held_ratio):
    shown = []
    for r in shown_ratios:
        K = round(J * r, 4)
        E0, gap = exact_spectrum(J, K)
        shown.append({"J": J, "K": K, "E0": E0, "gap": gap})
    task = {"J": J, "shown": shown, "held_K": round(J * held_ratio, 4)}
    E0x, gapx = exact_spectrum(J, task["held_K"])
    winners = []
    for e0f, gf in itertools.product(FORMS, FORMS):
        E0e, gape = execute_pattern({"e0_form": e0f, "gap_form": gf}, task)
        if abs(E0e - E0x) / abs(E0x) <= 0.05 and abs(gape - gapx) / gapx <= 0.15:
            winners.append((e0f, gf))
    return winners

# Designs: (shown ratios, held ratios to test)
designs = {
    "low_shown": ((0.3, 0.5, 0.7), [1.0, 1.4, 1.8, 2.2]),
    "high_shown": ((1.4, 1.8, 2.2), [0.4, 0.6, 0.8, 1.0]),
    "wide_shown": ((0.3, 1.0, 2.0), [0.5, 0.7, 1.5, 2.5]),
    "mid_shown": ((0.8, 1.0, 1.2), [0.4, 0.6, 1.6, 2.0]),
    "std_shown_far": ((0.6, 1.0, 1.4), [0.25, 3.5]),
}
res = {}
for name, (shown_r, helds) in designs.items():
    for hr in helds:
        agg = {"n": 0, "default_solves": 0, "any": 0, "winners_when_default_fails": Counter()}
        for J in [0.7, 0.85, 1.0, 1.15, 1.3]:
            w = spec_eval(J, shown_r, hr)
            agg["n"] += 1
            if w: agg["any"] += 1
            if DEFAULT in w: agg["default_solves"] += 1
            else:
                for p in w: agg["winners_when_default_fails"][str(p)] += 1
        res["%s held %s" % (name, hr)] = {
            "n": agg["n"], "default_solves": agg["default_solves"], "any": agg["any"],
            "winners_when_default_fails": dict(agg["winners_when_default_fails"])}
OUT["spectral_designs"] = res

# Which single forms win for E0 and gap separately, in the separating
# designs: marginal winner counts (e0 form of any winning pair, gap form)
marg = {"e0": Counter(), "gap": Counter(), "pairs": Counter(), "tasks": 0}
for name, (shown_r, helds) in designs.items():
    for hr in helds:
        for J in [0.7, 0.85, 1.0, 1.15, 1.3]:
            w = spec_eval(J, shown_r, hr)
            if DEFAULT in w or not w: continue
            marg["tasks"] += 1
            for (a, b) in w:
                marg["e0"][a] += 1; marg["gap"][b] += 1; marg["pairs"][str((a, b))] += 1
OUT["spectral_separating_marginals"] = {
    "tasks_where_default_fails_but_something_solves": marg["tasks"],
    "e0_form_counts": dict(marg["e0"]), "gap_form_counts": dict(marg["gap"]),
    "pair_counts": dict(marg["pairs"])}

# ---------------- graph: property-restricted analysis ----------------
POOL = ["edge_count_even", "has_vertex_degree_at_least_3", "edge_count_at_least_n",
        "has_cycle", "is_complete", "bipartite", "has_triangle", "connected",
        "all_even_degrees", "has_leaf", "is_tree", "always_true", "always_false"]
PROPS = ["bipartite", "has_triangle", "connected", "all_even_degrees", "has_leaf", "is_tree"]
pairs4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
baserate = {}
for rule in POOL:
    tot = 0.0; tru = 0.0
    for mask in range(64):
        edges = [pairs4[b] for b in range(6) if mask & (1 << b)]
        w = (0.45 ** len(edges)) * (0.55 ** (6 - len(edges)))
        tot += w
        if checkers.rule_predicts(rule, 4, edges): tru += w
    baserate[rule] = tru / tot

g = {"n": 0, "one_prop_fits": 0, "multi_prop_fits": 0,
     "prop_only_baserate_acc": 0, "prop_only_baserate_acc_multi": 0,
     "multi_prop_n": 0, "no_prop_fits": 0}
for seed in range(800000, 800400):
    prob = generators.make_problem("graph", seed)
    truth = prob["truth"]["property"]
    ex = prob["public"]["examples"]
    fit = [r for r in POOL if all(checkers.rule_predicts(r, e["n"], [tuple(x) for x in e["edges"]]) == e["label"] for e in ex)]
    pfit = [r for r in fit if r in PROPS]
    g["n"] += 1
    obs = sum(1 for e in ex if e["label"]) / len(ex)
    if not pfit: g["no_prop_fits"] += 1; continue
    pick = min(pfit, key=lambda r: abs(baserate[r] - obs))
    if len(pfit) == 1:
        g["one_prop_fits"] += 1
        if pick == truth: g["prop_only_baserate_acc"] += 1
    else:
        g["multi_prop_fits"] += 1; g["multi_prop_n"] += 1
        if pick == truth:
            g["prop_only_baserate_acc"] += 1; g["prop_only_baserate_acc_multi"] += 1
OUT["graph_property_restricted"] = g

with open(os.path.join(HERE, "scan2.json"), "w") as f:
    json.dump(OUT, f, indent=1)
print(json.dumps(OUT, indent=1))
