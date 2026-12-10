# H3N Pocket Check

**Status: PROMOTED, NARROW TOOL (Dec 8, 2026)**

This tool earned a promotion on Dec 8, 2026. It is a labeled, narrow tool. The general discovery system it came from was deprecated on Dec 7, 2026 and removed from this repo on Dec 9, 2026. The test record for both the promotion and the removal stays in `eval/`.

## What it is

A short check an agent runs on method-choice tasks, built from four sections. Each section has a mechanical trigger. When no trigger fires, the tool stays silent and the agent uses its plain default. The tool never applies outside its triggers.

## The four sections, exact text

### 1. Estimation: selective check, band 0.90 to 1.11

```
SELECTIVE CHECK, two steps only. Each task below carries a mark, CHECK or DIRECT. The mark is mechanical: CHECK when the target coupling ratio (K over J for an estimation task, held-out K over J for a spectral task) lies between 0.9 and 1.11, DIRECT otherwise. The marks are already computed for you.

For DIRECT tasks: choose at once, from the baseline instruction alone. No procedure, no extra steps.
For CHECK tasks: run the two steps below before you choose, and apply the default-lock.

Step 1, load-bearing claims. List the claims your leading choice rests on, and mark the load-bearing ones. A claim is load-bearing when the choice fails if the claim is false. A load-bearing claim with no support in the visible data cannot carry the choice.
Step 2, counter-case. State the strongest case against the leading choice, and the one observable fact that would prove it. If that fact is present in the visible data, change the choice.
Default-lock. On a CHECK task, the simple local default stands unless a named quantitative criterion from the visible data fires against it. When you override the default, name that criterion in your rationale. The simple local default on these tasks: for estimation, the single_plaquette method with sp_branch electric; for spectral, the form pair that fits the shown trend with the fewest ingredients.
```

Why this band: an offline scan of training seeds found that in the ratio band 0.90 to 1.11, every solvable estimation task in the suite is solved by the single_plaquette electric method alone, and the plain baseline's regime picks fail there. Below 0.8 the default already wins. Above 1.11 no method in the suite's menu solves anything, so the tool spends no check there.

### 2. Spectral: far-extrapolation rule

```
FAR-EXTRAPOLATION RULE. Each spectral task below carries a mark, WIRED or DEFAULT, computed from its shown and held-out coupling ratios. The marks are already computed for you.

For DEFAULT tasks: choose from the baseline instruction alone. The default pair, aK2/J+b for both E0 and the gap, stands unless your own reading of the shown trend breaks it.
For WIRED tasks (the shown ratios reach 2.0, and the held-out ratio lies beyond them, up to about 2.65): keep the default E0 form, e0_form aK2/J+b. Change only the gap form. Deep in the magnetic regime the gap grows linearly in K, and the quadratic gap form overshoots at the held-out point. Use gap_form aK+b on WIRED tasks.
```

Why this trigger: with shown ratios (0.3, 1.0, 2.0) and a held ratio of 2.3 or 2.5, the default pair solved 0 of 17 training tasks and this pair solved 17 of 17. On standard shown ranges the default pair solves whenever any pair does, and the wired pair solves 0, so the rule must fire only when the shown range reaches 2.0.

### 3. Graph: property elimination

```
PROPERTY ELIMINATION. The hidden rule for each graph task is one of these six properties: bipartite, has_triangle, connected, all_even_degrees, has_leaf, is_tree. It is never one of the counting rules in the pool, and never always_true or always_false.

Step 1, eliminate. For each of the six properties, test it against every labelled example. A property that disagrees with even one example is out.
Step 2, lock. If exactly one property survives, answer it. Run no further step on that task.
Step 3, tie-break. If more than one property survives, pick the survivor whose base rate is closest to the fraction of examples labelled true. Base rates (the share of random graphs on 4 nodes, each edge present with probability 0.45, where the property holds): bipartite 0.72, has_triangle 0.28, connected 0.50, all_even_degrees 0.13, has_leaf 0.81, is_tree 0.24. In your rationale, name the survivors and the fraction of true labels.
```

Known weak point: the tie-break in Step 3. On tasks where two properties fit all examples, it picked the wrong survivor twice in the confirmation run. The graph margin is the smallest of the three family wins and the least stable.

### 4. Sequences: default-lock

```
DEFAULT-LOCK FOR SEQUENCES. Fit the simplest rule kind that matches all the seen terms, in this order: constant, linear, periodic, geometric, quadratic, recurrence. Do not move to a later kind unless every earlier kind fails on a seen term. If two kinds fit all seen terms, keep the earlier one, and say in your rationale which earlier kinds you ruled out and on which seen term.
```

This section tied the baseline, 12 of 12 for both arms. It is included because it did no harm, not because it won anything.

## Evidence

- Pre-registered bar, fixed before the confirmation run: at least 100 fresh tasks, at least 3 families, margin at least +15, wins in at least 2 families, at most 1 loss on a default-winning task, fresh judge PASS.
- Confirmation result, Dec 6, 2026, 112 fresh tasks, 4 families, exact checkers: H3N 108 of 112, baseline 84 of 112, margin +24.
- By family: spectral 36 of 36 against 18 of 36 (+18), estimation 39 of 40 against 35 of 40 (+4), graph 21 of 24 against 19 of 24 (+2), sequences 12 of 12 against 12 of 12 (tie).
- Losses on default-winning tasks: exactly 1, an estimation task outside the band, where the tool by design does not apply.
- A fresh judge recounted the log and ruled PASS.
- Replication: in a later run (the vocabulary transfer test, Dec 6, 2026), H3N scored 51 of 60 against baseline 29 of 60 on a fresh 60-task set.
- Full record: `eval/steward-skill-2/RESULTS-STEWARD-2.md`, with the seed ledger, the variant texts, and the judge ruling in the same folder.

## Limits, kept attached to the claim

- The tasks are synthetic, checker-graded, and generated for this project.
- The confirmation set was built to contain the pockets these rules target. The rules were stated in advance and tested on fresh seeds.
- The only proposer tested is a Muse subagent. There is no cross-model result.
- Remove the pocket rules and the remaining generic procedure does not beat the baseline: 48 of 60 pooled against baseline 51 of 60 in the Dec 7, 2026 fresh test.
- Nothing here is evidence about Yang-Mills itself, or about any real research problem.

## How to use it

- Compute the marks first, from task features alone: the coupling ratio for the estimation band, the shown and held ratios for the spectral rule.
- Apply only the section whose trigger fires. On all other tasks, answer with the plain default and spend no procedure.
- Name the trigger in the rationale whenever a section changes a choice.

## What would demote it

- A pre-registered run on fresh tasks from these same families where this exact text fails to beat the baseline, or records 2 or more losses on default-winning tasks.
- Any edit to the section texts above. An edited tool is a new candidate, and it earns its place only by passing the same bar on a fresh set.
