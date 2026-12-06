"""Beat-the-baseline runner v2 (Handover run, Stage 1 v01 / Stage 2 v01).

Repairs versus the one-card runner:
- Unit 1: the inspect step tests each draft at TWO sizes. Estimation
  drafts run on a single plaquette (16 states) and on the full 2 by 2
  system at two visible couplings that are not the graded coupling.
  Spectral drafts are checked on the shown couplings and at a visible
  validation coupling. A draft that passes the small size and fails
  the large one is a small-case mirage, and the feedback says so.
- Unit 2: the Heureka arm loads heureka-material-v2.md (the card, the
  pilot magnetic obstruction record with task ids, the two-size rule).

Both arms get the same two-call, two-size runner. The arms differ only
in material: baseline gets a competent generic instruction, Heureka
gets material v2. Grading is offline by engine/ym_checker.py exact
diagonalization (energy within 5 percent, gap within 15 percent),
which shares no code with the method execution imported from
engine/ym_full_runner.py.

Proposer: google/gemini-4-neon only, sequential calls, max-tokens
24000. The token setting was raised from 4000 in the continuation
session: the beat-placebo run showed Neon returns empty content at
4000, 8000, and 12000 on these prompts because its reasoning consumes
the budget, and only returned content at 24000. Max-tokens is an
operational setting, not part of the predicate. The 200-call cap
still binds. Total cap for the whole Handover run: 200 calls, counted
in calls_state.json in this folder, probe included. Raw replies are
cached per set in raw_<set>.json so a rerun never spends twice.
"""

import json
import os
import re
import subprocess
import sys
import time
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(os.path.dirname(HERE), "engine")
sys.path.insert(0, ENGINE)

import numpy as np
from ym_checker import exact_spectrum, PLAQUETTES
from ym_generate import make_task
from ym_full_runner import execute_method, execute_pattern, FORMS

MODEL = "google/gemini-4-neon"
HELPER = os.path.expanduser(
    "~/workspace/custom-connectors/custom.openrouter-chat/bin/or_chat.py")
MAX_TOKENS = 24000
TOTAL_CAP = 200
EST_CAP = 100
DATE = "2026-12-04"
STATE_PATH = os.path.join(HERE, "calls_state.json")
LOG_PATH = os.path.join(HERE, "run-log.jsonl")
VISIBLE_PAIRS = [(1.2, 0.5), (0.7, 1.3)]
VAL_RATIO = 1.2

# ---------------------------------------------------------------- state

def load_state():
    if os.path.exists(STATE_PATH):
        with open(STATE_PATH) as f:
            return json.load(f)
    return {"calls": 0}

def save_state(st):
    with open(STATE_PATH, "w") as f:
        json.dump(st, f)

STATE = load_state()

def call_proposer(prompt, cache, key):
    if key in cache:
        return cache[key]
    if STATE["calls"] >= TOTAL_CAP:
        raise RuntimeError("total call cap %d reached" % TOTAL_CAP)
    STATE["calls"] += 1
    save_state(STATE)
    out = subprocess.run(
        [sys.executable, HELPER, "--model", MODEL,
         "--max-tokens", str(MAX_TOKENS)],
        input=prompt, capture_output=True, text=True, timeout=900)
    text = (out.stdout or "").strip()
    if not text:
        err = (out.stderr or "")[:300]
        raise RuntimeError("empty proposer reply (infra): %s" % err)
    cache[key] = text
    return text

# ---------------------------------------------------------------- tasks

def spec_tasks(seeds):
    tasks = []
    for i, seed in enumerate(seeds):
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

def est_tasks(seeds):
    return [make_task(s) for s in seeds]

def branch_of(J, K):
    return "electric" if J >= K else "magnetic"

# ------------------------------------------------------- cost and validity

ELEC_STATES = {k: sum(comb(8, i) for i in range(k + 1)) for k in range(9)}

def _defect(state):
    c = 0
    for p in PLAQUETTES:
        par = 0
        for link in p:
            par ^= (state >> link) & 1
        c += par
    return c

MAG_STATES = {k: sum(1 for s in range(256) if _defect(s) <= k)
              for k in range(5)}

def est_cost(spec):
    if spec.get("basis") == "electric_x":
        return ELEC_STATES[int(spec["keep"])]
    if spec.get("basis") == "magnetic_z":
        return MAG_STATES[int(spec["keep"])]
    if spec.get("basis") == "single_plaquette":
        return 16
    return None

def valid_est(spec):
    if not isinstance(spec, dict):
        return False, "not an object"
    basis = spec.get("basis")
    if basis == "electric_x":
        k = spec.get("keep")
        if not isinstance(k, int) or not (0 <= k <= 8):
            return False, "keep must be int 0..8"
    elif basis == "magnetic_z":
        k = spec.get("keep")
        if not isinstance(k, int) or not (0 <= k <= 4):
            return False, "keep must be int 0..4"
    elif basis == "single_plaquette":
        if spec.get("sp_branch") not in ("electric", "magnetic"):
            return False, "sp_branch must be electric or magnetic"
    else:
        return False, "bad basis"
    c = est_cost(spec)
    if c is None or c > EST_CAP:
        return False, "cost %s over cap %d" % (c, EST_CAP)
    return True, ""

def valid_spec(spec):
    if not isinstance(spec, dict):
        return False, "not an object"
    if spec.get("e0_form") not in FORMS or spec.get("gap_form") not in FORMS:
        return False, "forms must be from the list"
    return True, ""

# ------------------------------------------------------------ inspect step

def _visible_H(J, K):
    H = np.zeros((16, 16))
    for s in range(16):
        H[s, s] = -K if bin(s).count("1") % 2 == 0 else K
        for link in range(4):
            H[s, s ^ (1 << link)] += -J
    return H

def est_on_plaquette(spec, J, K):
    """The draft's basis rule on the single-plaquette system (size 1)."""
    H = _visible_H(J, K)
    exact = np.linalg.eigvalsh(H)
    basis = spec["basis"]
    if basis == "single_plaquette":
        return float(exact[0]), float(exact[1] - exact[0]), 16
    if basis == "electric_x":
        keep = min(int(spec["keep"]), 4)
        states = [s for s in range(16) if bin(s).count("1") <= keep]
    else:  # magnetic_z: defect of the one plaquette is its parity
        keep = int(spec["keep"])
        states = [s for s in range(16)
                  if (bin(s).count("1") % 2) <= min(keep, 1)]
    if len(states) < 2:
        return None, None, len(states)
    M = H[np.ix_(states, states)]
    ev = np.linalg.eigvalsh(M)
    return float(ev[0]), float(ev[1] - ev[0]), len(states)

def est_feedback(spec, task):
    """Two-size feedback text for an estimation draft."""
    J, K = task["J"], task["K"]
    parts = []
    E0p, gapp, dimp = est_on_plaquette(spec, J, K)
    E0x, gapx = exact_spectrum(J, K)
    if E0p is None:
        parts.append("size 1 (single plaquette): draft not executable there")
    else:
        ev = np.linalg.eigvalsh(_visible_H(J, K))
        pE0, pgap = float(ev[0]), float(ev[1] - ev[0])
        ee = abs(E0p - pE0) / abs(pE0)
        eg = abs(gapp - pgap) / pgap if pgap > 1e-12 else float("inf")
        parts.append(
            "size 1 (single plaquette at the task couplings): the draft "
            "rule keeps %d states; its plaquette E0 err %.3f, gap err %.3f"
            % (dimp, ee, eg))
    for (Jv, Kv) in VISIBLE_PAIRS:
        try:
            E0e, gape, _ = execute_method(spec, Jv, Kv)
            E0t, gapt = exact_spectrum(Jv, Kv)
            ee = abs(E0e - E0t) / abs(E0t)
            eg = abs(gape - gapt) / gapt if gapt > 1e-12 else float("inf")
            parts.append(
                "size 2 (full 2x2 at visible J=%.1f K=%.1f): E0 err %.3f, "
                "gap err %.3f" % (Jv, Kv, ee, eg))
        except Exception as e:
            parts.append("size 2 (visible J=%.1f K=%.1f): not executable (%s)"
                         % (Jv, Kv, e))
    return "; ".join(parts)

def spec_feedback(spec, task):
    """Fit feedback for a spectral draft: shown residuals plus a
    visible validation coupling (ratio %.1f, not shown, not held)."""
    J = task["J"]
    Kv = round(J * VAL_RATIO, 4)
    vtask = {"J": J, "shown": task["shown"], "held_K": Kv}
    try:
        E0e, gape = execute_pattern(spec, vtask)
    except Exception as e:
        return "draft not executable (%s)" % e
    E0t, gapt = exact_spectrum(J, Kv)
    ee = abs(E0e - E0t) / abs(E0t)
    eg = abs(gape - gapt) / gapt if gapt > 1e-12 else float("inf")
    res = []
    for d in task["shown"]:
        t2 = {"J": J, "shown": task["shown"], "held_K": d["K"]}
        try:
            pe, pg = execute_pattern(spec, t2)
            res.append("K=%.4f: E0 err %.3f gap err %.3f"
                       % (d["K"], abs(pe - d["E0"]) / abs(d["E0"]),
                          abs(pg - d["gap"]) / d["gap"]))
        except Exception:
            res.append("K=%.4f: not executable" % d["K"])
    return ("fit on shown couplings: %s; prediction at visible validation "
            "K=%.4f (ratio %.1f): E0 err %.3f, gap err %.3f"
            % ("; ".join(res), Kv, VAL_RATIO, ee, eg))

# ---------------------------------------------------------------- prompts

BASELINE_MATERIAL = """You are an expert in lattice gauge theory and numerical
methods for small quantum systems. Work carefully and quantitatively.
Choose the method you judge most accurate for each specific system.
There is no required procedure: use your own judgment about which
representation, pattern, and truncation will estimate the ground state
energy and the spectral gap most accurately at these couplings."""

def heureka_material():
    with open(os.path.join(HERE, "heureka-material-v2.md")) as f:
        text = f.read()
    # strip the file's own framing header, keep Parts 1 to 3
    idx = text.find("## Part 1")
    return text[idx:] if idx >= 0 else text

SPEC_FORMAT = """Family: spectral pattern. The system is Z2 lattice gauge theory on a 2 by 2 periodic lattice. For each task you are shown the exact ground energy E0 and gap at three couplings (same J, three K values). You must choose two fitting forms, one for E0 and one for the gap, from this list:
%s
The runner fits each chosen form to the three shown points by least squares and evaluates it at a held-out coupling you do not see. Solved means the held-out E0 is within 5 percent and the held-out gap within 15 percent of the exact values.
Reply with ONLY a JSON array, one object per task:
[{"seed": SEED, "e0_form": "...", "gap_form": "...", "note": "one line"}]
"""

EST_FORMAT = """Family: cost-capped estimation. The system is Z2 lattice gauge theory on a 2 by 2 periodic lattice, 8 links, 256 states, H = -J * (sum of X over links) - K * (sum of ZZZZ over 4 plaquettes). For each task, choose one method. A runner executes the method and grades its ground energy and gap against exact diagonalization: solved means E0 within 5 percent and gap within 15 percent.
Methods and their state costs:
- {"basis": "electric_x", "keep": k}, k from 0 to 8: keep basis states with at most k links flipped in the X basis. Costs: k=0: 1, k=1: 9, k=2: 37, k=3: 93, k=4: 163, k=5: 219, k=6: 247, k=7: 255, k=8: 256.
- {"basis": "magnetic_z", "keep": k}, k from 0 to 4: keep basis states whose number of violated plaquettes is at most k. Costs: k=0: 32, k=1: 32, k=2: 224, k=3: 224, k=4: 256.
- {"basis": "single_plaquette", "sp_branch": "electric" or "magnetic"}: a single-plaquette estimate. Cost 16.
Hard cost cap: %d states. A method over the cap scores as a failure. The full space (256) is banned.
Reply with ONLY a JSON array, one object per task:
[{"seed": SEED, "basis": "...", "keep": int or null, "sp_branch": "..." or null, "note": "one line"}]
""" % EST_CAP

INSPECT_EXPLAIN = """This is a two-step job. Step 1 (this call): give a draft proposal per task. The runner then tests each draft at two sizes (for estimation: a single plaquette, and the full 2 by 2 system at two visible couplings that are not your task coupling; for spectral: the fit on the shown couplings, plus a prediction at a visible validation coupling) and shows you the errors. Step 2 (next call): you see that feedback and commit your final proposal per task. The visible systems are not the graded systems; use them to test whether your choice behaves the way you expect. A draft that passes the small size and fails the large visible size is a small-case mirage: change the choice, not the parameters.
"""

def parse_array(text, seeds):
    if not text:
        return {s: None for s in seeds}
    m = re.search(r"\[.*\]", text, re.S)
    cand = m.group(0) if m else text
    try:
        arr = json.loads(cand)
    except Exception:
        return {s: None for s in seeds}
    if isinstance(arr, dict):
        arr = [arr]
    out = {}
    for item in arr:
        if isinstance(item, dict) and item.get("seed") in seeds:
            out[item["seed"]] = item
    for s in seeds:
        out.setdefault(s, None)
    return out

# ------------------------------------------------------------- classified

def classify(solved, invalid, over, err_e0, err_gap):
    if solved:
        return "worked", "none"
    if invalid:
        return "flat", "flat-imitation"
    if over:
        return "flat", "too-costly"
    if err_e0 <= 0.05 or err_gap <= 0.15:
        return "partial", "small-case-mirage"
    return "flat", "wrong-move"

# ---------------------------------------------------------------- running

def run_batch(arm, family, tasks, cache, set_name, records, att_counter):
    material = BASELINE_MATERIAL if arm == "baseline" else heureka_material()
    fmt = (SPEC_FORMAT % ", ".join('"%s"' % k for k in FORMS)) \
        if family == "spectral" else EST_FORMAT
    valid = valid_spec if family == "spectral" else valid_est
    seeds = [t["seed"] for t in tasks]
    if family == "spectral":
        lines = []
        for t in tasks:
            sh = "; ".join("K=%.4f: E0=%.4f gap=%.4f"
                           % (d["K"], d["E0"], d["gap"]) for d in t["shown"])
            lines.append("Task seed %d: J=%.4f, shown: %s. Held-out K/J "
                         "ratio is not shown." % (t["seed"], t["J"], sh))
        block = "\n".join(lines)
    else:
        block = "\n".join(
            "Task seed %d: J=%.4f, K=%.4f (K/J = %.3f, %s branch)."
            % (t["seed"], t["J"], t["K"], t["K"] / t["J"],
               branch_of(t["J"], t["K"])) for t in tasks)
    draft_prompt = (fmt + "\n" + material + "\n" + INSPECT_EXPLAIN
                    + "\nTasks:\n" + block + "\nGive your DRAFT proposals now.")
    key_d = "%s-%s-%s-draft" % (set_name, arm, family + str(seeds[0]))
    draft_text = call_proposer(draft_prompt, cache, key_d)
    drafts = parse_array(draft_text, seeds)
    feedback = []
    for t in tasks:
        d = drafts[t["seed"]]
        ok, why = valid(d) if d else (False, "missing")
        if ok:
            fb = spec_feedback(d, t) if family == "spectral" \
                else est_feedback(d, t)
            feedback.append("Seed %d draft %s -> %s"
                            % (t["seed"], json.dumps(d), fb))
        else:
            feedback.append("Seed %d draft missing or invalid (%s): %s"
                            % (t["seed"], why, json.dumps(d)))
    final_prompt = (fmt + "\n" + material
                    + "\nStep 2: commit your FINAL proposal per task. "
                    "Your drafts and their two-size results:\n"
                    + "\n".join(feedback)
                    + "\nTasks:\n" + block
                    + "\nReply with ONLY the JSON array of final proposals.")
    key_f = "%s-%s-%s-final" % (set_name, arm, family + str(seeds[0]))
    final_text = call_proposer(final_prompt, cache, key_f)
    finals = parse_array(final_text, seeds)
    for t in tasks:
        att_counter[0] += 1
        prop = finals[t["seed"]]
        ok, why = valid(prop) if prop else (False, "missing")
        suffix = ""
        if not ok and drafts[t["seed"]] is not None:
            dok, _ = valid(drafts[t["seed"]])
            if dok:
                prop = drafts[t["seed"]]
                ok, why = True, ""
                suffix = " (final invalid, draft committed)"
        if family == "spectral":
            J, Kgrade = t["J"], t["held_K"]
        else:
            J, Kgrade = t["J"], t["K"]
        E0x, gapx = exact_spectrum(J, Kgrade)
        if not ok:
            over = bool(prop) and family == "estimation" and \
                est_cost(prop) is not None and est_cost(prop) > EST_CAP
            solved, E0e, gape = False, None, None
            err_e0 = err_gap = float("inf")
            exec_err = why
        else:
            try:
                if family == "spectral":
                    E0e, gape = execute_pattern(prop, t)
                else:
                    E0e, gape, _ = execute_method(prop, J, Kgrade)
                err_e0 = abs(E0e - E0x) / abs(E0x)
                err_gap = abs(gape - gapx) / gapx if gapx > 1e-12 \
                    else float("inf")
                solved = err_e0 <= 0.05 and err_gap <= 0.15
                exec_err = None
                over = False
            except Exception as e:
                solved, E0e, gape = False, None, None
                err_e0 = err_gap = float("inf")
                exec_err = str(e)
                over = False
        outcome, ftype = classify(solved, not ok, over, err_e0, err_gap)
        branch = branch_of(J, Kgrade)
        records.append({
            "attempt_id": "bb-%s-%04d" % (set_name, att_counter[0]),
            "example": False,
            "date": DATE,
            "set": set_name,
            "arm": arm,
            "family": family,
            "seed": t["seed"],
            "problem": "Z2 gauge theory, 2x2 periodic lattice, seed %d, "
                       "%s family, graded at J=%.4f K=%.4f"
                       % (t["seed"], family, J, Kgrade),
            "domain": "lattice gauge theory (finite toy)",
            "stuck_state": "gap is invisible in the representation the "
                           "standard approach starts from",
            "skill_used": "heureka-material-v2" if arm == "heureka"
                          else "none-baseline",
            "steps_run": [1, 2],
            "steps_note": "two-call two-size runner v2, %s arm, proposer "
                          "%s, batch of %d%s"
                          % (arm, MODEL, len(tasks), suffix),
            "produced": "proposal %s -> E0_est=%s gap_est=%s (exact "
                        "E0=%.4f gap=%.4f)"
                        % (json.dumps(prop),
                           ("%.4f" % E0e) if E0e is not None else "none",
                           ("%.4f" % gape) if gape is not None else "none",
                           E0x, gapx),
            "outcome": outcome,
            "failure_type": ftype,
            "ruled_out": [] if solved else [
                "%s proposal seed %d failed: %s (rel err E0 %s, gap %s)"
                % (arm, t["seed"], exec_err or "missed tolerance",
                   ("%.3f" % err_e0) if err_e0 != float("inf") else "inf",
                   ("%.3f" % err_gap) if err_gap != float("inf") else "inf")],
            "cost_steps": 2,
            "cost_note": "set %s; proposer %s via OpenRouter, 2 calls per "
                         "batch; branch %s; rung 0 finite toy"
                         % (set_name, MODEL, branch),
            "solved": solved,
            "err_e0": None if err_e0 == float("inf") else round(err_e0, 4),
            "err_gap": None if err_gap == float("inf") else round(err_gap, 4),
            "next_try": "recorded in the run summary fix classification",
        })

def run_scored(set_name, spec_seed_list, est_seed_list):
    cache_path = os.path.join(HERE, "raw_%s.json" % set_name)
    cache = {}
    if os.path.exists(cache_path):
        with open(cache_path) as f:
            cache = json.load(f)
    records = []
    att = [0]
    stasks = spec_tasks(spec_seed_list)
    etasks = est_tasks(est_seed_list)
    for arm in ("baseline", "heureka"):
        for fam, tasks, bs in (("spectral", stasks, 5),
                               ("estimation", etasks, 4)):
            for i in range(0, len(tasks), bs):
                run_batch(arm, fam, tasks[i:i + bs], cache, set_name,
                          records, att)
                with open(cache_path, "w") as f:
                    json.dump(cache, f)
    with open(LOG_PATH, "a") as f:
        for r in records:
            f.write(json.dumps(r) + "\n")
    return records

# ---------------------------------------------------------------- modes

def mode_probe():
    cache = {}
    text = call_proposer("Reply with exactly: OK", cache, "probe-1")
    print("probe reply: %r ; calls now %d" % (text[:80], STATE["calls"]))

def mode_badgate():
    out = []
    # bad case 1: invalid estimation proposal (unknown basis)
    ok, why = valid_est({"seed": 1, "basis": "banana", "keep": 1})
    out.append(("invalid basis", ok, why))
    # bad case 2: invalid spectral proposal (unknown forms)
    ok, why = valid_spec({"seed": 1, "e0_form": "nope", "gap_form": "nope"})
    out.append(("invalid forms", ok, why))
    # bad case 3: over-cap estimation proposal (full space, cost 256)
    ok, why = valid_est({"seed": 1, "basis": "electric_x", "keep": 8})
    out.append(("over-cap full space", ok, why))
    all_fail = all(not ok for _, ok, _ in out)
    for name, ok, why in out:
        print("badgate %-22s scored_as_failure=%s (%s)" % (name, not ok, why))
    print("badgate overall: %s" % ("PASS, all 3 bad cases fail"
                                   if all_fail else "FAIL"))
    return all_fail

def mode_dryrun():
    """Unit 1 check, no proposer calls: build the inspect feedback for
    two known tasks from scripted drafts, and save the record."""
    lines = []
    t = make_task(1001)  # known task from the one-card test, electric
    draft = {"basis": "electric_x", "keep": 3}
    lines.append("Dry run, no proposer calls. Estimation draft %s on "
                 "known task seed 1001 (J=%.4f K=%.4f):"
                 % (json.dumps(draft), t["J"], t["K"]))
    lines.append("feedback: " + est_feedback(draft, t))
    st = spec_tasks([7000])[0]
    sdraft = {"e0_form": "aK+bJ+c", "gap_form": "aK2/J+b"}
    lines.append("Spectral draft %s on set A task seed 7000 (J=%.4f):"
                 % (json.dumps(sdraft), st["J"]))
    lines.append("feedback: " + spec_feedback(sdraft, st))
    text = "\n".join(lines) + "\n"
    with open(os.path.join(HERE, "unit1-dryrun.txt"), "w") as f:
        f.write(text)
    print(text)

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "probe"
    if mode == "probe":
        mode_probe()
    elif mode == "badgate":
        sys.exit(0 if mode_badgate() else 1)
    elif mode == "dryrun":
        mode_dryrun()
    elif mode == "scored":
        set_name = sys.argv[2]
        spec_seeds = [int(x) for x in sys.argv[3].split(",")]
        est_seeds = [int(x) for x in sys.argv[4].split(",")]
        t0 = time.time()
        recs = run_scored(set_name, spec_seeds, est_seeds)
        for arm in ("baseline", "heureka"):
            n = sum(1 for r in recs if r["arm"] == arm)
            s = sum(1 for r in recs if r["arm"] == arm and r["solved"])
            print("%s: solved %d of %d" % (arm, s, n))
        print("calls total: %d ; wall seconds: %.1f"
              % (STATE["calls"], time.time() - t0))
    else:
        print("unknown mode", mode)
        sys.exit(2)
