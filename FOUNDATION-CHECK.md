# Foundation Check: How the System Knows It Lacks a Foundation

A discovery move assumes foundations: concepts, objects, and prior results it stands on. If one of those is not in the repo, the move can still run and produce fluent work on top of nothing. This file is the mechanism that stops that. It gives every skill and every card a declared list of prerequisites, a way to resolve each one against the repo, and a rule for what happens at each level of missing. It also covers the harder case: foundations the system does not know it needs, which no list can declare.

## The declaration

Every skill file in `skills/` and every card in the deck declares a `prerequisites` field (see SCHEMA.md). The field is a list of coverage ids, the `cov-` ids used in `index.json`, one per concept, object, or prior move the skill assumes. A prerequisite is a foundation the move loads, not a topic it mentions. Example shape:

```yaml
prerequisites:
  - cov-spectral-theory-of-self-adjoint-operators-stones-theorem
  - cov-lattice-gauge-theory-wilson-loops-and-the-strong-coupling-area-law
  - cov-renormalization-group-explains-universality
```

The list is written when the skill or card is written, and revised only when an attempt shows the list was wrong. A revision cites the attempt id that exposed it, the same discipline as every other learned change in this repo.

## The four states

Before a move runs, each declared prerequisite id is resolved, in this lookup order: `index.json` first, then `foundations/gaps.md`, then the coverage maps by name. The resolution lands in exactly one of four states.

- **full**: the id is in `index.json` with status full. A full skill file exists for the move, or a full coverage entry exists for the concept.
- **mapped**: the foundation is recorded in a coverage map, but it has no home entry where it belongs and no skill file. The working case today: Sobolev spaces and the Atiyah-Singer index theorem have full rows in `COVERAGE-PHYSICS.md` and no entry at all in `COVERAGE-MATH.md`. The breakthrough is on the record; the working foundation an attempt would load is not written.
- **queued**: the foundation is named and nothing is written. Either its coverage entry carries status queued in `index.json` (the move is named, its closest full skill is named, no skill file exists), or it is named in a map's gap list or in `foundations/gaps.md` with no index entry at all, like connections on fiber bundles today.
- **missing**: the id resolves nowhere. Not in `index.json`, not in `foundations/gaps.md`, not named in any map. Either the declaration names something the repo has never heard of, or an audit finds a load-bearing foundation that no file mentions.

## The run rule

The check runs on the whole prerequisite list, and the worst state on the list governs.

- All full: the move may run.
- Any mapped, none worse: the move may run. The attempt record carries a foundation warning naming each mapped id. Borrowed foundations are visible in the log, never silent.
- Any queued, none missing: the move does not run yet on a serious attempt. The check first creates a foundation task: write the skill file, or write the missing map entry, for that prerequisite. The foundation task is its own logged attempt in `attempts/log.jsonl`, with its own outcome. When the foundation task closes, the state is re-resolved and the original move is reconsidered. On cheap exploratory runs the loop may proceed past a queued prerequisite, but the attempt is then marked ungrounded in the sense of YANG-MILLS-SYSTEM.md and is excluded from learning.
- Any missing: the run stops before the move is selected. The check files a foundation-gap record (format below) and the loop moves to other work. A missing prerequisite is never papered over by proceeding carefully.

## Where the check sits

The check runs twice in the Steward Loop of ARCHITECTURE.md.

1. Before selection. In the full loop, after the Tag step and before the Router selects (step 4): the check resolves the prerequisites of every eligible card, and a card with a missing prerequisite leaves the eligible set for this run. In the one-card v1 runner, the check runs before the construct call, on that card's list.
2. Again when a run blocks. At the flat test (step 8), and in v1 after a blocked inspect step, the loop asks a diagnostic question: did this run block on a foundation? If every declared prerequisite resolved full and the run still blocked on something the state note can only describe as missing background, that is evidence for the unknown-foundation path below, and the block is logged as a suspected foundation block, not as a flat move.

## What the Attempt Log records

The attempt record gains four fields. Nothing about the check is kept in prose only.

```json
{"foundation_check": [{"id": "cov-...", "state": "full"}],
 "foundation_warnings": ["cov-..."],
 "foundation_block": null,
 "gap_ids": []}
```

`foundation_check` is the full resolved list. `foundation_warnings` holds the mapped ids the run borrowed. `foundation_block` holds the id that stopped or re-routed the run, or null. `gap_ids` holds any foundation-gap records this attempt filed. The Evaluator can then answer, from the log alone, how much of the system's work stands on full foundations and how much is borrowed, queued around, or stopped.

## Unknown foundations: the ones no list can declare

A declared list can only name foundations the author already knew about. The dangerous gaps are the others: a proof step that needs a theorem nobody listed, a limit that needs a kind of compactness the repo has never heard of. No declaration catches those. Two counters exist, and both work from shadows the missing foundation casts on work that does exist.

**Counter 1: the recurring unexplained obstruction.** The obstruction library of YANG-MILLS-SYSTEM.md holds obstructions with witnesses and promotion states. When the same obstruction signature has been recorded in 3 or more distinct attempts or chains, and no current move, prerequisite, or decomposition-tree node explains it, the Evaluator raises a suspected-missing-foundation flag on that obstruction. Three is a chosen threshold, stated here so it can be argued with and changed in the open: one occurrence is an anecdote, two is a coincidence worth a note, three unexplained recurrences is a pattern that earns a hunt.

**Counter 2: the scaling break with no named cause.** The scaling tracker of YANG-MILLS-SYSTEM.md fits how graded quantities behave across rungs and sizes. When a fit breaks, a gap closes, opens, or changes character between rungs, and no prerequisite in the claim decomposition tree accounts for the change, the tracker raises the same flag. A behavior change with no named cause is what a missing foundation looks like from outside.

**The flag creates a foundation hunt.** A hunt is a logged task, run like an attempt, with one job: find the concept that names this obstruction. The hunt searches the coverage maps of neighboring fields first, using the survey method of ADDING-A-SCIENCE.md, because most missing foundations are known mathematics or physics that this repo has not imported yet. A hunt ends in one of three recorded outcomes: the concept is found in a neighboring map, and it enters this repo as a mapped or queued entry with a gap record showing the path; the concept is found nowhere the hunt looked, and the gap record is filed at missing as a candidate new foundation; or the obstruction turns out to be explained by an existing prerequisite, the flag closes, and the link is written into the obstruction entry so the next occurrence is explained on arrival.

**The honest limit.** This detects some missing foundations, never all. Both counters fire only when a missing foundation has already broken work at least once, and the first counter needs three breakages. A foundation that no attempt has leaned on yet casts no shadow, raises no flag, and stays invisible until the work reaches it. Absence of flags is not evidence of completeness. It is evidence only that nothing has broken in that particular way yet. The audit in YANG-MILLS-READINESS.md exists because of this limit: a deliberate human-style pass over the prerequisite chain found two missing foundations, nonlinear PDE and Euclidean measure theory, that no flag had ever raised, because no attempt had yet run far enough to lean on them.

## Foundation-gap records

Every stop, flag, and audit finding about a foundation lands in one store: `foundations/gaps.md`. One record per gap, with these fields:

- **id**: `gap-` plus a short slug, for example `gap-fiber-bundles`.
- **where it surfaced**: the attempt id, audit, hunt task, or map passage that exposed it.
- **prerequisite or obstruction**: the coverage id if one exists, or the obstruction signature if the gap came from the unknown path.
- **state**: queued, missing, or suspected (for flags not yet hunted), plus mapped when the gap is a missing home entry for a recorded foundation.
- **what was done**: the foundation task created, the hunt outcome, the entry written, or "still open" with the reason.

A gap record closes only when the foundation resolves full and a re-run of the check on the original prerequisite list passes. Closing cites the file that now carries the foundation.
