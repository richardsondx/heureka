# Heureka

An archive of discovery moves taken from how the people who built mathematics found theirs, the test record that judged them, and one narrow tool that passed.

Named for Archimedes' word at the moment of discovery: heureka, I have found it. Built with Steward, an agent coordination method that separates proposer, grader, and judge. This repo was previously called Discovery Skills.

## Status: the general discovery system is deprecated (Dec 7, 2026)

**Heureka as a general discovery system is deprecated. No further coverage work will be done, and coverage will not be expanded to other sciences. The evaluation record and the promoted H3N tool stay as they are.**

A fresh pre-registered test on Dec 7, 2026 (30 new tasks, including a family no rule was built for, exact checkers, baseline run twice) found: baseline 51 of 60 pooled, Heureka prose before a choice 26 of 30 (no gain), Heureka prose after a choice 26 of 30 (0 answers changed), and the generic H3N procedure without its pocket-specific rules 48 of 60 pooled. That repeats every earlier test: the discovery moves in `skills/` tied or lost against a plain baseline in every completed test.

What stays, and why:

- The evaluation record in `eval/` stays. It is a clean negative result, graded by exact checkers, and it is the valuable part of this project.
- H3N is promoted, as a narrow, labeled tool only, at `tools/h3n-pocket-check/TOOL.md` (promoted Dec 8, 2026). Its win (108 of 112 against baseline 84 of 112, judge PASS, replicated at +22 on a fresh set) came from specific rules for specific task pockets found by scanning the task generator. The promotion covers that tool, with its limits attached. It is not evidence for a general discovery method, and it does not change the deprecation above. The full test record stays in `eval/steward-skill-2/`.
- The coverage maps in `coverage/` stay as historical source material. They are not a claim that more coverage improves an agent.

What would reopen this project: a pre-registered win, by a bar fixed before the run, on task families the method was not designed for, repeated by a second model type. For any new science, a checker-graded win on tasks from that science would have to come before any mapping work.

## What is in this repo, stated plainly

This repo contains two different things, and they have different evidence behind them. Read this section before citing either.

1. **A library of discovery moves** (in `skills/`): structured workflows extracted from named historical breakthroughs. As guidance material for an AI agent, these moves were tested repeatedly against a plain baseline and did **not** beat it. The negative record is in `eval/`.
2. **H3N, a tested hybrid procedure** (promoted as a narrow tool at `tools/h3n-pocket-check/TOOL.md`, test record in `eval/steward-skill-2/`): a short reasoning procedure built from the failure evidence. It uses a locked default, a two-step check in a mechanically defined band, and specific rules for specific task pockets. H3N passed a controlled internal evaluation, described below.

Two source rules hold throughout: a move counts as historical only when it rests on real, named breakthroughs, and an invented move is always marked as a candidate. Failures are published in `eval/` alongside the wins, in `eval/FAILURES.md` and the result files.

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

Historical moves are the seed set. New workflows may be invented and logged as candidates, per `INNOVATE.md`. A candidate is promoted only by beating the baseline under the evaluation standard above.

## Sciences

Coverage work is stopped (see the deprecation notice above). No new sciences will be added.

- Covered: mathematics. The coverage map is `coverage/COVERAGE-MATH.md`: 87 breakthroughs mapped to the skills in `skills/`.
- Mapped: physics. `coverage/COVERAGE-PHYSICS.md` is a breakthrough coverage map: 62 entries, each mapped to the skill it used. It is a map, nothing more.

## Layout

The root holds only the entry files. Everything else sits in one of five folders.

- `README.md`: this file
- `SCHEMA.md`: the exact skill format, including the candidate fields for invented skills
- `WORKFLOW.md`: the Discovery Loop, plus Workflow Innovation
- `INNOVATE.md`: how new candidate workflows are recorded and promoted
- `PARENT-HUB.md`: the meta-patterns across all moves, and how to choose a move from a stuck state
- `INDEX.md`: the human-readable skill index
- `index.json`: the machine-readable index of every skill and coverage item
- `skills/`: one file per discovery skill
- `coverage/`: the mathematics and physics coverage maps, the discovery ledger, and the sequence record
- `engine/`: the general simulation engine, its generators, its checkers, and its sample and mathematics run records
- `eval/`: the evaluation record that supports the claims in this README, including both steward runs, the result summaries, the failure library, and the attempt log format
- `tools/`: promoted tools. Currently one: `tools/h3n-pocket-check/`, the H3N pocket check, promoted as a narrow, labeled tool on Dec 8, 2026
- `design/`: the architecture, the utilization guide, the independent review summary, and the design review syntheses

## Author

**Richardson Dackam**

- X: [x.com/richardsondx](https://x.com/richardsondx)
- GitHub: [github.com/richardsondx](https://github.com/richardsondx)
- LinkedIn: [linkedin.com/in/richardsondx](https://www.linkedin.com/in/richardsondx)
