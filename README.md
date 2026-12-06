# Heureka

Repeatable workflows for finding new ideas, taken from how the people who built mathematics actually found theirs.

Named for Archimedes' word at the moment of discovery: heureka, I have found it. Built with Steward. This repo was previously called Discovery Skills.

## What this is

Each file in `skills/` is one discovery move: a structured, repeatable workflow an agent can run on a new problem. A move is not a proof technique and it is not advice. It is the generative step that produced something new: a new object, a new representation, a new question, a new hypothesis.

Euclid did not only prove there are infinitely many primes. He invented a construction: take any finite list, multiply it, add 1, and a new prime is forced into view. Cantor did not only prove the reals are uncountable. He invented a way to build an object that escapes any system that claims to list everything. This repo extracts moves like those, from named breakthroughs, and writes them so an agent can run them today on a problem nobody has solved.

## Why it exists

An agent that only knows finished results can answer questions that already have answers. Discovery needs the earlier step: what the discoverer was stuck on, what did not fit, the question they asked that others were not asking, what they stopped assuming, what they imported from another field, and the new object or notation they created to make something invisible visible.

That is what each skill records. The output of a skill is never a certificate. The output is a new hypothesis, a new object, a new representation, or a new question, stated plainly enough that the next step can work on it.

Target use: an agent working on open problems, including the Yang-Mills mass gap, where the missing thing is an idea, not a check. The skills guide the search for that idea and keep a log of what each move produced, so the search compounds instead of restarting.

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
8. Hand off. Verification is a later, separate, optional step.
9. Log the move and what it produced, so the loop compounds.

## The growth rule: the agent innovates, it does not only reuse

Historical moves are the seed set. The agent's job is to combine and mutate them into new moves, and every invention goes back into the repo in the same format.

An agent creates a new workflow by combining two or more moves that have never been combined, running known moves in a new order, applying a move from one domain to a stuck problem in another, inverting a step, or removing a step everyone assumes is needed. The new workflow gets named, its target stuck-state gets stated, and it is logged as a candidate in the same schema. See `INNOVATE.md` and the Workflow Innovation section of `WORKFLOW.md`.

The repo grows two ways: historical research adds moves from past breakthroughs, and invention adds candidate moves the agent created and used. A candidate that produces a real discovery on a real problem gets promoted. A candidate that never produces anything stays marked as a candidate, so the repo does not fill with untested inventions presented as proven moves.

## Sciences

The repo is built to grow science by science, and the moves are shared across all of them. The full plug-in procedure is in `ADDING-A-SCIENCE.md`.

- Mathematics: the first covered science. Foundation map in `COVERAGE-MATH.md`, 17 full skills in total across the repo, 90 breakthroughs mapped.
- Physics: the Yang-Mills prerequisite chain is covered in full in `COVERAGE-PHYSICS.md`: 62 breakthrough entries, 59 mapped to skill files, 2 queued with named moves (both outside the chain), 1 open problem. The 5 physics-specific chain moves now have their own skill files. Starter at `sciences/physics.md`, re-audit at `READINESS-UPDATE.md`.
- Astrophysics, chemistry, biology: scaffolded. Starter files in `sciences/` list each field's foundational areas and the landmark breakthroughs that will need mapping, all queued.
- Later: earth science, computation, and beyond, added by the same procedure.

The plug-in rule, in 3 lines:

1. A new science gets a coverage map of its foundations, never a private skill set.
2. Each breakthrough maps to an existing skill and becomes a new instance of it. A new skill is created only for a move no existing skill covers.
3. Every instance feeds the parent hub, so a move seen in more sciences counts as stronger evidence that the move is a real discovery pattern.

## The honesty rule

No skill counts as a historical move unless it has real source breakthroughs: names, dates, and the actual stuck problem each discoverer faced. Invented moves are welcome, and they must be marked as candidates with their parent moves named, per `INNOVATE.md`. What is not allowed is presenting an invented move as a historical one, or presenting a move with no worked story at all. A skill with no story is a guess about discovery, and it does not belong in `skills/`.

## Layout

- `README.md`: this file
- `SCHEMA.md`: the exact skill format, including the candidate fields for invented skills
- `INNOVATE.md`: how new candidate workflows are recorded and promoted
- `WORKFLOW.md`: the Discovery Loop, plus Workflow Innovation
- `PARENT-HUB.md`: the meta-patterns across all moves, and how to choose a move from a stuck state
- `UTILIZATION.md`: how an agent loads the repo in practice, one skill at a time via index.json
- `index.json`: machine-readable index of every skill and coverage item, for selection by stuck-state, each entry tagged with its science
- `COVERAGE-MATH.md`: the mathematics foundation map and backlog
- `COVERAGE-PHYSICS.md`: the physics foundation map and backlog
- `ADDING-A-SCIENCE.md`: the repeatable procedure for plugging in a new science, with the coverage file template and the rule for when a science counts as covered
- `sciences/`: one starter file per science not yet fully mapped (physics, astrophysics, chemistry, biology), plus a README explaining the per-science layout
- `INDEX.md`: table of all v1 skills
- `skills/`: one file per skill
- `candidates/`: invented workflows, in the same schema, marked as candidates (created when the first candidate is logged)
