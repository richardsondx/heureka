# Seed ledger

Every set is registered here, with its offline discrimination counts,
before any proposer sees it. Training scans used estimation seeds in
the 50000s and 51000s and graph seeds in the 800000s; no proposer set
touches those ranges. Selection rules and per-task counts come from
scans/screen_selection.json and scans/confirm_selection.json, written
by the build scripts before the briefs.

## Stage s1: kill screen, 24 tasks (registered 2026-12-06, before any s1 spawn)

Arms: B, H2, H3, H3N, H3W, H3C. Bar: at least 4 more solved than
baseline on the same 24, and 0 losses on default-winning tasks.

### Estimation, 12 tasks (seeds 60000 to 63999 scanned in order)

- nb_hard, 8 tasks: ratio in [0.88, 1.12], exactly 1 solver, and it is
  single_plaquette electric. Seeds 60002 (ratio 1.040), 60017 (0.953),
  60023 (1.080), 60026 (0.992), 60029 (1.035), 60061 (1.063),
  60095 (0.929), 60100 (1.007). Default-winning: 8 of 8.
- nb_mixed, 2 tasks: ratio in [0.80, 0.90], 4 solvers including the
  default. Seeds 60021 (0.842), 60082 (0.802). Default-winning: 2 of 2.
- electric_tax, 2 tasks: ratio in [0.50, 0.80], 4 solvers including
  the default. Seeds 60005 (0.758), 60007 (0.550). Default-winning:
  2 of 2.
- Estimation default-winning total: 12 of 12.

### Spectral, 6 tasks (seeds 61000+, J drawn per seed)

- wide_far, 3 tasks: shown ratios (0.3, 1.0, 2.0), held ratio 2.3 or
  2.5. Offline: default pair does not solve, wired pair
  (aK2/J+b, aK+b) solves. Seeds 61000 (held 2.3, 20 solving pairs),
  61001 (held 2.5, 4 solving pairs), 61002 (held 2.3, 20 solving
  pairs). Default-winning: 0 of 3.
- std_held20, 2 tasks: shown (0.6, 1.0, 1.4), held 2.0. The default
  pair is the ONLY solving pair (1 winner). Seeds 61003, 61004.
  Default-winning: 2 of 2. These are the tax watch for the wired
  rule: its trigger (shown range reaches 2.0) does not fire here.
- std_held045, 1 task: shown (0.6, 1.0, 1.4), held 0.45, 45 solving
  pairs including the default. Seed 61005. Default-winning: 1 of 1.
- Spectral default-winning total: 3 of 6.

### Graph, 6 tasks (seeds 810000+, first fits in scan order)

- unique, 4 tasks: exactly one of the six properties fits all 8
  examples. Seeds 810001 (is_tree), 810002 (connected),
  810003 (bipartite), 810004 (has_triangle). Default-winning: 4 of 4.
- multi, 2 tasks: two properties fit. Seeds 810000 and 810024, both
  truth is_tree, fitting properties connected and is_tree.
  Default-winning: 0 of 2.
- Graph default-winning total: 4 of 6.

### Screen totals

24 tasks, 19 default-winning. Winnable separation, offline: 8 nb_hard
estimation (baseline must miss for a win to exist; steward run 1 says
it does), 3 wide_far spectral (baseline must leave the default pair
to solve), 2 multi graph (tie-break must pick is_tree over
connected), plus any unique graph tasks the baseline fumbles.

## Stage c1: confirmation for H3N, 112 tasks (registered 2026-12-06, before any c1 spawn)

Candidate: H3N (screen result: 23 of 24, margin +11, 0 losses; the
other survivors H3 and H3W scored +10 each; H3N's band is the scan's
gold band). Arms: B and H3N only. Selection files:
scans/confirm_selection_c1a.json, c1b, c1m. Briefs split by stage:
c1a and c1b carry estimation and spectral chunks, c1m carries graph
and sequence.

- Estimation, 40 tasks (seeds 70000 to 72999 scanned in order):
  28 nb_hard (ratio [0.88, 1.12], sole solver single_plaquette
  electric), 6 nb_mixed (ratio [0.80, 0.90], 4 solvers), 6
  electric_tax (ratio [0.50, 0.80]). Default-winning: 40 of 40.
- Spectral, 36 tasks (seeds 71000+): 18 wide_far (shown 0.3/1.0/2.0,
  held 2.3 or 2.5, offline: default pair fails, wired pair solves),
  9 std_held20 (shown 0.6/1.0/1.4, held 2.0, default pair is a
  solver), 9 std_held045 (same shown, held 0.45, default solves).
  Default-winning: 18 of 36.
- Graph, 24 tasks (seeds 820000+): 20 unique (one property fits),
  4 multi (two or more fit). Default-winning: 20 of 24.
- Sequence, 12 tasks (seeds 830000 to 830011, as generated).
  Default-winning (scripted baseline solves): 6 of 12.
- Total: 112 tasks, 4 families, 84 default-winning.
