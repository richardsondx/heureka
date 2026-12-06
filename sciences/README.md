# Sciences: The Per-Science Layout

One folder, one starter file per science, one finished coverage map per science at repo root. This file explains how the pieces fit. The procedure for doing the work is in `../ADDING-A-SCIENCE.md`.

## What lives where

- `sciences/<science>.md`: the starter file for a science that has not finished its coverage map. It lists the science's foundational areas and the landmark breakthroughs that will need mapping, all status `queued`. It is a scaffold, not a map.
- `coverage/COVERAGE-<SCIENCE>.md`: the finished coverage map for a science, in the template format from `../ADDING-A-SCIENCE.md`. Mathematics has one: `../coverage/COVERAGE-MATH.md`. Physics has one in outline form: `../coverage/COVERAGE-PHYSICS.md`.
- `../skills/`: the shared skill set. Skills do not belong to a science. A skill's instances come from as many sciences as have produced them.
- `../index.json`: every skill and coverage entry, each tagged with a `science` field. Starter areas appear there as queued placeholder entries pointing at their starter file.
- `../PARENT-HUB.md`: where the instances from all sciences are compared, and where a move's reach across sciences is recorded.

## The rules that keep this layout clean

1. A science gets files, not a fork. Its coverage map and starter file are new. Its breakthroughs go into the existing skills as instances. No science gets a private copy of a skill.
2. A new skill is created only when a breakthrough's move is covered by no existing skill, whatever science the breakthrough came from. The new skill then belongs to all sciences.
3. When a science finishes its map, its starter file stays in this folder as the record of the starting scope, and gains a line at the top pointing at the finished `COVERAGE-<SCIENCE>.md`.
4. Border areas are shared, not duplicated silently. An area that sits between two sciences is listed in both, marked shared, and its breakthroughs are mapped once, with both sciences named in `index.json` entries only where the breakthrough genuinely belongs to both. When in doubt, map it in the science where the breakthrough was made and note the neighbour.

## Current state

| science | state | map |
|---|---|---|
| mathematics | covered, 12 full skills, 87 breakthroughs mapped | `../coverage/COVERAGE-MATH.md` |
| physics | mapped in outline, 41 breakthroughs, all queued | `../coverage/COVERAGE-PHYSICS.md`, starter at `physics.md` |
| astrophysics | scaffolded, areas and breakthroughs listed, all queued | starter at `astrophysics.md` |
| chemistry | scaffolded, areas and breakthroughs listed, all queued | starter at `chemistry.md` |
| biology | scaffolded, areas and breakthroughs listed, all queued | starter at `biology.md` |

The next sciences, when their turn comes, follow the same path: starter file here, survey of foundations, coverage map, instances into the shared skills, hub update. Earth science and computation are named in the README roadmap and have no starter file yet.
