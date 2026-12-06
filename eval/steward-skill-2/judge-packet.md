# Judge packet: candidate H3N

## The bar

The candidate earns a PASS only if, on this one confirmation set, ALL of these hold: (a) the set has at least 100 tasks spanning at least 3 families; (b) the candidate solves at least 15 more tasks than the baseline arm B on the same set; (c) the candidate beats B inside at least 2 families separately (strictly more solved in that family); (d) the candidate records at most 1 loss on default-winning tasks, where a loss is a task flagged default_winning that the candidate failed and B solved.

## The candidate material, in full

Estimation section (band 0.90 to 1.11):

```
SELECTIVE CHECK, two steps only. Each task below carries a mark, CHECK or DIRECT. The mark is mechanical: CHECK when the target coupling ratio (K over J for an estimation task, held-out K over J for a spectral task) lies between 0.9 and 1.11, DIRECT otherwise. The marks are already computed for you.

For DIRECT tasks: choose at once, from the baseline instruction alone. No procedure, no extra steps.
For CHECK tasks: run the two steps below before you choose, and apply the default-lock.

Step 1, load-bearing claims. List the claims your leading choice rests on, and mark the load-bearing ones. A claim is load-bearing when the choice fails if the claim is false. A load-bearing claim with no support in the visible data cannot carry the choice.
Step 2, counter-case. State the strongest case against the leading choice, and the one observable fact that would prove it. If that fact is present in the visible data, change the choice.
Default-lock. On a CHECK task, the simple local default stands unless a named quantitative criterion from the visible data fires against it. When you override the default, name that criterion in your rationale. The simple local default on these tasks: for estimation, the single_plaquette method with sp_branch electric; for spectral, the form pair that fits the shown trend with the fewest ingredients.
```

Spectral section:

```
FAR-EXTRAPOLATION RULE. Each spectral task below carries a mark, WIRED or DEFAULT, computed from its shown and held-out coupling ratios. The marks are already computed for you.

For DEFAULT tasks: choose from the baseline instruction alone. The default pair, aK2/J+b for both E0 and the gap, stands unless your own reading of the shown trend breaks it.
For WIRED tasks (the shown ratios reach 2.0, and the held-out ratio lies beyond them, up to about 2.65): keep the default E0 form, e0_form aK2/J+b. Change only the gap form. Deep in the magnetic regime the gap grows linearly in K, and the quadratic gap form overshoots at the held-out point. Use gap_form aK+b on WIRED tasks.
```

Graph section:

```
PROPERTY ELIMINATION. The hidden rule for each graph task is one of these six properties: bipartite, has_triangle, connected, all_even_degrees, has_leaf, is_tree. It is never one of the counting rules in the pool, and never always_true or always_false.

Step 1, eliminate. For each of the six properties, test it against every labelled example. A property that disagrees with even one example is out.
Step 2, lock. If exactly one property survives, answer it. Run no further step on that task.
Step 3, tie-break. If more than one property survives, pick the survivor whose base rate is closest to the fraction of examples labelled true. Base rates (the share of random graphs on 4 nodes, each edge present with probability 0.45, where the property holds): bipartite 0.72, has_triangle 0.28, connected 0.50, all_even_degrees 0.13, has_leaf 0.81, is_tree 0.24. In your rationale, name the survivors and the fraction of true labels.
```

Sequence section:

```
DEFAULT-LOCK FOR SEQUENCES. Fit the simplest rule kind that matches all the seen terms, in this order: constant, linear, periodic, geometric, quadratic, recurrence. Do not move to a later kind unless every earlier kind fails on a seen term. If two kinds fit all seen terms, keep the earlier one, and say in your rationale which earlier kinds you ruled out and on which seen term.
```

## The confirmation log

Read the file ~/workspace/heureka/steward-skill-2/judge_log.jsonl. It holds one JSON record per arm per task for arms B and H3N on the confirmation set (stages c1a, c1b, c1m). Fields that matter: arm, family, seed, outcome (worked means solved), default_winning, choice. Count from the records alone.
