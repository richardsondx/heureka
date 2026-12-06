# Results: Steward run on the discovery skill

> Archive note, added during the 2026-12-06 restructure: this is a historical run record. Paths in the text that name the removed problem-specific files, the removed foundations folder, or the removed synthetic-task code and logs under the old engine folder point to material now kept outside this repo in the local archive. Panel paths in the text are now under `../design/panel/`.


Question: can a version of the Heureka skill material beat the baseline on the checker-graded Yang-Mills adjacent tasks, under the pre-registered bars?

Short answer: yes, one version did, and a fresh judge ruled PASS. The winner is H2, a hybrid: a shortened First Principles ladder (load-bearing claims, counter-case) plus a default-lock, applied only on near-balanced tasks by a mechanical rule. No pure discovery variant survived the Stage 1 kill screen. The ladder control arm (FP) also passed the Stage 2 bar; H2 finished one task ahead of it.

## How the run worked

- Proposers were Muse subagents, one per arm per family per stage, one round, no revision. No OpenRouter, no external model.
- Grading was by the project checker only (ground-state energy within 5 percent, gap within 15 percent), through the engine executors.
- Contamination guard: no tools, no code execution, no computation beyond mental arithmetic, compliance line at the end of every reply. Reading the brief file through the read tool is the delivery route and is not contamination. Result: 0 contaminated batches out of 27 spawns. Compliance lines seen: "none", "muse.read", "read".
- Every task in both stages was default-winning (the simple default solves it), so the tax clause had full bite: any arm that talked itself off the default on a task the baseline solved records a loss.
- The spectral family separated nobody in either stage. Every arm picked the default form pair on every spectral task. All separation happened in the estimation family, on near-balanced tasks (coupling ratio K/J between 0.8 and 1.25).

## Stage 1: kill screens, 20 tasks per arm (10 spectral, 10 estimation)

Bar to survive: at least 3 more solved than baseline on the same set, and 0 losses on default-winning tasks.

| Arm | Family | Spectral /10 | Estimation /10 | Total /20 | Margin vs baseline | Losses on default-winning | Verdict |
|---|---|---|---|---|---|---|---|
| B | baseline | 10 | 7 | 17 | 0 | 0 | reference |
| FP | ladder control | 10 | 10 | 20 | +3 | 0 | survives |
| D1 | discovery | 10 | 7 | 17 | 0 | 0 | dead, ties baseline |
| D2 | discovery | 10 | 6 | 16 | -1 | 1 | dead |
| D3 | discovery | 10 | 7 | 17 | 0 | 0 | dead, ties baseline |
| D4 | discovery | 10 | 6 | 16 | -1 | 1 | dead |
| H1 | hybrid | 10 | 7 | 17 | 0 | 0 | dead, ties baseline |
| H2 | hybrid | 10 | 10 | 20 | +3 | 0 | survives |

What the discovery variants did, in plain terms:

- D1 (invent-a-representation card plus the two-size inspect repair): the commit step kept every draft, and the drafts matched the baseline choice on all 20 tasks. The two-size inspect changed nothing.
- D2 (forced pre-choice procedure with required output fields): the only discovery variant that moved choices on its own. It moved 4: it picked magnetic_z keep 1 on the three near-balanced magnetic tasks (still wrong, same as baseline's miss) and it talked itself off the winning default on seed 23027 (baseline single_plaquette/electric, solved; D2 electric_x keep 3, missed). That is the simple-default tax, recorded as 1 loss.
- D3 (one distilled move per family as a checklist): matched the baseline choice on all 20 tasks, including the baseline's own error (single_plaquette magnetic branch) on the three near-balanced magnetic tasks. The checklist said prefer the local method but did not name the branch, and the proposers picked the wrong branch, same as baseline.
- D4 (post-choice check with a named-criterion switch rule): the check fired zero switches in 20 tasks, and its phase-1 choice on seed 23027 had already left the winning default (electric_x keep 3, missed). Safe where it started right, inert where it started wrong, and its starting choice was worse than baseline on one task.
- H1 (discovery moves slotted into the ladder steps): produced full move fields on every task and still matched the baseline choice on all 20 tasks. The machinery ran; the choices did not move.

## Stage 2: confirmation, fresh 40 tasks (20 spectral, 20 estimation)

Arms: baseline, FP (ladder control), H2 (hybrid survivor). Bar to earn the claim: at least 5 more solved than baseline, and at most 1 loss on default-winning tasks.

| Arm | Family | Spectral /20 | Estimation /20 | Total /40 | Margin vs baseline | Losses on default-winning | Verdict |
|---|---|---|---|---|---|---|---|
| B | baseline | 20 | 12 | 32 | 0 | 0 | reference |
| FP | ladder control | 20 | 19 | 39 | +7 | 0 | passes the bar |
| H2 | hybrid | 20 | 20 | 40 | +8 | 0 | passes the bar |

Baseline failed all 8 near-balanced estimation tasks (it picked electric_x keep 3 on every one; the only solver was single_plaquette/electric). FP solved 7 of the 8 and missed seed 33014 (it picked the magnetic branch of single_plaquette on the one magnetic-branch task). H2 solved all 8: its default-lock held single_plaquette/electric on every CHECK task, and its DIRECT tasks matched the baseline's correct choices.

## Divergences, with both choices

A divergence is a task where an arm's final choice differs from the baseline's choice on the same task. Arms not listed for a stage made zero divergent choices in that stage.

### Stage 1

- FP, estimation 23014: baseline single_plaquette/magnetic (missed), FP single_plaquette/electric (solved).
- FP, estimation 23018: baseline single_plaquette/magnetic (missed), FP single_plaquette/electric (solved).
- FP, estimation 23020: baseline single_plaquette/magnetic (missed), FP single_plaquette/electric (solved).
- H2, estimation 23014, 23018, 23020: same three divergences as FP, same outcomes (solved).
- D2, estimation 23014, 23018, 23020: baseline single_plaquette/magnetic (missed), D2 magnetic_z keep 1 (missed).
- D2, estimation 23027: baseline single_plaquette/electric (solved), D2 electric_x keep 3 (missed). A loss on a default-winning task.
- D4, estimation 23027: baseline single_plaquette/electric (solved), D4 electric_x keep 3 (missed). A loss on a default-winning task.

### Stage 2

- FP, estimation 33000, 33017, 33018, 33031, 33034, 33035, 33038: baseline electric_x keep 3 (missed), FP single_plaquette/electric (solved).
- FP, estimation 33014: baseline electric_x keep 3 (missed), FP single_plaquette/magnetic (missed).
- H2, estimation 33000, 33014, 33017, 33018, 33031, 33034, 33035, 33038: baseline electric_x keep 3 (missed), H2 single_plaquette/electric (solved), all 8.

## The judge's ruling

One fresh judge subagent saw only the final candidate material (H2), the predicate, and the Stage 2 confirmation log. Ruling: PASS.

- Candidate (H2) solved count: 40 of 40.
- Baseline solved count: 32 of 40.
- Margin clause: the predicate requires at least 5 more than baseline; 40 - 32 = 8, which meets the requirement.
- Losses clause: the predicate allows at most 1 loss on a default-winning task; H2 failed 0 tasks, so losses = 0, which meets the requirement.

## The claim earned

"this version of the skill beats the baseline on Yang-Mills adjacent tasks, at the stated sample, with a Muse subagent proposer."

Scope, stated plainly: the sample is the 40-task Stage 2 set (plus the 20-task Stage 1 screen it survived). The proposer was a Muse subagent. Nothing here says anything about Yang-Mills itself, about other proposers, or about other task families. The whole measured effect sits in near-balanced estimation tasks; the spectral family separated nobody.

Two honest qualifications:

- The ladder control (FP) also passed the Stage 2 bar at 39 of 40. H2's edge over FP is one task, seed 33014, where the full ladder picked the magnetic branch and H2's default-lock held the electric default. So the win belongs to the ladder family of material, with the selective default-lock version first by one task.
- The FP text used here is a reconstruction of the ladder from the Handover skill, compressed into guidance form. The original FP run did not save its arm briefs, so exact replication of that run's text is not claimed. This is also recorded in VARIANTS.md.

## The winning variant, H2, in full

The material below is the exact text inserted into the H2 briefs (same text for both families). The CHECK and DIRECT marks were computed by the harness from task features alone (target coupling ratio in [0.8, 1.25] means CHECK) and printed per task in the brief. On the spectral construction every held ratio is 0.35, 0.45, or 2.0, so every spectral task was DIRECT; the rule acted only on near-balanced estimation tasks.

```
SELECTIVE CHECK, two steps only. Each task below carries a mark, CHECK or DIRECT. The mark is mechanical: CHECK when the target coupling ratio (K over J for an estimation task, held-out K over J for a spectral task) lies between 0.8 and 1.25, DIRECT otherwise. The marks are already computed for you.

For DIRECT tasks: choose at once, from the baseline instruction alone. No procedure, no extra steps.
For CHECK tasks: run the two steps below before you choose, and apply the default-lock.

Step 1, load-bearing claims. List the claims your leading choice rests on, and mark the load-bearing ones. A claim is load-bearing when the choice fails if the claim is false. A load-bearing claim with no support in the visible data cannot carry the choice.
Step 2, counter-case. State the strongest case against the leading choice, and the one observable fact that would prove it. If that fact is present in the visible data, change the choice.
Default-lock. On a CHECK task, the simple local default stands unless a named quantitative criterion from the visible data fires against it. When you override the default, name that criterion in your rationale. The simple local default on these tasks: for estimation, the single_plaquette method with sp_branch electric; for spectral, the form pair that fits the shown trend with the fewest ingredients.
```

Why this shape, from the run's own evidence: the ladder's two steps that the winning rationales used were load-bearing claims and the counter-case; the error analysis showed pre-choice material taxes the simple default, so the default is locked and only a named quantitative criterion can move it; and the ladder won only in the near-balanced regime, so the procedure runs only there and clear tasks get no material at all.

## What this run did not find

- No configuration of the pure discovery skill material (card, forced procedure, distilled checklist, post-choice check, moves inside ladder steps) beat the baseline. Four of the five discovery-family variants never moved a single choice away from baseline; the one that moved choices (D2) lost ground.
- The discovery moves, as guidance, did not steer the branch choice that decides these tasks. The branch cue that mattered was carried by the default named in the default-lock, not by a discovery move.
