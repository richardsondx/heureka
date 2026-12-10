---
name: forge-the-missing-instrument
description: Diagnose and repair a research instrument that cannot decide a specific proof step, or expose the missing theorem that would still block a perfect instrument. Use during bounded adaptive research loops with a concrete inconclusive result.
---

# Forge the Missing Instrument

**Trigger:** A named proof step is open and a reproduced blind spot, uncertain sign, mismatched input or prohibitive cost prevents a decisive test. This is an opt-in Heureka candidate, not a general discovery engine. Do not use it when the existing instrument can already answer the question.

1. **Start from the proof obligation.** Copy the exact target and pin one open leaf, its prerequisites, both outcome thresholds, and its scope (object/law, states or quantifier, scale, limits). Commit a working baseline before trying alternatives. State exactly what passes from this leaf to its parent, and by which implication.
2. **Run the perfect-instrument question.** If the proposed measurement were exact and free, could its outcome decide this leaf? If no, isolate the missing theorem, coverage or transfer argument. A valid proxy on the wrong law, a missing source object and a mathematical theorem are different blockers. More samples cannot repair them.
3. **Make failure concrete.** Build a matched pass and fail pair; include the distinguishing edge case (hidden direction, zero denominator, wrong sign, regulator mismatch, unproved input, or cost growth). Log what the current instrument says on both. Reject unsupported claims of impossibility.
4. **Pick one reversible action.** Reuse when the measurement exists; repair a reproducible implementation flaw; obtain valid inputs before collecting more; invent the smallest missing measurement or representation; optimize only a sound bottleneck; or attack the mathematical statement directly. Freeze one output that would change the next decision. If building, specify invariants, error budget, refusal cases and how to run the smallest real instance before writing code.
5. **Grade separately.** Re-run both exact controls and the baseline, then one real matched input if available. Keep synthetic, finite actual, and limit evidence separate. Report rigorous errors separately from statistical uncertainty. If exact data cannot certify the conclusion, mark it inconclusive. Do not promote the skill from its own fixtures. A new tool that only restates the inequality has not cleared it.
6. **Compound.** Append a decision record: goal/leaf, input and scope IDs, baseline, witness IDs, action and artifact, measured outcome, ruled-out claim, budget used, and one exact next action. A result on the wrong scope can update the instrument, not the target leaf. Reopen dependencies only when a witness changes. On the next pass, choose the highest-leverage unmet prerequisite that could change the proof or disproof branch. Reuse the receipt and start that action before reporting when authorized and feasible.

## Continuation and stop rules

Continue inside the caller's approved budget. Checkpoint the exact next input, command or derivation, and acceptance criterion **before** starting or reporting. A saved plan is not a launch: only say a run started when there is an execution receipt. On restart, consult the receipt; do not duplicate an active run. Repeat a stalled probe only with a named change in data, method, scope or error budget. After exhaustion, an explicit pause, an unavailable prerequisite, or no distinct eligible next probe, report the concrete stop and save the resume action. Never treat proof or disproof as inevitable, raise a resource cap, or schedule unrelated work on the skill's authority.

The caller owns the execution loop: record the attempt, run `python scripts/referee.py --finalization RECORDS.jsonl`, and obey its final row. If it says `terminal_allowed: false`, do not end the run: launch the named action or run it in-process, record the execution receipt, grade it, and return to the gate. Closing a leaf sends the runner back to planning, not to a final reply. Interim reports are optional and never replace this transition. A proven or disproven **parent** requires its own independent verifier receipt; exhausting a budget is allowed to end an attempt, not to mark the goal accomplished.

Use [the deterministic referee](scripts/referee.py) for closure and repeat checks. It validates record consistency, not mathematical truth or authenticity of evidence. Only an independently verified same-scope implication can close a target. The runtime does not replace Heureka's separate proof verification stage.

## Yang–Mills calibration

The proof-facing working target is one positive contraction margin at fixed **physical** time across a dense vacuum-free family in the same admissible continuum theory. The discarded-direction guard and the retained-spectrum check cover different mathematical obligations. A hidden eigenmode can pass every finite-span plot, or appear only after eliminating cross terms. Opening a block and changing the law, holding the number of time steps fixed under refinement, or matching smooth-field Taylor jets alone does not give the desired inference. A low-energy witness for one construction does not rule out alternatives. See the [official statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf).
