"""Scan 3: verify the spectral wired rule across many J; NB sub-band
distribution of sole-solver estimation tasks."""
import itertools, json, sys, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(os.path.dirname(os.path.dirname(HERE)), "engine")
sys.path.insert(0, ENGINE)
import numpy as np
from ym_checker import exact_spectrum
from ym_generate import make_task
from ym_full_runner import execute_method, execute_pattern, FORMS

OUT = {}
DEFAULT = ("aK2/J+b", "aK2/J+b")
WIRED = ("aK2/J+b", "aK+b")

def winners(J, shown_ratios, held_ratio):
    shown = []
    for r in shown_ratios:
        K = round(J * r, 4)
        E0, gap = exact_spectrum(J, K)
        shown.append({"J": J, "K": K, "E0": E0, "gap": gap})
    task = {"J": J, "shown": shown, "held_K": round(J * held_ratio, 4)}
    E0x, gapx = exact_spectrum(J, task["held_K"])
    w = []
    for e0f, gf in itertools.product(FORMS, FORMS):
        E0e, gape = execute_pattern({"e0_form": e0f, "gap_form": gf}, task)
        if abs(E0e - E0x) / abs(E0x) <= 0.05 and abs(gape - gapx) / gapx <= 0.15:
            w.append((e0f, gf))
    return w

Js = [round(0.6 + 0.05 * i, 2) for i in range(17)]
for hr in [2.3, 2.5, 2.8, 3.0]:
    c = Counter()
    for J in Js:
        w = winners(J, (0.3, 1.0, 2.0), hr)
        c["n"] += 1
        if DEFAULT in w: c["default"] += 1
        if WIRED in w: c["wired"] += 1
        if w: c["any"] += 1
    OUT["wide_shown held %s" % hr] = dict(c)
# controls: wide shown, held inside range; std shown held 2.0
for name, shown_r, hr in [("wide held 1.5", (0.3, 1.0, 2.0), 1.5),
                          ("wide held 0.5", (0.3, 1.0, 2.0), 0.5),
                          ("std held 2.0", (0.6, 1.0, 1.4), 2.0),
                          ("std held 0.45", (0.6, 1.0, 1.4), 0.45)]:
    c = Counter()
    for J in Js:
        w = winners(J, shown_r, hr)
        c["n"] += 1
        if DEFAULT in w: c["default"] += 1
        if WIRED in w: c["wired"] += 1
        if w: c["any"] += 1
    OUT[name] = dict(c)

# NB sub-bands: sole-solver and default-winning counts (training seeds)
from math import comb
from ym_checker import PLAQUETTES
def _defect(state):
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
        + [{"basis": "single_plaquette", "sp_branch": b} for b in ("electric", "magnetic")])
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

sub = Counter()
for seed in range(51000, 51600):
    t = make_task(seed)
    J, K = t["J"], t["K"]
    r = K / J
    if not (0.7 <= r <= 1.45): continue
    win = [label(m) for m in MENU if solves(m, J, K)]
    if r < 0.8: b = "0.70-0.80"
    elif r < 0.9: b = "0.80-0.90"
    elif r <= 1.11: b = "0.90-1.11"
    elif r <= 1.25: b = "1.11-1.25"
    else: b = "1.25-1.45"
    sub[b + " n"] += 1
    if win: sub[b + " solvable"] += 1
    if win == ["single_plaquette/electric"]: sub[b + " sole spE"] += 1
    if "single_plaquette/electric" in win: sub[b + " spE wins"] += 1
    sub[b + " solvers hist " + str(len(win))] += 1
OUT["nb_subbands"] = dict(sub)

with open(os.path.join(HERE, "scan3.json"), "w") as f:
    json.dump(OUT, f, indent=1)
print(json.dumps(OUT, indent=1))
