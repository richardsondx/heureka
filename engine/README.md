# Engine Prototype

A working prototype of the simulation engine described in `../eval/ENGINE.md`. Standard library Python only. The agent proposes, the checker disposes: strategies in `runner.py` never see a ground truth, and checkers in `checkers.py` share no code with the strategies they grade.

## Files

- `generators.py`: problem generators. Each makes a problem with a sealed ground truth, from a seed. Generator version is `GENERATOR_VERSION` at the top of the file.
- `checkers.py`: exact checkers, one per family, plus the exhaustive optimum searches for the extremal family.
- `runner.py`: two strategies (baseline and skill-guided), the grading translation, checker hand tests, and the main run.
- `sample_log.jsonl`: the attempt records from the last sample run, one JSON object per line, in the exact format of `../eval/attempts/README.md`. Generator name, version, and seed are in each record's `cost_note`.
- `sample_run.txt`: the printed summary of the last sample run, including the hand test results.

## The three problem families

- Sequence rule discovery (`generators.gen_sequence`): the generator picks a hidden rule (linear, quadratic, geometric, periodic, or a two-term recurrence) and shows the agent the first 6 terms. The agent proposes a rule. The checker evaluates the proposed rule and the hidden rule, as two separate functions, at indices 6 to 20, which the agent never saw.
- Graph invariant hunt (`generators.gen_graph_problem`): the generator picks a hidden property (bipartite, has a triangle, connected, all degrees even, has a leaf, is a tree) and shows the agent 8 labelled graphs on 4 nodes. The agent proposes a rule from a candidate pool. The checker tests the rule against the property on all 64 graphs on 4 nodes, exactly, plus a seeded sample of 200 graphs on 5 nodes.
- Extremal small case (`generators.gen_extremal`): two tasks alternate. Largest subset of {0..N-1} with no 3-term arithmetic progression (N from 10 to 14), and most edges in a triangle-free graph on 5 or 6 nodes. The agent proposes a construction. The checker verifies it and compares its size to the true optimum, which it finds by exhaustive search.

## The two strategies

- Baseline: no repo skill. Last-two-terms linear extrapolation for sequences, majority label for graphs, greedy in natural order for extremal problems.
- Skill-guided: procedure versions of repo skills. Small-cases-pattern-hunting for sequences: fit the simplest rule that matches every seen term, in a fixed simplicity order. Invariance-hunting for graphs: test every candidate quantity against every labelled example, discard on first disagreement, keep the first survivor. Extremal-play for constructions: build the extreme form directly (balanced complete bipartite graph, branch and bound search), then improve it step by step.

## How to run it

```bash
cd engine
python3 runner.py                 # default sample: 40 + 40 + 30 problems, both strategies, 220 attempts
python3 runner.py --seq 100 --graph 100 --extremal 60   # a bigger run
```

The run first executes the checker hand tests: a known-correct proposal must pass and a known-wrong one must fail, for each family. If a hand test fails, the run stops before logging anything, because a checker that fails its hand tests grades nothing. The summary is printed and also written to `sample_run.txt`. Every attempt is written to `sample_log.jsonl`.

## What the sample output means

Per strategy and family: attempts, the outcome counts from `../eval/FAILURES.md` (worked, partial, flat, blocked), the worked rate, and the failure type counts. Read the baseline and skill-guided lines as a pair: the gap between them is what the skills added, on problems whose answers nobody memorized. Read the failure counts as the emerging failure library: a failure type that dominates one skill's row is that skill's known weakness, with counts, ready for aggregation under `../eval/SELF-LEARNING.md`.

One honest reading of the prototype sample: the sequence family is close to saturated for the skill-guided strategy, because 6 seen terms identify most rules in the generator's family. The graph family is where the interesting failures live, because 8 labelled examples often cannot separate two candidate rules, and the checker catches the wrong survivor on graphs the agent never saw. That is a small-case-mirage cluster, found by the engine, not by introspection.

## How to add a problem family

1. Write the generator in `generators.py`: a function that takes an rng and returns the standard problem dict (family, gen, version, public, truth, and the seed added by `make_problem`). The public part is all the agent may see.
2. Write the checker in `checkers.py`: a function that takes the problem and a proposal and returns a verdict dict. Recompute the ground truth from the problem definition on the checker's own code path. Do not import the generator's internals and do not reuse strategy code.
3. Add hand tests for the checker in `runner.py`: one known-correct proposal, one known-wrong one, with asserts.
4. Add a baseline and a skill-guided strategy in `runner.py`, a grading translation into the outcome scale and failure taxonomy, and entries in the `SKILL_IDS`, `STUCK_STATES`, and `DOMAINS` maps.
5. Run it small first (10 problems), read the failure rows, then scale up.
