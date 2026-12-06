# The Engine: Finding Failed Moves at Scale

History gives this repo its successes and hides its failures. `FAILURES.md` fixes that one attempt at a time: every real Discovery Loop pass logs its outcome, win or lose. That is honest, and it is slow. An agent working on real problems makes a handful of attempts a day, and the failure types that matter most, the ones that only appear as patterns across hundreds of runs, stay invisible for months.

This file is the fast source: a simulation engine that runs attempts at scale in small invented worlds, where every outcome is decided by a mechanical checker. The engine manufactures the denominator history never kept: how often each move was tried, on what kind of stuck state, and how it failed. It also gives invented workflows (see `INNOVATE.md`) a place to earn or lose trust before they ever touch a real problem.

## The trust rule

An attempt outcome counts only when a mechanical checker decided it. The agent proposes, the checker disposes. The agent never grades its own attempt, never writes its own outcome field, and never sees the ground truth it is being graded against.

This is the same shape as the trust in Lean. Lean is trusted not because the people writing proofs are careful, but because the kernel that checks a proof is small, mechanical, and indifferent to who wrote the proof or how confident they sound. The engine copies that shape at a smaller scale: the checkers are short, exact programs, written separately from the agent strategies, with no shared code between the two sides. A strategy cannot pass by sounding right. It passes by producing an artifact the checker accepts.

Checker types, in order of how much of the repo each can grade:

- Brute-force enumeration over a finite space. The checker tries everything: every graph on 4 nodes, every subset of a 14-element set, every edge set on 6 nodes. Enumeration cannot be argued with and cannot be fooled by a good story. It is the strongest checker and the most limited: it only works where the space is small enough to finish.
- Exact computation. Integers, rationals, and finite fields, computed exactly, no floating point. A proposed sequence rule is evaluated at indices the agent never saw and compared term by term. Exact arithmetic means a match is a match, not a rounding accident.
- A solver, SAT or SMT style. For problem worlds too large to enumerate but structured enough to state as constraints, a solver decides satisfiability or finds a counterexample. The solver is trusted the way enumeration is: it is a mechanical procedure with a definite answer, not a judgment.
- A physics toy simulation with known ground truth. A small lattice, a few-body system, a discretized equation whose behaviour at small size is known exactly or computable to controlled precision. The agent's discovery moves run on the toy; the checker's ground truth comes from the exact small case, not from the agent's simulation choices.
- Lean checking for small formal statements. Named here as a checker type, not built in the prototype. Where a discovery can be stated as a small formal claim, Lean is the checker and the trust is the kernel's. This is the most expensive checker per attempt, so it grades the few attempts that survive the cheaper checkers, not the whole stream.

Every checker shares three properties. It is independent: separate code, separate author intent, no helper shared with the strategy it grades. It is simple: short enough to read in one sitting and test by hand, and the prototype ships hand tests where a known-correct proposal must pass and a known-wrong one must fail. And it is indifferent: it takes an artifact and returns a verdict, and it has no access to the agent's reasoning, confidence, or reputation.

## Problem worlds

The engine does not run on real open problems. It cannot grade them; that is the whole difficulty. It runs on synthetic worlds with known ground truth, made by a generator the agent does not control.

- Invented finite structures: small graphs, functions, sequences, subsets, small axiom systems. The generator picks the hidden rule, property, or optimum; the agent sees only the public face of the problem.
- Small-case extremal problems: the largest structure avoiding a property, on sizes small enough that exhaustive search knows the true optimum. The agent proposes a construction; the checker knows how far from optimal it is, exactly.
- Pattern tasks: the true rule is known to the generator and hidden from the agent. The agent sees the first terms, or the first labelled examples, and must produce the rule, not a description of the rule.

Invented worlds matter for a reason beyond convenience: their answers are not in any training data. A famous problem can be "solved" by an agent that remembers the solution, and the attempt record would say worked while no discovery happened. Nobody has published the answer to a sequence rule invented this morning from a random seed. In an invented world, memorization cannot fake discovery, so a worked outcome is evidence that a move actually ran and actually worked, and a flat outcome is evidence it did not. That is what makes engine failures worth learning from: they are failures of the move, not failures of recall.

The generator is part of the trusted base, and it is held to the same standard as the checkers: versioned, seeded, and simple. A generator bug is a grading bug, so generators change rarely, every change bumps the version, and records made under an old version stay labelled with it.

## The run loop

One engine run is one attempt, and it has five steps:

1. Generate. The generator, given a seed, makes one problem and seals its ground truth.
2. Route. The router picks a skill for the problem's stuck state, using the same choosing table in `PARENT-HUB.md` that real loop passes use. Baseline runs skip the router and use a fixed cheap heuristic, so the engine can measure what the skills add.
3. Run. The agent, or in the prototype a hard-coded procedure version of a skill, runs the skill's workflow and produces an artifact: a rule, a construction, an invariant.
4. Check. The checker grades the artifact against the sealed ground truth and returns a verdict: how much matched, where it first broke, what the optimum was. The runner translates the verdict into the outcome scale and failure taxonomy of `FAILURES.md`. The strategy never touches this translation.
5. Record. The attempt is written as one line in the attempts format (see `attempts/README.md`), with the generator name, generator version, and seed carried in the record. Engine records in the prototype go to `engine/sample_log.jsonl`; at production scale they go to the same log real attempts use, marked as engine attempts by their generator and seed fields, so aggregation in `SELF-LEARNING.md` can include or separate them on purpose, never by accident.

Runs are cheap by design, so the loop runs at scale: hundreds to thousands of attempts, cheap problem families first, expensive checkers last. A single afternoon of engine runs produces more graded attempts than a year of real loop passes. That volume is the point. The failure library stops being a diary and becomes a dataset.

## Emergence: what scale shows that one run cannot

A single failed attempt says one move failed once. Aggregated engine attempts say things no single run can:

- Worked rates per skill and stuck state. Measured, not remembered. A move that history celebrates and the engine measures at 20 percent on its own claimed stuck state is a finding, and it feeds the hub correction rule in `SELF-LEARNING.md` with hundreds of citations instead of three.
- Failure clusters. Failures stop being anecdotes and start grouping: a skill whose failures are nearly all one type (in the prototype sample, invariance-hunting failing as small-case-mirage, when the labelled examples cannot separate two candidate rules) has a specific, fixable weakness, and the cluster names it.
- Moves that only fail in combination. A sequence of two moves can fail where each move alone succeeds: the first move's output quietly violates the second move's precondition. Single attempts blame whichever move ran last. Aggregated sequence data shows the pair, not the individual, is the problem, which is exactly the kind of fact `SEQUENCES.md` looks for in history and history rarely records.
- Sequences that look good historically but fail in the engine. History's sequences are survivors. The engine runs the same sequences on problems where the answer is not pre-selected for success, and some famous sequences turn out to work only on the kind of problem that made them famous. That is the hindsight correction, measured instead of suspected.
- Trap detectors with real counts. `SELF-LEARNING.md` Rule 3 promotes a failure type to a trap detector after 3 attempts across different problems. Engine volume means trap detectors form from hundreds of attempts, with the earliest visible sign of each trap located by data, not by one agent's hindsight.

The reverse direction matters as much. Invented workflows from `INNOVATE.md` are, at birth, claims. The engine is where a claim gets tested before promotion: a candidate workflow runs in the engine across many seeded problems, against its parent skills on the same problems and the same budget. A candidate that beats its parents in the engine has earned something mechanical, not rhetorical. A candidate that goes flat in the engine stays a candidate, with a track record, exactly as `INNOVATE.md` requires, except now the track record is hundreds of graded runs instead of a few afternoons. Promotion stops depending on whether the inventor argued well.

## Repeatability

Every engine record carries its generator name, its generator version, and its seed. Given those three, anyone can regenerate the exact problem, rerun the exact strategy, and recheck the exact artifact, and get the exact verdict. A record that cannot be replayed is an anecdote with a JSON wrapper, and the engine's whole claim to trust is that its records are not anecdotes.

Two rules protect this. Generators and checkers are versioned together, and a version bump is required when either changes in a way that could change a verdict. And strategies are recorded by name and version in the record's cost note, so a worked rate always names the exact strategy that earned it. When a number in `PARENT-HUB.md` cites engine attempts, the citation can be chased all the way down to a seed.

## Limits, stated honestly

Engine results are trusted about the engine worlds. The checkers are exact, the seeds replay, and a worked rate measured over 500 invented sequence problems is a real fact about those 500 problems. Transfer to real open problems is a hypothesis the engine cannot prove. A move that works on invented graphs of 4 to 6 nodes may fail on the problems that matter for reasons the invented worlds never contained: scale, structure, a missing piece of mathematics that no small world exercises. Toy world success is evidence, not a guarantee. The engine's job is narrower and still valuable: it kills weak moves cheaply, it prices the moves that survive, and it builds the failure library at a speed real problems cannot. What survives the engine earns the right to be tried on real problems. It does not earn the right to be believed about them.
