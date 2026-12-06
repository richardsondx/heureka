# Readiness Update: The Yang-Mills Chain, Re-Audited

This file records the pass that took the Yang-Mills prerequisite chain from mapped to covered. It re-audits the chain in `COVERAGE-PHYSICS.md` against the standard the chain was set: every prerequisite at state full, meaning a skill file exists in `skills/` for the move it used, or mapped with a runnable skill. No queued and no missing items left in the chain.

Note on sources: the foundation audit files `FOUNDATION-CHECK.md` and `YANG-MILLS-READINESS.md` had not landed when this pass ran, so the work order came from the top section of `COVERAGE-PHYSICS.md` itself, which names the same five queued moves and the same three mathematics gaps. If the audit, when it lands, names any further queued chain move, that move is not covered by this pass and this file does not claim it.

## Counts per state, before and after

Yang-Mills chain (47 entries in `COVERAGE-PHYSICS.md` sections 1, 2, 3, 5, 6, 7, 8, 9):

| state | before | after |
|---|---|---|
| full | 41 | 46 |
| queued | 5 | 0 |
| open problem (the mass gap itself, the target, not a prerequisite) | 1 | 1 |

Mathematics gaps the chain exposed (entries in `COVERAGE-MATH.md`):

| gap | before | after |
|---|---|---|
| Sobolev spaces | no mathematics entry (physics entry only) | full entry, section 6, plus `foundations/sobolev-spaces.md` |
| Atiyah-Singer index theorem | no mathematics entry (physics entry only) | full entry, section 11, plus `foundations/atiyah-singer-index-theorem.md` |
| Connections on fiber bundles | no entry in either map | full foundation entry, section 5, plus `foundations/connections-on-fiber-bundles.md` |

Whole repo, after this pass: 17 full skills (12 from mathematics, 5 new from physics), 90 mathematics breakthroughs mapped (81 full, 9 queued, all 9 outside this chain), 62 physics breakthroughs mapped (59 full, 2 queued, 1 open problem; both queued entries, Kerr stability and the Higgs mechanism, are outside the Yang-Mills chain). `index.json` version 1.3: 198 entries, 156 full, 42 queued, and the queued count includes the area placeholders of the scaffolded sciences, not chain items.

## What was built

- Five skill files in `skills/`, each following `SCHEMA.md`, each with at least two real historical breakthroughs, a worked discovery story, and a prerequisites field: `renormalization-group-flow` (Gell-Mann and Low, Kadanoff, Wilson), `systematic-renormalization` (QED 1947 to 1949, BPHZ), `constructive-limit` (Glimm and Jaffe, the phi4 in three dimensions constructions), `constructive-limit-existence` (Wiener, Donsker, the Ising scaling limit, and the 2026 Yang-Mills existence submission as recorded in this repo), and `limit-from-structure` (Heisenberg and Kennard, Hardy, Hirschman and Beckner). The coverage map separates the constructive limit into two moves, the uniform-estimates move and the existence move, so both were written, as separate files with separate cores: one controls the limit's properties, the other proves there is a limit at all.
- Three mathematics coverage entries and three foundations notes, listed in the table above.
- Physics instances added to the six mathematics skills the chain uses most: invariance-hunting (8), invent-a-representation (13), invent-a-new-object (11), unify-two-fields (3), analogy-transfer (4), anomaly-hunting (7), each as a labelled Physics instances section, 46 instances in total.
- `PARENT-HUB.md` gained a "Counts with physics included" section: pair and sequence counts shown as math, physics, and combined, keeping the math-only tables intact above it. The material changes are recorded there; the largest is invariance-hunting plus invent-a-representation rising from 3 (mathematics) to 11 (combined), and the sequence invent-a-representation then invariance-hunting appearing 7 times in physics and never in the mathematics ledger.
- `index.json`: the 5 queued chain entries flipped to full and pointed at their skill files, with prerequisites added; 5 skill entries and 3 mathematics coverage entries added; counts recomputed. `COVERAGE-PHYSICS.md`, `COVERAGE-MATH.md`, `README.md`, and `INDEX.md` updated to match.

## What is still not full, and why

- The mass gap entry stays an open problem. It is the target of the chain, not a prerequisite of it, and no skill file can be written for a discovery that has not happened. It is excluded from the verdict below on those grounds, openly, not quietly.
- Two physics entries outside the chain remain queued: Kerr stability estimates and the Higgs mechanism move. Neither is a Yang-Mills prerequisite. They are the next physics work, in that order.
- Nine mathematics entries remain queued (homology axiomatization, double counting, the probabilistic method as a standalone, Szemeredi's move, probabilistic combinatorics, and the rest of the original v1 queue). None is a Yang-Mills chain prerequisite at the level the chain uses it: the chain's homology and index needs are covered by the entries named above.
- `SCHEMA.md` does not yet list prerequisites as a numbered field; the five new skill files already carry it, and the index entries for the chain carry it. Adding it to the schema's field list belongs to the foundation-check pass.
- One instance rests on this repo's own record rather than on a settled historical literature: the 2026 Yang-Mills existence submission, used in `constructive-limit-existence`. The skill file states what the repo records about it and what it does not show (no mass gap, no uniqueness of the limit). If that record is ever revised, the instance must be revised with it. The skill does not stand or fall on this instance alone: Wiener and Donsker carry its core.

## Verdict

Yes: the Yang-Mills prerequisite chain is now serious at the top, in the coverage sense this repo can certify. Every one of its 47 entries is full except the target problem itself: 46 full, 0 queued, 0 missing, with skill files for all five moves that were queued, mathematics entries and foundations notes for all three gaps the chain exposed, and physics instances inside the skills the chain runs on.

What this verdict does not say: that any agent has yet run these skills successfully on a Yang-Mills problem, or that the missing continuum limit argument is any closer. Coverage is the precondition for the experiment in `EXPERIMENT-YANG-MILLS.md`, not a substitute for it. The experiment is now unblocked on coverage grounds, and it, not this file, is where the skills earn or lose their claim.
