# Direction After Two Review Loops

This is the design as it stands after two full panel loops: three models hunting flaws independently, cross-examining each other, and a second loop attacking the improved design. Loop 2 is complete: its first run finished with one model voice because the review account ran out of credits mid-round, and the missing Opus and Neon hunts plus all three cross-examinations were re-run after credits were restored. The full record is in panel/loop2-synthesis.md, and the section "Loop 2 completed" below states what the full Loop 2 changed. Nothing in this file is a result. It is a plan with a test attached.

## What it is

A library of discovery moves, extracted from how foundational breakthroughs in mathematics actually happened, written as short cards an agent can load while working on a hard problem. A move is a generative step: it produces a new object, a new representation, a new hypothesis, or a sharper question. The library exists to test one bet: that a reusable move, given to an agent at the right moment, raises the chance the agent produces something useful it would otherwise have missed.

## Layers

1. Archive: the historical record. Coverage maps, the discovery ledger, worked stories, sequence patterns. This layer is documentation. It has zero influence on what the agent does at runtime, because history records successes only and its labels are post-hoc.
2. Card library: the moves, rewritten as short executable cards. Each card has observable trigger conditions, numbered steps that each produce an artifact, and one required output type. Historical stories do not ship inside runtime cards.
3. Engine: generated problem worlds with known ground truth, graded by small mechanical checkers that the agent cannot influence. The engine is the only source of outcome labels the system learns from.
4. Runtime: a small program that shows the agent a problem snapshot, selects at most one card, meters the budget, collects one frozen submission, and hands it to the checker. In the first release the selection is frozen and uniform: there is no learned router.
5. Decision manifest: one versioned file listing every requirement, its status, what it supersedes, and its test. The runtime loads only what the manifest allows. This file replaces the pile of design documents as the single source of truth.

## How an agent uses it at runtime

The agent works inside a typed workspace: instances, computed tables, anomalies, active assumptions, representations, invariants, hypotheses, and counterexample witnesses, each in its own slot, facts kept separate from tentative artifacts. Selection uses observable features of that workspace, computed before any move runs, never the agent's own diagnosis of why it is stuck. The agent runs the card's steps, produces one artifact, and submits it once. The checker grades it against consequences the agent has not seen. The harness, not the agent, writes the record of what happened.

## The failure library and the engine

History never kept the failures, so the system manufactures its own denominator. Every engine run is logged, win or lose, with the problem, the card used, the artifact, the checker's raw verdict, and the cost. Failure tags are computed mechanically from the trace (no operational difference, failed stress test, degenerate artifact, budget exceeded, timeout), not introspected by the agent. Scoped records of what was ruled out are kept as exact claims with their assumptions and a concrete witness; only an exact scope match blocks a retry.

The engine prototype exists and its checkers pass hand tests. One warning belongs here in plain words: the prototype's strong sample result came from a hard-coded procedure written by the same team that wrote the generators. That procedure is a solver control, a useful regression fixture. It is not evidence that an agent benefits from a card, and it is never quoted as a discovery result.

## Self-learning

Self-learning is deliberately small in the first release: there is none in the runtime. Records accumulate under a frozen policy. Learning is allowed only later, and only from checker grades and blinded downstream observations, stored as typed events with provenance. A learned router may be proposed only after a static card has beaten its control and different cards have been shown to win on different observable states. Any learned change must cite the attempt records it came from. Invented workflows follow the same rule at a higher bar: they stay out of production until they beat their parent moves in a fresh, preregistered engine test.

## Adding sciences

Expansion is frozen until the mathematics test below passes. Physics is mapped and queued; astrophysics, chemistry, and biology have starter outlines. When a science reopens, it follows the plug-in procedure: a coverage map of its foundations, each breakthrough mapped to an existing move as a new instance, a new card only for a move nothing covers, and its own engine assay before any capability claim. Empirical sciences may need their own moves (experiment design, scaling arguments, confounder control); the shared infrastructure does not force shared moves.

## Build order

1. Decision manifest and runtime allowlist. Archive everything not on it.
2. One representation-use assay: a fixed consumer that scores a submitted representation by the incremental prediction or compute benefit it gives over the original observations, with decoding charged. Hand-built artifacts, including cheats (aliases, lookup tables, tautologies), must sort correctly before any agent runs.
3. One card and one competent generic control, frozen independently, with a single replacement slot in the model adapter, full budget metering, submission lock, and a transactional attempt store.
4. A priced pilot: smallest worthwhile gain, maximum spend, and precision stated before confirmation runs. If the design cannot resolve the decision inside the spend cap, the assay is feasibility work only and the project stops there.

## The deciding test

One preregistered paired comparison. Fresh tasks drawn from one named generator version. Two arms: the frozen card, and a competent generic instruction, on the same model, same tools, same budget. The endpoint is the probability that one frozen submission per episode qualifies under the representation-use contract. The card must beat the control by at least the preregistered margin, with an interval that excludes zero. A null with adequate precision retires or rewrites the card. An imprecise result authorizes nothing. Only a pass here unlocks a second card, and only a second pass on an independently authored task family unlocks any claim about transfer.

## Loop 2 completed

Loop 2 attacked the design above with all three model voices: 58 raw flaw entries across the three hunts, consolidated to 35 distinct flaws, and every one of the 35 was accepted as a real problem by all three cross-examinations. 28 of the 35 also have an agreed fix. What the full Loop 2 changed:

1. ARCHITECTURE.md loses all governing status. It predates this file and reinstated mechanisms Loop 1 had cut (a learned router, live invention, agent-written logs, self-tagged state, free-text ruled-out lines). The decision manifest in layer 5 is the single source of truth, and those resurrections are deletion rows in it.
2. The deciding test gains identification conditions: both arms receive the identical artifact contract, the arms differ in one declared slot only, thinking tokens are charged inside the same budget, the control is reviewed blind for competence, and the card and control are committed before the assay is built, not after.
3. The claim a v1 pass supports is narrowed to the package: this card versus this control, on draws from one named generator, for one named consumer. Claims about the move itself, the card format, or the right moment each need their own later arm or experiment.
4. Both arms gain a shared warm-up state and a metered sandbox for computation on public instances, so the test measures the card rather than cold-start starvation or mental arithmetic. Hidden grading stays behind the lock: one qualification call, after the submission hash is fixed.
5. Grading quality is part of the instrument: hidden-test label noise near the boundary is measured, raw verdicts are primary data, and a checker fault invalidates that checker version for both arms.
6. Process error is controlled: card rewrites after a null spend from a preregistered budget, and two independently authored cards failing against placebo with adequate precision stops funding the library in this form.

Seven remedies stay open and are recorded with both sides in panel/loop2-synthesis.md: the artifact language (bounded DSL versus bounded Python), the consumer count (one versus two), the size of the public sandbox, the timing of the placebo and name-only arms, the endpoint's secondary outcome, the release mechanics for later promotion, and the scope of the representation contract's second axis. Settling them is build step zero, before the assay.

## Unresolved flaws, stated honestly

1. The representation-use contract is specified, not built. If a useful representation cannot be graded without planting its syntax in the task, the assay fails and the project has no instrument. Risk: fatal, and it is the first thing tested.
2. One generator family cannot support general claims. The first result, if it comes, covers one card, one model, one generator, one budget. Risk: the project proves a small true thing and is tempted to describe it as a big thing. The claims table exists to block exactly that.
3. Loop 2 is no longer an open risk: the re-run completed it (see "Loop 2 completed"). What remains open from Loop 2 is narrower: 7 of its 35 consolidated flaws have an agreed problem and an open remedy, listed in panel/loop2-synthesis.md. Risk: the open remedies (artifact language, consumer count, sandbox scope, release mechanics) must be settled before the build, not during it.
4. Transfer from generated worlds to real research is untested. The bridge experiment (conjecture mining on real, post-cutoff mathematical data with held-out checking) is designed, not run. Risk: the engine could produce a system that is excellent at engine worlds and ordinary everywhere else.
5. The grouping of discoveries by shared move may still be partly an artifact of hindsight. The measured multi-fit rate is 28 percent. Grouping earns trust only if the prospective tests show different cards winning on different observable states. Risk: the library could collapse to a handful of generic prompts, which the deciding test would reveal as a null.

## Claims we are not making yet

- That the agent is smarter at discovery, in any domain, by any amount.
- That any specific card helps, hurts, or does anything at all.
- That the historical grouping reflects real cognitive moves rather than tidy stories told afterward.
- That anything here bears on Yang-Mills or any other open problem. Yang-Mills appears nowhere in the runtime and is not a target claim.
- That the system learns, routes, or invents workflows. Those are later stages with their own gates.
- That any other science is covered. Mathematics is the only science in scope, and even it is in scope only as far as the deciding test reaches.
