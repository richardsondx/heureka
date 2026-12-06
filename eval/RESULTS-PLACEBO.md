# Results: The Beat-Placebo Run (Partial, Cut by Infrastructure)

> Archive note, added during the 2026-12-06 restructure: this is a historical run record. Paths in the text that name the removed problem-specific files, the removed foundations folder, or the removed synthetic-task code and logs under the old engine folder point to material now kept outside this repo in the local archive. Panel paths in the text are now under `../design/panel/`.


## The bar, pre-registered, unchanged

18 tasks: 10 spectral pattern tasks with held-out couplings, at least 5 of them magnetic, and 8 cost-capped estimation tasks with full diagonalization banned and a stated cost cap. Three arms (baseline, fair placebo, Heureka), up to 3 proposer calls per run, equal across arms, graded by exact diagonalization at the pilot tolerances (ground energy within 5 percent, gap within 15 percent). Heureka must solve at least 4 more tasks than the fair placebo arm AND more than baseline, or the run is a fail and is reported as a fail.

## Verdict

Beat placebo: not judged. The run did not finish. OpenRouter credits ran out mid-run, after 14 of 54 runs, and the runner was stopped rather than let it grind through the remaining runs as infrastructure blocks. What the completed runs show is stated below without softening: on every task all three arms completed, Heureka and placebo are tied, and both trail baseline. No arm separated from any other on any completed task.

## What changed before the run

Two changes, both on the record:

- Model: Richardson ordered one model only, Gemini 4 Neon (`google/gemini-4-neon`), as proposer for all arms, replacing GPT 6.2 Astra. The order arrived before any task call was spent, so the switch is clean: Astra task calls spent, zero. The affordability probe (one short call, max-tokens 4000) returned OK and the run proceeded.
- Per-call token budget: the brief's max-tokens 4000 was set for Astra and does not work for Neon. On a real task prompt, Neon returned empty content at max-tokens 4000, 8000, and 12000 (the helper printed the literal text None; the model's reasoning consumes the whole budget before any answer text). At 24000 it returned a valid JSON proposal. The run therefore used max-tokens 24000 per call. The 160 total call cap was kept. The first attempt at 4000 spent 6 calls on two runs (superseded records kept in `engine/ym_placebo_log_aborted4000.jsonl`), and 4 diagnostic calls located the working budget. This deviation is a cost problem, not a cosmetic one: each Neon call at this budget reserves far more credit than the 4000-token calls the experiment was priced for, which is part of why the credits ran out mid-run.

## What ran, and what did not

- Spectral family: 14 runs recorded (att-3001 to att-3014), covering seeds 6000 to 6004. Seed 6004 is incomplete: baseline solved it, placebo was blocked by infrastructure (att-3014), and the Heureka run (att-3015) was in flight when the credits died and has no record. Its 402 retry attempts are in `engine/ym_placebo_infra.jsonl`, not in the attempt log, and are not counted as a proposer result anywhere below.
- Estimation family: never started. 0 of 24 runs. The 8 pre-registered tasks (seeds 5023, 5029, 5010, 5035, 5002, 5009, 5024, 5028 at cost cap 100) remain unrun.
- Calls: 37 in the written records, plus 6 recorded 402 retry attempts, plus 11 pre-run calls (1 probe, 6 aborted, 4 diagnostic). About 54 of the 160 cap.

## Results on completed runs

Spectral family, per arm:

- Baseline: solved 5 of 5 completed runs. Mean relative error E0 0.008, gap 0.057. Failure types: none in 5 runs.
- Placebo: solved 3 of 4 completed runs. Mean relative error E0 0.006, gap 0.033 (means over the 3 runs that produced estimates). Failure types: none 3, missing-piece 1 (att-3008, seed 6002: no valid JSON proposal in 3 calls), infrastructure 1 (att-3014, not a completed run).
- Heureka: solved 3 of 4 completed runs. Mean relative error E0 0.006, gap 0.033 (means over the 3 runs that produced estimates). Failure types: none 3, missing-piece 1 (att-3003, seed 6000: no valid JSON proposal in 3 calls).

Totals on completed runs: baseline 5 of 5, placebo 3 of 4, Heureka 3 of 4.

On the 4 tasks all three arms completed (seeds 6000 to 6003): baseline solved 4, placebo solved 3, Heureka solved 3.

The sharpest fact in the partial data: every solved run in every arm, on every completed task, chose the identical proposal, the form pair (aK2/J+b, aK2/J+b), and produced identical errors per task (magnetic tasks: E0 0.012, gap 0.093; electric tasks: E0 0.002 to 0.003, gap 0.002 to 0.003). The arms did not merely tie on score. They did the same thing. The only differences in the whole partial run are the two missing-piece blocks, one in the placebo arm and one in the Heureka arm, which are output-format failures, not reasoning differences.

## What this means, and what it does not

The pre-registered bar cannot be judged: 13 of 18 tasks never ran, including the entire estimation family, which is the family where arm material could plausibly have mattered most, because the spectral family's winning form is a textbook perturbation result that a strong proposer reaches with or without guidance. The partial spectral data is consistent with the first full run's finding (limit 6 in `RESULTS-YANG-MILLS.md`): at this scale, the proposer routes around the arm material.

No claim dies on this run, because the run is incomplete, and no claim is supported either. The claim that remains untested, again, is the only one that matters: that Heureka's skills change what an agent does on tasks where the answer is not already in the proposer's training. The estimation family is where that test lives, and it has still never run.

What would finish this experiment: enough OpenRouter credit on the key to cover roughly 120 Neon calls at a 24000-token reservation (the remaining 40 runs at up to 3 calls each), with no parallel run drawing on the same key. Until then, any further attempt will produce this same report with a new date.

## Files

- Attempt log: `engine/ym_placebo_log.jsonl` (14 records, att-3001 to att-3014).
- Summary: `engine/ym_placebo_run.txt`.
- Runner: `engine/ym_placebo_runner.py`.
- Infrastructure record: `engine/ym_placebo_infra.jsonl` (the earlier capped-key probes, the successful probe after the top-up, the instrument note on the token budget, and the 402 blocks from this run).
- Superseded first attempt at max-tokens 4000: `engine/ym_placebo_log_aborted4000.jsonl`.
