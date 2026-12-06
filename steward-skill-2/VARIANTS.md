# Variants under test: steward-skill-2, the significance push

## The bar (fixed before any run)

A single candidate material earns the claim only if, on one fresh
confirmation set of at least 100 tasks spanning at least 3 families, it
(a) solves at least 15 more tasks than the baseline on the same set,
(b) beats the baseline inside at least 2 families separately,
(c) records at most 1 loss on default-winning tasks, and
(d) is ruled PASS by a fresh judge who sees only the candidate, the
bar, and the confirmation log.

Kill screens come first: 24 tasks per variant, a variant survives at
4 or more solved above baseline with 0 losses on default-winning
tasks. A screen pass earns a confirmation run, nothing more.

## What the offline scans established (training seeds only, no proposer)

All counts below come from scans/scan1.py, scan2.py, scan3.py, run on
training seed ranges (estimation 50000s and 51000s, graph 800000s)
that no proposer set uses. The checkers and executors decided every
count. No scan result is a proposer result.

### Estimation: where solvers live, by coupling ratio K/J

- Ratio below 0.8 (electric side): the default, single_plaquette
  electric, always solves, with 4 to 5 menu methods solving. The
  baseline solves these. Tax watch only.
- Ratio 0.90 to 1.11: of 59 tasks, 52 solvable, and every solvable one
  is solved by single_plaquette electric ALONE (sole solver). This is
  the gold band: the baseline's regime picks fail here (steward run 1,
  stage 2: baseline failed 8 of 8 such tasks).
- Ratio 0.80 to 0.90: solvable, default wins, mixed sole and 4-solver.
- Ratio 1.11 to 1.45: no menu method solves any of 67 tasks. Dead
  zone. H2's band [0.8, 1.25] spends its check on dead tasks above
  1.11 and cannot gain there.
- Ratio above 1.25 (magnetic side): no menu method solves any of 252
  tasks. The gap there is a collective splitting no capped method in
  the menu captures. No material can win these tasks, so no variant
  gets a regime-naming step for the magnetic side; that idea from the
  brief is dropped on this evidence, recorded here as its kill reason.

### Spectral: the default pair can be beaten, with a wider shown range

- With the standard shown ratios (0.6, 1.0, 1.4), the default pair
  (aK2/J+b, aK2/J+b) solves whenever any pair solves, at every held
  ratio tested. That is why the spectral family never separated.
- With shown ratios (0.3, 1.0, 2.0) and held ratio 2.3 or 2.5, the
  default pair solves 0 of 17 J values, and the pair (aK2/J+b, aK+b)
  solves 17 of 17. Every winning pair keeps the default E0 form and
  changes only the gap form: deep in the magnetic regime the gap
  grows linearly in K, and the quadratic gap form overshoots.
- Held ratio 2.8 or 3.0 on the same shown range: nothing solves.
- Control: standard shown, held 2.0: the default pair solves 17 of 17
  and the wired pair solves 0. The wired rule must fire only when the
  shown range already reaches ratio 2.0, or it would tax exactly the
  tasks the default owns.

### Graph: the hidden rule is one of six properties, usually the only fit

- The generator (engine/generators.py, public repo code) picks the
  hidden property from six: bipartite, has_triangle, connected,
  all_even_degrees, has_leaf, is_tree. The baseline brief offers a
  13-rule pool and never says the truth is one of the six.
- On 400 training tasks: exactly one of the six properties fits all 8
  labelled examples in 361 tasks (90 percent). In 39 tasks two or more
  properties fit; a base-rate tie-break (pick the fitting property
  whose true-rate over the example distribution is closest to the
  observed share of true labels) picks the truth in 16 of those 39.
- Base rates under the example distribution (graphs on 4 nodes, each
  edge present with probability 0.45), computed exactly from the
  checker's rule definitions: bipartite 0.72, has_triangle 0.28,
  connected 0.50, all_even_degrees 0.13, has_leaf 0.81, is_tree 0.24.
- The math-arms baseline failed its 2 graph tasks by picking
  always_false (not a property) and a second fitting property. An
  elimination procedure over the six properties, with the base-rate
  tie-break, is the math analogue of H2: the surviving property is
  the default, locked unless the tie-break criterion fires.

### Extremal and sequences: no headroom found

- no3ap: the simple digits 0/1 base-3 construction equals the
  exhaustive optimum at every n from 10 to 18. trifree: the balanced
  bipartite construction is the optimum and the baseline finds it.
  Extremal tasks can only tax, never separate, so the confirmation
  set carries no extremal tasks.
- Sequences: the baseline proposer solved 8 of 8 in the math-arms
  run. The confirmation set carries 12 sequence tasks as breadth and
  tax watch, with a default-lock text expected to tie.

## The arms

- B: baseline instruction alone, per family, same spirit as every
  earlier run.
- H2: the incumbent from steward run 1, unchanged. Estimation and
  spectral material as in steward-skill/VARIANTS.md. No graph or
  sequence material (baseline text there).
- H3: H2's estimation selective check (band [0.8, 1.25]) plus two
  wired additions: the spectral far-extrapolation rule and the graph
  property-elimination procedure, plus the sequence default-lock.
- H3N: H3 with the estimation band narrowed to [0.90, 1.11], the
  gold band the scan found. Hypothesis: same wins, less check spent
  on dead and mixed tasks, less tax risk.
- H3W: H3 with the estimation band widened to [0.70, 1.40].
  Hypothesis from the scan: no added wins (0.70 to 0.80 is already
  baseline-solved, above 1.11 is dead), added tax risk only. Tested
  because the brief requires band variants to be settled by a screen,
  not by the scan alone.
- H3C: H3 with the counter-case step required to name a number, not
  a direction. On an estimation CHECK task the counter-case must
  state the coupling ratio to two decimals and the state cost of the
  leading choice against the default's 16. On a spectral task it
  must state the second difference of the shown gap values. On a
  graph task it must state the count of surviving properties. A
  counter-case without its number does not count, and the default
  stands.

## Default-winning, defined offline per family

- Estimation: single_plaquette electric is among the task's solvers
  under the 100-state cap.
- Spectral: the default pair (aK2/J+b, aK2/J+b) is among the task's
  solving pairs.
- Graph: exactly one of the six properties fits all labelled
  examples (the elimination default wins).
- Sequence: the scripted baseline strategy in engine/runner.py
  solves the task.
A loss on a default-winning task: the candidate arm fails such a
task that the baseline arm solved. Raw candidate failures on
default-winning tasks are also reported, baseline or not.

## Exact material texts

The baseline brief static text for the Yang-Mills families is taken
byte for byte from engine/ll_briefs/ (same as steward run 1). The
math family baseline briefs are written for this run in the same
spirit as RESULTS-MATH-ARMS.md: a competent generic instruction, the
candidate pool stated, no procedure. Material texts for H2 are the
steward run 1 texts, unchanged. The new texts (H3 family sections)
are dumped verbatim from harness2.py into this file's appendix by
the run script before the first screen spawn, and any later edit to
a material creates a new variant name.

## Appendix: exact new material texts, dumped from harness2.py

### Estimation selective check, band as parameter (H3 uses 0.8 and 1.25, H3N 0.9 and 1.11, H3W 0.7 and 1.4)

```
SELECTIVE CHECK, two steps only. Each task below carries a mark, CHECK or DIRECT. The mark is mechanical: CHECK when the target coupling ratio (K over J for an estimation task, held-out K over J for a spectral task) lies between 0.8 and 1.25, DIRECT otherwise. The marks are already computed for you.

For DIRECT tasks: choose at once, from the baseline instruction alone. No procedure, no extra steps.
For CHECK tasks: run the two steps below before you choose, and apply the default-lock.

Step 1, load-bearing claims. List the claims your leading choice rests on, and mark the load-bearing ones. A claim is load-bearing when the choice fails if the claim is false. A load-bearing claim with no support in the visible data cannot carry the choice.
Step 2, counter-case. State the strongest case against the leading choice, and the one observable fact that would prove it. If that fact is present in the visible data, change the choice.
Default-lock. On a CHECK task, the simple local default stands unless a named quantitative criterion from the visible data fires against it. When you override the default, name that criterion in your rationale. The simple local default on these tasks: for estimation, the single_plaquette method with sp_branch electric; for spectral, the form pair that fits the shown trend with the fewest ingredients.
```

### H3C number rule (added to H3C briefs)

```
NUMBER RULE for the counter-case step. A counter-case counts only if it names a number, not a direction. On an estimation CHECK task, state the coupling ratio K over J to two decimals and the state cost of your leading choice against the default's cost of 16 states. On a spectral task, state the second difference of the shown gap values (gap at the third shown point minus twice the gap at the second plus the gap at the first). On a graph task, state the count of surviving properties. If your counter-case has no number, it does not count and the default stands.
```

### Spectral far-extrapolation rule (all H3 arms)

```
FAR-EXTRAPOLATION RULE. Each spectral task below carries a mark, WIRED or DEFAULT, computed from its shown and held-out coupling ratios. The marks are already computed for you.

For DEFAULT tasks: choose from the baseline instruction alone. The default pair, aK2/J+b for both E0 and the gap, stands unless your own reading of the shown trend breaks it.
For WIRED tasks (the shown ratios reach 2.0, and the held-out ratio lies beyond them, up to about 2.65): keep the default E0 form, e0_form aK2/J+b. Change only the gap form. Deep in the magnetic regime the gap grows linearly in K, and the quadratic gap form overshoots at the held-out point. Use gap_form aK+b on WIRED tasks.
```

### Graph property elimination (all H3 arms)

```
PROPERTY ELIMINATION. The hidden rule for each graph task is one of these six properties: bipartite, has_triangle, connected, all_even_degrees, has_leaf, is_tree. It is never one of the counting rules in the pool, and never always_true or always_false.

Step 1, eliminate. For each of the six properties, test it against every labelled example. A property that disagrees with even one example is out.
Step 2, lock. If exactly one property survives, answer it. Run no further step on that task.
Step 3, tie-break. If more than one property survives, pick the survivor whose base rate is closest to the fraction of examples labelled true. Base rates (the share of random graphs on 4 nodes, each edge present with probability 0.45, where the property holds): bipartite 0.72, has_triangle 0.28, connected 0.50, all_even_degrees 0.13, has_leaf 0.81, is_tree 0.24. In your rationale, name the survivors and the fraction of true labels.
```

### Sequence default-lock (all H3 arms)

```
DEFAULT-LOCK FOR SEQUENCES. Fit the simplest rule kind that matches all the seen terms, in this order: constant, linear, periodic, geometric, quadratic, recurrence. Do not move to a later kind unless every earlier kind fails on a seen term. If two kinds fit all seen terms, keep the earlier one, and say in your rationale which earlier kinds you ruled out and on which seen term.
```

### Graph baseline brief body

```
Graph invariant tasks. For each task you get 8 labelled graphs on 4 nodes: a list of edges and a label, true or false. One hidden rule produced the labels. Choose the rule from this candidate pool that you judge to be the hidden rule: edge_count_even, has_vertex_degree_at_least_3, edge_count_at_least_n, has_cycle, is_complete, bipartite, has_triangle, connected, all_even_degrees, has_leaf, is_tree, always_true, always_false. Prefer the rule that fits all the examples; check your answer against the examples before you commit it.
```

### Sequence baseline brief body

```
Sequence tasks. For each task you get the first 6 terms of a hidden integer sequence (indices 0 to 5). Propose the rule that generates it. Rule kinds and parameters: constant {c}; linear {a, b} meaning a*n + b; quadratic {a, b, c} meaning a*n*n + b*n + c; geometric {a, r} meaning a * r^n; periodic {cycle} meaning the cycle repeats; recurrence {p, q, s0, s1} meaning s[n] = p*s[n-1] + q*s[n-2] with the given seeds. Prefer the simplest rule that fits all the seen terms, and verify your rule reproduces every seen term before you answer.
```
