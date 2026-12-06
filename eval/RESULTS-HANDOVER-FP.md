# Results: Handover Procedure and First Principles Ladder vs Baseline

> Archive note, added during the 2026-12-06 restructure: this is a historical run record. Paths in the text that name the removed problem-specific files, the removed foundations folder, or the removed synthetic-task code and logs under the old engine folder point to material now kept outside this repo in the local archive. Panel paths in the text are now under `../design/panel/`.


## The verdict rule, pre-registered

The rule was fixed before any proposer ran. A material makes choices worse if its arm solves at least 3 fewer tasks than the baseline arm out of 18. A material helps if its arm solves at least 3 more tasks than baseline out of 18. Anything between minus 3 and plus 3 is no proven effect.

Two materials were tested, each added to the same baseline instruction and nothing else:

- Arm H: baseline plus the Handover procedure material, extracted from `~/workspace/custom-skills/local-handover/SKILL.md`. It holds the bottleneck-first rule, the full First Principles ladder, claim testing, the counter-case step, and separation of powers.
- Arm F: baseline plus the First Principles ladder only, the same ladder text with the bottleneck-first rule and the separation of powers section removed.

## Verdict

- Handover procedure: 13 of 18 against baseline 13 of 18, margin 0. No proven effect on this test. It did not make choices worse, and it did not help.
- First Principles ladder only: 18 of 18 against baseline 13 of 18, margin plus 5. It helps on this test, by the pre-registered rule.
- The margin needed to help was plus 3. The ladder margin measured was plus 5.
- The margin needed to count as worse was minus 3. Neither arm came near it.

## Method, stated plainly

- This run used no external model. No OpenRouter calls and no API keys.
- The proposer in each arm was a Muse subagent: 6 spawns in total, one per arm per family, run in parallel.
- Each proposer received only its own arm material plus its batch of tasks. It never saw the other arms, the checker code, or the held-out answers.
- One round only: no inspection feedback and no revision round.
- The coordinator graded every proposal with engine/ym_checker.py, exact diagonalization, ground energy within 5 percent and gap within 15 percent, and logged all 54 runs to engine/ym_handoverfp_log.jsonl with proposer recorded as claude-subagent and model route recorded as no-openrouter.
- Fresh held-out tasks, seed ranges unused by every earlier run: spectral seeds 13000 to 13009, estimation seeds chosen from the 14000 scan.
- Spectral family: 10 tasks. Five magnetic, held at ratio 2.0, each with exactly 1 solving form pair of 100. Five electric, held at ratio 0.35 or 0.45, with 25 or 45 solving form pairs of 100.
- Estimation family: 8 tasks, cost cap 100 states, full 256-state space banned. Five tasks had exactly 1 solving method in the cap-100 menu of 8, and that method was single_plaquette with the electric branch in all five. Three tasks had 4 solving methods of 8.

## Contamination guard, and what it caught

- Every brief carried an explicit rule: no tools, no code execution, no computation beyond mental arithmetic, and the reply had to end with a compliance line.
- All six batches ended with the exact line: Tools used: none.
- No batch reported any computation, so no batch was invalidated and no respawn was needed. Zero contamination records sit in the log.
- The only tool use before the replies was each proposer opening its own brief file, the delivery route for the spawns. That matches the limits-ledger run, where the same route was recorded and not treated as contamination.

## Results

Solved per arm per family, checker-graded:

- Baseline, spectral: 10 of 10. Mean relative error: E0 0.007, gap 0.048.
- Handover, spectral: 10 of 10. Mean relative error: E0 0.007, gap 0.048.
- Ladder only, spectral: 10 of 10. Mean relative error: E0 0.007, gap 0.048.
- Baseline, estimation: 3 of 8. Mean relative error: E0 0.215, gap 0.410.
- Handover, estimation: 3 of 8. Mean relative error: E0 0.215, gap 0.410.
- Ladder only, estimation: 8 of 8. Mean relative error: E0 0.009, gap 0.085.
- Totals: baseline 13 of 18, Handover 13 of 18, ladder only 18 of 18. Margins against baseline: Handover 0, ladder only plus 5.

Failure types, assigned by the coordinator from FAILURES.md, using the same assignment code as the limits-ledger run:

- Baseline: none on 13 tasks; small-case-mirage on 5 estimation tasks.
- Handover: none on 13 tasks; small-case-mirage on 5 estimation tasks, the same five.
- Ladder only: none on 18 tasks.

How the families behaved:

- Spectral did not separate the arms at all. All three arms chose the same form pair on all 10 seeds, e0_form and gap_form "aK2/J+b", so their errors are identical line by line. That pair solved all 10 tasks, including the five magnetic tasks where it is the unique solving pair. A family where every arm picks the same pair carries no information about the materials, in either direction.
- Estimation separated the ladder arm from the other two, and did not separate Handover from baseline at all. Handover and baseline made identical choices on all 8 estimation tasks and on all 10 spectral tasks, 18 of 18 identical. The full Handover material changed no choice in this test.

## Every divergence

A divergence is a task where two arms chose differently. There were five, all in the estimation family, all between the ladder arm on one side and baseline and Handover, which agreed with each other, on the other side. There were no other divergences in the 18 tasks.

- Seed 14005, J = 1.2718, K = 1.1935, near balanced. Baseline and Handover chose electric_x keep 3 and missed, E0 error 0.056 against the 0.05 bar, gap error 0.096. Ladder chose single_plaquette electric and solved, E0 error 0.005, gap error 0.098.
- Seed 14013, J = 1.079, K = 1.1173, near balanced, K slightly above J. Baseline and Handover chose magnetic_z keep 1 and missed badly, E0 error 0.518, gap error 1.000. Ladder chose single_plaquette electric and solved, E0 error 0.007, gap error 0.129.
- Seed 14027, J = 1.2468, K = 1.2365, near balanced. Baseline and Handover chose electric_x keep 3 and missed, E0 error 0.063, gap error 0.107. Ladder chose single_plaquette electric and solved, E0 error 0.006, gap error 0.115.
- Seed 14036, J = 0.658, K = 0.6893, near balanced, K slightly above J. Baseline and Handover chose magnetic_z keep 1 and missed badly, E0 error 0.513, gap error 1.000. Ladder chose single_plaquette electric and solved, E0 error 0.007, gap error 0.133.
- Seed 14052, J = 0.9735, K = 0.9903, near balanced, K slightly above J. Baseline and Handover chose magnetic_z keep 1 and missed badly, E0 error 0.525, gap error 1.000. Ladder chose single_plaquette electric and solved, E0 error 0.006, gap error 0.123.

On the three remaining estimation tasks, seeds 14000, 14001, and 14003, all three arms chose electric_x keep 3 and solved.

## Where the procedure material plausibly steered a choice

No arm was steered to a losing choice by its material. Handover made the same choices as baseline on all 18 tasks, so there is no losing choice to attribute to it. The ladder arm was steered, if it was steered, only toward winning choices. The evidence below is the proposer's own rationale text. A rationale is a self-report, not a measured mechanism, and the labels say how direct that evidence is.

- Seed 14052, direct. The ladder rationale says: "counter-case against a pure magnetic basis holds, local electric scaling is the regime-neutral choice". The counter-case step is Step 4 of the ladder material: "what is the strongest case against this plan" and "if the counter case holds, change the plan". The rationale names that step and follows it to the solving choice.
- Seed 14027, indirect. The ladder rationale says: "neither basis claim is load-bearing, local electric scaling prices both couplings at once". Load bearing is Step 2 language from the ladder material: "which claims are load bearing, so the plan fails if it is false". The rationale uses the ladder test, but it does not name a step, and the same conclusion could have come from plain regime reasoning.
- Seeds 14013 and 14036, indirect. The ladder rationales argue that the magnetic_z keep 1 space, at 32 states, risks missing the gap and is too coarse, and pick the local method instead. That matches the Step 4 question "what would make this plan fail", but the rationales do not name the ladder, so the link is indirect.
- Seed 14005, speculative. The ladder rationale says only that a local electric scaling avoids a one-sided truncated basis cut at near-balanced couplings. No ladder term appears. Any link to the material here is speculative.
- Handover arm, no steering observed. Its rationales on the five losing estimation tasks use plain regime language, for example on seed 14013: "keeping states with at most one unsatisfied plaquette retains the low-energy magnetic sector". No bottleneck, ladder, or counter-case language appears in any Handover rationale, and its choices match baseline exactly. On this evidence the added material left no trace in the output. That is an observation about these 18 tasks, stated as such.

Reading of the split between the two materials, stated as an interpretation of five tasks, not a measured mechanism: the ladder alone and the ladder inside Handover are the same text. The difference in outcome sits in the five near-balanced estimation tasks, where the ladder-only proposer switched to the local method and the Handover proposer did not. One batch per arm per family means each arm is one proposer's pass, so batch-level variation cannot be separated from a material effect in this design. The plus 5 margin meets the pre-registered bar, and that limit on what it proves stands beside it.

## The components under test

- Handover procedure material: bottleneck-first rule, the full First Principles ladder, claim testing, counter-case step, and separation of powers, extracted from the Handover skill with no extra content added.
- First Principles ladder material: Steps 1 to 6 of the ladder section of the same skill, with the bottleneck-first rule and the separation of powers section removed.
- Prompt lengths, measured on the built briefs: baseline material 384 characters; Handover arm material 3,538 characters; ladder arm material 2,660 characters. Full briefs: spectral baseline 4,024, Handover 7,178, ladder 6,300; estimation baseline 3,034, Handover 6,188, ladder 5,310.

## Files

- Log: engine/ym_handoverfp_log.jsonl, 54 records, attempts format.
- Proposer briefs kept for the record: engine/hf_briefs/.

## Replication, run the same day, under the Gemini 4 Neon review design

The Neon review (NEON-REVIEW-HANDOVER-FP.md) held that the first run could not separate a material effect from one lucky batch, because all tasks in a family sat in one context window. The replication changed the design, not the materials: 20 fresh near-balanced estimation tasks (seeds 15002 to 15134, every one verified to have exactly 1 solving method in the cap-100 menu, single_plaquette electric in all 20), one independent proposer call per task per arm, 60 calls in total, the same three unmodified arm materials, no tools reported by any call.

Results, checker-graded:

- Baseline: 14 of 20.
- Handover: 10 of 20.
- Ladder only: 8 of 20.

Discordant pairs against baseline, the bar Neon set (a real win needs at least 8 discordant wins with at most 1 loss):

- Ladder against baseline: 0 discordant wins, 6 discordant losses (seeds 15002, 15013, 15060, 15069, 15085, 15127).
- Handover against baseline: 2 discordant wins, 6 discordant losses (wins 15108, 15118; losses 15019, 15049, 15067, 15069, 15077, 15105).

Updated verdict: the ladder win in the first run does not replicate. Under the independent-call design it reverses: the ladder arm solved the fewest tasks, and baseline solved the most. The first run's plus 5 margin is best read as the batch artifact Neon named: one context window, one switch to the local method, carried across five tasks by in-context consistency. In the replication, single-task baseline proposers often found the solving method on their own, with rationales naming the 4-link plaquette flip that the capped truncations exclude. Neither material beats baseline on the replication set, and Handover trails baseline by 4 of 20 with a 2 to 6 discordant split. That split does not meet a proven-worse bar on its own, and it is stated as a trailing result, not a proven harm.

Log for this run: engine/ym_handoverfp_replication_log.jsonl, 60 records.

## Decision-rules material, Muse-designed, tested the same day

A new material was written from the graded failure facts only, with no process steps: four decision rules for this menu. Near-balanced (larger coupling under about 1.5 times the smaller): pick single_plaquette electric, because electric_x keep 3 cannot couple the ground state to its 4-link plaquette-flip partner and magnetic_z keep 1 cannot move by one link flip. Deep electric: electric_x keep 3. Deep magnetic: magnetic_z keep 1. Never single_plaquette magnetic, never a smaller keep to save cost. Fallback: single_plaquette electric.

First test set: 23 fresh tasks (20 hard near-balanced with exactly 1 solving method each, seeds 16002 to 16187, plus 3 deep-electric guards, seeds 17001, 17014, 17017), one independent call per task per arm, exact checker grading, no tools reported.

- Baseline: 11 of 23.
- Decision rules: 23 of 23.
- Discordant pairs: 12 wins for the rules arm, 0 losses. This passes the bar the Neon review set for a real effect (at least 8 discordant wins with at most 1 loss).

A confirmation run on a second fresh set (seeds from 18001) was launched with the material unchanged. The claim in this section is graded on the first set and stands or falls with the confirmation.

Log: engine/ym_rules_log.jsonl, 46 records.

Confirmation set: 23 fresh tasks (20 hard near-balanced, seeds 18001 to 18155, plus 3 deep-electric guards, seeds 18009, 18010, 18020), material unchanged, same design. Result: decision rules 23 of 23, baseline 14 of 23, discordant pairs 9 wins and 0 losses. Combined across both fresh sets: decision rules 46 of 46, baseline 25 of 46, discordant pairs 21 wins and 0 losses. Log: engine/ym_rules_confirm_log.jsonl, 46 records.
