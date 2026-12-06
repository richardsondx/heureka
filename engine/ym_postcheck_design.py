"""Design scan for the post-choice check test. No proposer calls.

Fresh seed ranges, unused by every earlier run: spectral 15000-15009
(same construction as the limits-ledger design scan), estimation
scanned from 16000. Verifies with the exact checker that the spectral
tasks discriminate and counts, per estimation task, the menu solvers
under the 100-state cap, flagging tasks where the simple local default
(single_plaquette, sp_branch electric) is a graded winner.
"""
import itertools
import os
import sys
from math import comb

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ym_checker import exact_spectrum, PLAQUETTES
from ym_generate import make_task
from ym_full_runner import execute_method, execute_pattern, FORMS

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


def spec_tasks():
    tasks = []
    for i in range(10):
        seed = 15000 + i
        rng = np.random.RandomState(seed)
        J = round(float(rng.uniform(0.7, 1.3)), 4)
        shown = []
        for r in (0.6, 1.0, 1.4):
            K = round(J * r, 4)
            E0, gap = exact_spectrum(J, K)
            shown.append({"J": J, "K": K, "E0": E0, "gap": gap})
        if i % 2 == 0:
            held_ratio = 2.0
        elif i % 4 == 1:
            held_ratio = 0.35
        else:
            held_ratio = 0.45
        tasks.append({"seed": seed, "J": J, "shown": shown,
                      "held_ratio": held_ratio,
                      "held_K": round(J * held_ratio, 4)})
    return tasks


def main():
    form_names = list(FORMS)
    print("=== spectral, seeds 15000-15009 ===")
    for t in spec_tasks():
        cnt = 0
        for e0f, gf in itertools.product(form_names, form_names):
            E0e, gape = execute_pattern({"e0_form": e0f, "gap_form": gf}, t)
            E0x, gapx = exact_spectrum(t["J"], t["held_K"])
            if (abs(E0e - E0x) / abs(E0x) <= 0.05
                    and abs(gape - gapx) / gapx <= 0.15):
                cnt += 1
        branch = "electric" if t["J"] >= t["held_K"] else "magnetic"
        print("seed %d J=%.4f held_ratio %.2f branch %s solvers %d of 100"
              % (t["seed"], t["J"], t["held_ratio"], branch, cnt))
    print()
    print("=== estimation scan, seeds 16000-16079, cap 100 ===")
    menu = [m for m in METHODS if cost(m) <= 100]
    print("menu size at cap 100:", len(menu))
    sp_elec = {"basis": "single_plaquette", "sp_branch": "electric"}
    for seed in range(16000, 16080):
        t = make_task(seed)
        win = []
        for m in menu:
            E0e, gape, _ = execute_method(m, t["J"], t["K"])
            E0x, gapx = exact_spectrum(t["J"], t["K"])
            if (abs(E0e - E0x) / abs(E0x) <= 0.05
                    and abs(gape - gapx) / gapx <= 0.15):
                win.append(m)
        branch = "electric" if t["J"] >= t["K"] else "magnetic"
        flag = " SP_ELEC_WINS" if sp_elec in win else ""
        print("seed %d J=%.4f K=%.4f branch %s solvers %d of %d%s"
              % (seed, t["J"], t["K"], branch, len(win), len(menu), flag))


if __name__ == "__main__":
    main()
