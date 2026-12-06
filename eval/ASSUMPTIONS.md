# Assumptions Register: What Heureka Bets On

> Archive note, added during the 2026-12-06 restructure: this is a historical run record. Paths in the text that name the removed problem-specific files, the removed foundations folder, or the removed synthetic-task code and logs under the old engine folder point to material now kept outside this repo in the local archive. Panel paths in the text are now under `../design/panel/`.


This file lists the claims Heureka stands on. Each entry states one assumption, the evidence that exists today, a status, and the test that would settle it. Evidence comes only from files in this repo. A claim with no test behind it stays marked untested, however reasonable it sounds.

Status words, one meaning each:
- supported: a checker-graded test backs the claim.
- unsupported: the claim is used as if true, and the evidence that exists does not back it.
- refuted: a checker-graded test went against the claim.
- untested: no test that can separate the claim from its alternatives has run yet.

## A1. Keeping the history of discovery steps is beneficial

- Assumption: an agent given the recorded discovery steps of past breakthroughs solves more tasks than the same agent without them.
- Evidence today: no test isolates history as the only difference between arms. The placebo arms in the tests that exist are history prose, so the placebo comparisons already bear on this claim. In the one-card test the placebo arm was matched-length historical prose with no steps, and it solved 5 of 12 against the card arm at 8 of 12 (engine/ym_card_run.txt). In the full run the placebo arm tied the Heureka arm on every completed task (RESULTS-YANG-MILLS.md). The scripted pilot placebo arm was narrative constants with no computation, a sabotaged arm, and its 0 of 24 says nothing about history (EXPERIMENT-YANG-MILLS.md, section 5).
- Status: untested.
- Test that settles it: the ablation in ABLATION-PLAN.md. One arm gets the full Heureka material with the ledger history included. One arm gets the same material with the ledger history removed and nothing else changed. Same proposer, same fresh tasks, same budget, checker-graded, two independent task sets.

## A2. Grouping discoveries by shared move is real

- Assumption: the skill labels carved from the ledger name real, distinct moves, and the grouping is not label-fitting after the fact.
- Evidence today: the ledger itself carries the warning sign. 24 of 87 discoveries are marked multi-fit, where three or more skills fit about equally (DISCOVERIES.md, counts section). 85 of 87 discoveries carry three distinct skills in their sequence, which is what soft labels look like. The panel challenger raised exactly this risk before any test ran (panel/opus-challenger.md). No test has asked the grouping to predict anything it was not built from.
- Status: unsupported.
- Test that settles it: a prediction test on held-out material. Take discoveries the grouping was not built from, have the labels assigned blind, and check whether the assigned primary skill predicts the recorded sequence better than a shuffled label assignment. A grouping that cannot beat shuffled labels out of sample is a naming scheme, not a structure.

## A3. Skills transfer across domains

- Assumption: a move learned from mathematics breakthroughs helps on physics tasks, and the reverse.
- Evidence today: transfer has never been isolated in a scored run. The full run loaded two physics skills (renormalization-group-flow, constructive-limit) beside three mathematics skills, and the run's own limit 4 records that the proposal format could not express the physics moves at all, so their guidance never reached the checker (RESULTS-YANG-MILLS.md, limit 4). The physics counts in PARENT-HUB.md are counts of labels in index.json, not results.
- Status: untested.
- Test that settles it: two arms on physics tasks, one with mathematics-origin skills only, one with no skills, same format that can express the moves. Then the mirror test on mathematics tasks with physics-origin skills. Transfer is supported only if the cross-domain arm beats the no-skill arm in both directions, or a stated one direction.

## A4. The failure library improves later attempts

- Assumption: feeding an agent the recorded failures of earlier attempts makes its later attempts better.
- Evidence today: the machinery exists and has never been measured. FAILURES.md defines the record format and taxonomy. SELF-LEARNING.md defines aggregation rules that trigger after 20 real attempts. No scored run has yet fed failure entries back into an arm and compared the result against the same arm without them. The beat-baseline Handover run plans the first such feed: its Unit 2 adds the pilot magnetic obstruction record to the Heureka material (handover-beat-baseline/STAGE1-v01.md).
- Status: untested.
- Test that settles it: the ablation rows for the failure library entries and the obstruction records in ABLATION-PLAN.md. Remove them from the full arm, keep everything else, and read the delta. A separate solo test adds them to the baseline arm alone.

## A5. Sequences predict useful next moves

- Assumption: the pattern of what historically came next, mined in SEQUENCES.md, tells an agent which move to run next better than chance or a fixed order.
- Evidence today: the sequences are retrospective counts over the 87-ledger only. The strongest pairs rest on 9, 9, and 7 discoveries (SEQUENCES.md). PARENT-HUB.md turns them into a "what historically came next" table. No run has used sequence guidance as an arm and compared it against the same skills with a fixed or random order. Retrospective frequency is not prediction: the ledger records successes only, so the counts carry no denominator of how often the same next move was tried and failed.
- Status: untested.
- Test that settles it: on multi-step tasks, one arm picks its next move from the sequence table, one arm picks from a fixed order, one arm picks at random among the same skills. Same proposer, same budget, checker-graded. Sequence guidance is supported only if the sequence arm beats both other arms.

## A6. Hub routing beats fixed allocation

- Assumption: choosing the move from the stuck state, through the hub table or the index triggers, beats giving the agent a fixed allocation of moves.
- Evidence today: no comparison has run. DIRECTION-V2.md freezes selection in its first-release design (frozen and uniform, no learned router), and the trim panel cut the learned router on arithmetic grounds: the attempt counts needed to fit routing weights do not exist (ARCHITECTURE.md, final section). The hub table in PARENT-HUB.md and the trigger matching in index.json are both untested as selection methods.
- Status: untested.
- Test that settles it: three arms with the same skills and the same tasks. One routes through the hub, one runs a fixed order, one selects uniformly at random. Routing is supported only if the hub arm beats both. This test needs more attempts than any run so far, because routing differences are per-state, so it runs after the cheaper ablations.

## A7. More coverage improves guidance

- Assumption: widening the archive, more discoveries ledgered and more sciences mapped, makes the guidance better.
- Evidence today: coverage grew all day on 2026-12-04, from 87 mathematics discoveries to physics, astrophysics, chemistry, and biology maps, and no run compared guidance before and after any of that growth. The full run loaded 5 skills out of 17 and tied the baseline (RESULTS-YANG-MILLS.md). Nothing in any result file connects a coverage increase to a solved-count increase.
- Status: untested.
- Test that settles it: the same arm at two coverage snapshots, the 12 mathematics skills alone against the full 17, on the same fresh tasks. If the wider set does not beat the narrower set, coverage growth is archive work, not guidance work, and it stops being counted as progress.

## A8. A skill, as guidance, beats a competent generic instruction

- Assumption: an agent given a Heureka skill solves more tasks than the same agent given a competent generic instruction with no skill.
- Evidence today: two LLM tests bear on this and both are ties. The one-card test: card 8 of 12, generic 8 of 12 (engine/ym_card_run.txt). The full run: Heureka and baseline both solved every completed task, on families that sat at a ceiling (RESULTS-YANG-MILLS.md). The scripted pilot is not evidence for this claim: its strategies were hand-written procedures, and DIRECTION-V2.md states that result is a solver control, never a discovery result.
- Status: unsupported. Two ties and no win is not refutation, because both tests had design faults the files name, but the claim has no supporting result today.
- Test that settles it: the beat-baseline Handover run already approved (handover-beat-baseline/STAGE1-v01.md), pass bar Heureka by at least 3 of 18 on fresh discriminating tasks. The ablation in ABLATION-PLAN.md then prices each part of whatever wins.

## A9. The foundation check improves attempts

- Assumption: checking a skill's declared prerequisites before an attempt makes the attempt more likely to work, or stops attempts that would fail.
- Evidence today: the check ran on all 20 Heureka attempts in the full run and blocked nothing, and three of the five loaded skills declare no prerequisites at all, so the check was vacuous for most of the material loaded (RESULTS-YANG-MILLS.md, limit 5). No run compares attempts with the check active against attempts with it off.
- Status: untested.
- Test that settles it: after the prerequisite declarations are backfilled, run matched tasks with the check on and off. The check earns its place only if the on arm solves more, or the off arm wastes calls on attempts the check would have stopped. Until the backfill exists, the check is plumbing, not guidance.

## What the evidence says today about A1

Three runs exist. Read in order, they say less than each one seemed to say on its own.

- The scripted pilot (EXPERIMENT-YANG-MILLS.md, section 5): 24 tasks per arm. Baseline 13 of 24, scripted Heureka 14 of 24, placebo 0 of 24. This is not agent evidence. The strategies were hand-written by the generator authors, the placebo arm was narrative constants that could not compute anything, and the file itself states the pilot does not show that an LLM agent with Heureka beats one without it. It bears on A1 not at all.
- The full LLM run (RESULTS-YANG-MILLS.md): proposer openai/gpt-6.2-astra in all arms. Family 1, 8 tasks per arm: baseline 8 of 8, placebo 8 of 8, Heureka 8 of 8, a tie at a ceiling the task menu created. Family 2, completed runs only: baseline 4 of 4, placebo 3 of 3, Heureka 3 of 3. Family 3 never ran for two of the three arms: 25 of 60 runs were lost to a credit cap. The placebo arm in this run was history prose, and it matched the Heureka arm exactly, including identical method choices and identical errors in family 2. At these sample sizes, on these tasks, history prose did exactly as well as the full Heureka material. That is the strongest current reading against A1, and it is weak evidence, because the tasks could not separate any arms at all.
- The one-card LLM test (engine/ym_card_run.txt): 12 tasks per arm, proposer openai/gpt-6.2-astra. Card 8 of 12, generic instruction 8 of 12, placebo 5 of 12. The placebo arm was historical prose about representation invention in physics, matched length, no steps. Here history prose did worse than both the card and a generic instruction, by 3 tasks of 12. That gap is inside the noise band for 12 tasks, and the file notes the placebo losses came mostly from proposals the runner could not execute at all, which measures the missing artifact contract as much as the missing history value.

Net reading: A1 has one weak signal each way and no discriminating test. The history material has never been the only difference between two arms. Until the ablation runs, the honest position is that the archive may be authoring material for humans, as ARCHITECTURE.md already rules, and its value as runtime guidance is unknown.
