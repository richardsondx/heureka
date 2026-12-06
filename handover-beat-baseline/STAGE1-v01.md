# Stage 1 package v01: Beat the baseline

## 1. Intent and audience
- Intent: produce the first checker-graded result where a Heureka-guided agent solves more Yang-Mills adjacent tasks than a competent baseline agent.
- Audience: Richardson. The result decides whether Heureka guidance claims survive.

## 2. Deliverable
- File: ~/workspace/heureka/handover-beat-baseline/RESULTS-BEAT-BASELINE.md
- Log: ~/workspace/heureka/handover-beat-baseline/run-log.jsonl, one record per run per task.
- Summary: ~/workspace/heureka/handover-beat-baseline/run-summary.txt

## 3. Finish predicate (proof of done)
- Proposer: google/gemini-4-neon only, all arms, sequential calls.
- Tasks: 18 fresh held-out tasks, never used in any earlier run. Mix: 10 spectral pattern (at least 5 magnetic held-out), 8 cost-capped estimation (full diagonalization banned).
- Arms: baseline (competent generic instruction), Heureka (current best Heureka material after the fix units below).
- Pass: Heureka solves at least 3 more tasks than baseline out of 18, checker exact diagonalization, tolerances energy 5 percent and gap 15 percent.
- An independent checker recounts the log and confirms the counts. The checker sees the log and the task set only, never the generator reasoning.
- Fail: any smaller margin, a tie, or a loss. A fail starts a fix cycle. The bar never moves.
- Held-out rule: a task set that a fix cycle has seen never gets re-scored for a later claim. Each fix cycle tests on a new fresh set.

## 4. Bottleneck (named before any unit runs)
- Bottleneck: Heureka guidance ties the baseline because its inspect step checks too small a system, so its errors survive to the real task.
- Failing example: one-card test, 2026-12-04, engine/ym_card_log.jsonl. Card arm 8 of 12, generic arm 8 of 12. All 4 card failures carry failure type small-case-mirage. The inspect step showed one plaquette only.
- Novelty tier: Tier 1. The fix targets a measured failure class on a real log. A Tier 2 step needs a win on a larger lattice or a second checker path.
- What this unblocks: a guidance change with a measured cause gets a fair retest, so a win or a loss both carry information.

## 5. Constraints and assumptions
- No change to the checker, the tolerances, or the task generator seeds rule: fresh seeds only.
- No GitHub push. Local files only.
- The placebo run already in flight finishes first. Its result enters this run as evidence, never as a scored unit.
- Assumption: the OpenRouter key holds enough credit for 200 Neon calls. The affordability probe runs before Unit 1.

## 6. Authority envelope
- Autonomous: local file writes under ~/workspace/heureka/, Neon calls up to the cap, checker runs.
- Prohibited: push, publish, send, delete, deploy, any spend on a second model.
- Cost cap: 200 Neon proposer calls for the whole run, all fix cycles included. Advisory cap: the platform cannot hard block calls, so the runner counts calls and stops at the cap itself.
- Time: each unit carries a timing line in the summary. No total gets guessed.

## 7. Plan and routing (units)
- Unit 0: evidence intake. Output: evidence.md. Reads the placebo run result and the one-card log. Check: every number in evidence.md matches its source file.
- Unit 1: inspect repair. Output: runner v2 in this folder. The inspect step shows two sizes: one plaquette and the 2x2 system at a visible coupling. Check: a dry run on 2 known tasks shows both sizes in the prompt record.
- Unit 2: magnetic guidance repair. Output: heureka-material-v2.md. Adds the pilot magnetic obstruction record and the degenerate manifold warning to the Heureka arm material. Check: the material names the obstruction task ids from the pilot log.
- Unit 3: first scored run. Output: run-log.jsonl set A plus run-summary.txt. 18 fresh tasks, 2 arms. Check: the independent checker recount passes.
- Unit 4: fix cycles, at most 5, shared. Each cycle: classify the failure, one distinct fix, fresh task set, fresh checker. Output: one results file per cycle.
- Unit 5: final ruling. Output: RESULTS-BEAT-BASELINE.md. A fresh judge reads the predicate, the logs, and the checker recounts only.
- Graph: Unit 0 first. Units 1 and 2 need Unit 0 and run in order after it. Unit 3 needs Units 1 and 2. Unit 4 needs Unit 3. Unit 5 needs all.

## 8. Verification
- Generator and checker stay separate. The checker recounts from the log alone.
- The judge runs last, in a fresh context, and cannot turn a gap into a pass.
- Every known bad case must fail: the runner feeds 2 invalid proposals and 1 over-cap proposal before the scored run. All 3 must score as failures.

## 9. Iteration and stopping
- Fix attempts: at most 5 for the whole run.
- Dead end: 3 distinct approaches fail for the same failure class, or the call cap ends.
- A dead end produces a dead-end report. It never produces a weaker success claim.

## 10. Approval
- Approve or reject the whole package, version Stage 1 v01, Stage 2 run plan v01 to follow on approval.
- Kit: Heureka experiment harness, draft, ~/workspace/heureka/engine/. This run is its proof run. No field kit gets claimed as proven before this run passes.
