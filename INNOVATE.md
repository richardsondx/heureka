# Innovate: How the Repo Grows by Invention

Historical moves are the seed set. This file is the rule for the second growth path: an agent invents a new workflow, records it in the same schema, and the repo gets a candidate move that no historical research produced.

## Why invention is part of the design

The catalogued moves were invented by people facing problems the old moves could not crack. Non-Euclidean geometry came from mutating Euclid's system. Generating functions came from transferring algebra into counting. If the repo only lets an agent replay old moves, it caps the agent at the discovery power of the past. The point of cataloguing the moves as repeatable steps is that steps can be recombined, and recombination is how several of the catalogued moves were themselves born.

## How a candidate is created

The full procedure is the Workflow Innovation section of `WORKFLOW.md`. In short, the agent:

1. Takes two or more known moves that have never been combined, or takes one known move and mutates it.
2. Runs the result on a real stuck problem, not on a toy invented to make it look good.
3. Records what it produced, including nothing, if nothing is what it produced.

## How a candidate is recorded

Create a file in `candidates/` named by the new workflow's id. The file follows `SCHEMA.md` completely, fields 1 to 13, plus the candidate fields 14 to 18:

- status: candidate
- parents: the skill ids it came from
- mutation type: combine, reorder, transfer, invert, or remove
- invented on: the problem and the stuck-state
- first-use result: what it produced, or where it stalled

The worked discovery story (field 10) for a candidate is its own first use, told in order. A candidate has no historical story yet. That is expected, and the file must not borrow a parent's story and present it as its own.

## Naming a candidate

Name the move for what it does, not for the problem it was invented on and not for its parents. "Vary and then import" is a usable name if that is the workflow. "Yang-Mills combo move" is not, because the next agent cannot tell from the name when to use it.

## Promotion

A candidate is promoted from `candidates/` to `skills/` when both hold:

1. It produced a real discovery product (a new object, hypothesis, representation, or question that later work actually used) on at least one real problem.
2. A second use, on a different problem, also produced something. One success can be luck or a problem that was already about to crack.

On promotion, the status field is removed, the source breakthroughs field gains the candidate's own successful uses as its cases, and the parents and mutation fields stay in the file as its lineage. Lineage matters: knowing a move came from inverting another move tells the next agent what to try when this one stalls.

## Demotion and cleanup

A candidate that has been tried on three real problems and produced nothing each time gets a note in its first-use result field, updated to a track record, and it stays a candidate. It is not deleted: its failures are instructions to future agents about where that combination breaks. It is also not promoted, and no agent should present it as an established move.

## What does not count as invention

- Renaming a catalogued move.
- Running one catalogued move exactly as written and calling the run an invention. That is use, and it belongs in the Discovery Loop log, not in `candidates/`.
- Combining moves on paper without running the combination on a real problem.
- A workflow whose invention step creates nothing. If the combination produces no new object, representation, hypothesis, or question, there is nothing to record.
