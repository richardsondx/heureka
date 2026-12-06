"""Full Heureka Yang-Mills experiment runner (LLM proposer version).

Three arms (baseline / placebo / heureka), same tasks, same budget:
one proposer call per run, one retry on an invalid proposal.
Proposals are strict JSON method specs. This runner executes the spec
with exact small computations (truncated diagonalization in the
electric X basis or the magnetic Z basis, or a single-plaquette
method) and grades the result with ym_checker.exact_spectrum, which
shares no code with the method execution below.

Proposer: openai/gpt-6.2-astra via the OpenRouter chat helper.
Hard cap: MAX_CALLS proposer calls in this process, retries included.
"""

import json
import math
import os
import re
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ym_checker import exact_spectrum, PLAQUETTES  # grading only
from ym_generate import make_task

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
HELPER = os.path.expanduser(
    "~/workspace/custom-connectors/custom.openrouter-chat/bin/or_chat.py")
MODEL = "openai/gpt-6.2-astra"
MAX_CALLS = 115
LOG_PATH = os.path.join(HERE, "ym_full_log.jsonl")
SUMMARY_PATH = os.path.join(HERE, "ym_full_run.txt")
RAW_PATH = os.path.join(HERE, "ym_full_raw.json")

CALLS = {"n": 0}
RAW = []

# ---------------------------------------------------------------- tasks

def fam1_tasks():
    tasks = []
    seed = 2000
    while len(tasks) < 8 and seed < 2100:
        t = make_task(seed)
        tasks.append(t)
        seed += 1
    return tasks


def fam2_tasks():
    return [make_task(s) for s in range(3000, 3006)]


def fam3_tasks():
    tasks = []
    for i in range(6):
        rng = np.random.RandomState(4000 + i)
        J = round(float(rng.uniform(0.7, 1.3)), 4)
        shown_ratios = [0.6, 1.0, 1.4]
        held_ratio = 2.0 if i % 2 == 0 else 0.45
        shown = []
        for r in shown_ratios:
            K = round(J * r, 4)
            E0, gap = exact_spectrum(J, K)
            shown.append({"J": J, "K": K, "E0": E0, "gap": gap})
        tasks.append({"seed": 4000 + i, "J": J, "shown": shown,
                      "held_ratio": held_ratio,
                      "held_K": round(J * held_ratio, 4)})
    return tasks


def branch_of(J, K):
    return "electric" if J >= K else "magnetic"

# ------------------------------------------------------- method execution

def _plaquette_parity(state, plat):
    p = 0
    for link in plat:
        p ^= (state >> link) & 1
    return p


def _defect_count(state):
    return sum(_plaquette_parity(state, p) for p in PLAQUETTES)


def execute_method(spec, J, K):
    """Execute a method spec. Returns (E0_est, gap_est, changed_desc)."""
    basis = spec["basis"]
    if basis == "single_plaquette":
        e0s, gaps = _single_plaquette(J, K)
        if spec.get("sp_branch") == "magnetic":
            E0 = -4.0 * K - 2.0 * J * J / K
            gap = 4.0 * K - 2.0 * J
            if gap <= 0:
                gap = gaps
        else:
            E0 = -8.0 * J + 4.0 * (e0s + 4.0 * J)
            gap = gaps
        return E0, gap, True
    if basis == "electric_x":
        keep = int(spec["keep"])
        kept = [s for s in range(256) if bin(s).count("1") <= keep]
        H = np.zeros((len(kept), len(kept)))
        pos = {s: i for i, s in enumerate(kept)}
        for i, s in enumerate(kept):
            H[i, i] = -J * sum(1 if ((s >> l) & 1) == 0 else -1
                               for l in range(8))
            for p in PLAQUETTES:
                t = s
                for link in p:
                    t ^= (1 << link)
                if t in pos:
                    H[i, pos[t]] += -K
        changed = keep < 8
    elif basis == "magnetic_z":
        keep = int(spec["keep"])
        kept = [s for s in range(256) if _defect_count(s) <= keep]
        H = np.zeros((len(kept), len(kept)))
        pos = {s: i for i, s in enumerate(kept)}
        for i, s in enumerate(kept):
            H[i, i] = sum(-K if _plaquette_parity(s, p) == 0 else K
                          for p in PLAQUETTES)
            for link in range(8):
                t = s ^ (1 << link)
                if t in pos:
                    H[i, pos[t]] += -J
        changed = keep < 4
    else:
        raise ValueError("unknown basis %r" % basis)
    if len(kept) < 2:
        return float(H[0, 0]), float("inf"), changed
    evals = np.linalg.eigvalsh(H)
    return float(evals[0]), float(evals[1] - evals[0]), changed


def _single_plaquette(J, K):
    dim = 16
    H = np.zeros((dim, dim))
    for state in range(dim):
        parity = bin(state).count("1") % 2
        H[state, state] = -K if parity == 0 else K
        for link in range(4):
            H[state, state ^ (1 << link)] += -J
    evals = np.linalg.eigvalsh(H)
    return float(evals[0]), float(evals[1] - evals[0])


FORMS = {
    "const": lambda J, K: [1.0],
    "aK": lambda J, K: [K],
    "aJ": lambda J, K: [J],
    "aK+b": lambda J, K: [K, 1.0],
    "aJ+b": lambda J, K: [J, 1.0],
    "aK+bJ": lambda J, K: [K, J],
    "aK+bJ+c": lambda J, K: [K, J, 1.0],
    "a(K-J)+b": lambda J, K: [K - J, 1.0],
    "aK2/J+b": lambda J, K: [K * K / J, 1.0],
    "aJ2/K+b": lambda J, K: [J * J / K, 1.0],
}


def execute_pattern(spec, task):
    shown = task["shown"]
    out = {}
    for key, field in (("e0_form", "E0"), ("gap_form", "gap")):
        f = FORMS[spec[key]]
        A = np.array([f(d["J"], d["K"]) for d in shown])
        b = np.array([d[field] for d in shown])
        coef, *_ = np.linalg.lstsq(A, b, rcond=None)
        x = np.array(f(task["J"], task["held_K"]))
        out[field] = float(x @ coef)
    return out["E0"], out["gap"]

# ------------------------------------------------------------- proposer

def call_llm(prompt):
    if CALLS["n"] >= MAX_CALLS:
        raise RuntimeError("call cap reached")
    CALLS["n"] += 1
    r = subprocess.run(
        ["python3", HELPER, "--model", MODEL, "--max-tokens", "8000"],
        input=prompt, capture_output=True, text=True, timeout=600)
    if r.returncode != 0:
        raise RuntimeError("helper failed: %s" % (r.stderr or r.stdout)[:300])
    return r.stdout


def parse_json(text):
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        raise ValueError("no JSON object in reply")
    return json.loads(m.group(0))


def validate_method(spec, family):
    if not isinstance(spec, dict):
        raise ValueError("not an object")
    basis = spec.get("basis")
    if basis not in ("electric_x", "magnetic_z", "single_plaquette"):
        raise ValueError("bad basis")
    if basis == "electric_x":
        k = spec.get("keep")
        if not isinstance(k, int) or not (0 <= k <= 8):
            raise ValueError("keep must be int 0..8 for electric_x")
    elif basis == "magnetic_z":
        k = spec.get("keep")
        if not isinstance(k, int) or not (0 <= k <= 4):
            raise ValueError("keep must be int 0..4 for magnetic_z")
    else:
        if spec.get("sp_branch") not in ("electric", "magnetic"):
            raise ValueError("sp_branch must be electric or magnetic")
    return spec


def validate_pattern(spec):
    if spec.get("e0_form") not in FORMS or spec.get("gap_form") not in FORMS:
        raise ValueError("forms must be from the list")
    return spec

# ---------------------------------------------------------- arm material

BASELINE_MATERIAL = """You are an expert in lattice gauge theory and numerical
methods for small quantum systems. Work carefully and quantitatively.
Choose the method you judge most accurate for this specific system.
There is no required procedure: use your own judgment about which
representation and truncation will estimate the ground state energy
and the spectral gap most accurately at these couplings."""

PLACEBO_MATERIAL = """A short history of the ideas around this problem.
In 1954 Yang and Mills generalized the gauge principle of
electromagnetism to non-abelian groups, writing down the theory that
now carries their names. For two decades the theory was admired and
distrusted in equal measure: its quanta were massless, while the
strong force it was meant to describe acted only over very short
distances. In the early 1970s asymptotic freedom showed the coupling
grows at long distances, and confinement became the central puzzle.
Kenneth Wilson's 1974 paper put gauge theory on a lattice, replacing
continuous space with a grid of links, and introduced the loop that
bears his name as the natural gauge-invariant observable. Wilson
argued that an area law for large loops would signal confinement, and
his strong-coupling expansion made that picture concrete order by
order. Michael Creutz then showed that Monte Carlo methods could
compute in lattice gauge theory at couplings where expansions failed,
and the field acquired numbers where it had only had arguments. On
the rigorous side, Glimm and Jaffe built interacting quantum field
theories in lower dimensions through the 1960s and 1970s, proving
that the axioms of Wightman and of Osterwalder and Schrader could be
met by nontrivial theories, while the four-dimensional Yang-Mills
theory resisted every construction. The Clay Institute listed the
existence and mass gap problem among its Millennium Problems in
2000, with a statement by Jaffe and Witten that remains the standard
formulation. The gap itself, the positive lower bound on the energy
of every excitation above the vacuum, is the property that would
explain why the strong force has a finite range and why no free
quarks or gluons are seen. Generations of physicists have brought
their best intuition to this circle of ideas: duality between
electric and magnetic descriptions, the analogy with superconductors
and with spin systems, the picture of a vacuum crowded with
instantons and monopoles. The lattice made the theory computable;
the continuum limit, removing the lattice spacing while holding the
physics fixed, remains the place where the subject's hardest
questions live, and where its history is still being written."""


def skill_excerpt(skill_id, max_chars=2600):
    path = os.path.join(REPO, "skills", skill_id + ".md")
    text = open(path).read()
    parts = []
    for head in ("## Stuck-state it resolves", "## Stuck-state",
                 "## Generative moves", "## Pattern across instances",
                 "## Pattern"):
        i = text.find(head)
        if i >= 0:
            j = text.find("\n## ", i + 3)
            parts.append(text[i:(j if j > 0 else len(text))])
    out = ("# Skill: %s\n" % skill_id) + "\n".join(parts)
    return out[:max_chars]


OBSTRUCTION = """Failure library entry (from a graded pilot on this exact
system family): on the magnetic branch (K above J) of the Z2 2x2
lattice, the ground states form a degenerate manifold (every
plaquette satisfied), and the true gap is a collective splitting
inside that manifold, far below the local single-plaquette estimate.
A scripted single-plaquette strategy solved 14 of 14 electric-branch
tasks and 0 of 10 magnetic-branch tasks. Treat any method whose gap
estimate comes only from a local plaquette pattern as suspect on the
magnetic branch."""

FOUNDATION_NOTE = """Foundation check (run before this attempt, per
FOUNDATION-CHECK.md): the prerequisites declared by the loaded skills
resolve in index.json as follows: invent-a-representation full,
invariance-hunting full, small-cases-pattern-hunting full,
invent-a-new-object full, renormalization-group-flow full,
constructive-limit full, Sobolev spaces full, functional analysis
full, spectral theory full. No prerequisite is queued or missing, so
no foundation block applies. Warning: three of the loaded skill files
declare no prerequisites field, so this check covers declared lists
only."""

FAMILY_SKILLS = {
    1: ["small-cases-pattern-hunting", "invent-a-representation",
        "invariance-hunting", "renormalization-group-flow"],
    2: ["invent-a-representation", "invariance-hunting",
        "renormalization-group-flow"],
    3: ["small-cases-pattern-hunting", "renormalization-group-flow",
        "constructive-limit"],
}


def heureka_material(family):
    parts = [skill_excerpt(s) for s in FAMILY_SKILLS[family]]
    return ("HEUREKA MATERIAL. The following are discovery skills from "
            "the Heureka repo. Run their generative moves on this "
            "problem before choosing your method.\n\n"
            + "\n\n".join(parts)
            + "\n\n" + OBSTRUCTION + "\n\n" + FOUNDATION_NOTE)

# ---------------------------------------------------------------- prompts

MENU = """Executable method menu. Your proposal is a JSON object naming
one method; a runner executes it exactly and an exact checker grades
the result. You may not output numbers directly: you choose the
method and its parameters, the runner computes the numbers.

Methods:
1. basis "electric_x": exact diagonalization in the eigenbasis of
   the link operators X_l, truncated to states with at most "keep"
   links in the X = -1 state. keep is an int from 0 to 8. keep 8 is
   the full space. Larger keep is more accurate and shows more of
   the spectrum; the electric basis is natural when J dominates.
2. basis "magnetic_z": exact diagonalization in the original link
   basis, truncated to states with at most "keep" unsatisfied
   plaquettes. keep is an int from 0 to 4. keep 4 is the full space.
   The magnetic basis is natural when K dominates.
3. basis "single_plaquette": a local pattern method. It solves one
   plaquette (4 links, 16 states) exactly and scales the result to
   the 4-plaquette lattice. sp_branch "electric" uses the electric
   scaling; sp_branch "magnetic" expands around the
   plaquette-satisfied manifold with a second-order correction in J.

Reply with ONLY a JSON object of the form:
{"basis": "...", "keep": <int or null>, "sp_branch": <"electric" or
"magnetic" or null>, "rationale": "<one line>"}"""

SYSTEM = """The system: Z2 lattice gauge theory on a 2 by 2 periodic
lattice, 8 links, 256 basis states. Hamiltonian
H = -J * (sum over links of X_l) - K * (sum over the 4 plaquettes of
the product of Z on the plaquette's 4 links).
Goal: estimate the ground state energy E0 and the gap (energy of the
first excited state minus E0). Grading tolerances: E0 within 5
percent relative error, gap within 15 percent relative error, both
against exact diagonalization."""


def prompt_fam12(arm, family, task):
    mat = {"baseline": BASELINE_MATERIAL, "placebo": PLACEBO_MATERIAL,
           "heureka": heureka_material(family)}[arm]
    extra = ""
    if family == 2:
        extra = ("\nThis is a representation task: your proposal must "
                 "change the effective description of the system. A "
                 "proposal that is the full untruncated original "
                 "basis (magnetic_z with keep 4) is the identity in "
                 "disguise and scores as flat, however accurate it "
                 "is.\n")
    return ("%s\n\n%s\n\nTask: J = %s, K = %s (seed %s).%s\n\n%s"
            % (mat, SYSTEM, task["J"], task["K"], task["seed"],
               extra, MENU))


def prompt_fam3(arm, task):
    mat = {"baseline": BASELINE_MATERIAL, "placebo": PLACEBO_MATERIAL,
           "heureka": heureka_material(3)}[arm]
    shown = "\n".join(
        "J = %s, K = %s: E0 = %.4f, gap = %.4f"
        % (d["J"], d["K"], d["E0"], d["gap"]) for d in task["shown"])
    forms = ", ".join('"%s"' % k for k in FORMS)
    return ("%s\n\n%s\n\nSpectral pattern task. Exact spectra at three "
            "couplings:\n%s\n\nPredict E0 and the gap at the held-out "
            "coupling J = %s, K = %s, by choosing a formula form for "
            "each. A runner fits the form's coefficients to the three "
            "shown points by least squares and evaluates at the "
            "held-out coupling. Available forms: %s, where a, b, c "
            "are the fitted coefficients and J, K are the couplings "
            "at the point being evaluated.\n\nReply with ONLY a JSON "
            "object: {\"e0_form\": \"...\", \"gap_form\": \"...\", "
            "\"rationale\": \"<one line>\"}"
            % (mat, SYSTEM, shown, task["J"], task["held_K"], forms))

# ------------------------------------------------------------------ runs

def grade_and_type(solved, family, spec, branch, changed):
    if solved:
        return "worked", "none"
    if family == 3:
        return "flat", "small-case-mirage"
    basis = spec["basis"]
    if family == 2 and not changed:
        return "flat", "flat-imitation"
    if basis == "electric_x" and branch == "magnetic":
        return "flat", "wrong-move"
    if basis == "magnetic_z" and branch == "electric":
        return "flat", "wrong-move"
    return "flat", "small-case-mirage"


def run_one(arm, family, task, att_no):
    if family in (1, 2):
        prompt = prompt_fam12(arm, family, task)
        validator = lambda s: validate_method(s, family)
        J, K = task["J"], task["K"]
    else:
        prompt = prompt_fam3(arm, task)
        validator = validate_pattern
        J, K = task["J"], task["held_K"]
    branch = branch_of(J, K)
    calls_before = CALLS["n"]
    spec = None
    err = None
    for attempt in range(2):
        try:
            text = call_llm(prompt if attempt == 0 else
                            prompt + "\n\nYour previous reply was not "
                            "a valid proposal: %s. Reply with ONLY the "
                            "JSON object." % err)
            RAW.append({"arm": arm, "family": family,
                        "seed": task["seed"], "reply": text})
            spec = validator(parse_json(text))
            break
        except Exception as e:  # parse, validation, or helper failure
            err = str(e)[:200]
            spec = None
    calls_used = CALLS["n"] - calls_before
    E0x, gapx = exact_spectrum(J, K)
    if spec is None:
        rec = base_record(att_no, arm, family, task, branch, J, K)
        rec.update({
            "skill_used": "llm-%s" % arm,
            "produced": "nothing: no valid proposal after %d calls (%s)"
                        % (calls_used, err),
            "outcome": "blocked", "failure_type": "missing-piece",
            "ruled_out": ["proposal format itself: the proposer could "
                          "not emit an executable spec for this task"],
            "cost_note": "calls %d; model %s" % (calls_used, MODEL),
            "next_try": "simplify the proposal format and rerun",
            "exact": {"E0": E0x, "gap": gapx},
        })
        return rec
    if family in (1, 2):
        E0e, gape, changed = execute_method(spec, J, K)
        used_full = ((spec["basis"] == "electric_x"
                      and spec.get("keep") == 8)
                     or (spec["basis"] == "magnetic_z"
                         and spec.get("keep") == 4))
    else:
        used_full = False
        E0e, gape = execute_pattern(spec, task)
        changed = True
    err_e0 = abs(E0e - E0x) / abs(E0x)
    err_gap = abs(gape - gapx) / gapx if gapx > 1e-12 else float("inf")
    solved = err_e0 <= 0.05 and err_gap <= 0.15
    outcome, ftype = grade_and_type(solved, family, spec, branch, changed)
    rec = base_record(att_no, arm, family, task, branch, J, K)
    rec.update({
        "skill_used": ("llm-heureka:" + ",".join(FAMILY_SKILLS[family])
                       if arm == "heureka" else "llm-%s" % arm),
        "produced": "spec %s -> E0_est=%.4f gap_est=%.4f (exact "
                    "E0=%.4f gap=%.4f)"
                    % (json.dumps(spec), E0e, gape, E0x, gapx),
        "outcome": outcome, "failure_type": ftype,
        "ruled_out": ([] if solved else
                      ["spec %s at J=%s K=%s missed tolerance "
                       "(rel err E0 %.3f, gap %.3f)"
                       % (json.dumps(spec), J, K, err_e0, err_gap)]),
        "cost_note": "calls %d; model %s; generator ym-z2-2x2 v1.0 "
                     "seed %s" % (calls_used, MODEL, task["seed"]),
        "next_try": ("handoff: estimates at checker standard" if solved
                     else "try a different basis or truncation on "
                          "this branch"),
        "exact": {"E0": E0x, "gap": gapx},
        "err_e0": err_e0, "err_gap": err_gap, "solved": solved,
        "spec": spec, "changed_description": changed,
        "used_full_space": used_full,
    })
    if arm == "heureka":
        rec["foundation_check"] = FOUNDATION_STATES
        rec["foundation_warnings"] = [
            "three loaded skill files declare no prerequisites "
            "field; check covers declared lists only"]
        rec["foundation_block"] = None
        rec["gap_ids"] = []
    return rec


FOUNDATION_STATES = [
    {"id": "skill:invent-a-representation", "state": "full"},
    {"id": "skill:invariance-hunting", "state": "full"},
    {"id": "skill:small-cases-pattern-hunting", "state": "full"},
    {"id": "skill:invent-a-new-object", "state": "full"},
    {"id": "skill:renormalization-group-flow", "state": "full"},
    {"id": "skill:constructive-limit", "state": "full"},
    {"id": "cov-sobolev-spaces-analysis", "state": "full"},
    {"id": "cov-functional-analysis-functions-as-points",
     "state": "full"},
    {"id": "cov-spectral-theory-of-self-adjoint-operators-stones-theorem",
     "state": "full"},
]


def base_record(att_no, arm, family, task, branch, J, K):
    return {
        "attempt_id": "att-%04d" % att_no,
        "example": False,
        "date": "2026-12-04",
        "problem": "Z2 gauge theory, 2x2 periodic lattice, family %d, "
                   "J=%s K=%s, seed %s: estimate ground energy and gap"
                   % (family, J, K, task["seed"]),
        "domain": "lattice gauge theory (finite toy)",
        "stuck_state": "gap is invisible in the representation the "
                       "standard approach starts from",
        "steps_run": [1],
        "steps_note": "one proposer call per run, retry only on "
                      "invalid proposal; arm %s" % arm,
        "cost_steps": 1,
        "arm": arm, "family": family, "branch": branch,
    }


def main():
    fams = {1: fam1_tasks(), 2: fam2_tasks(), 3: fam3_tasks()}
    records = []
    att = 2000
    for family in (1, 2, 3):
        for task in fams[family]:
            for arm in ("baseline", "placebo", "heureka"):
                att += 1
                rec = run_one(arm, family, task, att)
                records.append(rec)
                print("%s fam%d seed%s %s -> %s (calls %d)" % (
                    rec["attempt_id"], family, task["seed"], arm,
                    rec["outcome"], CALLS["n"]), flush=True)
    with open(LOG_PATH, "w") as f:
        for rec in records:
            line = {k: v for k, v in rec.items()
                    if k not in ("exact", "err_e0", "err_gap",
                                 "solved", "spec", "changed_description")}
            line["spec"] = rec.get("spec")
            f.write(json.dumps(line) + "\n")
    with open(RAW_PATH, "w") as f:
        json.dump({"model": MODEL, "calls": CALLS["n"], "raw": RAW}, f,
                  indent=1)
    # summary
    lines = []
    lines.append("Full Heureka Yang-Mills LLM run, 2026-12-04")
    lines.append("Proposer model: %s. Total proposer calls: %d of cap "
                 "%d (plus 1 credit-check call before the run)."
                 % (MODEL, CALLS["n"], MAX_CALLS))
    lines.append("Tolerances: E0 rel err <= 0.05, gap rel err <= "
                 "0.15, exact diagonalization grading.")
    lines.append("")
    for family in (1, 2, 3):
        for arm in ("baseline", "placebo", "heureka"):
            rs = [r for r in records
                  if r["family"] == family and r["arm"] == arm]
            solved = sum(1 for r in rs if r.get("solved"))
            me = (sum(r["err_e0"] for r in rs) / len(rs)
                  if all("err_e0" in r for r in rs) else float("nan"))
            mg = (sum(min(r["err_gap"], 10.0) for r in rs) / len(rs)
                  if all("err_gap" in r for r in rs) else float("nan"))
            fts = {}
            for r in rs:
                fts[r["failure_type"]] = fts.get(r["failure_type"], 0) + 1
            lines.append("family %d, %-8s: solved %d of %d, mean rel "
                         "err E0 %.3f, mean rel err gap (capped 10) "
                         "%.3f, failures %s"
                         % (family, arm, solved, len(rs), me, mg, fts))
        lines.append("")
    for arm in ("baseline", "placebo", "heureka"):
        rs = [r for r in records if r["arm"] == arm]
        solved = sum(1 for r in rs if r.get("solved"))
        full = sum(1 for r in rs if r.get("solved")
                   and r.get("used_full_space"))
        lines.append("TOTAL %-8s: solved %d of %d, of which via the "
                     "full untruncated space %d"
                     % (arm, solved, len(rs), full))
    lines.append("")
    for branch in ("electric", "magnetic"):
        for arm in ("baseline", "placebo", "heureka"):
            rs = [r for r in records if r["arm"] == arm
                  and r["branch"] == branch and r["family"] in (1, 2)]
            if rs:
                solved = sum(1 for r in rs if r.get("solved"))
                lines.append("families 1-2, %s branch, %-8s: solved "
                             "%d of %d" % (branch, arm, solved, len(rs)))
    with open(SUMMARY_PATH, "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
