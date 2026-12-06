"""Design scan 2: spectral held-ratio grid, magnetic estimation at
higher caps, and solver identities for candidate estimation tasks."""
import itertools, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ym_checker import exact_spectrum
from ym_generate import make_task
from ym_full_runner import execute_method, execute_pattern, FORMS
from ym_checker import PLAQUETTES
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
MAG_STATES = {k: sum(1 for s in range(256) if _defect(s) <= k)
              for k in range(5)}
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

form_names = list(FORMS)

def spec_count(J, shown_ratios, held_ratio):
    shown = []
    for r in shown_ratios:
        K = round(J * r, 4)
        E0, gap = exact_spectrum(J, K)
        shown.append({"J": J, "K": K, "E0": E0, "gap": gap})
    task = {"J": J, "shown": shown, "held_K": round(J * held_ratio, 4)}
    cnt = 0
    winners = []
    for e0f, gf in itertools.product(form_names, form_names):
        E0e, gape = execute_pattern({"e0_form": e0f, "gap_form": gf}, task)
        E0x, gapx = exact_spectrum(J, task["held_K"])
        if abs(E0e - E0x) / abs(E0x) <= 0.05 and abs(gape - gapx) / gapx <= 0.15:
            cnt += 1
            winners.append((e0f, gf))
    return cnt, winners

print("=== spectral: held ratio grid, shown (0.6,1.0,1.4), J=1.0 ===")
for hr in (0.3, 0.4, 0.45, 0.5, 0.55, 0.7, 1.6, 1.7, 1.8, 1.9, 2.0, 2.2, 2.4):
    c, w = spec_count(1.0, (0.6, 1.0, 1.4), hr)
    print("held %.2f solvers %d winners %s" % (hr, c, w[:4]))
print("=== spectral: shown (0.8,1.2,1.6) ===")
for hr in (0.45, 0.55, 0.65, 2.0, 2.2, 2.5):
    c, w = spec_count(1.0, (0.8, 1.2, 1.6), hr)
    print("held %.2f solvers %d winners %s" % (hr, c, w[:4]))
print("=== spectral: shown (0.5,0.9,1.3) ===")
for hr in (0.35, 1.8, 2.0, 2.3):
    c, w = spec_count(1.0, (0.5, 0.9, 1.3), hr)
    print("held %.2f solvers %d winners %s" % (hr, c, w[:4]))

def solves(spec, J, K):
    E0e, gape, _ = execute_method(spec, J, K)
    E0x, gapx = exact_spectrum(J, K)
    return (abs(E0e - E0x) / abs(E0x) <= 0.05
            and abs(gape - gapx) / gapx <= 0.15)

print()
print("=== magnetic estimation at cap 230 ===")
for seed in range(5000, 5040):
    t = make_task(seed)
    if t["J"] >= t["K"]:
        continue
    menu = [m for m in METHODS if cost(m) <= 230]
    win = [m for m in menu if solves(m, t["J"], t["K"])]
    print("seed %d J=%.3f K=%.3f solvers %d %s" % (seed, t["J"], t["K"], len(win),
          [(m["basis"][:4], m.get("keep"), m.get("sp_branch")) for m in win]))

print()
print("=== solver identities, cap 100, candidate electric seeds ===")
for seed in (5029, 5023, 5035, 5002, 5010, 5014, 5005, 5036, 5024, 5009):
    t = make_task(seed)
    menu = [m for m in METHODS if cost(m) <= 100]
    win = [(m["basis"], m.get("keep"), m.get("sp_branch")) for m in menu
           if solves(m, t["J"], t["K"])]
    print("seed %d J=%.3f K=%.3f branch %s winners %s" % (
        seed, t["J"], t["K"], "electric" if t["J"] >= t["K"] else "magnetic", win))
