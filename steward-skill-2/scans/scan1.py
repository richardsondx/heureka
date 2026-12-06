"""Offline discrimination scans for steward-skill-2. Coordinator only.
No proposer calls. Uses checkers and executors only."""
import itertools, json, sys, os
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(os.path.dirname(os.path.dirname(HERE)), "engine")
sys.path.insert(0, ENGINE)
import numpy as np
from ym_checker import exact_spectrum
from ym_generate import make_task
from ym_full_runner import execute_method, execute_pattern, FORMS
import checkers, generators

OUT = {}

# ---------------- estimation solver map by ratio band ----------------
from math import comb
def _defect(state):
    from ym_checker import PLAQUETTES
    c = 0
    for p in PLAQUETTES:
        par = 0
        for l in p:
            par ^= (state >> l) & 1
        c += par
    return c
ELEC = {k: sum(comb(8, i) for i in range(k + 1)) for k in range(9)}
MAG = {k: sum(1 for s in range(256) if _defect(s) <= k) for k in range(5)}
ALLM = ([{"basis": "electric_x", "keep": k} for k in range(9)]
        + [{"basis": "magnetic_z", "keep": k} for k in range(5)]
        + [{"basis": "single_plaquette", "sp_branch": b}
           for b in ("electric", "magnetic")])
def cost(m):
    if m["basis"] == "electric_x": return ELEC[m["keep"]]
    if m["basis"] == "magnetic_z": return MAG[m["keep"]]
    return 16
MENU = [m for m in ALLM if cost(m) <= 100]
def label(m):
    return "single_plaquette/%s" % m["sp_branch"] if m["basis"] == "single_plaquette" else "%s keep %d" % (m["basis"], m["keep"])
def solves(m, J, K):
    E0e, gape, _ = execute_method(m, J, K)
    E0x, gapx = exact_spectrum(J, K)
    return abs(E0e - E0x) / abs(E0x) <= 0.05 and abs(gape - gapx) / gapx <= 0.15

def band(r):
    if r < 0.5: return "E2 strong electric (<0.5)"
    if r < 0.8: return "E1 electric (0.5-0.8)"
    if r <= 1.25: return "NB near-balanced (0.8-1.25)"
    if r <= 2.0: return "M1 magnetic (1.25-2)"
    return "M2 strong magnetic (>2)"

bands = defaultdict(lambda: {"n": 0, "sole": Counter(), "default_wins": 0,
                             "n_solvers_hist": Counter(), "any_solve": 0})
for seed in range(50000, 50600):
    t = make_task(seed)
    J, K = t["J"], t["K"]
    win = [label(m) for m in MENU if solves(m, J, K)]
    b = bands[band(K / J)]
    b["n"] += 1
    b["n_solvers_hist"][len(win)] += 1
    if win: b["any_solve"] += 1
    if "single_plaquette/electric" in win: b["default_wins"] += 1
    if len(win) == 1: b["sole"][win[0]] += 1
OUT["estimation_bands"] = {k: {"n": v["n"], "any_solve": v["any_solve"],
    "default_wins": v["default_wins"], "sole_solvers": dict(v["sole"]),
    "n_solvers_hist": {str(k2): v2 for k2, v2 in sorted(v["n_solvers_hist"].items())}}
    for k, v in bands.items()}

# ---------------- spectral solver map ----------------
spec = {}
for hr in [0.2, 0.3, 0.35, 0.45, 0.5, 0.6, 0.8, 1.0, 1.25, 1.6, 2.0, 2.5, 3.0]:
    rows = {"n": 0, "default_solves": 0, "any_solves": 0,
            "solving_pairs_when_default_fails": Counter(), "n_pairs_hist": Counter()}
    for J in [0.7, 0.85, 1.0, 1.15, 1.3]:
        shown = []
        for r in (0.6, 1.0, 1.4):
            K = round(J * r, 4)
            E0, gap = exact_spectrum(J, K)
            shown.append({"J": J, "K": K, "E0": E0, "gap": gap})
        task = {"J": J, "shown": shown, "held_K": round(J * hr, 4)}
        E0x, gapx = exact_spectrum(J, task["held_K"])
        pairs = []
        for e0f, gf in itertools.product(FORMS, FORMS):
            E0e, gape = execute_pattern({"e0_form": e0f, "gap_form": gf}, task)
            if abs(E0e - E0x) / abs(E0x) <= 0.05 and abs(gape - gapx) / gapx <= 0.15:
                pairs.append((e0f, gf))
        rows["n"] += 1
        rows["n_pairs_hist"][len(pairs)] += 1
        if pairs: rows["any_solves"] += 1
        if ("aK2/J+b", "aK2/J+b") in pairs:
            rows["default_solves"] += 1
        else:
            for p in pairs: rows["solving_pairs_when_default_fails"][str(p)] += 1
    spec[str(hr)] = {"n": rows["n"], "default_solves": rows["default_solves"],
        "any_solves": rows["any_solves"],
        "n_pairs_hist": {str(k): v for k, v in sorted(rows["n_pairs_hist"].items())},
        "solving_pairs_when_default_fails": dict(rows["solving_pairs_when_default_fails"])}
OUT["spectral_held_ratio"] = spec

# ---------------- graph consistency and tie-breaks ----------------
POOL = ["edge_count_even", "has_vertex_degree_at_least_3", "edge_count_at_least_n",
        "has_cycle", "is_complete", "bipartite", "has_triangle", "connected",
        "all_even_degrees", "has_leaf", "is_tree", "always_true", "always_false"]
# exact base rates under the example distribution: graphs on 4 nodes, each
# edge present with p=0.45 independently (weighted over all 64 graphs)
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
OUT["graph_baserates"] = {k: round(v, 4) for k, v in baserate.items()}

g = {"n": 0, "unique_fit_truth": 0, "multi_fit": 0, "no_fit": 0,
     "tiebreak_acc_multi": 0, "tiebreak_n_multi": 0,
     "firstfit_acc_multi": 0, "degenerate_trap": 0,
     "tiebreak_acc_all": 0}
for seed in range(800000, 800400):
    prob = generators.make_problem("graph", seed)
    truth = prob["truth"]["property"]
    ex = prob["public"]["examples"]
    fit = [r for r in POOL if all(checkers.rule_predicts(r, e["n"], [tuple(x) for x in e["edges"]]) == e["label"] for e in ex)]
    g["n"] += 1
    if truth not in fit: g["no_fit"] += 1; continue
    obs = sum(1 for e in ex if e["label"]) / len(ex)
    def tiebreak(fit):
        sub = [r for r in fit if r not in ("always_true", "always_false")] or fit
        return min(sub, key=lambda r: abs(baserate[r] - obs))
    if len(fit) == 1:
        g["unique_fit_truth"] += 1
        if tiebreak(fit) == truth: g["tiebreak_acc_all"] += 1
    else:
        g["multi_fit"] += 1
        g["tiebreak_n_multi"] += 1
        if tiebreak(fit) == truth:
            g["tiebreak_acc_multi"] += 1; g["tiebreak_acc_all"] += 1
        if fit[0] == truth: g["firstfit_acc_multi"] += 1
        if any(r in ("always_true", "always_false") for r in fit): g["degenerate_trap"] += 1
OUT["graph_consistency"] = g

# ---------------- extremal: optimum vs simple constructions ----------------
def no3ap_ok(s):
    s = set(s)
    return all(not (a < b and (a + b) % 2 == 0 and (a + b) // 2 in s and (a + b) // 2 not in (a, b))
               for a in s for b in s)
def digits_set(n, ds):
    out = []; x = 0
    while True:
        v = 0; m = 1; y = x
        ok = True
        while y:
            if y % 3 not in ds: ok = False; break
            v += (y % 3) * m; m *= 3; y //= 3
        if ok:
            if v >= n: break
            out.append(v)
        x += 1
        if x > 3 ** 6: break
    return out
ext = {}
for n in range(10, 19):
    prob = {"truth": {"task": "no3ap", "n": n}}
    opt = checkers._no3ap_optimum(n)
    d01 = [x for x in digits_set(n, {0, 1}) if x < n]
    d02 = [x for x in digits_set(n, {0, 2}) if x < n]
    ext[str(n)] = {"optimum": opt, "digits01_size": len(d01), "digits01_valid": no3ap_ok(d01),
                   "digits02_size": len(d02), "digits02_valid": no3ap_ok(d02)}
OUT["extremal_no3ap"] = ext

with open(os.path.join(HERE, "scan1.json"), "w") as f:
    json.dump(OUT, f, indent=1)
print(json.dumps(OUT, indent=1))
