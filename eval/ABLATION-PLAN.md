# Ablation Plan: Price Every Part, Trim What Does Not Pay

> Archive note, added during the 2026-12-06 restructure: this is a historical run record. Paths in the text that name the removed problem-specific files, the removed foundations folder, or the removed synthetic-task code and logs under the old engine folder point to material now kept outside this repo in the local archive. Panel paths in the text are now under `../design/panel/`.


Purpose: settle assumption A1 in ASSUMPTIONS.md, and give every skill and every architecture component a measured price. A part that does not change results leaves the runtime. The archive keeps everything; ablation decides what the agent loads, not what the repo remembers.

This plan runs no tests itself. It fixes the method, the parts list, and the trim rule before any result exists, so the rule cannot be bent around a favorite part after the fact.

## (a) Method: leave-one-out, plus solo addition

Two test shapes, both checker-graded, both on the Yang-Mills adjacent task families that already discriminate (spectral pattern with held-out couplings, and cost-capped estimation with full diagonalization banned, per the design scan in RESULTS-PLACEBO.md).

Leave-one-out, the main shape:
- The full arm is the winning Heureka material from the beat-baseline Handover run, unchanged.
- For each component, one ablation arm runs the full material with that one component removed and nothing else changed. Wording length is held close by replacing the removed part with neutral filler of similar length, so a delta measures the component, not the prompt size.
- Same proposer in every arm: google/gemini-4-neon. Same fresh tasks within a set. Same call budget per task, counted and capped. Sequential calls, one run at a time, on a key with credit confirmed before the first task.
- The checker grades every proposal: exact diagonalization, ground energy within 5 percent, gap within 15 percent, the pilot tolerances.
- Two numbers per component: delta against the full arm (full solved minus ablated solved), and delta against baseline (ablated solved minus baseline solved). The first number prices the component inside the system. The second shows whether the system without it still beats no guidance at all.

Solo addition, the promotion shape:
- For each component, one arm runs the baseline instruction plus that one component alone.
- A component that shows no gain alone can still earn its place inside the full arm through the leave-one-out shape, because parts can interact. A component that shows no gain in either shape has no route into the runtime.

Controls that never get ablated: the checker, the task generator, the tolerances, and the attempt log format. They are the instrument. Ablating the instrument measures nothing about guidance.

Arms per component per task set: full, minus-one, baseline, baseline-plus-one. The full and baseline arms run once per set and serve every component in that set, so one set of 18 tasks costs 2 shared arms plus 2 arms per component.

## (b) Components to ablate

Skill files actually used in a scored arm so far. A skill never loaded in a scored arm is not in this list; it has no runtime claim to defend, and it enters only through the solo addition shape if someone proposes it.

- invent-a-representation: the one-card test arm, the full run arm, and the scripted pilot. File: skills/invent-a-representation.md.
- small-cases-pattern-hunting: the full run arm and the scripted pilot. File: skills/small-cases-pattern-hunting.md.
- invariance-hunting: the full run arm and the scripted pilot. File: skills/invariance-hunting.md.
- renormalization-group-flow: the full run arm. File: skills/renormalization-group-flow.md.
- constructive-limit: the full run arm. File: skills/constructive-limit.md.

Material components, each removable on its own:

- Ledger history material: the historical discovery stories and worked examples drawn from DISCOVERIES.md that ride inside the runtime material. This is the A1 component. Removing it leaves the skill steps, triggers, and stop conditions in place.
- Sequences material: the "what historically came next" guidance from SEQUENCES.md and the matching table in PARENT-HUB.md.
- Hub routing: move selection through the PARENT-HUB.md stuck-state table and the index.json trigger matching, replaced in the ablation arm by a fixed order over the same skills.
- Failure library entries: the Known Failures material and failure type warnings drawn from FAILURES.md and the attempt records, fed to the arm as guidance.
- Obstruction records: the pilot magnetic obstruction record (EXPERIMENT-YANG-MILLS.md, section 5) and its sharpening (RESULTS-YANG-MILLS.md, limit 3), as fed to the Heureka arm. The beat-baseline run adds this material in its Unit 2, so it is part of the full arm this plan prices.
- Foundation check: the prerequisite check run before attempts, active in the full arm, off in its ablation arm. This row can only run after the missing prerequisite declarations are backfilled, per limit 5 in RESULTS-YANG-MILLS.md. Before that, the row is recorded as blocked, not skipped.

Format component:

- Card format versus full skill prose: the 6-field card form of invent-a-representation (the one-card test design) against the full skill file, each as the only guidance difference. This row prices the format, not the move.

## (c) The trim rule, pre-registered

- A component is marked dormant when removing it changes the solved count by zero, or improves it, on two independent fresh task sets of 18 tasks each.
- A dormant component leaves the runtime material in the same edit that records the verdict. It stays in the archive with its ablation record: the two task set ids, the two deltas, and the date.
- INDEX.md carries the dormant mark beside the component name, so the mark is visible where an agent chooses what to load.
- A component whose solo addition shows no gain over baseline, on the same two-set terms, is never promoted into the runtime. It can be re-proposed only with new evidence, not with new wording.
- A component survives when removing it costs solved tasks on both sets. One set is never enough, in either direction.
- No component is exempt. The ledger history is row one, not a protected class. If its removal costs nothing on two sets, A1 falls, the history leaves the runtime, and ASSUMPTIONS.md gets updated in the same edit.
- A tie between the full arm and baseline on the gate run (see sequencing) stops this plan before it starts. Ablating a system that does not beat baseline prices parts of a system that has not earned its parts.

## (d) Sample size honesty

What 18 tasks can and cannot see:

- One task is 5.6 points of solved rate. A delta of 1 task between two arms on one set is noise by any reading.
- A delta of 2 tasks on one set is a hint, not a finding. It can come from two borderline tasks landing on opposite sides of a tolerance.
- A delta of 3 tasks, in the same direction, on two independent sets, is the smallest pattern this design treats as real. That is 6 tasks of 36 moving the same way.
- A component with a true effect smaller than about 2 tasks per 18 will read as zero in this design and risks a false trim. That risk is accepted, and it is stated here so nobody later calls the trim proof that the component is worthless. The trim verdict means: no effect this design can see, at a price this system can pay.
- The minimum effect worth keeping a component for: at least 2 tasks per 18, in the same direction, on both sets. The reason is cost, not statistics alone. Every component rides in the prompt or the selection step of every later run, and a part that buys less than 2 tasks in 18 does not cover its own carrying cost in calls, tokens, and selection confusion.
- Paired tasks help: every arm in a set sees the same 18 tasks, so task difficulty cancels out of the deltas. What does not cancel is proposer variance between calls, which is why the two-set rule exists.
- If a future run can afford sets of 36, the detectable floor drops to about 3 tasks per set, and the trim rule should be re-registered at that size before those results are read. Changing the rule after seeing results is not allowed.

## (e) Sequencing

- Step 0: the beat-baseline Handover run reports (handover-beat-baseline/STAGE1-v01.md). Its pass bar is Heureka by at least 3 of 18 against baseline on fresh tasks. If it fails or dead-ends, this plan waits. Trimming a system that has not beaten baseline is bookkeeping, not measurement.
- Step 1: freeze the winning material from that run as the full arm, byte for byte, with its hash recorded in the results file.
- Step 2: backfill the missing prerequisite declarations in the three skill files named in limit 5 of RESULTS-YANG-MILLS.md, so the foundation check row can run honestly.
- Step 3: run set 1, all components, all four arm shapes. Record every delta in the ledger below.
- Step 4: run set 2, fresh seeds, same arms. Fill the second delta columns.
- Step 5: apply the trim rule in one edit pass: INDEX.md marks, runtime material changes, ASSUMPTIONS.md status updates, each citing the ledger rows.
- Step 6: re-run the trimmed full arm against baseline on a third fresh set. The trimmed system must still beat baseline by the Handover bar. If trimming broke the win, the last removed component that the delta blamed least gets restored and the ledger records the interaction as a finding.

Budget shape: each set costs 2 shared arms plus 2 arms per component, at 18 tasks per arm. With 10 components on the list, one set is about 22 arm-runs of 18 tasks. If credit forces a cut, cut components from the bottom of the list upward, never cut the second set. One set proves nothing under this plan's own rule.

## (f) Contribution ledger, template

Filled by the future run. One row per component. Delta signs: positive means the component helped (removal cost tasks, or solo addition gained tasks).

| component | set 1: delta vs full (leave-one-out) | set 1: delta vs baseline (solo addition) | set 2: delta vs full | set 2: delta vs baseline | verdict: keep or dormant |
|---|---|---|---|---|---|
| ledger history material (A1) |  |  |  |  |  |
| invent-a-representation |  |  |  |  |  |
| small-cases-pattern-hunting |  |  |  |  |  |
| invariance-hunting |  |  |  |  |  |
| renormalization-group-flow |  |  |  |  |  |
| constructive-limit |  |  |  |  |  |
| sequences material |  |  |  |  |  |
| hub routing |  |  |  |  |  |
| failure library entries |  |  |  |  |  |
| obstruction records |  |  |  |  |  |
| foundation check |  |  |  |  |  |
| card format vs full prose |  |  |  |  |  |

Below the filled table, the run adds three lines:
- Full arm solved, set 1 and set 2, with denominators.
- Baseline solved, set 1 and set 2, with denominators.
- Trimmed system against baseline on set 3: solved counts, and whether the Handover bar still passes.
