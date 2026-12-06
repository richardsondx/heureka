# Heureka-YM: System Design for Yang-Mills-Class Open Problems

Yang-Mills mass gap is not a harder version of finite-lattice problem solving. Its core obstruction is the **UV-to-IR crossover**: weak-coupling asymptotic freedom ($g(a) \to 0$ as $a \to 0$) must connect smoothly to strong-coupling confinement and a mass gap ($g(L)$ large as $L \to \infty$) in 4D non-abelian gauge theory, while preserving Osterwalder–Schrader (OS) reflection positivity and gauge invariance simultaneously.

A discovery system that treats toy models as direct proxies, relies on prose verification, or optimizes per-attempt win rates will actively steer into known traps. Below is a concrete redesign of Heureka built around its existing seven-component architecture.

---

## 1. Architecture & Component Integration

The existing seven-component spine remains intact; each component is upgraded to handle uncheckable top claims, long chains, and machinery synthesis without letting the agent grade itself.

1. **Move Deck (Split into Tactic Cards + Machinery Cards)**
   - **Tactic Cards**: Executable discovery moves that transform a problem state (e.g., character expansion, Perron–Frobenius bound, cluster expansion, small/large-field split).
   - **Machinery Cards**: Verified user- or agent-invented tools/representations (e.g., dual maps, blocking transforms, Lyapunov functionals) promoted from the Machinery Track.
   - Every card carries a Referee-assigned tuple: `(max_rung, regime_scope, status, obstruction_exclusions)`.

2. **Numeric Router (Stratified Portfolio + Regime-Conditioned Weights)**
   - Takes `(gap_id, state_signature, active_obstructions)` and outputs ranked Move Cards.
   - Masks out any card convicted of hitting an active `CONFIRMED` obstruction in the current regime unless paired with a Machinery Card targeting that obstruction.
   - Splits routing budget into three explicit strata rather than pure exploitation: **50% exploitation** (highest offline-verified credit in-regime), **30% machinery/obstruction targeting**, **20% cold-start exploration** (Beta-Binomial UCB/Thompson sampling to counter the denominator problem).

3. **Runtime Agent Loop (Artifact-Only Workspace)**
   - Runs bounded move chains (depth cap $D=8$ on Rungs 0–1; $D=20$ on Rungs 2–3) in a sandboxed workspace.
   - Every step must emit a **machine-checkable artifact** (executable code, symbolic inequality, transfer matrix, or formal proof state). Pure prose steps are rejected by the harness and never sent to the Referee.

4. **External Referee (Three Deterministic Engines + Obstruction Harness)**
   - **Engine N (Numerical/Exact)**: Exact diagonalization, transfer matrices, and rigorous interval arithmetic (e.g., Arb/FLINT) for finite systems and exact error enclosures.
   - **Engine S (Symbolic/Adversarial)**: CAS algebraic verification (SymPy/Sage), sum-of-squares/SDP inequality certification, and an **Adversarial Falsifier** (randomized + boundary + grid search trying to break claimed inequalities, gauge invariance, or positivity).
   - **Engine F (Formal Proof Kernel)**: Lean 4 kernel checking formalized algebraic/combinatorial definitions, OS positivity lemmas, and proof skeletons. Zero LLM or human grading.
   - **Obstruction Regression Harness**: Runs all relevant `CONFIRMED` obstructions as mandatory pre-flight unit tests before any candidate can receive a `PASS`.

5. **Attempt Log (Append-Only Trajectory Store)**
   - Stores every attempt as a structured trajectory tree: `(attempt_id, arm, gap_id, rung, state_hashes[], move_ids[], step_milestones[], referee_engine, referee_verdict, witness_artifact_hash, compute_cost)`.
   - Ungradeable work is logged with `grade_status = "SEARCH_ONLY"` and strictly isolated from Evaluator inputs.

6. **Offline Evaluator (Referee-Graded Only)**
   - Reads only Attempt Log rows with deterministic Referee verdicts (`PASS`, `FAIL`, `HIT_OBSTRUCTION`, `INVARIANT_VIOLATION`).
   - Runs four batch jobs: (a) Rung promotion/demotion, (b) Scaling Probe analysis, (c) Milestone-Factored Chain Credit + Replay Ablation, (d) Router stratum weight updates.

7. **Archive (Strictly Offline)**
   - Stores literature proofs, failed historical attempts (Gribov copies, Balaban steps, Osterwalder–Seiler cluster expansions, Migdal–Kadanoff failures). Never loaded at runtime. Used offline by curators to seed Gap Inventory branches, Adversarial Falsifier test suites, and unverified (`Rung -1`) candidate Move Cards.

---

## 2. The Ladder of Checkable Subproblems

Every rung below the top must have a deterministic mechanical Referee. The ladder is redesigned to prevent numerical toy overfitting from leaking upward.

| Rung | Name | Concrete Scope | Mechanical Referee | What Passing Proves |
| :--- | :--- | :--- | :--- | :--- |
| **0** | **Toy Exact** | Finite lattices ($2\times 2, 2^3$), discrete abelian/small groups ($\mathbb{Z}_2, \mathbb{Z}_3$), exact small truncations | Engine N (exact spectrum to $10^{-12}$) | Algebraic sanity, exact gauge invariance, absence of elementary bugs |
| **1** | **Non-Abelian & Dual Exact** | Finite non-abelian groups ($S_3, D_4, A_4, 2O$), truncated $SU(2)/SU(3)$ plaquette chains, exact dualities, finite-graph OS reflection positivity | Engine N + Engine S (exact spectrum, Gram/transfer positivity) | Survives non-commuting Gauss law, non-abelian character fusion, OS positivity on finite graphs |
| **2** | **Parametric Uniform Bounds** | *Analytic* inequalities valid uniformly over families: e.g., $L$-independent strong-coupling gap bounds $\Delta(L,g) \ge c(g) > 0$, 1-step UV RG stability bounds in a box, transfer-matrix spectral inequalities | Engine S (symbolic/SOS check + Adversarial Falsifier across parameter sweeps) + Engine N (interval arithmetic) | Method produces uniform, scale-tracked mathematical bounds rather than fixed-lattice numbers |
| **3** | **Mechanized Neighboring Theorems** | Complete formal proofs of *proved* neighboring results: 2D pure YM exact gap/area law, 1D/2D Ising-$\mathbb{Z}_2$ duality, discrete OS reconstruction lemmas, finite-lattice strong-coupling cluster convergence | Engine F (Lean 4 kernel, zero `sorry`, explicit axiom list) | Proof machinery constructs complete, gap-free deductive chains on gauge-theoretic structures |
| **4A** | **Formalized Frontier Lemmas** | Unproved 4D continuum/crossover bridge lemmas stated as exact Lean 4 signatures (or checkable Rung 2 inequality reductions) | Engine F (if a proof compiles, it is a genuine `PASS`) | Closes an actual formalized sub-obligation of the target problem |
| **4B** | **Ungradeable Frontier** | Informal conjectures, full-architecture proposals, unformalized Clay claim steps | **NONE** (`SEARCH_ONLY`, never scored) | Nothing; logged strictly as hypothesis generation |

### Rung-Tagging Rules (Earning and Losing Labels)

- **Earning Rung $k$ ($k \in \{0,1,2,3\}$)**: A Move Card earns tag `R(k)` (scoped to its tested `regime_scope`, e.g., `{non_abelian, strong_g}`) only when all three hold:
  1. Appears in Referee-verified `PASS` trajectories on at least **3 distinct tasks** at Rung $k$, spanning at least **2 distinct gauge groups or geometries**.
  2. **Passes Replay Ablation**: Removing or replacing the card with a baseline breaks the `PASS` on at least **2 of those 3 tasks** (blocks hitchhiker moves).
  3. **Zero Obstruction Hits**: Passes all `CONFIRMED` obstructions active at Rung $\le k$ in its claimed regime.
- **Losing / Demoting a Tag**: Automatic upon any of the following Referee events:
  1. Scaling Probe triggers `FINITE_STAGE` or `ABELIAN_ONLY` (downgrades to `R0`/`R1` or restricts `regime_scope`).
  2. Any `INVARIANT_VIOLATION` (breaks gauge invariance or OS reflection positivity when claimed to preserve them) strips the Rung tag immediately (`status = DEMOTED`).
  3. Adversarial Falsifier finds a counterexample to a Rung 2 bound produced by the card.
- Demoted cards are never deleted; their `regime_scope` is narrowed and the breaking witness is appended to the Attempt Log.

---

## 3. The Gap Inventory as the Task List

Instead of a flat 45-item checklist (which assumes one fixed proof path), the Gap Inventory is a **typed AND/OR dependency graph** supporting competing proof programs (e.g., Balaban RG, stochastic quantization, loop-space Schwinger–Dyson, dual-string representations).

### Exact Record Format

```json
{
  "gap_id": "GAP-019",
  "title": "OS-positivity-preserving block-spin map for 4D SU(2) at weak coupling",
  "program_branch": "RG_BlockSpin",
  "rung": "2",
  "formal_statement": "forall g in (0, g0), L >= 4, lambda_min(M_OS(T_b(S_g))) >= 0",
  "depends_on": ["GAP-011", "GAP-014"],
  "alternative_to": ["GAP-031"],
  "grading_spec": {
    "referee_engine": "S",
    "verifier_script_hash": "sha256:9f84c2...",
    "acceptance_predicate": "no_counterexample_in_10k_adversarial_probes AND symbolic_positivity_cert == true"
  },
  "status": "OPEN",
  "active_obstructions": ["OBS-004"],
  "closure_evidence": null,
  "split_lineage": {
    "parent_id": "GAP-007",
    "composition_proof_hash": "sha256:3a11e0..."
  }
}
```

Allowed `status` values: `OPEN | IN_PROGRESS | BLOCKED_BY_OBSTRUCTION | CLOSED | WAIVED_BY_ALT | UNGRADEABLE`.

### Lifecycle Rules

- **Adding**: Offline curators or Rung 4B search runs may propose a new node only by attaching it as an `AND`-child (`depends_on`) or `OR`-sibling (`alternative_to`) of an existing node. If no executable `grading_spec` is supplied, it is automatically forced to `rung: "4B"`, `status: "UNGRADEABLE"`.
- **Splitting (Anti-Gaming Rule)**: A gap $G$ may be split into $\{G_1, \dots, G_m\}$ only when:
  - On Rung 3/4A: Engine F verifies a **composition skeleton** (`G_1 ∧ ... ∧ G_m → G`) before the split is committed.
  - On Rungs 0–2: Closing child nodes does *not* increment top-level progress counters until parent $G$ itself passes its verifier.
- **Closing**: `status` transitions to `CLOSED` exclusively via an automated Referee webhook writing a non-null `closure_evidence` (`attempt_id`, `referee_cert_hash`) matching `verifier_script_hash` with zero active obstruction hits. If an `OR`-sibling closes, the other branch flips to `WAIVED_BY_ALT`.
- **Ungradeable Quarantine**: Nodes with `referee_engine == "NONE"` stay `UNGRADEABLE`. Attempts against them come from a hard-capped **10% search budget**, log as `SEARCH_ONLY`, and yield **0.0** Evaluator credit. The only way a node leaves `UNGRADEABLE` is via a **Formalization Attempt** that attaches a Referee-validated `grading_spec` (moving it to Rung 4A or splitting out checkable Rung 2–3 obligations).

---

## 4. Scaling Probes

Triggered automatically whenever any Move Card or solution chain passes a task on Rung 0, 1, or 2.

### Exact Procedure

The Referee runs the candidate along **four orthogonal probe axes** (all axes applicable to the artifact):

1. **Volume Axis ($L$)**: Exact/transfer-matrix runs at $L \in \{2, 3, 4, 6\}$ (or width $W \in \{2, 3, 4\}$) at fixed coupling $g$, plus symbolic inspection of $L$-dependence in analytic bounds.
2. **Coupling / Continuum Axis ($g$)**: Sweep across strong ($g=2.0$), crossover ($g=1.0, 0.7$), and weak ($g=0.4, 0.2$) coupling.
3. **Group Axis ($G$)**: $\mathbb{Z}_2 \to \mathbb{Z}_3 \to S_3 \to D_4 \to SU(2)_{\text{trunc}}(j_{\max}=1/2, 1, 3/2)$.
4. **Dimension Axis ($d$)**: For symbolic/analytic moves, evaluate $d = 2 \to 3 \to 4$ (catches moves relying on 2D zero-transverse-gluon degeneracy).

### Recorded Curves

For every probe parameter $p \in \{L, 1/g^2, |G|, d\}$, the Referee logs four quantities:
1. **Relative Error / Bound Slack**:
   $$\epsilon(p) = \frac{|\hat{\Delta}(p) - \Delta_{\text{exact}}(p)|}{\Delta_{\text{exact}}(p)}, \qquad \rho(p) = \frac{\Delta_{\text{exact}}(p)}{\Delta_{\text{lower}}(p)}$$
2. **Invariant Residuals**: Reflection positivity violation $\nu_{\text{OS}}(p) = \max(0, -\lambda_{\min}(M_{\text{OS}}(p)))$ and gauge-invariance violation $\nu_{\text{gauge}}(p) = \|[H_{\text{eff}}, G_x]\|_F$.
3. **Complexity Cost**: $C(p)$ (active Hilbert dimension, number of polymer terms, or symbolic AST node count required to maintain fixed error $\epsilon < 0.05$).
4. **Asymptotic Constant Audit (Rung 2)**: Symbolic check of $\lim_{L\to\infty} \Delta_{\text{lower}}(L, g)$ and $\lim_{a\to 0} \Delta_{\text{lower}}(a, g(a))$.

### Decision Rule for `FINITE_STAGE` and Regime Tagging

- **Immediate `INVALID_INVARIANT`**: $\nu_{\text{OS}}(p) > 10^{-10}$ or $\nu_{\text{gauge}}(p) > 10^{-10}$ at any probe point.
- **Marked `FINITE_STAGE`** (blocked from Rung $\ge 2$) if any of the following hold:
  1. *Analytic collapse*: Symbolic audit shows $\Delta_{\text{lower}}(L, g) \to 0$ as $L \to \infty$ (e.g., $O(L^{-\alpha})$) while exact or known reference gap remains bounded below by $c > 0$.
  2. *Numerical divergence*: $\epsilon(L)$ or $\log \rho(L)$ increases monotonically across $\ge 3$ consecutive sizes with fitted growth $\epsilon(L) \propto L^{\alpha}$, $\alpha > 0.15$.
  3. *Super-exponential blowup at fixed accuracy*: $C(L)$ grows faster than the brute-force exact baseline for the same system.
- **Marked `ABELIAN_ONLY`**: $\epsilon < 0.05$ on $\mathbb{Z}_2, \mathbb{Z}_3$, but $\epsilon > 0.50$ or structural failure on $S_3$ and $D_4$.
- **One-Sided Regime Guard (Anti-False-Positive Rule)**: A move whose error grows with $g$ (fails at strong coupling) while shrinking as $g \to 0$ is **not** marked `FINITE_STAGE`; it is tagged `WEAK_COUPLING_ONLY` (UV candidate). Symmetrically, strong-coupling cluster expansions that diverge as $g \to 0$ are tagged `STRONG_COUPLING_ONLY` (IR candidate).

---

## 5. The Obstruction Library

Failed proof attempts are treated as primary scientific outputs, equal in standing to closed gaps.

### Exact Record Format

```json
{
  "obs_id": "OBS-001",
  "name": "Z2_Magnetic_Degenerate_Manifold_Splitting",
  "regime": {
    "dim": 2,
    "group": "Z2",
    "geometry": "2x2_periodic",
    "coupling_band": "g < 0.5 (magnetic)"
  },
  "falsified_assumption": "local_plaquette_gap_bounds_global_spectrum",
  "failure_mechanism": "Ground states form a topologically degenerate manifold; true gap is collective tunneling splitting O(g^L), far below local excitation estimates.",
  "minimal_witness": {
    "spec_hash": "sha256:4c12a8...",
    "params": {"L": 2, "group": "Z2", "g": 0.25, "bc": "periodic"}
  },
  "regression_test_hash": "sha256:7d90b1...",
  "confirmation_status": "CONFIRMED",
  "confirming_attempts": ["ATT-004", "ATT-009", "ATT-017"],
  "blocking_gaps": ["GAP-002", "GAP-005"]
}
```

### Confirmation Protocol (Preventing Fake/Bug Obstructions)

A failure starts as `CANDIDATE` and promotes to `CONFIRMED` only after passing four deterministic Referee checks:
1. **Deterministic Reproduction**: Referee reproduces the exact failure on `minimal_witness` with identical hash.
2. **Automated Minimization**: Shrinking harness reduces $L$, group order, and truncation level to the smallest instance where the failure persists.
3. **Method-Independence Check**: At least **2 distinct strategy families** (or all existing cards in the affected move class) fail on `minimal_witness` under the Referee. (If only one card fails, it is logged as a `CARD_BUG`, not an obstruction.)
4. **Executable Test Packaging**: A standalone Referee regression script is generated and verified to return `HIT_OBSTRUCTION` on the failing baseline and `PASS_OBSTRUCTION` on the exact ground-truth reference (or a verified workaround).

### Mandatory Consumption Before Starting

Consumption is enforced mechanically, not by hoping the agent obeys prose warnings:
1. **Hard Referee Pre-Flight Gate**: Before any attempt on gap $G$ is graded for a `PASS`, the Referee automatically executes every `CONFIRMED` obstruction whose `regime` intersects $G$'s regime against the candidate method. Hitting any obstruction aborts grading with `HIT_OBSTRUCTION(OBS-xxx)` and zero solve credit.
2. **Router Masking**: Move Cards previously convicted of `HIT_OBSTRUCTION(OBS-xxx)` are masked out in that regime unless invoked downstream of a Machinery Card explicitly tagged `targets: OBS-xxx`.
3. **Compact Agent Header**: The agent receives only structured 100-token headers (`obs_id`, `falsified_assumption`, `minimal_witness.params`) for active obstructions—never long narrative histories.

---

## 6. The Machinery-Invention Track

To counter Limit #2 (needed machinery may not exist in the current Move Deck), Heureka allocates a dedicated **Machinery-Synthesis Mode** (20% fixed attempt budget, plus automatic activation whenever a gap enters `BLOCKED_BY_OBSTRUCTION`).

### How Moves Target Machinery Instead of Direct Solutions

The Move Deck includes four **Meta-Moves** whose output is a reusable tool rather than a gap estimate:
- `SYNTH_CHANGE_OF_VARS`: Proposes an explicit map $\Phi$ from link variables $U_e$ to new coordinates (e.g., dual plaquette variables, Wilson loop basis, electric flux strings, heat-kernel representations).
- `SYNTH_RG_MAP`: Proposes a gauge-invariant coarse-graining map $T_b$ from scale $a$ to $ba$ plus candidate effective action functional.
- `SYNTH_INVARIANT_BOUND`: Proposes a new norm, Lyapunov functional, or spectral comparator $F[\psi]$ to bound transfer-matrix eigenvalues.
- `EXTRACT_LEMMA_SCHEMA`: Abstracts a verified derivation across $\ge 2$ tasks into a parameterized symbolic or Lean 4 lemma.

### Representation of Candidate Machinery

Every candidate is emitted as a **Machine-Executable Artifact Package (MEAP)**:
- `signature`: Exact input/output domain (e.g., `LatticeGaugeModel → TransformedModel` or `TransferMatrix → LowerBoundExpr`).
- `executable_impl`: Deterministic Python/SymPy/JAX module (Rungs 0–2) or Lean 4 `def`/`structure` (Rung 3+).
- `claimed_invariants`: Explicit checkable checklist (`gauge_invariance`, `OS_positivity`, `exact_spectrum_preservation`, `valid_lower_bound`).
- `target_obstruction`: The `OBS-xxx` or `GAP-xxx` it aims to unlock.

### Keep/Drop Verification Gate

A candidate MEAP is promoted into the Move Deck as a Machinery Card only if it passes three checks:
1. **Soundness Gate (Hard)**: Referee verifies every `claimed_invariant` on a 10-case test suite (exact on Rung 0–1; Adversarial Falsifier + symbolic/Lean check on Rung 2–3). Any invariant violation = instant `DROP`.
2. **Obstruction-Clearance Gate**: Applying the MEAP to `target_obstruction.minimal_witness` must allow a simple baseline Tactic Card to solve (or tighten the bound by $\ge 25\%$ on) the witness where it previously scored `HIT_OBSTRUCTION` (e.g., rediscovering Kramers–Wannier duality turns `OBS-001` magnetic branch into a solvable electric branch).
3. **Held-Out Utility Gate (Rung-Appropriate)**:
   - *For Rung 0–1 tools*: Must transfer to at least **2 held-out instances** (different $L$, $g$, or group) without hardcoded lookup tables.
   - *For Rung 2–4 tools*: **Do not require beating elementary solvers on tiny Rung 0 toys.** Require only Soundness on Rung 0–1 plus either (a) strictly tightening a uniform Rung 2 bound or (b) reducing proof obligations/eliminating an obstruction on a Rung 2–3 task.

MEAPs that pass Soundness and Obstruction Clearance but fail held-out transfer are stored as `SPECIALIZED_TOOL` (callable only in their narrow regime), not added to the global Move Deck.

---

## 7. Chain Scoring (Offline Credit Assignment)

Per-attempt terminal scoring kills correct early moves (e.g., a change of variables that enables a bound five steps later). Pure end-to-end RL fails due to extreme sparsity and tiny sample counts.

Heureka uses **Milestone-Factored Difference Scoring (MFDS) + Replay Ablation**, computed entirely offline by the Evaluator from logged trajectories.

### 1. Referee-Verified Structural Milestones (No Agent Self-Grades)

At every step $t$ of trajectory $(s_0, m_1, s_1, \dots, m_T, s_T)$, the Referee evaluates objective structural progress via a bounded potential $\Phi(s_t) \in [0, 1]$:
- $\Phi = 0.00$: Raw initial state.
- $+0.15$: Valid invariant-preserving representation change (gauge redundancy reduced or dualized, Referee-verified).
- $+0.25$: Active `CONFIRMED` obstruction cleared on its `minimal_witness`.
- $+0.20$: Valid problem decomposition (effective dimension / variable count / treewidth strictly reduced while Referee verifies bound soundness).
- $+0.20$: Strict improvement in Referee-verified uniform lower bound ($\Delta_{\text{lb}}(s_t) > 1.05 \cdot \Delta_{\text{lb}}(s_{t-1})$) or formal sub-lemma compiled in Lean.
- $\Phi = 1.00$: Terminal task `PASS`.
- Abort (`-1.0` penalty to offending step $m_t$ only): `INVARIANT_VIOLATION`.

Immediate step credit is the telescoping difference:
$$\delta_t = \Phi(s_t) - \Phi(s_{t-1})$$
An early setup move that clears an obstruction or performs an exact dualization receives immediate positive $\delta_t$ even if a later step fails.

### 2. Counterfactual Replay Ablation (On Passing Chains)

Whenever a chain achieves a terminal `PASS` (or clears a Rung $\ge 1$ obstruction), the Offline Evaluator runs up to $T$ deterministic **Replay Ablations**: for each step $t \in \{1, \dots, T\}$, delete $m_t$ (or substitute a no-op/baseline) and re-run the suffix $(m_{t+1}, \dots, m_T)$ through the Referee.
- **Necessity weight $w_t$**:
  - $w_t = 1.0$ if removing $m_t$ turns `PASS` into `FAIL`/`HIT_OBSTRUCTION`.
  - $w_t = 0.25$ if `PASS` survives with $\ge 20\%$ worse bound or $\ge 2\times$ higher cost.
  - $w_t = 0.0$ if `PASS` survives unchanged (eliminates hitchhiker credit completely).
- **Final Move Credit for trajectory**:
  $$C(m_t) = w_t \cdot \frac{R_{\text{rung}}}{\sum_{j=1}^{T} w_j} + 0.5 \cdot \max(0, \delta_t)$$
  where $R_{\text{rung}} \in \{1, 2, 4, 8\}$ weights Rungs $0, 1, 2, 3$ respectively.

### 3. Handling the Denominator Problem

- Scores are tracked per `(move_id, rung, regime_tag)` as empirical Bayes posteriors with a skeptical prior ($\text{Beta}(\alpha_0=1, \beta_0=4)$) rather than raw win rates.
- **Diagnostic Credit Is Separated**: Moves that uncover a `CONFIRMED` obstruction receive credit on a separate `diagnostic_value` axis (used by the 30% Obstruction-Targeting Router stratum) without polluting their `solve_rate` axis.

---

## 8. The First 100 Attempts on Yang-Mills

Every block uses controlled comparisons across three arms where applicable:
- **Arm A (Baseline)**: Standard algebraic/numerical solver or vanilla LLM-to-Lean without Move Deck or Machinery Track.
- **Arm B (Heureka-Full)**: Full Move Deck, Machinery Track, Obstruction Pre-Flight Gate, and Stratified Router.
- **Arm C (Control/Placebo)**: Same agent loop and Referee, but with randomized card routing and no Obstruction Pre-Flight (tests whether gains are real structure vs. compute luck).

| Block | Attempts | Rung | Task Family | Arm Split (A / B / C) | Primary Purpose | Concrete Decision Gate |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **1–20** | 0–1 | $\mathbb{Z}_2$ magnetic branch (pilot's 0/10 failure, `OBS-001`) + held-out $\mathbb{Z}_3$ duals | 5 / 15* / 0 (*10 in Machinery Synthesis, 5 eval) | Prove Machinery Track can resolve a confirmed gauge obstruction (e.g., synthesizing duality/flux variables) and transfer | **Pass if**: Verified MEAP raises $\mathbb{Z}_2$ magnetic branch from 0/10 to $\ge 7/10$ AND transfers to $\ge 3/5$ on $\mathbb{Z}_3$. If fail, debug Machinery Synthesis before non-abelian tasks. |
| **2** | **21–45** | 1 | Non-abelian finite groups ($S_3, D_4$) & truncated $SU(2)$ ($j_{\max}=1/2, 1$) across strong ($g=2$), crossover ($g=1$), weak ($g=0.4$) | 8 / 12 / 5 | Calibrate Scaling Probes on the abelian $\to$ non-abelian cliff; harvest first non-abelian obstructions | **Pass if**: Probes cleanly tag $\mathbb{Z}_2$ duals `ABELIAN_ONLY`; Arm B beats A & C by $\ge 20\%$ on non-abelian tasks OR logs $\ge 2$ `CONFIRMED` non-abelian obstructions (e.g., non-commuting Gauss-law / truncation artifacts). |
| **3** | **46–70** | 2 | Two uniform-bound families: **(3A) IR** $L$-independent 3D/4D $SU(2)$ strong-coupling gap lower bound; **(3B) UV** 1-step gauge-invariant blocking map + OS positivity audit | 5 / 16 / 4 | Escape fixed lattices; test Engine S symbolic verification + Adversarial Falsifier on actual UV/IR split | **Pass if**: $\ge 1$ $L$-independent strong-coupling bound certified at Rung 2 AND $\ge 1$ `CONFIRMED` UV/OS-positivity obstruction logged (e.g., naive blocking breaks OS2). If 0/16 survive Engine S, halt Rung 3 and strengthen inequality cards. |
| **4** | **71–90** | 3 | Mechanized discrete/algebraic proofs in Lean 4 (Engine F): **(4A)** 2D pure $SU(2)$ lattice YM exact character expansion / area law; **(4B)** OS reflection positivity preservation for a concrete lattice transfer matrix | 5 / 15 / 0 | Verify Engine F (Lean 4) loop works end-to-end on gauge-theory algebra without human grading | **Pass if**: Arm B closes $\ge 1$ full Rung 3 theorem (zero `sorry`) or $\ge 70\%$ of its formally verified sub-lemmas, outperforming Arm A. If fail, audit whether failures are math vs. Lean library friction. |
| **5** | **91–100** | 4B $\to$ 4A/2 | 5 `UNGRADEABLE` crossover gaps from the 45-gap inventory (2 attempts each): attempt to formalize exact Lean signatures + falsifiable Rung 2 sub-inequalities | 0 / 10 / 0 (`SEARCH_ONLY`) | Stress-test whether the Gap Inventory can be converted from prose into checkable frontier obligations | **Pass if**: $\ge 2$ of 5 `UNGRADEABLE` gaps convert into valid Rung 4A/Rung 2 tasks (or are refuted/split with confirmed obstructions). Determines whether Attempts 101–500 are funded. |

---

## 9. Claims Discipline

| Stage / Artifact | Permitted Claims | Strictly Forbidden Claims |
| :--- | :--- | :--- |
| **Rung 0–1 `PASS`** | "Method X solved finite model family Y to exact precision $10^{-12}$ and preserved invariants Z on sizes up to $L=k$." | Any claim about continuum limits, infinite volume, 4D Yang-Mills, or "evidence for a mass gap." |
| **Rung 2 `PASS`** | "Referee Engine S verified parametric bound $\Delta(L,g) \ge c(g) > 0$ uniformly over regime R (e.g., $g \ge g_0$, all $L
