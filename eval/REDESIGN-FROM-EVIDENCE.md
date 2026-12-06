# Redesign From Evidence: Why Heureka Got the Opposite Result, and the System We Should Have Built

> Archive note, added during the 2026-12-06 restructure: this is a historical run record. Paths in the text that name the removed problem-specific files, the removed foundations folder, or the removed synthetic-task code and logs under the old engine folder point to material now kept outside this repo in the local archive. Panel paths in the text are now under `../design/panel/`.


Sources: ERROR-ANALYSIS.md (offline, from the run logs), RESULTS-YANG-MILLS.md, RESULTS-GAP-LEDGER.md, RESULTS-LIMITS-LEDGER.md, engine/ym_card_run.txt, ASSUMPTIONS.md, ABLATION-PLAN.md, and three Gemini 4 Neon calls saved verbatim at panel/neon-opposite-analysis.md, panel/neon-redesign.md, and panel/neon-redesign-hostile.md.

Reading rule for this file: counts and log facts are measured. Anything labelled model judgment is Neon's opinion or the synthesis author's reading. Model judgment is never presented as a measured fact.

## Why we got the opposite result

Measured facts, from the logs:

- Across all four runs, added material solved zero tasks that the baseline failed. Zero wins is the headline number of the whole project so far.
- In the one clean test (limits ledger, no contamination), the material changed the choice on exactly 4 of 18 tasks. On all 4, the baseline's simple local method was already the graded winner. All 4 changes made the result worse: 3 misses and 1 larger error. Net measured effect of the material: minus 3 tasks.
- On the other 14 of 18 tasks in that test, the material changed nothing at all. Choices and errors were identical.
- The limits material prescribed a remedy (magnetic_z at keep 0 or 1) in its own text. The arm picked that remedy 0 times in 8 chances. The material moved the proposer away from a working default, never toward the method it named.
- The damaging shift had the same shape in three runs: away from the simple or maximal default, toward heavier truncations and sector-restricted options, on balanced and magnetic tasks. It cost nothing in two runs and cost the test in the clean run.
- No material arm ever produced an invalid proposal (0 in every run). The failures are choice failures, not format failures. Only unstructured placebo prose produced invalid proposals (6 of 12 in the card run).
- Three of the four runs gave the material no room to win at all. The full run's menu contained the exact solution, so every arm scored perfectly. The gap test was contaminated by proposers computing answers themselves, so both arms sat at the ceiling. The limits test baseline scored 18 of 18, so a win was arithmetically impossible; only a tie or a tax could be measured.
- The full run's format could not express the physics skills' moves at all (flows, uniform estimates, limits). The only open choices were basis and truncation, which the baseline made identically. Heureka prose and placebo prose produced the same choice and the same errors on every completed family 2 pair.

What the evidence suggests but does not prove:

- Two candidate causes fit the same 4 clean divergences: prompt dilution (extra text disrupts a simple winning default) and caution shift (warnings scare the proposer into heavier options). The logs record choices, not rationales, and the clean test had no placebo arm, so the counts cannot separate the two. The error analysis labels both supported as patterns; the causal split between them is unproven.
- The steering labels on the 3 clean misses are 2 indirect and 1 speculative. No miss has a direct textual link from a material line to the losing choice.

Model judgment (Neon, call 1), consistent with the facts above:

- The deepest cause is treating guidance as a prose reading problem instead of an action and control problem. The library was built as text to read before choosing, inside a fixed menu the text could not steer. Extra text inside a fixed menu acts as noise: easy to knock a proposer off a working default, hard to steer it to a named better method.
- The earliest cheap check that would have exposed this: compare the verbs in the skill files against the fields in the runner's proposal schema before any model call. The guidance could not map onto the controls, visible on paper at zero cost.
- The library was built before any single skill was validated: 87 discoveries ledgered, 17 skills, hub, sequences, failure library, two ledgers, while 7 of 9 core assumptions stayed untested and 2 unsupported.

## The ground-up design

Short form, from Neon's redesign (panel/neon-redesign.md), with the hostile pass corrections folded in:

- Day one system: the bare baseline, nothing else. A short neutral prompt, the task spec, a strict executable output schema, and a locked harness. No skill, ledger, card, warning, or history reaches the agent.
- The harness enforces what the old runs left to honor: tools hard-disabled for the proposer, the exact solution removed from the menu, fresh seeds from a registry that never reuses a seed, rationale-free baseline output, and a pre-flight credit check that runs the discriminating tasks first so a cap cannot eat them.
- An intake gate prices every candidate before any model call: the candidate must name the exact runner field, gate, or action it changes, declare its prerequisites with no blank fields, and show its verbs map onto the runner schema. A component whose moves cannot be executed is rejected on paper at zero cost.
- Every component enters only through a one-at-a-time test against the current default, on fresh tasks, checker-graded, with a pre-registered keep bar and kill bar. Nothing is grandfathered. Nothing enters because it sounds right or is historically inspired.
- Every test runs two sets: a hard set where the baseline passes 30 to 70 percent (room to win) and a tax set where the baseline passes at least 95 percent (room to price the damage). A component must win on the hard set and lose nothing on the tax set. A win bought by taxing solved tasks is a kill.
- The negative catalogue is a first-class registry, checked automatically at intake. Each entry records the component, its measured tax (tasks lost, error drift, divergence rate), its hard-set delta, the mechanism diagnosis, and the test provenance. A killed component cannot return by rewording. It returns only through an overturn ticket: an executable rewrite, a prerequisite that has since passed its own bar, or an environment shift, and the retest bar is stricter than the entry bar. A second failure is permanent for that model and problem class.
- Pairs are tested only after both singles pass. A pair must beat the better single by a set margin at zero new tax, or it is classified redundant, antagonistic, or cost-inefficient, and the catalogue records which.
- The archive changes jobs. DISCOVERIES, the gap ledger, the limits ledger, sequences, and the hub become an offline evidence store and engineering backlog for humans: a source of candidate mechanisms to translate into executable form, and a spec for building harder tasks. The runtime has no read access to the archive. A piece of the archive becomes guidance only by surviving translation into an executable component and passing its bar.
- Demotion is automatic. When the model, the menu, or the runtime changes, a canary ablation compares the runtime against itself minus each active component. A component whose removal costs almost nothing, or recovers taxed tasks, goes back to the archive and into the catalogue.

Hostile pass corrections (Neon, call 3, model judgment, adopted into this synthesis because each names a concrete hole):

- The 20-task bars are too weak to separate signal from coin flips: 4 flips up and 1 down passes at p = 0.375. Fix, and it has no small version: the 20-task run becomes a kill screen only, and any winner must pass a fresh 40-task confirmation at a stated significance bar before promotion. This cuts the first-week candidate list roughly in half.
- Tests must run on each component's declared target slice, not a mixed hard set, or a perfect specialist on a small family can never reach the flip bar.
- The inspect step must use subsystems strictly smaller than the target lattice. Inspecting the full 2x2 target is peeking, and its verdict would not transfer to larger lattices.
- Wired rules (thresholds and menu locks written in code) need a zero-LLM deterministic control: if the rule alone matches the agent-plus-rule score, the result is a solver upgrade, not a guidance win, and gets logged as such.
- A witness check that passes needs a blind-switch control: if a generic "pick another legal option" prompt flips the same tasks, the witness text itself added nothing.
- The tax bar needs a tail check (a high-percentile error drift cap), not only medians, or a component can push many tasks to just under the cliff and still pass.
- New menu moves need an atomic bundle rule: a new executable move may be tested with a short capped usage note, or solo testing kills every real move for looking useless without instructions.

## The one-at-a-time test queue

Order follows the evidence: price the known tax first, then test control shapes before content, then wire named remedies, then content-bearing pieces last. Every test: same locked proposer, paired fresh seeds, hard set plus tax set, 0 invalid proposals required everywhere. Bars below are the redesign's bars (model judgment, pre-registered before any run, not measured fact). Under the hostile correction, each 20-task hard set is a screen; promotion needs the 40-task confirmation.

1. Tax-pricing audit: pre-choice limits prose vs length-matched placebo vs bare baseline, 30 tax tasks, 1 call each. Keep (licenses only a hard-set test): 0 tasks lost of 30, median error drift at most +0.005 energy and +0.015 gap, divergence at most 1 of 30. Kill: any task lost, or drift over cap, or 2 or more divergences with higher error. This test exists to price dilution against caution shift separately, the split the current logs cannot make.
2. Two-size inspect loop: draft, inspect on subsystems smaller than the target, commit. 20 hard plus 20 tax. Keep: net +4 hard, at least 4 baseline misses flipped, 0 tax lost. Kill: +3 or less, or any tax loss. The bar is higher because it costs 2 calls per task.
3. Limits as post-choice witness checks: commit first, deterministic witness check on the committed choice, revision call only when a named criterion fires. 20 hard plus 20 tax. Keep: +3 hard if average calls stay at or under 1.3 per task, +4 if above; at least 4 flips; 0 tax lost. Kill: below the call-adjusted bar, or any tax loss.
4. Default-lock gate: the default local method is locked on balanced and magnetic tasks unless a named quantitative criterion is met and cited. 20 hard plus 20 tax, 1 call. Keep: +3 hard, at least 4 flips, 0 tax lost. Kill: +2 or less, or any tax loss. Runs with a zero-LLM deterministic control beside it.
5. Wired named remedy: magnetic_z keep 0 or 1 as a menu rule triggered at a fixed coupling threshold, replacing the prose that was picked 0 of 8 times. 20 hard (magnetic-heavy slice) plus 20 tax, 1 call. Keep: +3 hard, at least 4 flips, 0 tax lost. Kill: +2 or less, or any tax loss. Also runs with the deterministic control, so a pass is credited to guidance or to the solver honestly.
6. Cost caps as guidance: a states budget and per-state cost readout inside the menu. 20 hard plus 20 tax. Keep: +3 hard, at least 4 flips, 0 tax lost. Kill: +2 or less, or any tax loss.
7. Executable 6-field card (invent-a-representation, no narrative prose): 20 hard plus 20 tax. Keep: +3 hard, at least 4 flips, 0 tax lost. Kill: +2 or less, or any tax loss.
8. Obstruction flag: limit 3 as an executable veto on truncated bases for the magnetic-gap observable, with a legal fallback route exposed. 20 hard (magnetic-gap slice) plus 20 tax (energy-only). Keep: +3 hard on gap grading, at least 4 flips, 0 tax lost. Kill: +2 or less, or any tax loss.
9. One wired physics move: a single executable solver move from the physics skills (a coupling-limit or flow estimator) added to the menu with zero skill prose, under the atomic bundle rule if it needs a short usage note. 20 hard plus 20 tax. Keep: +3 hard, at least 4 flips, 0 tax lost, and a recorded selection rate so an ignored move is visible. Kill: +2 or less, or any tax loss.
10. Structured failure lookup: machine-matched failure records for the same regime and observable, delivered as one structured blocked-choice field, never as prose history. 20 hard plus 20 tax. Keep: +3 hard, at least 4 flips, 0 tax lost, false-veto rate recorded. Kill: +2 or less, or any tax loss.

After the singles: pairs of proven singles only, 4 arms (baseline, A, B, A+B) on fresh paired seeds. Pair keep bar: beat the better single by +2 net hard tasks (+3 if the pair raises average calls by more than 0.5), 0 tax lost, 0 invalid. A failing pair is logged redundant, antagonistic, or cost-inefficient, and an antagonistic pair earns a mutual-exclusion rule in the runner.

## Where the error analysis and Neon disagree

Mostly they agree. The disagreements worth recording:

- Strength of the mechanism labels. The error analysis labels prompt dilution supported and caution shift supported as a pick pattern, resting on 4 tasks in one run, and states that limit itself. Neon's hostile pass argues that patterns of exactly this size would not clear a confirmation standard (4 up, 1 down is p = 0.375 at these set sizes). Both readings are in their files. The synthesis position: the direction of the 4 divergences is a log fact; calling the underlying mechanism proven is stronger than the sample carries.
- Scope of the cause list. The error analysis stays inside choice divergences and does not treat ceiling design as a choice error. Neon call 1 adds the instrument causes (menu contained the exact solution, baseline at 100 percent, contaminated run) as first-class reasons the tests could not show a win. These are complementary, not contradictory: the error analysis explains the one clean loss, Neon explains why the other three runs could not have shown anything either way.
- One shared blind spot, named by Neon call 1 and not contradicted by the logs: no run has ever tested the material on tasks where the baseline fails at a useful rate, in a format that can express the material's moves, with a proposer that cannot self-compute. Until that run exists, the strongest honest claim is narrow: as delivered, as prose before the choice, inside this menu, the material taxed solved tasks and won nothing.

## Files

- panel/neon-opposite-analysis.md: Neon call 1, verbatim.
- panel/neon-redesign.md: Neon call 2, verbatim.
- panel/neon-redesign-hostile.md: Neon call 3, verbatim.
- ERROR-ANALYSIS.md: the offline error analysis this synthesis and call 1 both rest on.
