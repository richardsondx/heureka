# Direction: Discovery Skills after two hostile rounds

This is the direction that survived two hostile review rounds (Opus 5.5, then Gemini 4 Neon), one tackling pass (GPT 6.2 Astra), and a final review (Neon). It replaces the v1 plan wherever they conflict. Panel files are in `panel/`.

## What the repo is now

Two things, kept apart:

1. An archive of reconstructions: the 12 prose discovery essays, the ledger of 87 math breakthroughs, and the sequence notes. Reconstructions, not records of how discoverers actually worked. The archive is research material. The solving agent never loads it.
2. An experiment: do four structured move cards help an agent build a usable new representation better than prose, better than a wrong card, and better than spending the same budget on direct work? Nothing else is claimed until this experiment answers.

## The layers

- Archive (offline): essays, ledger, disputed entries marked possible_instance. Never mounted for the solving agent. No fallback to history when retrieval misses.
- Frozen move library: four versioned cards for finite weighted enumeration: retain a boundary, quotient states by a relabeling, mark a local event before aggregating, convert a recurrence into a series equation. Each card has typed input slots, ordered steps, stop and abandon conditions, limits, one worked example, and one near-miss contrast. Honest naming: a card is a structured template that tells the model how to call shared tools. It is not an executable program unless a state machine runs it, and v1 does not claim that.
- Runner: one entry point, one budget ledger, a sandbox, and a pinned manifest (model, cards, chooser, checker, release hash). The runner writes every record. The agent writes nothing.
- Evidence store: two append-only stores, development and evaluation, with separate credentials. Machine-populated assignment, attempt, consumer, and correction records, keyed by UUID.
- Independent evaluation: sealed task families, verified reference solutions, and a frozen consumer that grades the submitted artifact and never sees the transcript, the arm, or the explanation.

## How an agent uses it

1. The agent receives a task, a public small-case checker, a slow baseline enumerator, and the artifact contract: one pure Python file with a stated function signature, graded on hidden larger inputs under hard CPU and memory caps.
2. A pinned chooser sees only the task and a short neutral menu of the four cards, picks one, and its choice and cost are logged. A post-hoc diagnostic reports how often the chooser picked the card that later worked, so a failed run can be blamed on the chooser or the cards separately.
3. The agent runs the card's steps with the shared helper tools (the same tools every test arm gets), checking its work against the public checker.
4. If the card's stop conditions trigger, the agent abandons the card and spends the remaining budget on direct work. Abandonment is a normal outcome, not a failure of the run.
5. The agent submits one artifact or abstains. The runner logs the attempt, the cost, and the consumer's verdict. Within a run the agent sees only its own checker output. Across runs it sees nothing.

## Failures and self-learning

- Failures are captured by the runner, not by the agent: assignment, artifact, consumer verdict, cost, and corrections that supersede by reference.
- The agent never grades its own work. Success means one thing: the frozen consumer used the artifact to do a previously blocked, budgeted handoff.
- Dead, and staying dead: prose trap detectors, Known Failures write-back into skills, the ten-type failure taxonomy as routing labels, LLM-classified stuck states as join keys, cross-session ruled-out pruning, and any learning rule based on counts of 1 or 3.
- A later learning phase, only if the frozen pilot passes: routing may change only on predeclared machine-observable signals computed from task inputs, updated offline by a deterministic rule, and it must beat both the frozen release and the best single fixed card on fresh sealed families, with training costs counted. That separate test is the first thing that could support any self-learning claim.

## How sciences plug in

- Not yet. Physics, astrophysics, chemistry, and biology starter files are scaffolding, not coverage, and no cross-science pattern claim is allowed from them.
- A new science enters only after the math pilot passes, and only by bringing its own sealed task families, its own artifact contract, and verified reference solutions in that science's own terms.
- Transfer is a result to be measured, never a procedure to be assumed. A move earns a second science by passing that science's test, not by being mapped onto it.

## What gets built first

1. The consumer and the scorekeeper: reference artifact passes, over-budget correct enumerator fails, subtly wrong artifacts produce reproducible witnesses, budget and outage accounting work. This proves the handoff is measurable. It proves nothing about skills.
2. The four cards and their controls: prose renderings matched in length, one coherent wrong card per derangement (a complete card, never a header glued to a wrong body), the pinned chooser, development fixtures with ablation and wrong-program checks. This proves the cards are implementable and distinguishable.
3. The sealed pilot, run once, with no repairs after outcomes are seen.

## The test that decides

- Tasks: 12 independently designed generator families in finite weighted enumeration, 2 private tasks per family, authors blind to the cards. Every task ships with a verified passing reference solution and a public small-case checker.
- Arms, all with the same model, tools, and total budget, and the same right to iterate and redraft inside that budget: A direct work, B loop only, C static prose, D coherent mismatched card, E frozen card runtime. 240 budgeted runs.
- Pass bar: E beats each of A, B, C, and D by at least 10 points on the family-balanced score, and beats C in at least 8 of 12 families. Family-level scoring, not a task-level sign test.
- Outcomes: E fails against C, program authoring stops and the repo stays an archive plus, at most, a static guide. E fails against D, alignment of card to problem earned nothing and the runtime stops. All gates pass, the only licensed claim is the bounded result for that release, model, and domain, and the next experiment is learning versus frozen.

## What we are not claiming yet

- That the archive records how discoverers actually found their results. It holds reconstructions.
- That mathematics is covered, that these are the most powerful moves, or that grouping by move is proven real.
- That the hub routes, that the agent has intuition, or that any meta-pattern is established.
- That the failure library supplies a valid denominator today, or that the search compounds.
- That the agent invents new moves. No candidate has beaten its parents in a fair test.
- That physics or any other science is supported, or that Yang-Mills is a target this design can reach.

## The most likely failure, stated in advance

The cards do not beat their own prose renderings. Earliest signal, visible before the pilot: in development fixtures, removing a card's essential operation, or swapping in the close wrong program, does about as well as the card itself. If that signal appears, the pilot is still run as registered, and its result is published either way.
