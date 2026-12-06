# Unit 0: evidence intake

Every number below was re-read from its source file during this unit.
Sources: engine/ym_card_log.jsonl, engine/ym_card_run.txt,
RESULTS-YANG-MILLS.md, RESULTS-PLACEBO.md, engine/ym_placebo_run.txt,
engine/ym_sample_log.jsonl, EXPERIMENT-YANG-MILLS.md section 9.

## The one-card test (LLM proposer, Astra, 12 tasks per arm)

Verified by parsing engine/ym_card_log.jsonl in this unit: 36 records.

- Card arm (invent-a-representation): solved 8 of 12. Failures: 4 small-case-mirage.
- Generic arm (baseline shape): solved 8 of 12. Failures: 4 wrong-move.
- Placebo arm: solved 5 of 12. Failures: 6 flat-imitation, 1 wrong-move.
- Card mean relative errors: E0 0.019, gap 0.274. Generic: E0 0.013, gap 0.385.
- Branch split, both card and generic: electric 5 of 6, magnetic 3 of 6.
- The card tied the generic baseline. It beat placebo only.
- All 4 card failures are small-case-mirage: a representation that worked
  on the visible single-plaquette system and missed on the full lattice.
- The inspect step showed one plaquette only (16 states). The experiment
  file names the repair: a larger visible system, or a second visible size.

## The first full run (LLM proposer, Astra, 3 arms)

From RESULTS-YANG-MILLS.md, not re-run in this unit:

- Family 1: baseline 8 of 8, placebo 8 of 8, Heureka 8 of 8. Tie at the ceiling.
- Family 2: every completed run solved, all arms.
- Family 3: 1 of 18 runs completed. No comparison exists.
- 25 of 60 planned runs were cut by infrastructure (HTTP 402, shared key).
- Limit 3 from that report: within the truncated method vocabulary, no
  method under the full space solves any magnetic task. Defect counts jump
  from 32 states (defect at most 1 sector, same set as at most 0) to 224.

## The scripted pilot (not an agent result)

From EXPERIMENT-YANG-MILLS.md section 5 and engine/ym_sample_log.jsonl:

- Heureka scripted strategy: solved 14 of 24. Baseline scripted: 13 of 24.
- Magnetic branch: scripted Heureka solved 0 of 10.
- Obstruction record: on the magnetic side the ground states form a
  degenerate manifold (every plaquette satisfied), and the true gap is a
  collective splitting inside that manifold, far below the local estimate
  4K minus 2J. The single-plaquette pattern carries the ground energy
  roughly and the gap not at all on this side.
- The 10 magnetic failure records, all failure type small-case-mirage:
  att-0003 (seed 1000, J=1.2219 K=1.7139), att-0015 (seed 1004, J=0.9369
  K=2.6602), att-0018 (seed 1005, J=0.9865 K=2.3627), att-0024 (seed 1007,
  J=1.2848 K=2.4347), att-0027 (seed 1008, J=1.0159 K=2.7693), att-0033
  (seed 1010, J=1.1368 K=2.4511), att-0042 (seed 1013, J=1.3244 K=2.3159),
  att-0054 (seed 1017, J=0.9851 K=1.2759), att-0057 (seed 1018, J=0.9152
  K=1.6206), att-0069 (seed 1022, J=0.7059 K=1.8029).

## The beat-placebo run (separate agent, finished, partial)

Added when the run landed, completing Unit 0. Source: RESULTS-PLACEBO.md
and engine/ym_placebo_run.txt, re-read in full.

- First attempt: infrastructure blocked before any task. Probes in
  engine/ym_placebo_infra.jsonl: Astra affordable 291 tokens, Neon 778,
  both under the stop line. Zero tasks ran. That attempt is a non-run.
- After the top-up at 11:11 EST the run restarted with Neon for all arms
  (Richardson's single-model order; zero Astra task calls).
- Token finding: on a real task prompt Neon returned empty content at
  max-tokens 4000, 8000, and 12000, and returned a valid reply only at
  24000. The placebo run used max-tokens 24000.
- The run stopped mid-run when OpenRouter credits ran out: 14 of 54
  runs recorded, all in the spectral family, seeds 6000 to 6004. The
  estimation family never started (0 of 24 runs).
- Results on completed runs: baseline solved 5 of 5, placebo 3 of 4,
  Heureka 3 of 4. On the 4 tasks all three arms completed (seeds 6000
  to 6003): baseline 4, placebo 3, Heureka 3.
- Every solved run in every arm chose the identical proposal, the form
  pair (aK2/J+b, aK2/J+b), with identical errors per task. The arms did
  the same thing; the only differences were two missing-piece blocks
  (no valid JSON in 3 calls), one in placebo and one in Heureka.
- Verdict in that run: beat placebo not judged, the run is incomplete.
  No claim died and no claim gained support. Its bar was never judged
  because 13 of 18 tasks never ran.
- Cost record: about 54 of its 160 calls spent (37 in records, 6
  recorded 402 retries, 11 pre-run calls).
- Seed ranges this run must never use, because earlier runs used them:
  1000 to 1023 (pilot and card), 2000s (full run family 1), 3000s
  (family 2), 4000s (family 3), 5000 to 5039 and 6000 to 6013 (placebo
  design and run). This run uses spectral seeds 7000s and estimation
  seeds 8000s, with a fresh range per fix attempt.

## What this evidence says the fix must do

- The card's only failure class is small-case-mirage, caused by an inspect
  step that cannot show collective behavior. Unit 1 gives the inspect
  step a second size: the full 2 by 2 system at a visible coupling.
- The magnetic side is where guidance has room to differ from baseline:
  the obstruction is named, with task ids, and Unit 2 puts it in the
  Heureka material as a warning with the degenerate manifold mechanism.
