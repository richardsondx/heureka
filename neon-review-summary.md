# Neon review: 10 load-bearing recommendations

Source: Gemini 4 Neon design review, full text in neon-review.md

- Build reusable operators, not one skill per breakthrough: breakthroughs are chains of general moves, history is the test trace.
- Type the state change, not the discovery: discovery can guess, but each claim gets a trust level, from guess to Lean proof.
- Every skill needs typed inputs and outputs, preconditions, a cost budget, and pinned tools: no vague inputs like "an interesting problem".
- Every skill needs executable checks: a check must pass on a good result and fail on empty or corrupted output, or the skill cannot merge.
- Every skill needs at least 2 worked tests: 1 historical replay and 1 different or synthetic problem, to stop overfitting to one example.
- Share one typed state graph between skills: skills pass typed nodes with assumptions and regime tags, never chat logs.
- Falsify cheap first: run small cases and counterexample search before any proof attempt, and keep falsified ideas as global constraints.
- Lock the target and audit definitions: hash the problem statement, and require a non-trivial witness test so an agent cannot prove an empty or weakened version.
- Block illegal jumps between regimes: a result for 2D, abelian, or fixed lattice spacing cannot count for 4D continuum without a verified limit bound.
- Build v1 with only 9 skills, no physics: formalize, enumerate small cases, search counterexamples, probe invariants, extract patterns, reduce, extremal step, pigeonhole or induction, and Lean discharge, then beat a raw LLM on 20 obfuscated tasks.
