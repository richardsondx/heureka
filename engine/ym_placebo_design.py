"""Offline task design for the beat-placebo run. No LLM calls.

Evaluates every method in the menu on candidate tasks under several
cost caps, so the chosen tasks discriminate: at least one method
under the cap solves, and not every method under the cap solves.
Also counts solving form pairs for spectral pattern tasks.
"""
import itertools
import json
import math
import sys, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ym_checker import exact_spectrum, PLAQUETTES
from ym_generate import make_task
from ym_full_runner import execute_method, execute_pattern, FORMS

# state counts per method
from math import comb
ELEC_STATES = {k: sum(comb(8, i) for i in range(k + 1)) for k in range(9)}
def _defect(state):
    c = 0
    for p in PLAQUETTES:
        par = 0
        for l in p:
            par ^= (state >> l) & 1
        c += par
    return c
MAG_STATES = {}
for k in range(5):
    MAG_STATES[k] = sum(1 for s in range(256) if _defect(s) <= k)

METHODS = ([{"basis": "electric_x", "keep": k} for k in range(9)]
           + [{"basis": "magnetic_z", "keep": k} for k in range(5)]
           + [{"basis": "single_plaquette", "sp_branch": b}
              for b in ("electric", "magnetic")])

def cost(spec):
    if spec["basis"] == "electric_x":
        return ELEC_STATES[spec["keep"]]
    if spec["basis"] == "magnetic_z":
        return MAG_STATES[spec["keep"]]
    return 16

def solves(spec, J, K):
    E0e, gape, _ = execute_method(spec, J, K)
    E0x, gapx = exact_spectrum(J, K)
    return (abs(E0e - E0x) / abs(E0x) <= 0.05
            and abs(gape - gapx) / gapx <= 0.15)

print("electric states:", ELEC_STATES)
print("magnetic states:", MAG_STATES)
print()
for cap in (64, 100, 170, 230):
    menu = [m for m in METHODS if cost(m) <= cap]
    print("cap", cap, "menu size", len(menu))

print()
print("=== estimation candidates (seeds 5000..5039) ===")
rows = []
for seed in range(5000, 5040):
    t = make_task(seed)
    J, K = t["J"], t["K"]
    branch = "electric" if J >= K else "magnetic"
    for cap in (100, 170):
        menu = [m for m in METHODS if cost(m) <= cap]
        n = sum(1 for m in menu if solves(m, J, K))
        rows.append((seed, branch, round(J, 3), round(K, 3), cap, n, len(menu)))
for r in rows:
    if r[5] and r[4] == 100:
        print("seed %d %s J=%.3f K=%.3f cap100 solvers %d/%d" % (r[0], r[1], r[2], r[3], r[5], r[6]))

print()
print("cap170 for comparison, tasks with 1..8 solvers:")
for r in rows:
    if r[4] == 170 and 1 <= r[5] <= 8:
        print("seed %d %s J=%.3f K=%.3f cap170 solvers %d/%d" % (r[0], r[1], r[2], r[3], r[5], r[6]))

print()
print("=== spectral candidates ===")
form_names = list(FORMS)
for i in range(14):
    rng = np.random.RandomState(6000 + i)
    J = round(float(rng.uniform(0.7, 1.3)), 4)
    for held_ratio, tag in ((2.0, "magnetic"), (0.45, "electric"),
                            (2.6, "magnetic"), (0.35, "electric")):
        shown = []
        for r in (0.6, 1.0, 1.4):
            K = round(J * r, 4)
            E0, gap = exact_spectrum(J, K)
            shown.append({"J": J, "K": K, "E0": E0, "gap": gap})
        task = {"seed": 6000 + i, "J": J, "shown": shown,
                "held_ratio": held_ratio, "held_K": round(J * held_ratio, 4)}
        cnt = 0
        for e0f, gf in itertools.product(form_names, form_names):
            E0e, gape = execute_pattern({"e0_form": e0f, "gap_form": gf}, task)
            E0x, gapx = exact_spectrum(J, task["held_K"])
            if (abs(E0e - E0x) / abs(E0x) <= 0.05
                    and abs(gape - gapx) / gapx <= 0.15):
                cnt += 1
        print("seed %d held %s ratio %.2f solving pairs %d/100" % (6000 + i, tag, held_ratio, cnt))
