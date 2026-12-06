# Heureka

Repeatable workflows for finding new ideas, taken from how the people who built mathematics actually found theirs.

**Author: Richardson Dackam**

Named for Archimedes' word at the moment of discovery: heureka, I have found it. Built with Steward, an agent coordination method that separates proposer, grader, and judge. This repo was previously called Discovery Skills.

## Status, stated plainly

This repo contains two different things, and they have different evidence behind them. Read this section before citing either.

1. **A library of discovery moves** (in `skills/`): structured workflows extracted from named historical breakthroughs. As guidance material for an AI agent, these moves were tested repeatedly against a plain baseline and did **not** beat it. The negative record is in `eval/`.
2. **H3N, a tested hybrid procedure** (in `eval/steward-skill-2/`): a short reasoning procedure built from the failure evidence. It uses a locked default, a two-step check in a mechanically defined band, and specific rules for specific task pockets. H3N passed a controlled internal evaluation, described below.

**What is not claimed:** Heureka has not solved, or produced a proof of, any open problem. The scored runs used synthetic checker-graded tasks. They do not show that the library or H3N solves real research problems.

## Evaluation

The evaluation standard in this repo: a skill counts only if it beats a plain baseline on fresh tasks it was not designed on, graded by a checker that shares no code with the strategies, under a bar fixed before the run.

- Proposers in the scored runs were Muse subagents, one round, no revision, under a no-tools rule. Grading was by exact checkers only.
- The discovery moves as prose guidance tied or lost against the baseline in every completed test that is kept in `eval/`. See `eval/RESULTS-PLACEBO.md`, `eval/RESULTS-GAP-LEDGER.md`, `eval/RESULTS-LIMITS-LEDGER.md`, `eval/RESULTS-MATH-ARMS.md`, and `eval/ERROR-ANALYSIS.md`. The mechanism is plain: material given before the choice tends to talk the agent off a working default.
- First controlled win: a two-step reasoning check (load-bearing claims, counter-case) plus a default-lock, applied selectively, passed a 40-task confirmation 40 of 40 against baseline 32 of 40. See `eval/steward-skill/RESULTS-STEWARD-SKILL.md`.
- Significance run: H3N passed a pre-registered bar on 112 fresh tasks across 4 families, 108 solved against baseline 84 (margin +24, bar +15), wins inside 3 families, 1 loss on a default-winning task, and an independent judge recount ruled PASS. See `eval/steward-skill-2/RESULTS-STEWARD-2.md`, with the full log (368 graded records), the seed ledger, and every variant's exact text.

**Limits of the evaluation, kept attached to the claim:** the tasks are synthetic checker-graded tasks generated for this project; the confirmation set deliberately contains the pockets H3N's rules target, with the rules stated in advance and tested on fresh seeds; only one proposer type (Muse subagents) and one run per stage were tested, so there is no cross-model result and no variance estimate. This is a controlled internal evaluation, not independent external validation. The claim earned is exactly: H3N beats the baseline on this task suite, at the stated sample, with a Muse subagent proposer.

## What this is

Each file in `skills/` is one discovery move: a structured, repeatable workflow an agent can run on a new problem. A move is not a proof technique and it is not advice. It is the generative step that produced something new: a new object, a new representation, a new question, a new hypothesis.

Euclid did not only prove there are infinitely many primes. He invented a construction: take any finite list, multiply it, add 1, and a new prime is forced into view. Cantor did not only prove the reals are uncountable. He invented a way to build an object that escapes any system that claims to list everything. This repo extracts moves like those, from named breakthroughs, and writes them so an agent can run them today on a problem nobody has solved.

## Why it exists

An agent that only knows finished results can answer questions that already have answers. Discovery needs the earlier step: what the discoverer was stuck on, what did not fit, the question they asked that others were not asking, what they stopped assuming, what they imported from another field, and the new object or notation they created to make something invisible visible.

That is what each skill records. The output of a skill is never a certificate. The output is a new hypothesis, a new object, a new representation, or a new question, stated plainly enough that the next step can work on it, and, after this repo's testing, plainly enough that its effect can be measured against a baseline before anyone believes it helps.

## How a skill is structured

See `SCHEMA.md`. Every skill has the same fields:

- id, name, and power: what kind of discovery this move unlocks
- source breakthroughs: 2 to 3 historical cases of the move in action
- stuck-state it resolves, and trigger signs that show the move fits
- generative moves: numbered, repeatable steps
- questions the agent must ask itself while running the move
- invention step: the new thing the agent must try to create
- worked discovery story: short, how it actually happened
- output type, and next skills it hands off to
- common ways the move goes flat

## How an agent uses this repo

The agent runs the Discovery Loop in `WORKFLOW.md`:

1. Observe and map what is known.
2. Find the tension or anomaly.
3. Pick the move by its trigger signs.
4. Run the generative moves.
5. Create the new object or framing.
6. State the new hypothesis plainly.
7. Explore its consequences.
8. Hand off. Verification is a later, separate step.
9. Log the move and what it produced, so the loop compounds.

The testing in this repo adds one rule to that loop: a move earns a place in the runtime only by beating the baseline under the evaluation standard above. Moves that do not are kept in the archive with their test record, not deleted and not promoted.

## The growth rule

Historical moves are the seed set. An agent may combine, reorder, transfer, invert, or remove steps to invent new workflows, logged back as candidates in the same schema. See `INNOVATE.md`. A candidate is promoted only by the evaluation standard, never by sounding plausible.

## Sciences

The repo is built to grow science by science, and the moves are shared across all of them. The full plug-in procedure is in `ADDING-A-SCIENCE.md`.

- Mathematics: the first covered science. The foundation map is `coverage/COVERAGE-MATH.md`. It maps 87 breakthroughs. There are 17 full skills in total across the repo.
- Physics: 62 breakthrough entries are mapped to skills in `coverage/COVERAGE-PHYSICS.md`.
- Astrophysics, chemistry, biology: scaffolded. Starter files in `sciences/` list each field's foundational areas and the landmark breakthroughs queued for mapping.

## The honesty rule

No skill counts as a historical move unless it has real source breakthroughs: names, dates, and the actual stuck problem each discoverer faced. Invented moves are welcome, and they must be marked as candidates with their parent moves named, per `INNOVATE.md`. Presenting an invented move as a historical one, or a tested failure as a win, is not allowed. The failure library is part of the repo on purpose: `eval/FAILURES.md`, the attempts format in `eval/SELF-LEARNING.md`, and every results file in `eval/`, positive and negative.

## Layout

The root holds only the entry files. Everything else sits in one of six folders.

- `README.md`: this file
- `SCHEMA.md`: the exact skill format, including the candidate fields for invented skills
- `WORKFLOW.md`: the Discovery Loop, plus Workflow Innovation
- `INNOVATE.md`: how new candidate workflows are recorded and promoted
- `PARENT-HUB.md`: the meta-patterns across all moves, and how to choose a move from a stuck state
- `INDEX.md`: the human-readable skill index
- `index.json`: the machine-readable index of every skill and coverage item
- `ADDING-A-SCIENCE.md`: the repeatable procedure for plugging in a new science
- `skills/`: one file per discovery skill
- `sciences/`: one starter file per science not yet fully mapped
- `coverage/`: the mathematics and physics coverage maps, the discovery ledger, and the sequence record
- `engine/`: the general simulation engine, its generators, its checkers, and its sample and mathematics run records
- `eval/`: the evaluation record that supports the claims in this README, including both steward runs, the result summaries, the failure library, and the attempt log format
- `design/`: the architecture, direction, proof plan, utilization guide, independent reviews, and the general design review panel

## Author

Richardson Dackam. Heureka is his project: the design, the decision to test the skills against a baseline before believing them, and the call to publish the failures alongside the win are his. The runs were executed with AI agents under his direction.
