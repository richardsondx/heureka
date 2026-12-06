# Proof: how we show the Steward architecture works, in stages

Written from the proof sections of the Opus and Neon architecture drafts (`panel/arch-opus.md`, `panel/arch-neon.md`), sized to the trimmed architecture in `ARCHITECTURE.md`. Bars are stated before running. No stage is graded by the agent itself: every verdict comes from an exact checker, a probe or oracle the agent does not control, or blind graders who do not know which arm produced the output.

Shared rules for all stages:
- Frozen snapshots: deck, router, and loop instructions are frozen and versioned before a stage runs. Nothing is edited mid-stage.
- Same model, same metered budget in every arm. The referee meters tokens and tool calls, so extra compute cannot hide inside an arm.
- Held-out means held-out families and problems, not new seeds of a generator the card authors know.
- Results land in RESULTS.md, one line per claim with its test id, whichever way they come out.

## Stage 1: the engine with an LLM proposer

Question: do the cards and the router make a real LLM agent better at discovery inside worlds a checker can grade, or was the prototype result (0.22 baseline vs 0.94 hard-coded guided) only the authors grading their own strategies?

Setup:
- The proposer is the actual LLM agent running the Steward loop. No hard-coded strategies.
- Worlds are rebuilt first, per both drafts: budget-locked (a compute-matched brute-force or plain-sampling baseline solves under 15 percent within budget) and representation-locked (at least a third of families hide their structure behind a transform, for example a sequence simple only in another base, or a graph invariant visible only in the dual graph). Anti-brute-force grading: probes may inspect small instances only, while the hidden oracle grades the final artifact on larger or shifted instances.
- Arms, all on held-out families: A0 base loop with no cards (compute-matched, with best-of-n resampling to spend the same budget), A1 placebo (base plus length-matched generic heuristics and history text), A2 cards with random routing among trigger-eligible cards, A3 full Steward (deck plus router). About 250 attempts per arm.
- Metric: referee-verified target-artifact rate per attempt at fixed budget. Secondary: verified rate per 10k tokens.

Pass bar: A3 beats A0 and A1 by at least 10 points absolute, 95 percent bootstrap interval over problems excluding zero, and beats the brute-force ceiling check (the worlds stayed budget-locked).
Scale decision: passing earns stage 2 and lets router refitting start on engine attempts.
Fail bars: if A3 does not clear A1, the deck is a placebo inside the engine and card text goes back to authoring before any external test. If A3 wins on engine families here but the families prove brute-forceable on audit (baseline above 15 percent), the engine is redesigned before any result counts.

## Stage 2: the multi-arm test on sealed external tasks

Question: does the gain survive outside our own generators, on problems the system was never tuned on?

Setup:
- Sealed tranche: about 60 problems, written by outside experts or drawn from sources after the model's training cutoff, each with a target artifact that has a known answer. The tranche is never used for router fitting or card editing, and is opened once per deck snapshot.
- Grading: two blind graders per problem who do not know the arm, plus executable property tests where the problem allows them.
- Same 4 arms as stage 1 (the panel's 6-arm design was trimmed: shuffled-skills and random-skill both isolate routing, and random routing over real cards is the cleaner one). 60 problems times 3 runs per arm.
- Metric: same primary metric as stage 1, on the external tranche.

Pass bar: A3 beats both A0 and A1 by at least 5 points absolute, 95 percent interval excluding zero. (The Neon draft wanted plus 10 points on both tranches; stage 1 uses 10, this stage uses the Opus draft's 5, and the disagreement is recorded in ARCHITECTURE.md as unresolved.)
Scale decision: passing is the first point at which the claim "the repo makes the agent measurably smarter at discovery" may be written down, scoped to the tested model and budget.
Fail bars, each with its own consequence:
- A3 does not beat A0 and A1 here: stop the project as a runtime system. The repo is a placebo for this model; it stays an archive and a library, and building stops.
- A3 beats A0 on the engine (stage 1) but not here: the engine measures fit to our own generators. Freeze engine-driven development until the families are redesigned.
- A3 is not better than A2 (interval includes zero): cut the Router, replace it with uniform choice among eligible cards, and delete the refit machinery.
- Card level: any card whose weighted first-move worked rate is not above the random-eligible average after at least 60 explored first moves is cut; two cards with indistinguishable router rows are merged; if fewer than 4 cards survive, the grouped-moves thesis is reported as failed.
- Invention: if none of the first 10 gated candidate recipes is promoted, the invention step is turned off and that result is recorded.

## Stage 3: transfer to a domain the skills were not built from

Question: is any of this a discovery method, or only a mathematics deck? The skills were built from mathematics. The test domain is physics, the next science in the plug-in queue.

Setup:
- Physics enters only when it has the two things stage 2 required of math: a referee (engine worlds with checkers, for example hidden conservation laws in simulated particle systems, or a blind-grader tranche) and a sealed task tranche of about 40 to 60 physics problems with known target artifacts.
- Run order matters: first the math-only deck, unchanged, on the physics tranche (same 4 arms). Only then may new physics cards be written, and only for state tags where every existing card failed its first-move baseline. Each new card is gated through the same A2 versus A3 comparison before it joins the deck.

Pass bar: A3 with the math-only deck beats A0 and A1 on the physics tranche by at least 5 points, interval excluding zero. That is the transfer result. New physics cards then have to pass their own gate separately.
Scale decision: passing earns the cross-science claim for exactly one pattern at a time: a pattern is called cross-science only after its card passes in two sciences' tranches. The plug-in procedure in ADDING-A-SCIENCE.md resumes under this rule.
Fail bar: if the math deck does not transfer, all claims stay scoped to mathematics, the cross-science labels stay cut, and physics cards are built and tested as a separate deck rather than as instances of the math moves. A second failed transfer domain (chemistry or biology, when their referees exist) ends the shared-moves thesis, and the repo is reported as one deck per science with a shared format, not a shared method.

## What proof cannot come from these stages

- Nothing here tests Yang-Mills or any Millennium problem. Both hostile rounds named that a missing-machinery problem, not a move-selection problem, and it stays out of scope as an acceptance test.
- Engine and tranche gains are measured at one model and one budget. A model change reopens stage 2.
- A pass shows the deck and router help this agent on these task families. It does not show the historical grouping story is true, only that the cards built from it work. The archive keeps the history; the proof is about Steward.
