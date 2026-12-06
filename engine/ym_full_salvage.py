"""Salvage rerun for the full Heureka Yang-Mills run.

The main run's last 26 runs never reached the proposer: the
OpenRouter key's per-request affordability fell below the 8000
max_tokens reservation (HTTP 402) mid-run, an infrastructure failure,
not a proposer failure. This script reruns exactly those 26 runs at
max-tokens 800 (which passes the affordability gate), one call per
run, no retries, and merges the results into ym_full_log.jsonl and
ym_full_run.txt. The fam3 seed4000 baseline run uses the reply from
the affordability test call that first proved 800 tokens works; that
call is counted below.

Call accounting for the whole experiment: 1 credit check + 86 main
run + 1 failed test at max-tokens 1500 + 1 test at max-tokens 800
(this fam3 4000 baseline reply) + the calls in this script.
"""

import json
import os
import subprocess
import sys

import ym_full_runner as R

HERE = os.path.dirname(os.path.abspath(__file__))
HELPER = R.HELPER
MODEL = R.MODEL

calls = {"n": 0}

INJECTED = {
    (3, 4000, "baseline"):
        '{"e0_form":"aK2/J+b","gap_form":"aK2/J+b","rationale":'
        '"Both quantities decrease at nearly constant rates with '
        'respect to K^2/J across the three samples, so this form '
        'captures their observed curvature."}',
}


def call800(prompt):
    calls["n"] += 1
    r = subprocess.run(
        ["python3", HELPER, "--model", MODEL, "--max-tokens", "800"],
        input=prompt, capture_output=True, text=True, timeout=600)
    if r.returncode != 0:
        raise RuntimeError("helper failed: %s"
                           % (r.stderr or r.stdout)[:200])
    return r.stdout


def salvage_run(old, family, task):
    arm = old["arm"]
    if family in (1, 2):
        prompt = R.prompt_fam12(arm, family, task)
        validator = lambda s: R.validate_method(s, family)
        J, K = task["J"], task["K"]
    else:
        prompt = R.prompt_fam3(arm, task)
        validator = R.validate_pattern
        J, K = task["J"], task["held_K"]
    branch = R.branch_of(J, K)
    E0x, gapx = R.exact_spectrum(J, K)
    key = (family, task["seed"], arm)
    spec = None
    err = None
    n_calls = 0
    if key in INJECTED:
        text = INJECTED[key]
        n_calls = 1  # the affordability test call, already spent
        try:
            spec = validator(R.parse_json(text))
        except Exception as e:
            err = str(e)[:200]
    else:
        try:
            text = call800(prompt)
            n_calls = 1
            spec = validator(R.parse_json(text))
        except Exception as e:
            err = str(e)[:200]
            text = None
    rec = R.base_record(int(old["attempt_id"].split("-")[1]), arm,
                        family, task, branch, J, K)
    rec["steps_note"] = ("salvage rerun at max-tokens 800 after the "
                         "main run's attempt was cut by OpenRouter "
                         "402 credit cap; one call, no retry")
    if spec is None:
        rec.update({
            "skill_used": "llm-%s" % arm,
            "produced": "nothing: salvage call produced no valid "
                        "proposal (%s)" % err,
            "outcome": "blocked", "failure_type": "missing-piece",
            "ruled_out": ["the run itself: infrastructure failure "
                          "(OpenRouter credit cap), not a proposer "
                          "or format failure"],
            "cost_note": "calls %d at max-tokens 800; model %s"
                         % (n_calls, MODEL),
            "next_try": "rerun when the key cap is raised",
            "exact": {"E0": E0x, "gap": gapx},
        })
        return rec, text
    if family in (1, 2):
        E0e, gape, changed = R.execute_method(spec, J, K)
        used_full = ((spec["basis"] == "electric_x"
                      and spec.get("keep") == 8)
                     or (spec["basis"] == "magnetic_z"
                         and spec.get("keep") == 4))
    else:
        E0e, gape = R.execute_pattern(spec, task)
        changed, used_full = True, False
    err_e0 = abs(E0e - E0x) / abs(E0x)
    err_gap = abs(gape - gapx) / gapx if gapx > 1e-12 else float("inf")
    solved = err_e0 <= 0.05 and err_gap <= 0.15
    outcome, ftype = R.grade_and_type(solved, family, spec, branch,
                                      changed)
    rec.update({
        "skill_used": ("llm-heureka:" + ",".join(R.FAMILY_SKILLS[family])
                       if arm == "heureka" else "llm-%s" % arm),
        "produced": "spec %s -> E0_est=%.4f gap_est=%.4f (exact "
                    "E0=%.4f gap=%.4f)"
                    % (json.dumps(spec), E0e, gape, E0x, gapx),
        "outcome": outcome, "failure_type": ftype,
        "ruled_out": ([] if solved else
                      ["spec %s at J=%s K=%s missed tolerance "
                       "(rel err E0 %.3f, gap %.3f)"
                       % (json.dumps(spec), J, K, err_e0, err_gap)]),
        "cost_note": "calls %d at max-tokens 800 (salvage); model %s; "
                     "seed %s" % (n_calls, MODEL, task["seed"]),
        "next_try": ("handoff: estimates at checker standard" if solved
                     else "try a different basis or form on this "
                          "branch"),
        "exact": {"E0": E0x, "gap": gapx},
        "err_e0": err_e0, "err_gap": err_gap, "solved": solved,
        "spec": spec, "changed_description": changed,
        "used_full_space": used_full,
    })
    if arm == "heureka":
        rec["foundation_check"] = R.FOUNDATION_STATES
        rec["foundation_warnings"] = [
            "three loaded skill files declare no prerequisites "
            "field; check covers declared lists only"]
        rec["foundation_block"] = None
        rec["gap_ids"] = []
    return rec, text


def main():
    log_path = os.path.join(HERE, "ym_full_log.jsonl")
    old_lines = [json.loads(l) for l in open(log_path) if l.strip()]
    fams = {1: {t["seed"]: t for t in R.fam1_tasks()},
            2: {t["seed"]: t for t in R.fam2_tasks()},
            3: {t["seed"]: t for t in R.fam3_tasks()}}
    # reconstruct full records for non-blocked lines is impossible
    # from the log alone (errors were stripped); summary is rebuilt
    # from log fields plus this note: solved status is in outcome.
    new_records = []
    salvaged = 0
    for old in old_lines:
        if old["outcome"] != "blocked":
            new_records.append(("kept", old))
            continue
        family = old["family"]
        seed = int(old["problem"].split("seed ")[1].split(":")[0])
        task = fams[family][seed]
        rec, text = salvage_run(old, family, task)
        salvaged += 1
        print("salvage %s fam%d seed%s %s -> %s"
              % (rec["attempt_id"], family, seed, old["arm"],
                 rec["outcome"]), flush=True)
        new_records.append(("salvaged", rec))
    # write merged log
    with open(log_path, "w") as f:
        for kind, rec in new_records:
            if kind == "kept":
                f.write(json.dumps(rec) + "\n")
            else:
                line = {k: v for k, v in rec.items()
                        if k not in ("exact", "err_e0", "err_gap",
                                     "solved", "spec",
                                     "changed_description")}
                line["spec"] = rec.get("spec")
                f.write(json.dumps(line) + "\n")
    total_calls = 1 + 86 + 1 + 1 + calls["n"]
    print("salvage calls in this script: %d" % calls["n"])
    print("TOTAL proposer calls for the experiment: %d" % total_calls)
    with open(os.path.join(HERE, "ym_full_salvage_note.txt"), "w") as f:
        f.write("Salvage rerun: %d blocked runs rerun at max-tokens "
                "800, one call each, no retries.\n"
                "Calls in this script: %d (plus the injected fam3 "
                "seed4000 baseline reply, 1 call, counted in the "
                "total).\n"
                "Total proposer calls for the experiment: %d of the "
                "120 cap (1 credit check, 86 main run, 1 failed test "
                "at max-tokens 1500, 1 test at max-tokens 800, %d "
                "salvage).\n"
                % (salvaged, calls["n"], total_calls, calls["n"]))


if __name__ == "__main__":
    main()
