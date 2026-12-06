# Stage 2 run plan v01: Beat the baseline

- Approved: Stage 1 v01, approved by Richardson 2026-12-04 11:15 EST.
- Predicate version: beat-baseline v01. Pass: Heureka solves at least 3 more tasks than baseline out of 18 fresh tasks. The bar never moves inside this run.

## Now allowed
- Read any file under ~/workspace/heureka/.
- Write files under ~/workspace/heureka/handover-beat-baseline/ only.
- Run the checker and the runner code under ~/workspace/heureka/engine/ and this folder.
- Call google/gemini-4-neon through the OpenRouter chat helper, sequential calls only.
- Spawn subagents for Unit 0 to Unit 5, depth at most 1, one at a time.

## Limits
- Proposer calls: 200 total, all units and fix attempts included. The runner counts calls in the log header and stops at 200.
- Tasks per scored run: 18. Arms per run: 2 (baseline, Heureka).
- Fix attempts: at most 5 for the whole run.
- Each fix attempt tests on a fresh seed set. A seen seed set never gets re-scored.
- Failure threshold: the same tool fails 3 times in a row, the unit stops and reports.
- Start condition: the beat-placebo run in flight reports first. Its result enters as Unit 0 evidence.
- Time: each unit records wall seconds in run-summary.txt.

## Still blocked
- No GitHub push, no publish, no send, no delete, no deploy.
- No second model. No Astra, no Opus.
- No change to the checker, the tolerances, or the pass bar.
- No spend beyond the 200 call cap.

## Tools and risk
- OpenRouter chat helper: medium risk, cost per call, capped at 200 calls.
- Local file writes in this folder: low risk, reversible.
- Checker and runner scripts: low risk, read and compute only.

## Units, in order
- Unit 0 evidence intake: evidence.md.
- Unit 1 inspect repair: runner v2, two visible sizes.
- Unit 2 magnetic guidance repair: heureka-material-v2.md.
- Unit 3 first scored run: run-log.jsonl set A, run-summary.txt.
- Unit 4 fix attempts, at most 5, one results file each.
- Unit 5 final ruling: RESULTS-BEAT-BASELINE.md, fresh judge, checker recounts only.

## Verification
- Bad case gate before Unit 3: 2 invalid proposals and 1 over-cap proposal must all score as failures.
- Independent checker: recounts each scored log from the file alone.
- Judge: fresh context, predicate plus logs plus recounts only, cannot turn a gap into a pass.

## What changed since Stage 1
- Nothing changed except this run plan. Proof of done and cost stay as Stage 1 states them.
