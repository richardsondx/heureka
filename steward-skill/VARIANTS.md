# Variants under test: discovery skill material vs baseline

## Families and labels

- control: arm B, the baseline instruction alone, exactly as in the
  earlier runs (brief static text taken from engine/ll_briefs/).
- ladder: arm FP, the First Principles ladder alone, the current
  champion (plus 5 on 18 in RESULTS-HANDOVER-FP.md). Control arm on
  the Stage 1 sets. A discovery or hybrid variant must beat the
  baseline to survive, and its score is also reported next to the
  ladder's score on the same set.
- discovery: arms D1 to D4, built from the Heureka discovery skills.
- hybrid: arms H1 and H2, the ladder as Heureka's reasoning core,
  with the discovery moves inside it (H1), or the ladder improved
  from the failure evidence (H2).

## Why this order, from the evidence

- ERROR-ANALYSIS.md: pre-choice prose moved choices off the simple
  default exactly where the default won (4 departures, 4 worse), and
  a remedy prescribed in prose was picked 0 of 8 times. So the
  variants either wire the moves into steps with required outputs
  (D2, H1), shrink them to a checklist (D3), move them after the
  choice (D4), or lock the default and apply material selectively
  (H2).
- The one-card test: the invent-a-representation card tied the
  generic arm 8 of 12 and beat placebo 5 of 12; all its failures
  were small-case-mirage, and its inspect step showed one plaquette
  only. D1 is that card, verbatim, plus the two-size inspect repair
  from handover-beat-baseline/runner_v2.py.
- RESULTS-MATH-ARMS.md: pre-choice skill material lost 20 to 22 on
  math tasks; the post-choice check tied with 0 switches in 24.
  D4 tests the post-choice placement on the Yang-Mills families with
  the distilled checklist as the check material.
- RESULTS-HANDOVER-FP.md: the ladder's 5 wins were all near-balanced
  estimation tasks, coupling ratios 0.94 to 1.05, where the baseline
  picked a regime truncation and missed, and the ladder arm picked
  the local method. H2 keeps only the two steps those rationales
  used, adds the default-lock, and applies the material only inside
  the mechanical band below.
- REDESIGN-FROM-EVIDENCE.md: 20-task runs are kill screens; a claim
  needs a fresh 40-task confirmation.

## H2 selectivity rule, mechanical, from task features alone

A task is marked CHECK when its target coupling ratio lies in
[0.8, 1.25]: K over J for an estimation task, held-out K over J for
a spectral task. Otherwise it is marked DIRECT, and the proposer
answers it from the baseline instruction alone. The band is
log-symmetric and contains all 5 ladder wins from the FP test
(ratios 0.94 to 1.05). On the standard spectral construction the
held ratios are 0.35, 0.45, and 2.0, so every spectral task is
DIRECT under this rule; the rule's action is on near-balanced
estimation tasks. The marks are computed by the harness and printed
in the brief; the proposer does not compute them.

## Default-winning tasks, defined offline

- Estimation: single_plaquette with sp_branch electric is among the
  task's solvers under the 100-state cap.
- Spectral: the form pair (aK2/J+b, aK2/J+b) solves the task.
A loss on a default-winning task: the arm fails a default-winning
task that the baseline arm solved.

## Bars

- Stage 1 kill screen, 20 tasks: a variant survives at 3 or more
  solved above baseline on the same set, with 0 losses on
  default-winning tasks.
- Stage 2 confirmation, 40 fresh tasks: the claim is earned at 5 or
  more solved above baseline, with at most 1 loss on
  default-winning tasks.

## Note on the FP text

The side-chat run that produced RESULTS-HANDOVER-FP.md did not save
its arm brief files. The FP text below is a faithful reconstruction
from the First Principles Questions ladder section of
~/workspace/custom-skills/local-handover/SKILL.md, sized to the
recorded prompt lengths of that run (ladder material added about
2,276 characters over baseline in both families). V1-style exact
replication is therefore not claimed; the text is the ladder as
written in the skill, compressed into guidance form.

## Arm texts, exact

What follows is the exact material inserted into the baseline brief
for each arm and family, dumped from harness.py constants. The
baseline brief static text (rules header, expert instruction, system
description, method menu, forms list) is taken byte for byte from
engine/ll_briefs/ll_brief_baseline_spectral.txt and
ll_brief_baseline_estimation.txt and is not repeated here.


### FP, ladder control, both families

```
REASONING PROCEDURE. Apply it to each task before you choose.

Step 1, name the decision. State in one line what you must decide for
this task and what follows from the decision.
Step 2, list what must be true. List the claims your leading choice
rests on. Mark each claim load-bearing or not. A claim is load-bearing
when the choice fails if the claim is false. For each claim, note the
conditions it depends on: the coupling regime, the size of the
system, the data type. A claim checked under other conditions is not
checked for this task.
Step 3, test each claim. For each load-bearing claim, name what in the
visible data supports it or breaks it. Reasoning alone is not a test:
a claim passes only on a number or a pattern in the visible data. A
claim with no support in the visible data stays assumed, and an
assumed claim cannot carry a choice.
Step 4, ask what would break it. State the strongest case against your
leading choice, and one observable fact that would prove that case.
If that fact is present in the visible data, change the choice.
Step 5, rebuild from what survived. List only the claims that passed
Step 3. Choose the method those claims support. If they support a
different method than your leading choice, take the different method.
Step 6, decide and record. Your rationale line names the load-bearing
claim your final choice rests on, and what would change your mind.

Work through the steps compactly. The reply format does not change.
```


### D1, discovery: the card verbatim (both families), then the inspect explanation

```
CARD redescribe/1 (invent-a-representation), the one card under test.
Trigger: the pattern or the gap is suspected but cannot be seen in the current notation or basis; work in the starting basis is possible but blind.
Steps: 1. Name what the current representation hides (symmetry, locality, collective structure); pick one hidden thing to target. 2. List candidate encodings; for each, state in one line what it makes easy and what it makes hard. 3. Build the encoding for the smallest nontrivial example first. 4. Translate one known result into the new representation; if a known truth becomes false there, the encoding is wrong, not the result. 5. Run the encoding on the stuck case and record the first pattern that becomes visible. 6. Define the translation rules in both directions.
Artifact: one proposal per task in the required JSON format; the note must name the pattern the chosen representation makes visible.
Flat if: the proposal only renames the starting basis, or the note names no pattern the representation makes visible.
Sources: Descartes, coordinates, 1637. Euler, generating functions, 1748. Feynman, diagrams, 1948.
Apply the card's steps to each task below before choosing. In your note, name the hidden thing you targeted and the pattern the representation should make visible.

This is a two-step job. Step 1 (this reply): give a draft choice per task, in the reply format. A runner then executes your draft on visible systems only and shows you the errors. For an estimation draft you will see: your draft's basis rule run on a single plaquette at the task couplings, and your draft method run on the full 2 by 2 system at two visible coupling pairs, (J=1.2, K=0.5) and (J=0.7, K=1.3). For a spectral draft you will see: the residuals of your draft forms fitted on the shown couplings, and their prediction error at a visible validation coupling (ratio 1.2, not shown, not the held-out coupling). Step 2 (a later message): you see that feedback and commit your final choice per task. The visible systems are not the graded systems. A draft that passes the small size and fails the large one is a small-case mirage; treat that pattern as a warning about the draft, not as a detail.
```


### D2, discovery: forced procedure (both families), with required output fields in the reply

```
DISCOVERY PROCEDURE. It is required for every task. Run the moves in order, record each output in the reply fields named below, then choose.

Move 1, small cases first. Look at the smallest or most local version of this task that the visible data shows, and state the pattern it displays. Record it in the field "small_case".
Move 2, invent a representation. Name what the starting basis, or the raw numbers, hide at these couplings: a symmetry, a collective structure, the states the regime actually populates. Name the description that would make it visible. Record it in the field "hidden".
Move 3, invariance hunting. Name one quantity or structure that must stay fixed while the couplings move across this task's regime. Record it in the field "invariant".
Move 4, counter-check. State the strongest reason the choice the first three moves point to could fail on this task. Record it in the field "counter_check". If that reason holds in the visible data, change the choice before you commit it.

Then give your choice in the usual fields. A move output that could have been written without looking at this task's numbers does not count. Every field must name something specific to this task.
```


### D3, discovery: distilled checklist, spectral (small cases)

```
CHECKLIST, small cases and pattern hunting. Apply it before you choose.

1. Tabulate the trend in the shown points: how E0 and the gap move as K grows at fixed J. Steady, accelerating, or saturating.
2. Name the simplest formula shape that matches that trend's shape. Prefer the form with the fewest ingredients that matches the direction and the curvature.
3. Check the held-out point: it lies outside the shown range, so prefer the form whose shape stays sane when it is extended, over a form that only interpolates.
4. In your rationale, state the trend you read and the shape you matched.
```


### D3, discovery: distilled checklist, estimation (invent-a-representation)

```
CHECKLIST, invent a representation. Apply it before you choose.

1. Name what the starting basis hides at these couplings: which states the regime actually populates, and whether a truncation in the starting basis keeps them.
2. For each candidate method, state in one line what its representation makes easy and what it makes hard at these couplings.
3. When neither truncated basis clearly keeps the populated states, prefer the local method, which changes the representation instead of cutting the starting one.
4. In your rationale, state the pattern your chosen representation makes visible.
```


### D4, discovery: post-choice check. Phase 1 is the baseline brief unchanged. Phase 2 brief body, before the checklist above

```
CHECK PHASE. In an earlier step you committed one choice per task under the baseline instruction alone. Your committed choices are listed below, task by task. Now run the checklist that follows against each committed choice.

Switch rule. You may switch a choice only if you name a specific numbered checklist item that fires on this task, and state what it changes. If no item fires, the committed choice stands. For every task, reply with the final choice in the same format as before, plus one added field, "criterion": the number of the checklist item that fired, or "none".
```


### H1, hybrid: reasoning core (both families), with required output fields in the reply

```
REASONING CORE. Run it for every task, and record the outputs in the reply fields named below.

Step 1, generate claims with discovery moves. Run these three moves on this task, one line each.
Small cases: the pattern the smallest or most local visible case displays. Field "move_small_cases".
Invent a representation: an alternative description of this task, and the one thing it makes visible that the starting description hides. Field "move_representation".
Invariance hunting: one quantity or structure that must stay fixed across this task's regime. Field "move_invariant".
Step 2, test the claims. State your leading choice, and mark which move outputs it rests on. An output is load-bearing when the choice changes if that output is wrong. Field "load_bearing".
Step 3, counter-case. State the strongest case against the leading choice, and one fact in the visible data that would prove it. If that fact is present, the leading choice falls. Field "counter_case".
Step 4, commit only what survives. Your final choice must rest on move outputs that survived Step 3. If the leading choice fell, commit the choice the surviving outputs support. Give the choice in the usual fields.
```


### H2, hybrid: selective check (both families)

```
SELECTIVE CHECK, two steps only. Each task below carries a mark, CHECK or DIRECT. The mark is mechanical: CHECK when the target coupling ratio (K over J for an estimation task, held-out K over J for a spectral task) lies between 0.8 and 1.25, DIRECT otherwise. The marks are already computed for you.

For DIRECT tasks: choose at once, from the baseline instruction alone. No procedure, no extra steps.
For CHECK tasks: run the two steps below before you choose, and apply the default-lock.

Step 1, load-bearing claims. List the claims your leading choice rests on, and mark the load-bearing ones. A claim is load-bearing when the choice fails if the claim is false. A load-bearing claim with no support in the visible data cannot carry the choice.
Step 2, counter-case. State the strongest case against the leading choice, and the one observable fact that would prove it. If that fact is present in the visible data, change the choice.
Default-lock. On a CHECK task, the simple local default stands unless a named quantitative criterion from the visible data fires against it. When you override the default, name that criterion in your rationale. The simple local default on these tasks: for estimation, the single_plaquette method with sp_branch electric; for spectral, the form pair that fits the shown trend with the fewest ingredients.
```
