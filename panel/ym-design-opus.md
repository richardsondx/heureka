# Heureka for Yang-Mills-Class Problems: An Independent Design

## 0. Position in one paragraph

I agree with Richardson that Yang-Mills is in scope. I disagree with any framing in which the system is "trying to prove the mass gap." No machine can grade that. Running as if it could would turn every honest limitation into a hidden self-grading step.

The system's job on a problem like this is narrower and checkable:

1. Shrink the region of ignorance with graded results on lower rungs.
2. Make the missing pieces precise enough that they become gradeable.
3. Find and confirm obstructions, and turn them into executable regression tests.
4. Search for representations in which confirmed obstructions disappear.
5. Never let a finite-stage success pass for limit evidence.

Everything below serves one of those five jobs. Where an existing counter does not, it is in the Fake Counters section.

---

## 1. Components and how they plug in

### 1.1 Existing components, modified

**Move Deck.** Cards now come in six types:

| Type | Purpose | Output artifact |
|---|---|---|
| S (solve) | Close a task directly | Answer, bound, or proof step |
| P (probe) | Run a scaling probe on another card | Probe record |
| R (reframe) | Change representation | Encoded problem plus round-trip map |
| M (machinery) | Build a reusable tool | Machinery card (Section 6) |
| O (obstruction attack) | Explain or bypass a confirmed obstruction | Cause test or bypass attempt |
| T (statement) | Sharpen or formalize a statement | Statement at a higher precision level |

Every card gains two fields:
- **Rung profile** (Section 2).
- **Scale signature**: a declared statement of how the card's outputs and constants depend on volume L, lattice spacing a (equivalently coupling β), group size N, and dimension d. A card that cannot declare one gets `signature: unexposed` and cannot earn uniform-bound labels.

**Router.** The Router stays numeric but gains hard rules that override learned weights:

1. A card flagged finite-stage on axis X cannot be routed to a task requiring uniformity in X, except as the object of a repair task.
2. A card that failed an active obstruction regression in a task family is blocked from that family until it passes.
3. Fixed budget shares for the first 300 attempts:
   - solve: 45%
   - probe: 15%
   - reframe and machinery: 15%
   - obstruction attack: 10%
   - statement and formalization: 10%
   - ablation replays: 5%

   Learned weights only redistribute within a share. Learning across shares is disabled until enough data exists (Section 9, F15).

**Agent loop.** Two mandatory steps are added:

- **Pre-flight.** Before executing, the loop loads the task record, its statement card, and the executable breaking cases of every confirmed obstruction tagged to the task family. The Referee runs the agent's planned method on those breaking cases. The plan must pass them or declare a scope restriction that excludes them.
- **Break report.** On failure, the agent must state the failing step as a standalone claim. The Referee then tries to falsify that claim on small instances. Only falsified break claims count as located breaks.

**Referee.** The Referee becomes a checker registry with five checker classes:

| Class | Meaning | Examples |
|---|---|---|
| X (exact) | Exact computation | Exact diagonalization, exact enumeration, exact symbolic identities |
| S (statistical) | Monte Carlo with pre-registered tolerance | Referee's own long runs with independent seeds, autocorrelation-corrected errors |
| F (formal) | Proof assistant check | Lean, restricted to finite-dimensional lemmas |
| K (known-value) | Frozen table of published exact or numeric values | Extracted offline, hashed, never visible to the agent |
| C (control contrast) | Known-answer pairs where the right answer differs | Gapped vs gapless |

Every checker must pass a **mutation test** before use: it must reject at least 3 deliberately wrong answers from a fixed mutation set (sign flips, factor-of-2 errors, wrong sector, wrong group). A checker that cannot fail is not a checker.

**Attempt Log.** The log remains append-only, with new fields: `chain_id`, `input_artifacts`, `output_artifacts`, `scale_coords {L, beta, N, d}`, `rung`, `checker_id`, `checker_version`, `regression_results`, `break_report`, `pending_until`.

**Evaluator.** The Evaluator runs offline and learns only from Referee verdicts. It computes:
- rung profiles,
- finite-stage flags,
- chain credit (Section 7),
- inventory audits,
- router weights within shares.

It never reads agent self-assessments as signal.

**Archive.** The Archive is still never loaded at runtime. Two offline products are extracted from it by humans or offline jobs:
- the K-class known-value tables, which live on the Referee side only;
- the literature-confirmed obstruction records (class P, Section 5).

These are system data, not archive material in the agent's context.

### 1.2 New components

| Component | What it is | Plugs into |
|---|---|---|
| Statement Registry | Every task's statement at a precision level from S0 to S3 (Section 3.3) | Referee and Gap Inventory |
| Gap Inventory | Task store with frozen grading methods (Section 3) | Router (task source) and Evaluator (audits) |
| Obstruction Library and Regression Suite | Confirmed obstructions with executable breaking cases (Section 5) | Agent-loop pre-flight and Router hard rule 2 |
| Probe Runner | Template for scaling probes, executed as P-type attempts (Section 4) | Agent loop and Referee |
| Machinery Bench | Fixed test suite every candidate tool must pass (Section 6) | Referee and Deck (kept machinery becomes R or M cards) |
| Artifact Store | IDs and lineage for every artifact | Attempt Log and Evaluator (chain credit) |
| Claims Gate | Output filter: only templated claims bound to log IDs may leave the system (Section 8) | Everything that speaks externally |

---

## 2. The ladder

### 2.1 Rungs

| Rung | Content | Checker classes | What a pass means |
|---|---|---|---|
| R0 finite exact | Small lattices, exact diagonalization, exact enumeration, finite groups (Z2, Z3), SU(2) truncations at tiny sizes | X | Correct on that instance |
| R1 finite structured | Larger lattices by Monte Carlo (SU(2), SU(3) Wilson action up to about 16⁴), duality maps, representation tasks, sector-resolved spectra | X for exact dualities, S otherwise | Correct on that instance within registered tolerance |
| R2-F falsifier | Scaling probes, numerical trends, control contrasts | S, C | Can remove labels and set finite-stage flags. **Can never certify.** |
| R2-U uniform bound | A proved statement whose constants are explicitly independent of L or a (stated per axis) | F, or symbolic constant audit plus X/S spot checks | Uniformity on the named axis is established |
| R3 proved neighbor | Reproduction of published results that reduce to a mechanical check | K, X, F | Card reaches known proved ground |
| R4 top | Clay claim | None | Hypotheses may be stated. Never scored, never counted. |

R2 is split because the trap in limit 3 lives exactly there. Numerical trends on feasible sizes can tell you a move fails. They cannot tell you a move survives.

R3 admits only tasks with a mechanical check. Examples:
- 2D Yang-Mills partition functions on closed surfaces via the Migdal heat-kernel formula (exact, checkable).
- Exact area-law Wilson loop values in 2D.
- Explicit strong-coupling bounds in the Osterwalder-Seiler style, with a stated range of β.
- Numerical verification of reflection positivity of the Wilson action on small lattices via transfer-matrix positivity.
- The 3D versus 4D U(1) contrast (gapped versus gapless photon), as a control.

A published result that cannot be reduced to such a check is not an R3 task. It becomes an ungradeable inventory piece.

### 2.2 Rung profile and tagging rule

A card does not carry one "highest rung" label. It carries a profile vector:

```
rung_profile:
  R0: {passed: 7, failed: 1, families: [Z2-ham, Z3-ham]}
  R1: {passed: 3, failed: 2, families: [SU2-MC]}
  R2F: {probes_survived: [L-axis to L=16], flags: [a-axis: finite-stage]}
  R2U: {axes_proved: []}
  R3: {passed: 1, failed: 0, tasks: [G-2DYM-sphere]}
  controls: {passed: [U1-3D-vs-4D], failed: []}
  regressions: {passed: [O-001], failed: []}
```

The single headline label used by the Router is:

> **label = the highest rung r such that** (a) the card passed at least 3 independent instances at r across at least 2 sizes or groups, (b) it passed every registered lower-rung instance in the same task family, (c) it passed all active controls for that family, (d) it has no failed regression in that family, and (e) for r of R2 or above, it has no unresolved finite-stage flag on the axis the task requires.

### 2.3 Earning and losing labels

- **Earning.** A label is earned only through Referee verdicts under a frozen checker version.
- **Losing.** A card is demoted immediately to the highest rung it still fully satisfies when any of the following happens:
  - a regression failure (a new obstruction whose breaking case it fails),
  - a finite-stage flag on a relevant axis,
  - a control failure,
  - a lower-rung failure in the same family.
- **Re-verification.** When a checker version changes, every label that depended on it is set to `pending` until re-verified.
- **History.** Labels are timestamped. Old labels stay in the log and are never overwritten.

---

## 3. The gap inventory as the task list

### 3.1 Record format

```yaml
id: G-017
version: 2                      # new version if statement or method changes; old version retired, not edited
title: "Gap of SU(2) transfer matrix uniform in L at strong coupling"
statement: "<S1+ precise statement; all quantifiers and parameters explicit>"
statement_level: S2             # S0 informal, S1 semi-formal, S2 executable instances, S3 formal
parent: G-004
children: []
depends_on: [G-009, G-012]
rung: R3
axes_required: [L]              # which uniformity axes a closure must establish
grading_method:
  checker_id: K-OS78-bound + X-transfer-small
  instances: [L=2..6, beta in {0.1, 0.3, 0.5}]
  pass_criterion: "stated beta0 and gap bound match K-table within 1e-6; X spot checks satisfy bound"
  known_pass_instance: <ref>    # method must be shown able to pass
  known_fail_instance: <ref>    # and able to fail (mutation)
  method_hash: 9f3a...          # frozen at creation
status: open                    # open | in_progress | split | closed | ungradeable | blocked | retired
closure_evidence: []            # attempt ids
linked_obstructions: [O-001]
gradeability_history: []        # timestamps of ungradeable -> gradeable conversions
decorative_flag: false
last_audit: attempt 0
origin: prior-analysis-45 | attempt <id> | obstruction <id>
```

### 3.2 Rules

**Adding.** A piece can be added only by:
- a logged attempt,
- a confirmed obstruction (which auto-generates a "bypass" or "machinery" piece), or
- an offline human audit.

The new piece must come with either a grading method that passes the admissibility test, or an explicit `ungradeable` status.

**Admissibility test for a grading method.** The method must:
- be executable by a registered checker,
- have a known-pass instance,
- have a known-fail instance.

A method that cannot fail is rejected.

**Frozen method.** The method hash is fixed at creation. Changing the method creates version n+1 and retires version n. This prevents moving the goalposts after an attempt fails.

**Splitting.**
- Allowed when every child has an admissible method or is explicitly ungradeable.
- The parent's status becomes `split`.
- The parent closes only when all children close **and** a composition child closes. The composition child is the claim that the children together give the parent, and it has its own method.
- If the composition is ungradeable, the parent stays at `split: children closed, composition ungradeable`. It is never reported as closed.
- Maximum depth is 4 below an original piece, which stops infinite decomposition into trivia.

**Closing.** A piece closes only on a Referee pass under its frozen method, recorded with attempt IDs and checker version.

**Ungradeable.**
- Applies when no registered checker can grade any stated closure criterion.
- Work on an ungradeable piece logs as `search`, never `progress`.
- Ungradeable pieces are re-reviewed every 25 attempts.
- **Converting a piece from ungradeable to gradeable** (a new admissible method accepted by the Referee) is a logged terminal event with credit. On this problem it is often the most valuable thing the system can produce.

**Blocked.** A piece whose every known approach fails a confirmed obstruction's regression. It is unblocked when a machinery card passes that regression.

**Retired.** Applies when a piece is shown unnecessary (another route avoids it) or false (a counterexample is found at some rung). It is kept in the log.

**Active cap.** At most 12 pieces are `in_progress` at once, chosen by the Router from those adjacent to closed or gradeable pieces.

**Decorative audit.** Every 50 attempts, the Evaluator flags any closed piece whose closure changed nothing downstream (no dependent piece became gradeable, unblocked, or closed). Decorative closures are reported separately and given zero weight in progress summaries.

### 3.3 Statement precision levels (limit 8)

| Level | Requirement |
|---|---|
| S0 | Words |
| S1 | Every quantity defined, quantifiers and their order explicit, parameters named. Example: "for all β ≥ β₁ and all L, there exists c > 0 such that…" |
| S2 | Executable: the statement generates concrete test instances the Referee can check |
| S3 | Formal (Lean) |

Requirements by rung:
- R2-U requires S3, or S2 plus a passed symbolic constant audit.
- R0 and R1 require S2.
- Formalization effort is capped at 10% of attempts and aimed only at finite-dimensional lemmas. Examples: positivity of the transfer matrix, convergence conditions of a specific polymer expansion, properties of a given block-spin map on a finite lattice. Formalizing the OS axioms is out of budget for the first 300 attempts.

---

## 4. Scaling probes

### 4.1 Procedure

1. **Pre-register** the following before any point is run:
   - the card,
   - the task family,
   - the axis (L, β, N, or d),
   - at least 5 points in geometric progression with ratio at least 1.4,
   - the quantity Q,
   - the reference source (exact, K-table, or the Referee's own Monte Carlo),
   - the tolerance,
   - the held-out point, which is always the largest scale.
2. **Run.** Each point is run with 3 independent seeds if stochastic. The held-out point is run last, after the fit on the first 4 is frozen.
3. **Record per point:** `Q_move`, `Q_ref`, the relative error e, the cost (wall-clock, memory), and, for bound-producing moves, the explicit constants C_i(L, β, N) in the bound.
4. **Record the break.** If one occurs, record s* (the first scale where e exceeds tolerance) and a break mode from a fixed vocabulary:
   - `divergence`
   - `constant_blowup`
   - `cost_blowup`
   - `degenerate_manifold`
   - `phase_crossing`
   - `sector_mixing`
   - `sign_problem`
   - `other:<text>` (counts as unclassified)

### 4.2 Gap-specific quantities

The gap needs two separate probes, because the problem is a double limit (limit 4).

**Volume probe (fixed β).**
- Points: L ∈ {4, 6, 8, 12, 16} for Monte Carlo; {2, 3, 4, 5, 6} in 2D or 3D for exact diagonalization where feasible.
- Record the lowest gap m(L) in the zero electric-flux sector (see obstruction O-001 below) and the product m(L)·L.
- Signatures:
  - Gapless: m·L is approximately constant (the 4D U(1) weak-coupling signature, m ≈ 2π/L).
  - Gapped: m(L) tends to a constant, with corrections decaying in L.

**Continuum probe (constant physics).**
- Increase β while choosing L so that L·m(β) stays approximately fixed. This is the step-scaling design from finite-size scaling practice.
- Record the ratio m / Λ_L(β), where the two-loop asymptotic-freedom scale is

  a·Λ_L = (b₀g²)^(−b₁/(2b₀²)) · exp(−1/(2b₀g²)),

  with b₀ = 11N/(48π²), b₁ = 34N²/(3(16π²)²), and g² = 2N/β.
- Asymptotic scaling predicts the ratio approaches a constant. Known scaling violations at accessible β (for example, SU(2) Wilson action at β around 2.3 to 2.6) are registered in the reference, so the probe grades the card against the Referee's measured trend, not against the asymptotic formula.

**Constant audit (for analytic moves).** The card's bound must be stated as Q ≥ f(L, β, N) with f explicit. The Referee computes the relevant limit symbolically (computer algebra) along the axis:
- L → ∞ at fixed β, and
- β → ∞ with physical volume fixed.

If f's lower bound goes to 0, or the bound's validity region excludes the limit (for example, "valid for β < β₀"), the audit fails on that axis.

### 4.3 Decision rule

Flags are set per axis. A card can be L-uniform and still finite-stage in a. Strong-coupling cluster expansions are exactly this: uniform in volume, valid only for β < β₀, so automatically finite-stage in the continuum direction.

**A card is marked finite-stage on axis X if any of the following holds:**

1. The held-out error satisfies e₅ > max(2·e₁, tol), **and** the Spearman correlation of e with s over the 5 points is at least 0.8.
2. The constant audit fails on X.
3. The card fails a control contrast on X. Example: it predicts a gap in 4D U(1) at weak coupling, or fails to distinguish m·L ≈ constant from m ≈ constant.

**Marked `survived to s₅`** if every e_i ≤ tol, the Spearman correlation is below 0.5, and the audit (if applicable) passes. This label means exactly "did not break up to s₅." It never means "limit-safe."

**Otherwise `inconclusive`.** The probe is extended once by 2 more points. If it is still inconclusive, it is labeled `inconclusive` permanently. For routing purposes, inconclusive is treated as not cleared for uniformity tasks on that axis.

**Exact-at-every-finite-stage moves.** Exact diagonalization, for example, has error 0 everywhere and is still useless in the limit. These moves cannot be cleared by error curves at all. They are cleared for a uniformity task only by the constant audit or by an R2-U proof. Their probe records cost growth, which is what actually breaks them.

---

## 5. The obstruction library

### 5.1 Record format

```yaml
id: O-001
name: "Topological-sector splitting"
statement: "Local estimates miss gaps set by tunneling between flux sectors of the degenerate ground manifold on the torus"
class: E                        # E executable breaking case | P literature-proved | H hypothesized
breaking_cases:
  - code_ref: cases/z2_torus.py
    params: {L: [2,3,4], coupling: magnetic-branch values}
    failure_signature: "estimate exceeds exact sector splitting by > 10x"
regime: "Z2 Hamiltonian lattice gauge theory, periodic, deconfined/magnetic branch"
affected_families: [Z2-ham, ZN-ham, any torus gap task]
affected_cards: [S-local-perturbative, S-variational-product]
evidence_attempts: [pilot-*]
cause_test:
  prediction: "Sector-resolved diagonalization recovers the gap; splitting shrinks roughly exponentially in L"
  result: pending
confirmation: unconfirmed       # unconfirmed | confirmed | refuted
generality: {instances: 10, sizes: 1, cards: 3}
literature_known: yes           # set offline; this is toric-code-type topological degeneracy
consumption_count: 0
redirects: []                   # attempts whose plan changed because of it
resolution: null                # machinery id that bypasses it, if any
spawned_tasks: [G-046 "define gap in zero flux sector", M-task "sector-resolved representation"]
```

### 5.2 Confirmation

An obstruction stays class H (hypothesis) until all three of the following hold:

1. **Reproduction.** The Referee reruns the breaking case from scratch, with new seeds and a fresh environment, and the failure signature recurs.
2. **Generality.** The same failure appears either in at least 2 distinct cards, or in 1 card at 3 or more sizes. Otherwise the record is a failure of one card, not an obstruction.
3. **Cause test.** The obstruction's statement makes a falsifiable prediction about an intervention, and the intervention works. For O-001: project onto Wilson-loop sector eigenspaces and diagonalize the effective splitting within the ground manifold. This should recover the exact gap, and the splitting should shrink with L.
   - Feasible sizes: 2×2, 3×3 (18 links, about 1,024 gauge-invariant states), 4×4 (32 links, about 131,000 states).
   - If the intervention does not fix it, the named cause is wrong and the record is refuted. The raw failure stays in the log.

**Class P (literature-proved obstructions)** are entered offline from the Archive with the theorem's hypotheses listed as structured fields. Examples:
- The Gribov ambiguity and Singer's no-global-continuous-gauge-fixing result.
- Elitzur's theorem.
- The massless photon in 4D compact U(1) at weak coupling (Guth; Fröhlich-Spencer).
- Triviality of φ⁴₄.
- Strong-coupling expansions having finite radius in β.

Where possible, each P record gets an executable proxy case. For example, the U(1) 4D proxy is the volume probe at weak coupling, which must show m·L ≈ constant.

### 5.3 Consumption (mandatory before work starts)

- **Regression suite.** Every confirmed class-E obstruction contributes its breaking cases to the family's regression suite. In pre-flight, the Referee runs the agent's planned method on these cases. They are finite and cheap; the cap is 5% of the attempt's compute.
- **Outcomes of pre-flight:**
  - **Pass:** proceed.
  - **Fail with declared scope restriction:** proceed, but the attempt's eligible claims are restricted to the excluded regime, and the restriction is written into the log.
  - **Fail without restriction:** the attempt is aborted and logged as `blocked_by O-xxx`. This is cheap and counts toward the obstruction's consumption count.
- **Class P consumption** is weaker, and I say so. The plan must name which registered hypothesis of the theorem it violates. The Referee checks only that a valid hypothesis ID is named and, where a proxy case exists, runs it. Section 9 (F11) covers why this is mostly ceremony.
- **Value is consumption, not existence.** An obstruction's value in chain scoring comes only from redirects and resolutions. A confirmed obstruction that blocks nothing in 100 attempts gets no further credit.

### 5.4 Reinterpreting the pilot obstruction

The Z2 magnetic-branch failure is real data. It is, however, almost certainly the topological ground-state degeneracy of Z2 gauge theory on a torus, the toric-code physics. That is known in the literature. On a 2×2 lattice it is also inseparable from extreme finite-size effects.

It is still useful, for two reasons:
- It is a correct regression test against local-estimate moves.
- It forces a definitional decision that matters for Yang-Mills on a torus: **the gap must be measured within a specified flux sector.** In the confined phase, electric flux sectors cost energy that grows with L (string tension times L), and treating them as part of the spectrum would contaminate the gap.

So O-001 spawns statement task G-046: fix the gap definition on the torus.

It must be logged as `literature_known: yes`. It may not be described as a discovery.

---

## 6. The machinery-invention track

### 6.1 What the system can and cannot do here

The system will not invent Balaban-scale machinery in a few hundred attempts, and the design does not pretend it will. Two things are realistic and checkable:

- **(a) Representation search.** Find representations in which a confirmed obstruction's breaking case becomes tractable.
- **(b) Specification.** Turn "the missing machinery" into precise, gradeable inventory pieces, by stating what a tool would have to deliver, with which constants, on which axes.

Job (b) directly attacks limit 2: when the frame of "choosing among known moves" is wrong, the system's output is a sharper statement of what is missing.

### 6.2 How moves get aimed at tools

- **Obstructions spawn machinery tasks.** Every confirmed obstruction auto-generates a task of the form: "build a representation in which breaking case B becomes solvable by card family F, or in which the constants in bound K become uniform on axis X."
- **Registered representation families.** The registry holds 12 families:
  1. dualities (Wegner, Kramers-Wannier type),
  2. change of variables,
  3. gauge fixings (axial, temporal, Coulomb with Gribov handling, maximal tree),
  4. loop and Wilson-loop variables with lattice master loop equations,
  5. gradient-flow-smoothed observables,
  6. stochastic quantization (Langevin),
  7. block-spin renormalization-group maps,
  8. polymer and cluster expansions,
  9. random-surface or string representations,
  10. sector-resolved Hilbert spaces,
  11. transfer-matrix and reflection-positivity constructions,
  12. coupling-constant or large-N expansions.

  The agent may propose a 13th family, but it enters the registry only after passing test T1 (below).
- **Budget.** 15% of attempts, of which at most half go to any single family.

### 6.3 Machinery card format

```yaml
id: M-003
name: "Sector-resolved effective Hamiltonian for torus gauge theories"
family: sector-resolved
definitions: <code and math: objects, data types>
encoder: <map from standard lattice formulation>
decoder: <map back to standard observables>
claimed_properties:            # each must be a testable statement with checker id
  - {claim: "round-trip preserves spectrum on R0 instances", checker: X-ed}
  - {claim: "splitting computable at cost poly(L)", checker: X-cost}
interface: {computes: [gap in sector s], bounds: []}
scale_signature: {L: "cost ~ ...; error ~ ...", beta: "...", N: "..."}
status: candidate               # candidate | parked | kept | retired
parked_since: null
tests: {T1: pending, T2: pending, T3: pending, T4: pending}
```

### 6.4 Keep test

Status rules:
- **Kept:** passes all four tests below.
- **Parked:** passes T1 only. It expires to `retired` after 40 attempts with no further test passed.
- **Retired:** removed from the active deck. Retired cards stay in the log.

The four tests:

| Test | Requirement | Purpose |
|---|---|---|
| T1 Faithfulness | Round-trip on at least 3 R0 instances reproduces exact observables under an X checker | Not wrong |
| T2 Reach | A machinery-enabled attempt passes a breaking case or R1/R3 task on which **every** current deck card fails | Not a relabeling; does something new |
| T3 Discrimination | Correct answer on at least one control pair (gapped vs gapless, confined vs deconfined) | Not a gap-everywhere generator |
| T4 Scale signature | Survives a scaling probe on at least one axis with constants exposed, or proves uniformity on one axis at R2-U | Not purely finite-stage |

T4 is the guard against limit 3 inside the machinery track. Without it, the track selects tools that are good on toys, which is the trap itself.

A kept machinery card becomes an R- or M-type deck card, with its own rung profile starting empty.

---

## 7. Chain scoring

### 7.1 Why the obvious version fails

Back-propagating reward from final success has no signal here. There are zero top-level successes and there may never be any. Credit must flow from intermediate graded events that the Referee actually produces.

### 7.2 Terminal events and values

| Terminal event | Value |
|---|---|
| R0 closure | 1 |
| R1 closure | 2 |
| R3 closure | 4 |
| R2-U closure (per axis) | 8 |
| Finite-stage flag correctly set (confirmed by probe) | 1 |
| Confirmed obstruction | 3 |
| Ungradeable converted to gradeable | 3 |
| Machinery kept | 5 |
| Obstruction resolved (machinery passes its regression) | 6 |

These weights are arbitrary. Section 7.5 handles the consequence.

### 7.3 Credit computation, from logged data only

1. **Build the artifact DAG.** Every attempt declares input and output artifact IDs, and the Artifact Store records lineage. A chain is the set of attempts upstream of a terminal event.
2. **Assign necessity for each upstream attempt A of terminal event T:**
   - **1.0** if verified by ablation. Replay the downstream portion from the stored snapshot with A's output artifact replaced by a null or placebo artifact, run k = 3 times. At most 1 of 3 replays reaches T.
   - **0.0** if ablation shows A was not needed: at least 2 of 3 replays reach T without it.
   - **0.3** if A is declared as an input but not yet ablated. This is deliberately low so that declaring inputs cannot be gamed.
3. **Credit:** credit(A) = Σ over T of value(T) × necessity(A, T) / (number of attempts with necessity 1.0 for T).

   Sharing the value prevents long chains from inflating total credit.
4. **Pending window.** An attempt whose own task failed but which produced artifacts is `pending` for 30 attempts, or until its artifacts go unused for 30 consecutive attempts. Pending attempts are **excluded** from card failure rates.

   This is the mechanism that stops punishing correct early moves. An early reframing that fails its own task but whose representation is later consumed is never counted as a failure.
5. **Card score.** Mean credit per use, shrunk toward the deck mean with a weak prior (equivalent to 5 pseudo-uses). It is reported with an 80% interval. Within shares, the Router uses Thompson sampling on these posteriors.

### 7.4 Ablation budget

Ablations cost attempts. Limits:
- 5% of all attempts.
- Prioritized for chains ending in events worth 4 or more.
- Prioritized for upstream attempts whose card is a candidate for promotion or demotion.

### 7.5 Weight sensitivity

The Evaluator computes card rankings under three weight vectors:
- the table above,
- all values equal to 1,
- closures only (obstructions and gradeability set to 0).

Only ranking differences stable across all three are used to change Router weights or reported.

---

## 8. Claims discipline

### 8.1 The Claims Gate

Every outbound statement is generated from a template bound to log IDs. Free-text claims about results are blocked.

### 8.2 Permitted claims

| Evidence | Permitted claim template |
|---|---|
| R0 or R1 closure | "Card C solved task T (rung R, checker K v.n) in k of n attempts." |
| Probe survived | "Card C did not break on axis X up to s = s₅ (error ≤ tol). This is not evidence it survives the limit." |
| Finite-stage flag | "Card C is finite-stage on axis X (break mode M at s*)." |
| R3 closure | "Reproduced [result ID] under checker K." Add "(literature-known)" always. |
| R2-U closure | "Proved bound B uniform in X, checked by F or symbolic audit (statement level S)." |
| Obstruction | "Confirmed obstruction O (reproduced, general across n instances, cause test passed). Literature-known: yes/no." |
| Gradeability gain | "Piece G now has an admissible grading method M." |
| Arm comparison | "Arm A vs B on n paired tasks: difference d, [interval], pre-registered test result." Only if the test was registered before running. |

### 8.3 Never permitted, at any stage

- That the mass gap exists, is proved, or is "supported by evidence" from any finite-lattice computation.
- Any percentage of progress toward the Clay problem, including "x of 45 pieces closed" presented as a fraction of a solution.
- That a move "works for Yang-Mills." Only rung-and-axis-specific claims are allowed.
- "Discovered" or "novel" for anything not cleared by an offline human literature check. Default is `literature_known: unchecked`.
- Superiority of the deck over baseline from non-pre-registered or underpowered comparisons.
- A numerical lattice gap described as a continuum gap or as a gap "in the limit."
- Any statement graded by the agent itself.

---

## 9. The first 100 attempts

General rules for this block:
- No attempts are spent on R4.
- Router learning across shares is off.
- Allocation is fixed by the plan below.

### Block A: attempts 1 to 8. Repair the evidence base.

- **Attempts 1–2.** Audit the pilot's placebo arm.
  - Baseline solving 13 of 24 while placebo solved 0 of 24 means the placebo was not a placebo. A real placebo (cards of matched length and format with generic or shuffled content) should land near baseline.
  - Rebuild the placebo and rerun it on 6 pilot tasks to confirm it scores near baseline.
- **Attempts 3–6.** Confirm or refute O-001.
  - Reproduce at 2×2 with a fresh environment.
  - Run 3×3 and 4×4.
  - Run the sector-resolved cause test.
- **Attempts 7–8.** Mutation-test the Z2 exact-diagonalization checker and the first SU(2) Monte Carlo checker.

**Decision informed.** Is the referee stack trustworthy? Is O-001 a confirmed class-E obstruction (expected: yes, literature-known)? Is the placebo valid? If the placebo cannot be made to land near baseline, every arm comparison is postponed.

### Block B: attempts 9 to 38. Arm comparison at R0 and R1.

- 10 tasks × 3 arms (baseline, Heureka deck, rebuilt placebo) = 30 attempts, paired by task.
- Tasks:
  - 4 at R0: Z2 and Z3 Hamiltonian spectra in 2D and 3D, sector-resolved.
  - 3 at R1: SU(2) Wilson-action plaquette and string-tension estimates on 8⁴ and 12⁴, graded by Referee Monte Carlo.
  - 3 control tasks: classify gapped vs gapless for 3D U(1) vs 4D U(1) at weak coupling from volume-scaling data.

**Decision informed.** Pre-registered rule:
- If deck minus placebo is 4 or more tasks of 10, the deck has a detectable effect at this rung.
- If 1 or fewer, the deck is treated as unproven at R0 and R1, and future comparisons use larger paired sets.

With 10 paired tasks only very large effects are detectable, and that is stated up front. The top 3 cards used by the deck arm in winning attempts are carried to Block C.

### Block C: attempts 39 to 53. Scaling probes.

- 3 cards × 5 probe points = 15 attempts.
- Per card:
  - one volume probe at fixed β (SU(2), L ∈ {4, 6, 8, 12, 16}), with m·L recorded alongside m;
  - for any analytic card, the constant audit, which costs no attempts if the card's bound is already explicit.
- One of the three probes runs on 4D U(1) at weak coupling as a control. A card that reports a saturating gap there is flagged.

**Decision informed.** Finite-stage flags per axis. Which cards are cleared to attempt L-uniformity tasks at R2-U. Expected outcome: most cards end `inconclusive` or `finite-stage`. That is a correct and useful result.

### Block D: attempts 54 to 68. R3 reproduction.

15 attempts on 5 tasks × 3 attempts each (deck arm only; the baseline comparison was done in Block B):

1. 2D SU(2) Yang-Mills partition function on the sphere and torus via the heat-kernel formula, graded by K plus X.
2. Exact 2D Wilson-loop area law and string tension, graded by K.
3. Explicit strong-coupling gap bound with a stated β₀ for the SU(2) Wilson action, Osterwalder-Seiler style, graded by K plus X spot checks on small transfer matrices.
4. Reflection-positivity check of the Wilson action on a small lattice, graded by X.
5. Leading strong-coupling series coefficients for the plaquette expectation, graded by K.

**Decision informed.** Does the deck reach proved neighbor ground? Task 3 also delivers the system's first rigorous L-uniform, a-finite-stage card. That is the canonical example of the double-limit trap, now recorded with both flags.

### Block E: attempts 69 to 83. Machinery track.

3 candidates × 5 attempts:

- **M-a: sector-resolved representation.** Target: O-001. T2 = solve the magnetic-branch gap at 2×2, 3×3, and 4×4, where all local cards failed.
- **M-b: lattice master loop equations in Wilson-loop variables.** T1 on 2D exact values. T3 = distinguish area law from perimeter law in a 3D Z2 control at both couplings.
- **M-c: one-step block-spin map with explicit constants for 2D and 3D abelian models.** T4 = constant audit on the L axis.

**Decision informed.** Which machinery is kept, parked, or retired. Expected: M-a kept (it is close to known physics), M-b parked, M-c parked or retired. If none passes T1, the track's family registry is wrong and is reviewed offline.

### Block F: attempts 84 to 95. Gap inventory frontier.

- 6 pieces × 2 attempts. The pieces are those from the original 45 judged closest to the gradeable boundary by the offline audit.
- The goal for each is either closure or conversion from ungradeable to gradeable.
- One of the six is G-046 (gap definition in the zero flux sector), taken to S2.
- One is a finite-dimensional lemma attempted in Lean, so that a failed proof yields a machine-located break: a goal state rather than a narrative.

**Decision informed.** Whether the inventory's decomposition is usable. If 0 of 6 pieces gain gradeability or close, the 45-piece decomposition is sent to offline re-audit before more inventory work is routed.

### Block G: attempts 96 to 100. Chain credit calibration.

- 5 ablation replays on the longest chains ending in events worth 4 or more. These will likely be the Block D task 3 chain and the M-a chain.

**Decision informed.** Whether the necessity estimates are stable. If replicate replays disagree in more than half the cases, chain credit is not used for Router weights until k is raised to 5.

**Block totals:** 8 + 30 + 15 + 15 + 15 + 12 + 5 = 100.

---

## 10. How the design meets each limit

| Limit | Main counter | Honest residual |
|---|---|---|
| 1 No top checker | R4 is never scored; progress is measured at R0–R3 and in gradeability gains | Nothing measures closeness to the top |
| 2 Machinery may not exist | Obstruction-spawned machinery tasks, representation registry, specification of missing tools as gradeable pieces | Real new machinery may show no value at testable scales |
| 3 Toys mislead | R2-F is falsifier-only, per-axis finite-stage flags, controls, T4 | No control exists with a known 4D continuum non-abelian answer |
| 4 Double limit | Separate volume and constant-physics probes, per-axis flags, constant audits | Sizes reachable by Monte Carlo are far from the regime that decides the problem |
| 5 Denominator | Log every attempt, including pre-flight blocks; shrinkage priors; honest intervals | 100 attempts give wide intervals; the historical denominator is still empty |
| 6 Credit over chains | Artifact DAG, ablation necessity, pending window | Ablation is noisy with stochastic agents |
| 7 Failures as information | Break reports must be falsified to count; Lean goal states for finite lemmas; obstructions as regressions | Informal proof breaks remain poorly localized |
| 8 Formalization | Statement levels S0–S3, S1 required for any task, Lean only for finite lemmas, capped representation registry | Continuum statements stay at S1 |

---

## 11. Fake counters

The test applied to each counter: would this, in practice, change what the system does or what it may claim, in the direction of truth? Or does it only sound like rigor?

### Counters in the existing design

**F1. Rung 2 "trends graded on held-out sizes or couplings" as progress evidence. Fake as stated.**
- *Why it fails.* The known trap is gap-like behavior at every finite stage that does not survive the limit. Held-out points are still finite stages inside the feasible range. A trend that holds out to L = 16 says nothing about L → ∞, and nothing at all about a → 0, where the relevant scales move exponentially in β. Scoring trend success as rung-2 progress rewards exactly the moves that fall into the trap. Concrete case: 4D U(1) shows a finite gap on every finite torus.
- *Replace with.* R2-F, which is falsifier-only: it can set flags and remove labels, never award them. Positive standing at R2 comes only from R2-U, a proved uniform bound on a named axis.

**F2. "A move carries the label of the highest rung where a checker graded it." Fake and actively harmful.**
- *Why it fails.* It rewards rung-shopping. A card that fails 9 of 10 R0 instances but passes one R3 reproduction gets labeled R3. The label hides lower-rung failures, says nothing about which axis the card handles, and gives the Router a single number that misrepresents the card.
- *Replace with.* The rung profile vector plus the conjunctive label rule in Section 2.2: highest rung fully satisfied, including all lower-rung family instances, controls, and regressions.

**F3. Rung 3 "neighboring proved ground used as a checker made of published mathematics." Partly fake.**
- *Why it fails.* A paper is not executable. Unless the result reduces to a number, an exact formula, or a formal statement, "checking against the literature" means the agent or a model reading the paper and deciding whether the attempt matches. That is self-grading with extra steps.
- *Keep.* Only reproductions that reduce to K, X, or F checkers. Everything else becomes an ungradeable inventory piece.

**F4. Gap inventory shrinkage as a progress measure. Fake as a metric; real as a task list.**
- *Why it fails.* Pieces near the bottom are gradeable and pieces near the top are not, so shrinkage will come almost entirely from easy pieces. "The inventory shrinks only when a piece closes" is a good integrity rule, but the count of closed pieces will be read as progress, and it is mostly not progress. The number 45 also comes from a prior analysis: it is a hypothesis about decomposition, not a fact. And "work on ungradeable pieces logs as search" does nothing to stop a decomposition that is simply wrong.
- *Replace with.*
  - frozen grading methods with versioning,
  - the admissibility test (a method must be able to fail),
  - the decorative-closure audit,
  - gradeability conversion as the headline inventory metric,
  - a re-audit trigger if the frontier yields nothing (Block F decision).
  - Inventory counts are never reported as fractions.

**F5. Scaling probes as "a move whose error grows toward the limit is marked finite-stage." Half-fake.**
- *Why it fails.* It catches only failures visible at feasible sizes. It cannot flag moves that are exact at every finite stage (exact diagonalization, full transfer-matrix computation), whose failure is cost, not error. It has no notion of axis, so it cannot express the most important fact about strong-coupling methods: uniform in L, finite-stage in a. Without a pre-registered decision rule, "error grows" becomes a judgment call on noisy curves.
- *Replace with.*
  - per-axis flags,
  - pre-registered points and held-out point,
  - an explicit Spearman-plus-ratio rule,
  - the symbolic constant audit for analytic moves,
  - mandatory control contrasts,
  - "survived to s₅" as the strongest positive wording.

**F6. Obstruction records "equal in standing to solved tasks." Fake as an incentive.**
- *Why it fails.* Naming a failure is cheap, and every failed attempt can be relabeled as an obstruction. With equal standing, the system can manufacture "progress" by producing obstruction records, and the library fills with unconfirmed, overlapping, one-card failures.
- *Replace with.*
  - the three-part confirmation (reproduction, generality, cause test),
  - value assigned only through consumption (redirects) and resolution,
  - executable breaking cases as the binding form.

**F7. The pilot results as evidence. Not a counter, but the evidence base the counters stand on, and it is weaker than presented.**
- 14 vs 13 of 24 is a one-task difference. No test at this sample size distinguishes it from zero. It must not be cited as the scripted strategy beating baseline.
- Placebo at 0 of 24 while baseline scores 13 means the placebo was sabotaged, not inert. It therefore controls for nothing.
- 0 of 10 for every arm on the magnetic branch shows the task family was beyond all arms. It tests task design, not moves.
- The "first recorded gauge obstruction" is very likely textbook topological degeneracy on a 2×2 torus.
- *Replace with.* Block A repairs all four before any further arm comparison.

**F8. Chain scoring by back-propagating terminal reward (in any form: discounted return, TD, eligibility traces from top success). Fake here.**
- *Why it fails.* The terminal reward is always zero at R4. There is nothing to propagate. Variants that propagate from "partial success" smuggle in self-graded partial credit.
- *Replace with.* Referee-graded intermediate terminal events, ablation-verified necessity, the pending window, and weight-sensitivity checks.

**F9. The machinery track as "aim moves at building new tools rather than solving directly." Largely fake as usually specified.**
- *Why it fails.* If a candidate tool is judged by its description, that is self-grading. If it is judged by re-deriving known toy results, the track selects tools that work on toys, which is the trap from limit 3 moved into a new place. The machinery that matters (multi-scale renormalization-group control with uniform constants) is enormous and shows no payoff at small scale, so no short test detects its value.
- *What remains real.* Representation search against confirmed obstructions, with T2 (reach where all cards fail) and T4 (scale signature), plus turning missing machinery into gradeable specifications.
- *Cut.* Open-ended "invent new mathematics" attempts. They are capped inside the 15% share and expire when parked.
- *Admission.* My own T1–T4 test still favors small-scale tools. It reduces the problem; it does not solve it.

**F10. "Failed proof attempts are the main information source" implemented as agent-written failure narratives. Fake unless mechanized.**
- *Why it fails.* The agent's account of where its proof broke is self-assessment. It will often name the wrong step, and the log fills with confident misdiagnoses.
- *Replace with.*
  - break claims that count only when the Referee falsifies the stated failing step on small instances,
  - Lean goal states for finite lemmas.
  - Unfalsified break narratives are logged but carry no weight.

### My own proposals that are fully or partly fake

**F11. Class-P obstruction consumption (naming which hypothesis of a no-go theorem the plan violates). Mostly ceremony.**
- *Why it fails.* The Referee can check only that a valid hypothesis ID was named, not that the plan truly escapes the theorem. An agent will learn to name a plausible hypothesis every time. Example: claiming to avoid Gribov issues "because the method is gauge-invariant" while quietly using a gauge-fixed intermediate step.
- *Keep it only as.* A forced reading checklist, at near-zero cost.
- *Binding force* comes only from executable proxy cases. Effort goes into building proxies, not into the checklist.

**F12. Ablation replay with a stochastic agent at k = 3. Partly fake.**
- *Why it fails.* At k = 3, necessity is detectable only when it is near-total. Moderate contributions read as noise. Replays can also differ from originals because of agent variance unrelated to the ablated artifact.
- *Mitigations.* Ablate only high-value chains, raise k to 5 where replicates disagree (Block G decision), and treat necessity values as coarse (0, 0.3, 1), never finer.

**F13. Terminal event weights. Arbitrary.**
- The weights in Section 7.2 are my judgment, not data.
- *Guard.* Only rankings stable across three weight vectors are used. If nothing is stable, the honest output is "no card ranking yet."

**F14. Known-answer controls (4D vs 3D U(1), φ⁴₄ triviality). Real for one axis, fake for the other.**
- *Where it works.* Volume probes at fixed lattice spacing distinguish gapped from gapless, because m·L ≈ constant is measurable.
- *Where it fails.* No control exists whose answer is known for the 4D continuum non-abelian limit, because that is the open problem. φ⁴₄ triviality is a control for "construction moves must not produce a nontrivial φ⁴₄," but that is a different theory and a different failure mode.
- *Consequence.* Controls protect the L axis well and the a axis only weakly. I keep them and do not claim more.

**F15. Statistical card learning in the first 100 attempts. Fake.**
- *Why it fails.* About 10 to 30 graded uses per card cannot rank cards, except for effects of tens of percentage points. A learning Router at this scale chases noise and looks adaptive.
- *Replace with.* Fixed allocation and shares in the first 100 attempts. Learning only within shares, and only after enough uses that the 80% intervals separate.

**F16. Router priors from history for this problem. Fake.**
- *Why it fails.* The historical denominator for Yang-Mills is essentially empty (limit 5). Any "learned prior" for Yang-Mills-specific moves is a guess wearing a number.
- *Replace with.* Priors transferred only from neighbor theories with an explicit discount, used only at R0 and R1, and replaced by Yang-Mills data as soon as it exists. At R2-U and above, the prior is flat and labeled as such.

**F17. The active cap of 12 pieces and the depth limit of 4 on splits. Arbitrary but not fake.**
- These are numbers chosen to prevent sprawl, not derived.
- I keep them because the failure they prevent (decomposition into hundreds of trivial pieces) is real and cheap to prevent. They should be revisited after 300 attempts.

---

## 12. Summary of commitments

- **Six card types**, each with a scale signature.
- **Five checker classes**, all mutation-tested.
- **R2 split** into falsifier-only and proved-uniform.
- **Per-axis finite-stage flags** with a pre-registered decision rule and constant audits.
- **Inventory pieces with frozen, falsifiable grading methods**, with gradeability conversion as the headline metric.
- **Obstructions confirmed by reproduction, generality, and cause test**, consumed as executable regressions in pre-flight.
- **Machinery kept only if** it is faithful, reaches where all cards fail, discriminates a control, and has a scale signature.
- **Chain credit** from ablation-verified necessity on Referee-graded intermediate events, with a 30-attempt pending window.
- **First 100 attempts:** repair the pilot, run a paired arm comparison, probe, reproduce proved ground, test three machinery candidates, work the inventory frontier, and calibrate ablation. Zero attempts on the top claim.
- **A Claims Gate** that makes it impossible to say anything about the mass gap itself.
