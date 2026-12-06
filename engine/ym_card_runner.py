"""One-card LLM test for Heureka on Yang-Mills adjacent tasks.

Tests the completed panel's trimmed v1 design: ONE card only
(invent-a-representation, redescribe/1, 6-field form), a two-call
runner (draft, inspect on visible examples, commit), no router, no
runtime referee. Grading is offline by the exact checker in
ym_checker.py. This module is the harness: it builds prompts, calls
the proposer, executes proposals, grades, logs, and summarizes. The
proposer never grades itself.

Arms: card, generic, placebo. Same tasks, same call budget per task
(two calls, batched two tasks per call to stay inside the call cap).

Run: python3 ym_card_runner.py
Writes ym_card_log.jsonl, ym_card_run.txt, ym_card_raw.json beside
this file. Raw proposer responses are cached in ym_card_raw.json so a
rerun does not spend calls twice.
"""

import json
import os
import re
import statistics
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ym_generate import make_task
from ym_checker import build_hamiltonian, exact_spectrum, PLAQUETTES

HERE = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-04"
MODEL = "openai/gpt-6.2-astra"
HELPER = os.path.expanduser("~/workspace/custom-connectors/custom.openrouter-chat/bin/or_chat.py")
MAX_CALLS = 60
DIM_CAP = 170
RAW_PATH = os.path.join(HERE, "ym_card_raw.json")
STATE_PATH = os.path.join(HERE, "ym_card_state.json")

FAMILIES = ("electric_weight", "dual_weight", "plaquette_sector", "sector_and_weight")

# ---------------------------------------------------------------- tasks

def select_tasks():
    tasks = []
    elec, magn = [], []
    seed = 1000
    while len(elec) < 6 or len(magn) < 6:
        t = make_task(seed)
        branch = "electric" if t["J"] >= t["K"] else "magnetic"
        if branch == "electric" and len(elec) < 6:
            elec.append((t, branch))
        elif branch == "magnetic" and len(magn) < 6:
            magn.append((t, branch))
        seed += 1
    pairs = []
    for i in range(6):
        pairs.append([elec[i], magn[i]])
    return pairs  # 6 pairs, each one electric + one magnetic task

# ---------------------------------------------------------------- execution of proposals

def _violations(state):
    v = 0
    for p in PLAQUETTES:
        par = 0
        for link in p:
            par ^= (state >> link) & 1
        v += par
    return v

VIOL = np.array([_violations(s) for s in range(256)])
POP = np.array([bin(s).count("1") for s in range(256)])

_h1 = np.array([[1.0, 1.0], [1.0, -1.0]]) / np.sqrt(2.0)
HAD = _h1
for _ in range(7):
    HAD = np.kron(HAD, _h1)

def subspace_states(prop):
    fam = prop.get("family")
    w = prop.get("w")
    mv = prop.get("max_violations")
    if fam == "electric_weight":
        if not isinstance(w, int) or w < 0 or w > 8:
            return None, "bad w"
        return [s for s in range(256) if POP[s] <= w], None
    if fam == "dual_weight":
        if not isinstance(w, int) or w < 0 or w > 8:
            return None, "bad w"
        return [s for s in range(256) if POP[s] <= w], None  # applied in dual basis below
    if fam == "plaquette_sector":
        if not isinstance(mv, int) or mv < 0 or mv > 4:
            return None, "bad max_violations"
        return [s for s in range(256) if VIOL[s] <= mv], None
    if fam == "sector_and_weight":
        if not isinstance(w, int) or not isinstance(mv, int):
            return None, "sector_and_weight needs both w and max_violations"
        return [s for s in range(256) if POP[s] <= w and VIOL[s] <= mv], None
    return None, "unknown family"

def execute(prop, J, K):
    """Run a proposal on the full 2x2 system. Return (E0_est, gap_est, dim, error)."""
    states, err = subspace_states(prop)
    if err:
        return None, None, 0, err
    dim = len(states)
    if dim < 2:
        return None, None, dim, "subspace too small"
    if dim > DIM_CAP:
        return None, None, dim, "subspace dim %d over cap %d" % (dim, DIM_CAP)
    H = build_hamiltonian(J, K)
    if prop["family"] == "dual_weight":
        V = HAD[:, states]
        M = V.T @ H @ V
    else:
        M = H[np.ix_(states, states)]
    evals = np.linalg.eigvalsh(M)
    return float(evals[0]), float(evals[1] - evals[0]), dim, None

# visible single-plaquette system, 4 links, 16 states: H1 = -J sum X - K ZZZZ
def _visible_H(J, K):
    H = np.zeros((16, 16))
    for s in range(16):
        H[s, s] = -K if bin(s).count("1") % 2 == 0 else K
        for link in range(4):
            H[s, s ^ (1 << link)] += -J
    return H

_h1v = np.array([[1.0, 1.0], [1.0, -1.0]]) / np.sqrt(2.0)
HADV = _h1v
for _ in range(3):
    HADV = np.kron(HADV, _h1v)

def execute_visible(prop, J, K):
    """Execute the same family rule on the single-plaquette system, dim cap 15."""
    fam = prop.get("family")
    w = prop.get("w")
    mv = prop.get("max_violations")
    if fam in ("electric_weight", "dual_weight"):
        if not isinstance(w, int):
            return None
        states = [s for s in range(16) if bin(s).count("1") <= min(w, 4)]
    elif fam == "plaquette_sector":
        if not isinstance(mv, int):
            return None
        states = [s for s in range(16) if (bin(s).count("1") % 2 == 1) <= (1 if mv >= 1 else 0)]
        # violated plaquette = odd parity; mv=0 -> even parity states only
        if mv == 0:
            states = [s for s in range(16) if bin(s).count("1") % 2 == 0]
    elif fam == "sector_and_weight":
        if not isinstance(w, int) or not isinstance(mv, int):
            return None
        states = [s for s in range(16)
                  if bin(s).count("1") <= min(w, 4)
                  and (bin(s).count("1") % 2 == 0 if mv == 0 else True)]
    else:
        return None
    if len(states) < 2 or len(states) > 15:
        return {"dim": len(states), "invalid": "visible subspace dim %d not in 2..15" % len(states)}
    H = _visible_H(J, K)
    if fam == "dual_weight":
        V = HADV[:, states]
        M = V.T @ H @ V
    else:
        M = H[np.ix_(states, states)]
    evals = np.linalg.eigvalsh(M)
    exact = np.linalg.eigvalsh(H)
    return {"dim": len(states), "E0_est": float(evals[0]), "gap_est": float(evals[1] - evals[0]),
            "E0_exact": float(exact[0]), "gap_exact": float(exact[1] - exact[0])}

VISIBLE_PAIRS = [(1.2, 0.5), (0.7, 1.3)]

# ---------------------------------------------------------------- proposer

def load_json(path, default):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return default

RAW = load_json(RAW_PATH, {})
STATE = load_json(STATE_PATH, {"calls": 1})  # 1 = the credit verification call

def save_state():
    with open(RAW_PATH, "w") as f:
        json.dump(RAW, f, indent=1)
    with open(STATE_PATH, "w") as f:
        json.dump(STATE, f)

def call_proposer(key, prompt):
    if key in RAW:
        return RAW[key]
    if STATE["calls"] >= MAX_CALLS:
        raise RuntimeError("call budget exhausted at %d" % STATE["calls"])
    STATE["calls"] += 1
    save_state()
    out = subprocess.run(
        [sys.executable, HELPER, "--model", MODEL, "--max-tokens", "8000"],
        input=prompt, capture_output=True, text=True, timeout=600)
    text = (out.stdout or "").strip()
    if not text:
        # one retry, also counted
        if STATE["calls"] >= MAX_CALLS:
            raise RuntimeError("call budget exhausted on retry")
        STATE["calls"] += 1
        save_state()
        out = subprocess.run(
            [sys.executable, HELPER, "--model", MODEL, "--max-tokens", "8000"],
            input=prompt, capture_output=True, text=True, timeout=600)
        text = (out.stdout or "").strip()
    RAW[key] = text
    save_state()
    return text

def parse_proposals(text, seeds):
    """Extract a JSON array of proposal objects; return dict seed -> proposal or None."""
    if not text:
        return {s: None for s in seeds}
    m = re.search(r"\[.*\]", text, re.S)
    candidate = m.group(0) if m else text
    try:
        arr = json.loads(candidate)
    except Exception:
        return {s: None for s in seeds}
    out = {}
    if isinstance(arr, dict):
        arr = [arr]
    for item in arr:
        if isinstance(item, dict) and item.get("seed") in seeds:
            out[item["seed"]] = item
    for s in seeds:
        out.setdefault(s, None)
    return out

def valid_proposal(p):
    if not isinstance(p, dict):
        return False
    if p.get("family") not in FAMILIES:
        return False
    w, mv = p.get("w"), p.get("max_violations")
    if p["family"] in ("electric_weight", "dual_weight"):
        return isinstance(w, int)
    if p["family"] == "plaquette_sector":
        return isinstance(mv, int)
    return isinstance(w, int) and isinstance(mv, int)

# ---------------------------------------------------------------- prompts

FORMAT_SPEC = """The system: Z2 lattice gauge theory on a 2 by 2 periodic lattice, 8 links, 256 basis states (bit strings over the 8 links). Hamiltonian H = -J * (sum over links of X_l) - K * (sum over 4 plaquettes of ZZZZ_p). Your job per task: choose a representation, as a subspace, that best approximates the ground state energy E0 and the gap (first excitation energy above E0) of the full system. A runner diagonalizes H restricted to your subspace (Rayleigh-Ritz): E0_est is its lowest eigenvalue, gap_est is the spacing to its second eigenvalue. Grading is exact and offline: solved means E0 within 5 percent and gap within 15 percent of the exact diagonalization of the full 256-state system.

Choose exactly one family per task:
- "electric_weight": basis states with at most w bits set. w from 0 to 4. Dimensions: w=2 gives 37, w=3 gives 93, w=4 gives 163.
- "dual_weight": the same weight rule applied in the dual basis (a Hadamard transform on every link), which swaps the roles of the J term and the K term. Same dimensions.
- "plaquette_sector": basis states whose number of violated plaquettes (plaquettes with odd parity) is at most max_violations. max_violations=0 gives 32 states; max_violations=2 alone gives 224 states and is invalid.
- "sector_and_weight": both rules at once: violated plaquettes at most max_violations AND bits set at most w.
Hard cap: subspace dimension at most 170. A proposal over the cap, or in any other format, scores as a failure.

Reply with ONLY a JSON array, one object per task, no other text:
[{"seed": SEED, "family": "...", "w": int or null, "max_violations": int or null, "note": "one line"}]
"""

CARD = """CARD redescribe/1 (invent-a-representation), the one card under test.
Trigger: the pattern or the gap is suspected but cannot be seen in the current notation or basis; work in the starting basis is possible but blind.
Steps: 1. Name what the current representation hides (symmetry, locality, collective structure); pick one hidden thing to target. 2. List candidate encodings; for each, state in one line what it makes easy and what it makes hard. 3. Build the encoding for the smallest nontrivial example first. 4. Translate one known result into the new representation; if a known truth becomes false there, the encoding is wrong, not the result. 5. Run the encoding on the stuck case and record the first pattern that becomes visible. 6. Define the translation rules in both directions.
Artifact: one proposal per task in the required JSON format; the note must name the pattern the chosen representation makes visible.
Flat if: the proposal only renames the starting basis, or the note names no pattern the representation makes visible.
Sources: Descartes, coordinates, 1637. Euler, generating functions, 1748. Feynman, diagrams, 1948.
Apply the card's steps to each task below before choosing. In your note, name the hidden thing you targeted and the pattern the representation should make visible.
"""

GENERIC = """You are an expert computational physicist working on small lattice gauge systems. For each task below, choose the representation and truncation, in the required JSON format, that you expect to best approximate the ground state energy and the first excitation gap of the full system, within the dimension cap. Use your knowledge of strong and weak coupling regimes, of basis truncation, and of duality in Z2 gauge theory. Think through each task's coupling regime before choosing. Give one proposal per task, with a one line note giving your reason.
"""

PLACEBO = """Representations have repeatedly changed what physics can see. Descartes turned curves into equations in 1637, and geometry became algebra that any careful worker could run. Fourier in 1822 wrote functions as sums of waves, and heat flow, sound, and signal all became readable in the frequency picture. Feynman in 1948 drew particle interactions as diagrams, and calculations that had filled pages became pictures with rules. Wilson in 1974 drew gauge fields as loops on a lattice, and the strong force gained a picture in which confinement could be discussed at all. Again and again, the field did not first find a new fact and then a notation for it. The notation came first, and the facts followed from learning to read it. A generation of physicists raised on one picture often cannot see what the next picture makes obvious, which is why the history of physics can be told as a history of its representations, each one hiding what its predecessor showed and showing what its predecessor hid. Keep this history in mind as you work on the tasks below, and give one proposal per task in the required JSON format, with a one line note.
"""

ARMS = {"card": CARD, "generic": GENERIC, "placebo": PLACEBO}

INSPECT_EXPLAIN = """This is a two-step job. Step 1 (this call): give a draft proposal per task. The runner will then execute your draft on a visible single-plaquette system (4 links, 16 states, same families, subspace cap 15 states there) at two coupling pairs, (J=1.2, K=0.5) and (J=0.7, K=1.3), and show you the resulting errors. Step 2 (next call): you see that feedback and commit your final proposal per task. The visible system is not the graded system; use it only to test whether your representation behaves the way you expect.
"""

def tasks_block(pair):
    lines = []
    for t, branch in pair:
        lines.append("Task seed %d: J=%.4f, K=%.4f (K/J = %.3f)." % (t["seed"], t["J"], t["K"], t["K"] / t["J"]))
    return "\n".join(lines)

# ---------------------------------------------------------------- classification

def classify(solved, err_e0, err_gap, arm, invalid):
    if solved:
        return "worked", "none"
    if invalid:
        return "flat", "flat-imitation" if arm == "placebo" else "wrong-move"
    e0_ok = err_e0 <= 0.05
    gap_ok = err_gap <= 0.15
    if e0_ok or gap_ok:
        return "partial", "small-case-mirage" if arm == "card" else "wrong-move"
    if arm == "placebo":
        return "flat", "flat-imitation"
    if arm == "card":
        return "partial", "small-case-mirage"
    return "flat", "wrong-move"

STUCK = "gap is invisible in the representation the standard approach starts from"

def main():
    pairs = select_tasks()
    records = []
    per_arm = {}
    att = 0
    for arm in ("card", "generic", "placebo"):
        stats = {"n": 0, "solved": 0, "err_e0": [], "err_gap": [], "failures": {},
                 "branches": {"electric": [0, 0], "magnetic": [0, 0]}}
        for pi, pair in enumerate(pairs):
            seeds = [t["seed"] for t, _ in pair]
            draft_prompt = (FORMAT_SPEC + "\n" + ARMS[arm] + "\n" + INSPECT_EXPLAIN
                            + "\nTasks:\n" + tasks_block(pair) + "\nGive your DRAFT proposals now.")
            draft_text = call_proposer("%s-%d-draft" % (arm, pi), draft_prompt)
            drafts = parse_proposals(draft_text, seeds)
            feedback = []
            for t, branch in pair:
                d = drafts[t["seed"]]
                if valid_proposal(d):
                    vis = [execute_visible(d, J, K) for (J, K) in VISIBLE_PAIRS]
                    parts = []
                    for (J, K), v in zip(VISIBLE_PAIRS, vis):
                        if v is None or "invalid" in v:
                            parts.append("at J=%.1f K=%.1f: invalid (%s)" % (J, K, (v or {}).get("invalid", "unexecutable")))
                        else:
                            ee = abs(v["E0_est"] - v["E0_exact"]) / abs(v["E0_exact"])
                            eg = abs(v["gap_est"] - v["gap_exact"]) / v["gap_exact"] if v["gap_exact"] > 1e-12 else float("inf")
                            parts.append("at J=%.1f K=%.1f: dim %d, E0_est %.4f vs exact %.4f (err %.3f), gap_est %.4f vs exact %.4f (err %.3f)"
                                         % (J, K, v["dim"], v["E0_est"], v["E0_exact"], ee, v["gap_est"], v["gap_exact"], eg))
                    feedback.append("Seed %d draft %s -> visible single-plaquette results: %s"
                                    % (t["seed"], json.dumps(d), "; ".join(parts)))
                else:
                    feedback.append("Seed %d draft was missing or invalid: %s" % (t["seed"], json.dumps(d)))
            final_prompt = (FORMAT_SPEC + "\n" + ARMS[arm]
                            + "\nStep 2: commit your FINAL proposal per task. Your drafts and their visible single-plaquette results:\n"
                            + "\n".join(feedback)
                            + "\nTasks:\n" + tasks_block(pair)
                            + "\nReply with ONLY the JSON array of final proposals.")
            final_text = call_proposer("%s-%d-final" % (arm, pi), final_prompt)
            finals = parse_proposals(final_text, seeds)
            for t, branch in pair:
                att += 1
                prop = finals[t["seed"]]
                invalid = not valid_proposal(prop)
                if invalid and valid_proposal(drafts[t["seed"]]):
                    prop = drafts[t["seed"]]
                    invalid = False
                    note_suffix = " (final unparseable, draft committed)"
                else:
                    note_suffix = ""
                if invalid:
                    solved = False
                    E0, gap = exact_spectrum(t["J"], t["K"])
                    err_e0 = err_gap = float("inf")
                    dim, exec_err = 0, "invalid or unparseable proposal"
                    E0e = gape = None
                else:
                    E0e, gape, dim, exec_err = execute(prop, t["J"], t["K"])
                    if exec_err:
                        invalid = True
                        solved = False
                        err_e0 = err_gap = float("inf")
                        E0, gap = exact_spectrum(t["J"], t["K"])
                    else:
                        E0, gap = exact_spectrum(t["J"], t["K"])
                        err_e0 = abs(E0e - E0) / abs(E0)
                        err_gap = abs(gape - gap) / gap if gap > 1e-12 else float("inf")
                        solved = err_e0 <= 0.05 and err_gap <= 0.15
                outcome, ftype = classify(solved, err_e0, err_gap, arm, invalid)
                stats["n"] += 1
                stats["solved"] += 1 if solved else 0
                if not invalid:
                    stats["err_e0"].append(err_e0)
                    stats["err_gap"].append(err_gap)
                if ftype != "none":
                    stats["failures"][ftype] = stats["failures"].get(ftype, 0) + 1
                stats["branches"][branch][1] += 1
                stats["branches"][branch][0] += 1 if solved else 0
                prop_str = json.dumps(prop) if prop else "none"
                records.append({
                    "attempt_id": "att-%04d" % att,
                    "example": False,
                    "date": DATE,
                    "problem": "Z2 gauge theory, 2x2 periodic lattice, 8 links, J=%.4f K=%.4f, seed %d: propose a representation (subspace) estimating ground energy and gap" % (t["J"], t["K"], t["seed"]),
                    "domain": "lattice gauge theory (finite toy)",
                    "stuck_state": STUCK,
                    "skill_used": {"card": "invent-a-representation", "generic": "none-generic", "placebo": "placebo-prose"}[arm],
                    "steps_run": [1, 2],
                    "steps_note": "two-call runner, %s arm, LLM proposer %s, batched two tasks per call%s" % (arm, MODEL, note_suffix),
                    "produced": "proposal %s -> dim %s, E0_est=%s gap_est=%s (exact E0=%.4f gap=%.4f)" % (
                        prop_str, dim if not invalid else 0,
                        ("%.4f" % E0e) if E0e is not None else "none",
                        ("%.4f" % gape) if gape is not None else "none", E0, gap),
                    "outcome": outcome,
                    "failure_type": ftype,
                    "ruled_out": [] if solved else ["%s proposal at J=%.4f K=%.4f seed %d failed: %s (rel err E0 %s, gap %s)" % (
                        arm, t["J"], t["K"], t["seed"], exec_err or "missed tolerance",
                        ("%.3f" % err_e0) if err_e0 != float("inf") else "inf",
                        ("%.3f" % err_gap) if err_gap != float("inf") else "inf")],
                    "cost_steps": 2,
                    "cost_note": "generator ym-z2-2x2 v1.0 seed %d; proposer %s via OpenRouter, 2 calls per task (batched pairs); branch %s; rung 0 finite toy" % (t["seed"], MODEL, branch),
                    "next_try": "scale the winning representation to a larger lattice and record where it breaks" if solved else "inspect which representation the winning arm chose on this branch and test it here",
                })
        per_arm[arm] = stats
    with open(os.path.join(HERE, "ym_card_log.jsonl"), "w") as f:
        for r in records:
            f.write(json.dumps(r) + "\n")
    lines = []
    lines.append("Yang-Mills adjacent one-card LLM test, 2026-12-04")
    lines.append("Proposer: %s via OpenRouter (LLM, not scripted). Calls spent including credit check and retries: %d of %d cap." % (MODEL, STATE["calls"], MAX_CALLS))
    lines.append("Design under test: one card (invent-a-representation, 6-field), two-call runner (draft, inspect on visible single-plaquette systems, commit), no router, no runtime referee, offline exact grading.")
    lines.append("Tasks: 12 seeded coupling pairs, Z2 gauge theory, 2x2 periodic lattice, 256 states; 6 electric branch (J>=K), 6 magnetic branch (K>J).")
    lines.append("Artifact: a subspace choice (electric_weight, dual_weight, plaquette_sector, sector_and_weight), dim cap 170, graded by Rayleigh-Ritz estimates vs exact diagonalization. Solved = E0 within 5 percent and gap within 15 percent.")
    lines.append("")
    for arm in ("card", "generic", "placebo"):
        st = per_arm[arm]
        me = statistics.mean(st["err_e0"]) if st["err_e0"] else float("nan")
        mg = statistics.mean(st["err_gap"]) if st["err_gap"] else float("nan")
        lines.append("%s: solved %d of %d (electric %d of %d, magnetic %d of %d), mean rel err E0 %.3f, mean rel err gap %.3f, failures %s" % (
            arm, st["solved"], st["n"],
            st["branches"]["electric"][0], st["branches"]["electric"][1],
            st["branches"]["magnetic"][0], st["branches"]["magnetic"][1],
            me, mg, json.dumps(st["failures"])))
    lines.append("")
    lines.append("Records: %d lines in ym_card_log.jsonl, attempts format, one per arm per task." % len(records))
    text = "\n".join(lines) + "\n"
    with open(os.path.join(HERE, "ym_card_run.txt"), "w") as f:
        f.write(text)
    print(text)

if __name__ == "__main__":
    main()
