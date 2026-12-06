# Seed ledger

Seeds are registered here before the stage that uses them runs.
No seed is reused across stages. Ranges used by every earlier
Heureka run (spectral 6000s, 7000s, 9000s, 11000s, 13000s;
estimation 5000s, 8000s, 10000s, 12000s, 14000s; math 700000s)
are avoided.

## Stage 1 (kill screens, 20 tasks), registered 2026-12-05 before any Stage 1 proposer ran

### Spectral, seeds 21000 to 21009

Construction as in the earlier runs: J from the seed, shown ratios
0.6, 1.0, 1.4; held ratio 2.0 on even positions, 0.35 and 0.45
alternating on odd positions. Solving form pairs counted offline
with the checker over all 100 form pairs.

- seed 21000: J 0.7277, held ratio 2.00, magnetic, 1 of 100 solvers, default pair solves
- seed 21001: J 1.2028, held ratio 0.35, electric, 25 of 100 solvers, default pair solves
- seed 21002: J 1.0830, held ratio 2.00, magnetic, 1 of 100 solvers, default pair solves
- seed 21003: J 0.8077, held ratio 0.45, electric, 45 of 100 solvers, default pair solves
- seed 21004: J 0.7359, held ratio 2.00, magnetic, 1 of 100 solvers, default pair solves
- seed 21005: J 0.8728, held ratio 0.35, electric, 25 of 100 solvers, default pair solves
- seed 21006: J 0.7602, held ratio 2.00, magnetic, 1 of 100 solvers, default pair solves
- seed 21007: J 0.9319, held ratio 0.45, electric, 45 of 100 solvers, default pair solves
- seed 21008: J 1.2302, held ratio 2.00, magnetic, 1 of 100 solvers, default pair solves
- seed 21009: J 0.9966, held ratio 0.35, electric, 25 of 100 solvers, default pair solves

Magnetic share: 5 of 10 (50 percent). Default-winning: 10 of 10
(the default pair solves every task; this family has tied in every
earlier run, and any arm that loses one here pays the tax in the
open).

### Estimation, scanned from seeds 23000 to 23059, 10 picked

Selection rule, fixed before the picks: in scan order, take the
first 4 near-balanced tasks (ratio in [0.8, 1.25]) with 1 or 2
solvers under the cap; then the first 3 default-winning tasks that
are not near-balanced; then the next 3 tasks with 1 to 5 solvers.
Tasks with 0 solvers are never picked: no arm can solve them, so
they carry no information about guidance. Solver counts are over
the 8 cap-100 menu methods, counted offline with the checker.

- seed 23014: J 1.3359, K 1.3566, ratio 1.015, magnetic, near-balanced, 1 solver (single_plaquette/electric), default-winning
- seed 23018: J 1.3856, K 1.4794, ratio 1.068, magnetic, near-balanced, 1 solver (single_plaquette/electric), default-winning
- seed 23020: J 0.6472, K 0.6675, ratio 1.031, magnetic, near-balanced, 1 solver (single_plaquette/electric), default-winning
- seed 23027: J 1.0627, K 0.9449, ratio 0.889, electric, near-balanced, 1 solver (single_plaquette/electric), default-winning
- seed 23000: J 1.1022, K 0.5351, ratio 0.485, electric, 4 solvers, default-winning
- seed 23001: J 1.2109, K 0.6175, ratio 0.510, electric, 4 solvers, default-winning
- seed 23003: J 1.2630, K 0.5079, ratio 0.402, electric, 4 solvers, default-winning
- seed 23004: J 1.3771, K 0.7960, ratio 0.578, electric, 4 solvers, default-winning
- seed 23005: J 0.9123, K 0.6379, ratio 0.699, electric, 4 solvers, default-winning
- seed 23007: J 0.7662, K 0.3025, ratio 0.395, electric, 4 solvers, default-winning

Near-balanced share: 4 of 10. Default-winning: 10 of 10. The set
mirrors the FP test's estimation shape (unique-solver near-balanced
tasks where the unique solver is the local default, plus
multi-solver electric tasks), which is the ground where material
has both won (the ladder) and done its damage (the limits ledger).

## Stage 2 (confirmation, 40 tasks)

Registered below before any Stage 2 proposer runs, only if a
variant survives Stage 1. Planned ranges: spectral seeds 31000 to
31019, estimation scanned from 33000.

## Stage 2 (confirmation, registered before any Stage 2 proposer ran)

Arms: B (baseline), FP (ladder control), H2 (hybrid survivor). Stage 1 survivors only, plus baseline which runs on every set. Bar: at least 5 more solved than baseline on the same 40 tasks, with at most 1 loss on default-winning tasks.

### Spectral, seeds 31000-31019

Same construction as Stage 1. Held ratio 2.0 (magnetic) on even index: 31000, 31002, 31004, 31006, 31008, 31010, 31012, 31014, 31016, 31018, each with exactly 1 solving form pair of 100. Held ratio 0.35 on index %4==1: 31001, 31005, 31009, 31013, 31017, each 25 solvers. Held ratio 0.45 otherwise: 31003, 31007, 31011, 31015, 31019, each 45 solvers. Magnetic share 50 percent. The default pair (aK2/J+b, aK2/J+b) solves all 20, so all 20 spectral tasks are default-winning.

### Estimation, scanned 33000-33119, selection scaled (8 near-balanced hard, 6 default, 6 rest)

Full scan in stage2_est_scan.json, picks in stage2_est_selection.json. Picks in order:
- Near-balanced hard (ratio in [0.8, 1.25], exactly 1 solver, solver is single_plaquette/electric in every case): 33000 (ratio 0.888), 33014 (1.031, magnetic branch), 33017 (0.903), 33018 (0.932), 33031 (0.916), 33034 (0.923), 33035 (0.932), 33038 (0.998).
- Default-winning, not near-balanced (4 solvers each): 33003 (0.617), 33005 (0.665), 33006 (0.507), 33007 (0.506), 33010 (0.418), 33011 (0.353).
- Rest (1 to 5 solvers): 33012 (0.307, 5 solvers), 33013 (0.491, 4), 33015 (0.495, 4), 33019 (0.402, 4), 33021 (0.498, 4), 33022 (0.657, 4).
All 20 estimation tasks are default-winning (single_plaquette/electric is among the solvers). The whole 40-task Stage 2 set is default-winning, so the tax clause has full bite again.
