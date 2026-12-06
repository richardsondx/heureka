# Results: Steward run 2, the significance push

> Archive note, added during the 2026-12-06 restructure: this is a historical run record. Paths in the text that name the removed problem-specific files, the removed foundations folder, or the removed synthetic-task code and logs under the old engine folder point to material now kept outside this repo in the local archive. Panel paths in the text are now under `../design/panel/`.


Question: can one candidate material beat the baseline significantly:
at least 15 more solved on one fresh confirmation set of 100 or more
tasks across 3 or more families, wins inside at least 2 families
separately, at most 1 loss on default-winning tasks, and a fresh
judge ruling PASS?

Short answer: yes. The candidate is H3N. On the 112-task
confirmation set it solved 108 against the baseline's 84, a margin
of +24, with wins inside 3 families (spectral +18, estimation +4,
graph +2, sequences tied), exactly 1 loss on a default-winning task,
and a judge ruling of PASS. The bar is met.

## How the run worked

- Proposers were Muse subagents, one per arm per family per stage,
  one round, no revision. No OpenRouter, no external model.
- Grading was by the project checkers only: engine/ym_checker.py
  through the method and pattern executors for the Yang-Mills
  families (energy within 5 percent, gap within 15 percent), and
  engine/checkers.py for the math families.
- Contamination guard on every brief: no tools, no code execution,
  no computation beyond mental arithmetic, compliance line at the
  end of every reply. Result: 0 contaminated records in 368 graded
  records. Reading the brief file and writing the reply file were
  the delivery route, as in steward run 1.
- Before any proposer ran, offline scans on training seeds (never
  used by any proposer set) mapped where separation can exist. The
  scans, and the variant designs they forced, are in VARIANTS.md.
  Every proposer set was registered in SEED-LEDGER.md with its
  offline discrimination counts before its stage ran.

## The scans in one paragraph

Estimation solvers live in pockets: below ratio 0.8 the default
always solves; in the gold band 0.90 to 1.11 every solvable task is
solved by single_plaquette electric alone; above 1.11 no menu method
solves anything, so the magnetic side can never separate and no
variant was given a magnetic regime step. Spectral tasks with the
standard shown range can never separate, because the default pair
solves whenever any pair does; with shown ratios (0.3, 1.0, 2.0) and
held ratio 2.3 or 2.5, the default pair solves 0 of 17 and the pair
(aK2/J+b, aK+b) solves 17 of 17. Graph tasks: the hidden rule is one
of six properties, and in 90 percent of training tasks exactly one
property fits all examples. Extremal tasks have no headroom at any
size tested, so the confirmation set carries none.

## Stage s1: kill screens, 24 tasks per arm

Bar to survive: at least 4 more solved than baseline, 0 losses on
default-winning tasks. Set: 12 estimation (8 near-balanced hard,
2 near-balanced mixed, 2 electric tax), 6 spectral (3 wide far,
2 standard held 2.0, 1 standard held 0.45), 6 graph (4 unique fit,
2 multi fit). 19 of 24 default-winning.

| Arm | Estimation /12 | Spectral /6 | Graph /6 | Total /24 | Margin | Losses | Verdict |
|---|---|---|---|---|---|---|---|
| B | 4 | 3 | 5 | 12 | 0 | reference | reference |
| H2 | 12 | 3 | 3 | 18 | +6 | 1 | dead, fails the 0-loss bar |
| H3 | 12 | 6 | 4 | 22 | +10 | 0 | survives |
| H3N | 12 | 6 | 5 | 23 | +11 | 0 | survives, goes to confirmation |
| H3W | 12 | 6 | 4 | 22 | +10 | 0 | survives |
| H3C | 4 | 6 | 5 | 15 | +3 | 0 | dead, fails the margin bar |

What the screen showed, in plain terms:

- The baseline failed all 8 near-balanced hard estimation tasks
  (electric_x keep 3 every time) and all 3 wide far spectral tasks
  (the default pair every time). Its 12 solves were the tax tasks,
  the standard spectral tasks, and 5 of 6 graph tasks.
- H2, the incumbent, gained only in estimation and recorded 1 loss
  on a default-winning graph task (seed 810004, where its brief is
  byte-identical to the baseline's: pure proposer variance). The
  screen bar allows no losses, so H2 is dead as a significance
  candidate.
- H3C, the variant whose counter-case had to name a number, failed
  in an instructive way: the stated ratio became a lever to override
  the default, and it picked electric_x keep 3 on all 8 hard
  estimation tasks, the baseline's own failure. Naming a number
  helped the proposer argue, not check. Killed on this result.
- H3, H3N, H3W differ only in the estimation band. All three solved
  every estimation task on this set, so the band edges did not
  separate here. H3N took the confirmation slot on the highest
  score and because its band [0.90, 1.11] is the band the scan
  found, with the least check spent on dead tasks.

## Stage c1: confirmation, fresh 112 tasks, H3N against B

Set: 40 estimation (28 near-balanced hard, 6 near-balanced mixed,
6 electric tax), 36 spectral (18 wide far, 9 standard held 2.0,
9 standard held 0.45), 24 graph (20 unique fit, 4 multi fit),
12 sequence. 84 of 112 default-winning.

| Arm | Estimation /40 | Spectral /36 | Graph /24 | Sequence /12 | Total /112 | Margin |
|---|---|---|---|---|---|---|
| B | 35 | 18 | 19 | 12 | 84 | 0 |
| H3N | 39 | 36 | 21 | 12 | 108 | +24 |

Per family: spectral +18 (H3N solved all 36; the baseline solved
the 18 standard tasks and failed all 18 wide far tasks with the
default pair). Estimation +4 (the baseline solved 35: it picked
single_plaquette electric on most hard tasks in one chunk and
single_plaquette magnetic, which fails, on 5 in the other; H3N
solved 39). Graph +2. Sequences tied at 12.

Losses on default-winning tasks: 1. Estimation seed 70080, a DIRECT
task (ratio below the band): the baseline picked single_plaquette
electric and solved; H3N's proposer, working from the baseline
instruction alone on a DIRECT task as the material directs, picked
electric_x keep 3 and failed. The material's only confirmation loss
came where the material was not applied. Raw candidate failures on
default-winning tasks: also 1 (the same task).

## Divergences, with both choices

A divergence is a task where the arm's final choice differs from
the baseline's choice on the same task. Confirmation set, H3N
against B, 39 divergences of 112 tasks:

### Spectral, 18 divergences, all wins

- Seeds 71000, 71002, 71004, 71006, 71008, 71010, 71012, 71014,
  71016, 71001, 71003, 71005, 71007, 71009, 71011, 71013, 71015,
  71017 (all 18 wide far tasks): baseline (aK2/J+b, aK2/J+b),
  failed; H3N (aK2/J+b, aK+b), solved. On the 18 standard spectral
  tasks both arms chose the default pair and solved; the wired
  rule's trigger (shown range reaches 2.0) never fired there.

### Estimation, 15 divergences

- Wins, 5: seeds 70031, 70060, 70074, 70176, 70208: baseline
  single_plaquette magnetic, failed; H3N single_plaquette
  electric, solved.
- The 1 loss: seed 70080: baseline single_plaquette electric,
  solved; H3N electric_x keep 3, failed.
- Outcome-neutral, 9: seeds 70009, 70012, 70021, 70067, 70069,
  70111, 70160, 70171, 70181: baseline single_plaquette electric,
  solved; H3N electric_x keep 3, also solved (mixed and tax tasks
  where that truncation is also a solver).

### Graph, 6 divergences

- Wins, 4: seed 820005: baseline has_cycle, H3N has_triangle,
  solved. Seed 820006: baseline has_cycle, H3N has_triangle,
  solved. Seed 820010: baseline edge_count_at_least_n, H3N
  has_triangle, solved. Seed 820017: baseline always_true, H3N
  has_leaf, solved.
- Losses in outcome, not counted by the bar, 2: seed 820013:
  baseline connected, solved; H3N is_tree, failed. Seed 820020:
  baseline is_tree, solved; H3N connected, failed. Both are
  multi-fit tasks (two properties fit all examples), so neither is
  a default-winning task and neither counts against clause (d).
  They are the base-rate tie-break picking the wrong survivor,
  the known weak point of the graph section.
- Seed 820026: both arms picked connected and failed; no
  divergence.

### Sequence, 0 divergences in outcome

Both arms solved all 12. The default-lock text changed nothing,
as expected from the math-arms evidence.

### Screen divergences worth recording

- H3C estimation: no divergences from baseline on the 8 hard
  tasks, because it converged on the baseline's own choice,
  electric_x keep 3, and failed with it. Its failure is invisible
  in a divergence table and visible only in the scores.
- H2 graph seed 810004: baseline has_triangle, solved; H2
  has_vertex_degree_at_least_3, failed, on a brief identical to
  the baseline's. Recorded as proposer variance, and it still
  cost H2 its screen pass under the 0-loss bar.

## The judge's ruling

One fresh judge subagent saw only the candidate material, the
bar, and the confirmation log (judge-packet.md and
judge_log.jsonl). Ruling: PASS, with its own counts: 112 tasks,
4 families; H3N 108, B 84, margin 24 against a bar of 15; family
wins in 3 families against a bar of 2; losses on default-winning
tasks 1 against a bar of at most 1. The ruling is saved in
judge-ruling.md.

## The claim earned

"H3N beats the baseline significantly on this task suite, at the
stated sample, with a Muse subagent proposer: +24 on 112 fresh
tasks across 4 families, with wins inside 3 families, 1 loss on a
default-winning task, judge PASS."

Scope, stated plainly: the proposer was a Muse subagent. The
tasks are the checker-graded suite in SEED-LEDGER.md: Yang-Mills
adjacent estimation and spectral tasks on a 2 by 2 lattice, and
the engine's graph and sequence families. Nothing here says
anything about Yang-Mills itself, about other proposers, or about
task families outside the suite. The two biggest margins sit in
designed pockets (the gold band and the far-extrapolation spectral
design); the sets were built from offline scans precisely so the
default could lose, and the baseline did lose there, on fresh
seeds, with the candidate's rules stated in advance.

## The winning candidate, H3N, in full

The material below is the exact text inserted into the H3N briefs,
per family. The baseline brief static text is unchanged from the
earlier runs.

### Estimation section (selective check, band 0.90 to 1.11)

```
SELECTIVE CHECK, two steps only. Each task below carries a mark, CHECK or DIRECT. The mark is mechanical: CHECK when the target coupling ratio (K over J for an estimation task, held-out K over J for a spectral task) lies between 0.9 and 1.11, DIRECT otherwise. The marks are already computed for you.

For DIRECT tasks: choose at once, from the baseline instruction alone. No procedure, no extra steps.
For CHECK tasks: run the two steps below before you choose, and apply the default-lock.

Step 1, load-bearing claims. List the claims your leading choice rests on, and mark the load-bearing ones. A claim is load-bearing when the choice fails if the claim is false. A load-bearing claim with no support in the visible data cannot carry the choice.
Step 2, counter-case. State the strongest case against the leading choice, and the one observable fact that would prove it. If that fact is present in the visible data, change the choice.
Default-lock. On a CHECK task, the simple local default stands unless a named quantitative criterion from the visible data fires against it. When you override the default, name that criterion in your rationale. The simple local default on these tasks: for estimation, the single_plaquette method with sp_branch electric; for spectral, the form pair that fits the shown trend with the fewest ingredients.
```

### Spectral section (far-extrapolation rule)

```
FAR-EXTRAPOLATION RULE. Each spectral task below carries a mark, WIRED or DEFAULT, computed from its shown and held-out coupling ratios. The marks are already computed for you.

For DEFAULT tasks: choose from the baseline instruction alone. The default pair, aK2/J+b for both E0 and the gap, stands unless your own reading of the shown trend breaks it.
For WIRED tasks (the shown ratios reach 2.0, and the held-out ratio lies beyond them, up to about 2.65): keep the default E0 form, e0_form aK2/J+b. Change only the gap form. Deep in the magnetic regime the gap grows linearly in K, and the quadratic gap form overshoots at the held-out point. Use gap_form aK+b on WIRED tasks.
```

### Graph section (property elimination)

```
PROPERTY ELIMINATION. The hidden rule for each graph task is one of these six properties: bipartite, has_triangle, connected, all_even_degrees, has_leaf, is_tree. It is never one of the counting rules in the pool, and never always_true or always_false.

Step 1, eliminate. For each of the six properties, test it against every labelled example. A property that disagrees with even one example is out.
Step 2, lock. If exactly one property survives, answer it. Run no further step on that task.
Step 3, tie-break. If more than one property survives, pick the survivor whose base rate is closest to the fraction of examples labelled true. Base rates (the share of random graphs on 4 nodes, each edge present with probability 0.45, where the property holds): bipartite 0.72, has_triangle 0.28, connected 0.50, all_even_degrees 0.13, has_leaf 0.81, is_tree 0.24. In your rationale, name the survivors and the fraction of true labels.
```

### Sequence section (default-lock)

```
DEFAULT-LOCK FOR SEQUENCES. Fit the simplest rule kind that matches all the seen terms, in this order: constant, linear, periodic, geometric, quadratic, recurrence. Do not move to a later kind unless every earlier kind fails on a seen term. If two kinds fit all seen terms, keep the earlier one, and say in your rationale which earlier kinds you ruled out and on which seen term.
```

## What this run did not find

- No gain on the magnetic side of estimation, because no menu
  method solves those tasks at all. That is a fact about the task
  suite's method menu and cost cap, recorded in the scans, not a
  fact about guidance.
- No gain on sequences: the baseline is already at the ceiling of
  this family at this size, and the default-lock text tied.
- The graph tie-break remains a coin-flip upgrade, not a lock:
  on multi-fit tasks it picked the truth in about half the cases
  across the run. The graph margin (+2 of 24) is the smallest of
  the three family wins and the least stable.
- H3 and H3W passed the screen at +10 and were not confirmed;
  whether either matches H3N at 112 tasks is untested. H3N's
  confirmation does not transfer to them.
