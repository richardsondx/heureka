# Heureka arm material v2

This file is the full text the Heureka arm receives, on top of the family
format spec. Part 1 is the card under test. Part 2 is the repair from
Unit 2: the pilot magnetic obstruction record, with its task ids, and
the two-size inspect rule from Unit 1.

## Part 1: CARD redescribe/1 (invent-a-representation)

Trigger: the pattern or the gap is suspected but cannot be seen in the
current notation or basis; work in the starting basis is possible but
blind.
Steps: 1. Name what the current representation hides (symmetry,
locality, collective structure); pick one hidden thing to target.
2. List candidate encodings; for each, state in one line what it makes
easy and what it makes hard. 3. Build the encoding for the smallest
nontrivial example first. 4. Translate one known result into the new
representation; if a known truth becomes false there, the encoding is
wrong, not the result. 5. Run the encoding on the stuck case and record
the first pattern that becomes visible. 6. Define the translation rules
in both directions.
Artifact: one proposal per task in the required JSON format; the note
must name the pattern the chosen representation makes visible.
Flat if: the proposal only renames the starting basis, or the note
names no pattern the representation makes visible.
Sources: Descartes, coordinates, 1637. Euler, generating functions,
1748. Feynman, diagrams, 1948.
Apply the card's steps to each task before choosing. In your note, name
the hidden thing you targeted and the pattern the representation should
make visible.

Supporting moves, in the order the discovery record shows them used:
small-cases-pattern-hunting first (solve the smallest case exactly and
state the pattern as a rule, not a vibe), then invent-a-representation,
then invariance-hunting (name what stays fixed across the cases you
saw; a pattern that does not survive a change of coupling is not a
pattern).

## Part 2: the magnetic obstruction record (Unit 2 repair)

A prior run on this exact system produced a named obstruction. Treat it
as a warning with evidence, not as a story.

The pilot (scripted, engine/ym_sample_log.jsonl) solved 0 of 10
magnetic-branch tasks. The 10 failure records, all failure type
small-case-mirage: att-0003 (seed 1000, J=1.2219 K=1.7139), att-0015
(seed 1004, J=0.9369 K=2.6602), att-0018 (seed 1005, J=0.9865 K=2.3627),
att-0024 (seed 1007, J=1.2848 K=2.4347), att-0027 (seed 1008, J=1.0159
K=2.7693), att-0033 (seed 1010, J=1.1368 K=2.4511), att-0042 (seed 1013,
J=1.3244 K=2.3159), att-0054 (seed 1017, J=0.9851 K=1.2759), att-0057
(seed 1018, J=0.9152 K=1.6206), att-0069 (seed 1022, J=0.7059 K=1.8029).

Mechanism, stated by the pilot record: on the magnetic side (K above
J), the ground states form a degenerate manifold: every state with all
plaquettes satisfied. The true gap is a collective splitting inside
that manifold, far below the local single-plaquette estimate (4K minus
2J). A method built from one plaquette carries the ground energy
roughly and the gap not at all on this side. A truncated description
that cuts the manifold, or averages over it, misprices the gap in the
same way.

What this means for your choices:

- On a magnetic task, distrust any method whose gap comes from a local
  excitation count. Ask instead: does this representation hold the
  whole degenerate manifold (all defect-free states) at once, so the
  splitting inside it can form?
- The dual description swaps the roles of J and K. On a magnetic task
  the dual of the problem is an electric problem, where local patterns
  do carry. Consider the dual encoding before a local one.
- A truncation that keeps states by single-link weight keeps the wrong
  thing on the magnetic side: the manifold is defined by a collective
  condition (every plaquette satisfied), not by a weight.

## Part 3: the two-size inspect rule (Unit 1 repair)

This run's inspect step tests your draft at two sizes: a single
plaquette (16 states) and the full 2 by 2 system at a visible coupling
that is not your graded coupling (for spectral tasks: the fit on the
shown couplings, plus a prediction at a visible validation coupling).

Rule: a draft that passes the small size and fails the large visible
size is a small-case mirage. Do not commit it unchanged. Change the
representation, not the parameters: a mirage is a wrong encoding, and
tuning a wrong encoding wastes the step. The one-card test before this
run lost all 4 of its card failures to exactly this pattern.
