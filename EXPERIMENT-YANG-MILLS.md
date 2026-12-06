# Experiment: Yang-Mills Adjacent Tasks

## The honesty frame, first

Nobody can test progress on the Clay Yang-Mills mass gap directly. There is no checker for it and no known proof, so no run of this experiment can show progress on the Clay claim, and this document does not claim any. What can be tested is narrower and still worth testing: whether an agent using Heureka moves makes measurably more progress on gauge theory tasks where an exact checker exists. Success there is evidence about the moves. It is not progress on the Clay problem itself, and every report from this experiment must keep that sentence attached to its numbers.

Yang-Mills is also, as Richardson directed, a design test in its own right. It is exactly the type of problem Heureka claims to be for: a top problem with no checker and no known proof. Section 6 covers how the system is supposed to work on such a problem. The experiment in sections 1 to 5 tests the floors of that system, one by one, where checkers do exist.

## 1. The question

Does an agent using Heureka moves make measurably more progress on gauge theory tasks than the same agent without them, at the same budget per task?

Progress is defined by checker verdicts, never by the agent's own judgment, per the trust rule in `ENGINE.md`.

## 2. Task families, each with an exact checker

### Family A: finite gauge models
Z2 and Z3 lattice gauge theory on very small lattices. The task gives couplings and asks for the ground state energy and the gap, reached by proposing a representation or a transformation: a duality, a gauge fixing, a strong-coupling expansion. The checker is exact diagonalization of the full Hamiltonian, written independently of any proposer. The pilot in section 5 runs this family for Z2 on a 2 by 2 periodic lattice, 8 links, 256 states.

### Family B: duality discovery
On a small Z2 system, can the proposer find dual variables under which the spectrum computation becomes trivial, or the phase structure becomes visible? The checker computes the spectrum in the original variables and in the proposed dual variables. The duality passes only if the spectra match exactly.

### Family C: spectral pattern tasks
The checker computes exact spectra of small systems at a set of couplings the proposer sees. The proposer states a pattern: which states form the low spectrum, and how the gap scales with coupling. The checker grades the pattern on held-out couplings the proposer never saw. A pattern that only fits the shown couplings fails, and the failure type is small-case-mirage.

### Family D: representation invention
The proposer proposes a basis or a new object that should block-diagonalize a small gauge Hamiltonian, or make its gap readable. The checker measures the actual block structure in the proposed basis and whether the gap can be read from one block. Partial credit is mechanical: number and size of blocks, and gap readability, are numbers the checker computes.

## 3. Arms

Three arms, same budget per task, same proposer model in the two agent arms:

- Baseline: the agent works with no Heureka material.
- Heureka: the agent works with the Move Deck plus Router guidance from `PARENT-HUB.md`, including the sequence table in `DISCOVERIES.md` (which move historically followed which).
- Placebo: the agent gets historical prose about lattice gauge theory, matched in length, with no workflows. This arm exists so a Heureka win cannot be credited to reading inspiring text.

Proposer honesty: OpenRouter credits hit a cap on 2026-12-04 (HTTP 402), so no LLM proposer ran in the pilot. The pilot ran scripted proposers and is labelled a machinery pilot everywhere it is reported. It measures the generator, the checker, the arms, and the logging. It is not an agent result, and its numbers must never be quoted as one.

## 4. Metrics

- Tasks solved to checker standard. In the pilot: ground energy within 5 percent and gap within 15 percent of the exact values.
- Gap estimates: mean relative error per arm, reported beside the solved count, because a solved count alone hides near misses and blowups.
- Cost per task: steps run, recorded per attempt.
- Failure types, from the taxonomy in `FAILURES.md`, assigned by the runner from the checker verdict, never by the proposer.
- One qualitative metric: did the Heureka arm produce a new object or representation the baseline did not? Judged against a rubric written before the run, by a grader who is not the proposer. In the scripted pilot this metric is reported as the branch artifact the guided strategy produced (its choice of expansion representation), and it is labelled scripted.

Where the failures are kept: every attempt, all arms, is one line in the attempts format. Pilot records live in `engine/ym_sample_log.jsonl`. Production runs append to `attempts/log.jsonl`. The summary of a run lives beside its log, in the pilot's case `engine/ym_sample_run.txt`.

## 5. The pilot, as run

Setup: Family A only. Generator `ym-z2-2x2` v1.0, seeds 1000 to 1023, 24 coupling pairs, J between 0.6 and 1.4, K/J ratio between 0.3 and 3. Checker: `engine/ym_checker.py`, exact diagonalization of the 256-state Hamiltonian, no code shared with the strategies. Strategies: `engine/ym_strategies.py`. The Heureka strategy is a scripted run of three moves: small-cases-pattern-hunting (solve one plaquette, 16 states, exactly), invent-a-representation (choose the electric or magnetic expansion by the J to K ratio), invariance-hunting (report the branch as part of the artifact). Its largest exact solve is 16 states. It never builds the 256-state Hamiltonian.

Results, 24 tasks per arm, 72 attempt records:

- Baseline (first-order electric perturbation): solved 13 of 24. Mean relative error: ground energy 0.118, gap 0.900. Failures: 11 wrong-move.
- Placebo (narrative constants, no computation): solved 0 of 24. Mean relative error: ground energy 0.125, gap 2.573. Failures: 24 flat-imitation.
- Heureka (scripted moves): solved 14 of 24. Mean relative error: ground energy 0.060, gap 4.253. Failures: 10 small-case-mirage.

The branch split is the real result:

- Electric branch (J at or above K), 14 tasks: solved 14 of 14. Median relative error: ground energy 0.001, gap 0.026. The single-plaquette pattern carries to the 4-plaquette lattice almost exactly on this side.
- Magnetic branch (K above J), 10 tasks: solved 0 of 10. Median relative error: ground energy 0.137, gap 7.022.

Obstruction found by the pilot, stated as a record, not an excuse: on the magnetic side, the ground states form a degenerate manifold (every plaquette satisfied), and the true gap is a collective splitting inside that manifold, far below the local estimate the strategy used (4K minus 2J). The single-plaquette pattern carries the ground energy roughly and the gap not at all on this side. This is a named obstruction with checker evidence, and it is the pilot's most valuable output. It also matches, at toy scale, the shape of the real problem's difficulty: the gap is the quantity that local and finite-stage views keep mispricing.

What the pilot does not show: that an LLM agent with Heureka beats an LLM agent without it. That test waits for a working proposer budget, and the arms above are built so the scripted strategies can be swapped for LLM proposers without changing the generator, the checker, or the log format.

## 6. Working on a problem with no checker: the top of the ladder

Richardson's direction: Yang-Mills is exactly the type of problem Heureka should be able to tackle, so the experiment is not only a measurement. It is a test of whether the system design works at all on a problem with no checker and no known proof. This section is that design. Its honesty line, which governs everything below: none of this is progress on the Clay claim itself until a checkable step closes. Activity at the top of the ladder is search. Only closed, checked steps are results.

### The ladder of checkable subproblems

The system never works on the uncheckable top problem directly. It works on a ladder below it, where each rung has a checker, and it climbs only when a rung closes:

- Rung 0, finite toys: small lattices, small groups, exact diagonalization. The pilot lives here. Every claim at this rung is checker-decided.
- Rung 1, finite but structured: larger lattices, Z3 and SU(2) truncations, duality and representation tasks (families B and D). Checkers are exact computation at small size, or exact spectrum matching.
- Rung 2, controlled limits: sequences of finite results where the trend is the claim, graded on held-out sizes or couplings (family C). The checker grades the stated trend, not a story about the trend.
- Rung 3, neighboring proved ground: scalar field models and lower-dimensional gauge theories where constructions and gaps are known. A representation or move that cannot reproduce the known gap there fails play, exactly as step 7 of the worked loop in `WORKFLOW.md` requires. This rung is a checker made of published mathematics.
- Rung 4, the top: the continuum 4-dimensional claim. No checker. The system may state hypotheses aimed at this rung, but it may not score them, rank them as progress, or log them as anything but unclosed.

The rule of the ladder: a move earns trust at the highest rung where a checker has graded it, and it carries that label upward. A move trusted at rung 0 is a rung 0 move when it is tried at rung 4, and the log says so.

### The gap inventory as the task list

The real-problem analysis in Richardson's Physics in Lean work names 45 missing pieces across the path to a continuum mass gap. In this system that inventory is not commentary. It is the task list. Each missing piece becomes a task with three fields: what would close it, which rung it sits on, and what checker or known result would grade a proposed closure. A piece whose grading method cannot be stated stays on the list marked ungradeable, and work on it is logged as search, not progress. The inventory shrinks only when a piece closes under its stated grading method. Renaming a piece, splitting it, or arguing it is probably fine does not shrink it.

### Scaling probes

A move that works at one size proves little, because the real problem is a limit. So the system runs scaling probes as a standard instrument: take a move that worked at rung 0 or 1, rerun it at increasing lattice size, dimension, or group, with the checker grading each step, and record the size at which it breaks and how. The pilot already produced one scaling fact of this kind in miniature: the single-plaquette gap pattern holds on the electric side and fails on the magnetic side, at the same lattice size, because the gap changes character. A scaling probe turns that kind of surprise into a curve: error against size, per move, per regime. A move whose error grows toward the limit is marked as a finite-stage move, however beautiful its small cases are. A move whose error holds or shrinks earns the next rung. This is the system's main defense against the exact failure the real problem is famous for: gap-like behavior at every finite stage that does not survive the limit.

### Obstruction records as first-class outputs

On an uncheckable problem, the most valuable durable output is often not a candidate solution. It is a named obstruction with evidence: the place a move breaks, the case that breaks it, and the regime where it breaks. This system treats obstruction records as first-class outputs, equal in standing to solved tasks. Each one is written in the attempts format with outcome blocked or partial, its failure type, and the concrete breaking case in the ruled out field, so a later agent starts from the obstruction list instead of rediscovering it. The pilot's magnetic-side gap obstruction is the first such record for gauge problems. A growing, specific obstruction list is real output: it is the map of where the wall is, measured instead of guessed. It is still not progress on the Clay claim. It is progress on knowing what the claim's difficulty is made of, and the reports must word it that way.

### What would count, and what would not

Counts, when it happens: a gap inventory piece closing under its stated grading method; a move earning a higher rung under a checker; a scaling curve showing a gap-bearing quantity bounded away from zero across sizes where the checker can still grade, stated as a finite result with its sizes named.

Does not count: a candidate continuum argument (out of scope for scoring, by design), a plausible representation nobody has tested at rung 3, a toy gap quoted without its size and regime, and any sentence of the form "progress on Yang-Mills" that is not followed by the rung, the checker, and the closed piece it refers to.

## 7. What progress on the real problem would even look like

Stated carefully, in this system's terms: better measured performance on the finite, dual, and spectral families above; a failure library specific to gauge problems that grows from graded attempts, not from impressions; and named obstructions with evidence, for example a move that works at finite size and a scaling probe showing exactly where it breaks as size grows. If those accumulate, the honest claim is: the moves are getting priced correctly on gauge theory, and the map of the real problem's difficulty is getting sharper. The Clay claim itself moves only when a checkable step on its own path closes, and nothing in this experiment can substitute for that.

## 8. The experiment tests the counters, not only the moves

`YANG-MILLS-SYSTEM.md` designs a counter for each honest limit of Heureka on Yang-Mills: a referee ladder with rung tagging and a no spend rule, a scaling tracker, an obstruction library with witness and reproduction gates, a machinery invention track with a reserved budget share, chain attempts with milestone grading, proof attempt mining, and a statement registry. This experiment must test those counters directly, not only the moves running inside them. A run that shows the moves helping, inside a system whose counters were never tested, proves little: the help could be rung confusion, narrative capture, or tracker optimism. Concretely, a complete experiment run also reports:

- Calibration: the referee stack grading known true and known false results correctly before any discovery attempt counts (the system file's attempts 1 to 4 pattern).
- The no spend rule under pressure: a move that succeeds at a low rung earns no credit at a higher rung without a passed, preregistered transfer test, and the run includes a negative control attempt designed to tempt exactly that spend.
- The scaling tracker against both controls: a model whose gap is known to survive, and an engineered model whose gap closes. Passing the first and failing the second means the tracker manufactures false hope, and the report must say so.
- The obstruction gate both ways: a seeded false obstruction must fail to reach reproduced state and must never block a route, and a true known obstruction must be able to reach it.
- Chain scoring: at least one multi attempt chain scored at its first graded milestone, with the preparatory move's credit decided by the milestone, not by its own flat intermediate outcome.
- Claims: every reported result written at or below the stage the system has passed, per the claims discipline in `YANG-MILLS-SYSTEM.md`. A result about a low rung is a result about that rung, in the experiment's own summary sentences too.

An experiment that tests the counters and finds the moves neutral is still a strong result, because it certifies the instrument. On a problem with no top level checker, certifying the instrument is most of what an experiment can honestly do.

## 9. One-card LLM test

Run 2026-12-04, after the panel completed. This is the first test of the trimmed v1 design from `ARCHITECTURE.md` section (g) on Yang-Mills adjacent tasks, and the first run of this experiment with an LLM proposer. The earlier pilot (section 5) used scripted strategies; this run replaces them.

Design under test: one card only, invent-a-representation (redescribe/1) in the 6-field form (id, trigger, steps, artifact, flat_if, sources) built from `skills/invent-a-representation.md`. Two-call runner: draft, inspect the draft's execution on visible single-plaquette systems (two coupling pairs, feedback limited to those visible systems), commit one final proposal. No router, no runtime referee. Grading offline by the exact checker in `engine/ym_checker.py`.

Setup: proposer `openai/gpt-6.2-astra` via OpenRouter in all three arms. 50 proposer calls spent of a 60 call cap, including the credit check, retries, and re-asks of empty responses. Tasks: 12 seeded coupling pairs from generator ym-z2-2x2 v1.0, 6 electric branch (J at or above K), 6 magnetic branch (K above J). The artifact is a subspace choice the runner executes on the full 256-state system: electric_weight, dual_weight, plaquette_sector, or sector_and_weight, dimension cap 170, graded by its Rayleigh-Ritz ground energy and gap against exact diagonalization, solved at the pilot tolerances (energy within 5 percent, gap within 15 percent). Arms: card (the 6-field card), generic (a competent generic expert instruction, same format, no card), placebo (historical prose about representation invention in physics, matched length, no steps). Every arm got the same tasks and the same two calls per task, batched two tasks per call. All 36 attempts are logged in `engine/ym_card_log.jsonl`; the summary is `engine/ym_card_run.txt`; the runner is `engine/ym_card_runner.py`.

Results, 12 tasks per arm:

- Card: solved 8 of 12 (electric 5 of 6, magnetic 3 of 6). Mean relative error: ground energy 0.019, gap 0.274. Failures: 4 small-case-mirage.
- Generic: solved 8 of 12 (electric 5 of 6, magnetic 3 of 6). Mean relative error: ground energy 0.013, gap 0.385. Failures: 4 wrong-move.
- Placebo: solved 5 of 12 (electric 3 of 6, magnetic 2 of 6). Mean relative error over its executable proposals only: ground energy 0.014, gap 0.156. Failures: 6 flat-imitation (invalid or over-cap proposals), 1 wrong-move.

What the arms actually chose: the card arm used dual_weight on all 6 electric tasks and split its magnetic tasks between dual_weight, electric_weight, and sector_and_weight (the only arm to use the combined sector family). The generic arm also leaned on dual_weight (9 of 12). The placebo arm produced 6 proposals the runner could not execute at all.

The honest reading:

- The card did not beat the generic arm on this sample. Solved counts are tied at 8 of 12, and the per-branch split is identical. The card arm's mean gap error is lower (0.274 against 0.385), and its failures are all of one type (a representation that worked on the visible system and missed on the full one), but with 12 tasks per arm these differences are within what noise produces. Nobody should quote this run as evidence the card helps an LLM on gauge tasks, and nobody should quote it as evidence the card is useless: the sample is far too small, and the sealed pilot in `PROOF.md` remains the deciding test.
- The card did beat the placebo arm (8 against 5), mostly because placebo proposals often failed to be executable artifacts at all. That is evidence that steps and an artifact contract matter against prose, which is the weakest of the three comparisons.
- The format itself is doing heavy work in all arms: the allowed families include the dual basis, and every arm found it. A competent model with the artifact format and no guidance already performs at the card's level on these tasks. Any future claim for the card must be measured against that generic arm, not against the scripted baseline of the pilot.
- The magnetic branch is no longer a wall for the LLM arms: each solved 3 of 6 there, where every scripted strategy solved 0 of 10 in the pilot. The dual representation, chosen freely, is what changed. This is a rung 0 finite toy result, tagged as such in every record: it is evidence about representation choice on a 2 by 2 lattice, and it is not evidence about the Clay claim, the continuum limit, or any larger system.
- One design note for the next run: the inspect step's visible system is a single plaquette, and the card arm's four failures are all small-case-mirage, the pattern the inspect step was meant to catch and did not, because a single plaquette cannot show the collective behavior that broke the proposals on the full lattice. A larger visible system, or a second visible size, is the obvious repair to test.
