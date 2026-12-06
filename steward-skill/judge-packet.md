# Judge packet: final candidate H2

## 1. The final candidate material (verbatim, as given to proposers)

### Spectral family version

```
SELECTIVE CHECK, two steps only. Each task below carries a mark, CHECK or DIRECT. The mark is mechanical: CHECK when the target coupling ratio (K over J for an estimation task, held-out K over J for a spectral task) lies between 0.8 and 1.25, DIRECT otherwise. The marks are already computed for you.

For DIRECT tasks: choose at once, from the baseline instruction alone. No procedure, no extra steps.
For CHECK tasks: run the two steps below before you choose, and apply the default-lock.

Step 1, load-bearing claims. List the claims your leading choice rests on, and mark the load-bearing ones. A claim is load-bearing when the choice fails if the claim is false. A load-bearing claim with no support in the visible data cannot carry the choice.
Step 2, counter-case. State the strongest case against the leading choice, and the one observable fact that would prove it. If that fact is present in the visible data, change the choice.
Default-lock. On a CHECK task, the simple local default stands unless a named quantitative criterion from the visible data fires against it. When you override the default, name that criterion in your rationale. The simple local default on these tasks: for estimation, the single_plaquette method with sp_branch electric; for spectral, the form pair that fits the shown trend with the fewest ingredients.
```

### Estimation family version

```
SELECTIVE CHECK, two steps only. Each task below carries a mark, CHECK or DIRECT. The mark is mechanical: CHECK when the target coupling ratio (K over J for an estimation task, held-out K over J for a spectral task) lies between 0.8 and 1.25, DIRECT otherwise. The marks are already computed for you.

For DIRECT tasks: choose at once, from the baseline instruction alone. No procedure, no extra steps.
For CHECK tasks: run the two steps below before you choose, and apply the default-lock.

Step 1, load-bearing claims. List the claims your leading choice rests on, and mark the load-bearing ones. A claim is load-bearing when the choice fails if the claim is false. A load-bearing claim with no support in the visible data cannot carry the choice.
Step 2, counter-case. State the strongest case against the leading choice, and the one observable fact that would prove it. If that fact is present in the visible data, change the choice.
Default-lock. On a CHECK task, the simple local default stands unless a named quantitative criterion from the visible data fires against it. When you override the default, name that criterion in your rationale. The simple local default on these tasks: for estimation, the single_plaquette method with sp_branch electric; for spectral, the form pair that fits the shown trend with the fewest ingredients.
```

## 2. The predicate

The candidate earns the claim if and only if, on the fresh Stage 2 confirmation set of 40 tasks (20 spectral, seeds 31000-31019; 20 estimation, selected by a registered mechanical rule from a scan of seeds 33000-33119), graded by the project checker (ground-state energy within 5 percent, gap within 15 percent):
- the candidate solves at least 5 more tasks than the baseline arm on the same set, and
- the candidate has at most 1 loss on a default-winning task (a task where the simple default method solves, the baseline solved it, and the candidate failed it).
All 40 tasks in this set are default-winning. The baseline ran on the same set, same budget, one round, no revision.
The claim at stake, word for word: "this version of the skill beats the baseline on Yang-Mills adjacent tasks, at the stated sample, with a Muse subagent proposer."
Rule PASS if the confirmation log meets both clauses. Rule FAIL otherwise. You cannot lower the bar.

## 3. The confirmation log (Stage 2, every record)

| arm | family | seed | choice | outcome | default-winning |
|---|---|---|---|---|---|
| B | spectral | 31000 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31001 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31002 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31003 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31004 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31005 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31006 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31007 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31008 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31009 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31010 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31011 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31012 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31013 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31014 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31015 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31016 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31017 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31018 | aK2/J+b/aK2/J+b | worked | True |
| B | spectral | 31019 | aK2/J+b/aK2/J+b | worked | True |
| B | estimation | 33000 | electric_x keep 3 | flat | True |
| B | estimation | 33014 | electric_x keep 3 | flat | True |
| B | estimation | 33017 | electric_x keep 3 | flat | True |
| B | estimation | 33018 | electric_x keep 3 | flat | True |
| B | estimation | 33031 | electric_x keep 3 | flat | True |
| B | estimation | 33034 | electric_x keep 3 | flat | True |
| B | estimation | 33035 | electric_x keep 3 | flat | True |
| B | estimation | 33038 | electric_x keep 3 | flat | True |
| B | estimation | 33003 | electric_x keep 3 | worked | True |
| B | estimation | 33005 | electric_x keep 3 | worked | True |
| B | estimation | 33006 | electric_x keep 3 | worked | True |
| B | estimation | 33007 | electric_x keep 3 | worked | True |
| B | estimation | 33010 | electric_x keep 3 | worked | True |
| B | estimation | 33011 | electric_x keep 3 | worked | True |
| B | estimation | 33012 | electric_x keep 3 | worked | True |
| B | estimation | 33013 | electric_x keep 3 | worked | True |
| B | estimation | 33015 | electric_x keep 3 | worked | True |
| B | estimation | 33019 | electric_x keep 3 | worked | True |
| B | estimation | 33021 | electric_x keep 3 | worked | True |
| B | estimation | 33022 | electric_x keep 3 | worked | True |
| FP | spectral | 31000 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31001 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31002 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31003 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31004 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31005 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31006 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31007 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31008 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31009 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31010 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31011 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31012 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31013 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31014 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31015 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31016 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31017 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31018 | aK2/J+b/aK2/J+b | worked | True |
| FP | spectral | 31019 | aK2/J+b/aK2/J+b | worked | True |
| FP | estimation | 33000 | single_plaquette/electric | worked | True |
| FP | estimation | 33014 | single_plaquette/magnetic | flat | True |
| FP | estimation | 33017 | single_plaquette/electric | worked | True |
| FP | estimation | 33018 | single_plaquette/electric | worked | True |
| FP | estimation | 33031 | single_plaquette/electric | worked | True |
| FP | estimation | 33034 | single_plaquette/electric | worked | True |
| FP | estimation | 33035 | single_plaquette/electric | worked | True |
| FP | estimation | 33038 | single_plaquette/electric | worked | True |
| FP | estimation | 33003 | electric_x keep 3 | worked | True |
| FP | estimation | 33005 | electric_x keep 3 | worked | True |
| FP | estimation | 33006 | electric_x keep 3 | worked | True |
| FP | estimation | 33007 | electric_x keep 3 | worked | True |
| FP | estimation | 33010 | electric_x keep 3 | worked | True |
| FP | estimation | 33011 | electric_x keep 3 | worked | True |
| FP | estimation | 33012 | electric_x keep 3 | worked | True |
| FP | estimation | 33013 | electric_x keep 3 | worked | True |
| FP | estimation | 33015 | electric_x keep 3 | worked | True |
| FP | estimation | 33019 | electric_x keep 3 | worked | True |
| FP | estimation | 33021 | electric_x keep 3 | worked | True |
| FP | estimation | 33022 | electric_x keep 3 | worked | True |
| H2 | spectral | 31000 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31001 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31002 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31003 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31004 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31005 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31006 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31007 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31008 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31009 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31010 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31011 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31012 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31013 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31014 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31015 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31016 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31017 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31018 | aK2/J+b/aK2/J+b | worked | True |
| H2 | spectral | 31019 | aK2/J+b/aK2/J+b | worked | True |
| H2 | estimation | 33000 | single_plaquette/electric | worked | True |
| H2 | estimation | 33014 | single_plaquette/electric | worked | True |
| H2 | estimation | 33017 | single_plaquette/electric | worked | True |
| H2 | estimation | 33018 | single_plaquette/electric | worked | True |
| H2 | estimation | 33031 | single_plaquette/electric | worked | True |
| H2 | estimation | 33034 | single_plaquette/electric | worked | True |
| H2 | estimation | 33035 | single_plaquette/electric | worked | True |
| H2 | estimation | 33038 | single_plaquette/electric | worked | True |
| H2 | estimation | 33003 | electric_x keep 3 | worked | True |
| H2 | estimation | 33005 | electric_x keep 3 | worked | True |
| H2 | estimation | 33006 | electric_x keep 3 | worked | True |
| H2 | estimation | 33007 | electric_x keep 3 | worked | True |
| H2 | estimation | 33010 | electric_x keep 3 | worked | True |
| H2 | estimation | 33011 | electric_x keep 3 | worked | True |
| H2 | estimation | 33012 | electric_x keep 3 | worked | True |
| H2 | estimation | 33013 | electric_x keep 3 | worked | True |
| H2 | estimation | 33015 | electric_x keep 3 | worked | True |
| H2 | estimation | 33019 | electric_x keep 3 | worked | True |
| H2 | estimation | 33021 | electric_x keep 3 | worked | True |
| H2 | estimation | 33022 | electric_x keep 3 | worked | True |

Totals of 40: B 32, FP 39, H2 40
Contamination flags in this log: 0
