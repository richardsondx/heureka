# Independent Design Review: "Lean for Discovery" Skill Repository

## Premise Check (Read Before Building)

Two parts of the project premise will break if taken literally:

1. **"One skill per foundational breakthrough" will fail.** Breakthroughs are not atomic moves; they are compositions of general operators plus domain-specific insight. Creating a skill called `perelman_ricci_flow_surgery` produces overfit historical narrative that an agent cannot generalize. **What works instead:** build a catalog of *reusable research operators* (typed transformations over epistemic state), and treat historical breakthroughs as *benchmark traces* and *lineage metadata* showing how operators compose.
2. **"Checkable like a formal proof step" only applies to verification, not to discovery.** Deduction is monotonic and truth-preserving; discovery is abductive, exploratory, and wrong most of the time. If every skill must emit a formally proved truth, the system cannot conjecture, approximate, or build toy models. **What works instead:** type the *state transitions* and enforce *executable verification gates* on claims according to an explicit trust hierarchy (empirical test, symbolic check, formal reduction, full proof).

---

## 1. Machine-Usable Discovery Skills vs. Useless Prose

A discovery skill is **useless prose** if:
- Its inputs and outputs are natural-language descriptions ("an interesting open problem" -> "a deeper understanding").
- Its steps require an LLM to interpret vague verbs ("reflect on symmetries", "find the right abstraction") with no tool boundary.
- Its success condition is self-reported by the LLM ("check that the intuition makes sense").

A discovery skill is **machine-usable** if and only if:
- It binds to typed artifacts in a shared state graph.
- It invokes deterministic or bounded-budget tools (Lean 4, SMT solvers, CAS, Python numerical runners, AST analyzers) to ground its work.
- It emits structured state patches accompanied by executable verification receipts.
- It defines explicit, machine-detectable failure tags so the planner knows when to abandon it.

### Enforced Skill Schema

Each skill lives in a directory (`skills/<skill_id>/`) containing `skill.yaml`, executable checker scripts (`checks/`), and runnable test fixtures (`examples/`).

| Field | Req / Opt | Type & Specification | Automated CI Validation Check |
| :--- | :--- | :--- | :--- |
| `id` | Required | Unique `snake_case` string (`^[a-z][a-z0-9_]{2,63}$`). | Regex + global uniqueness check across repo. |
| `version` | Required | SemVer string (`MAJOR.MINOR.PATCH`). | SemVer parser; CI fails if breaking schema/type change lacks `MAJOR` bump. |
| `kind` | Required | Enum: `formalize`, `probe_numeric`, `falsify`, `abstract`, `reduce`, `construct`, `estimate`, `discharge`. | Enum membership check. |
| `input_types` | Required | Non-empty map of `slot_name -> TypeID` registered in `core/type_registry.yaml`. | Schema check verifying every `TypeID` exists in `type_registry.yaml`. |
| `preconditions` | Required | List of deterministic predicate expressions (Python/CEL/JSONLogic) over input node metadata, regime tags, and AST features. | Static parse + execution test: must return `True` on positive fixtures and `False` on negative fixtures. |
| `tool_requirements` | Required | List of pinned tool IDs and versions (e.g., `lean:4.14`, `z3:4.13`, `python:3.11+sympy`). | Container dry-run verifying every listed binary/package is installed and matches version constraint. |
| `cost_budget` | Required | Object: `{max_wall_sec, max_tool_calls, max_llm_tokens, max_memory_mb}`. | Bounds check against global limits; runtime harness enforces hard timeouts/caps during fixture tests. |
| `parameters` | Optional | Typed JSON Schema of configurable knobs with defaults (e.g., `max_n: int = 12`). | Valid JSON Schema check; defaults must validate against their own schema. |
| `procedure` | Required | Structured DAG of atomic steps (`step_id`, `actor: tool | llm_structured`, `input_bindings`, `output_schema`, `command_or_prompt_template`). No unstructured essays. | Acyclicity check (DAG validation), variable binding check (no unbound references), and structured output schema validation. |
| `invariants` | Required | List of executable invariant checks run against `(pre_state, post_state)` (e.g., target statement hash unchanged, dimensional consistency preserved, no silent hypothesis added). | Mutation test: CI injects known invariant violations (e.g., mutates target statement or drops a condition) and verifies at least one invariant script exits non-zero. |
| `output_types` | Required | Non-empty map of `artifact_name -> {type: TypeID, max_trust_level: TrustEnum}` plus allowed edge types. | Registry check verifying all output `TypeID`s, edge types, and trust-level ceilings are legal. |
| `verification_checks` | Required | List of executable scripts/commands (`checks/*.py`, `lean` commands) returning exit code `0` + structured JSON receipt. | CI runs checks on valid examples (must pass) AND on corrupted/empty outputs (must fail). A check that passes on noise fails CI. |
| `failure_modes` | Required | Non-empty list of `{tag: Enum, detector: predicate_or_exit_code, state_action: PRUNE_BRANCH | LOG_OBSTRUCTION | RETRY_WITH_PARAMS}`. | Every failure tag must exist in global `failure_taxonomy.yaml`; at least one fixture must trigger a failure mode cleanly. |
| `worked_examples` | Required | At least 2 reproducible bundles: 1 historical replay + 1 held-out/synthetic problem (input state JSON, execution trace, expected output types, passing verification receipt). | CI replays both examples end-to-end inside a clean container and asserts exit code `0` and matching artifact types/trust levels. |
| `historical_lineage` | Optional | List of `{breakthrough_id, citation, role_in_breakthrough}`. Metadata only; never passed to execution engine. | Reference check against `lineage/breakthroughs.yaml`. |
| `anti_patterns` | Optional | Machine-readable predicates flagging regimes where the skill has historically failed or wasted budget. | Predicate syntax validation against `type_registry.yaml`. |

---

## 2. Composition Model and State Representation

Linear pipelines fail on real research because research requires branching, empirical dead-ends, negative results, and reformulations. The composition engine must be an **AND-OR hypergraph search over an append-only epistemic state store**.

### State Representation (`ResearchState`)

Skills never pass chat logs to one another. All communication happens through a typed, content-addressed graph:

```yaml
ResearchState:
  run_id: uuid
  target_root: NodeID                # Cryptographically locked problem statement
  nodes:                             # Map<NodeID, Node>
    - id: sha256
      type: TypeID                   # e.g., Conjecture, LeanGoal, Counterexample, ToyModel, Bound, Obstruction
      payload_uri: path              # Immutable file (Lean file, Python script, SymPy expr, JSON table)
      trust_level: Enum              # FALSIFIED < HEURISTIC_CLAIM < NUMERICALLY_TESTED < SYMBOLIC_VERIFIED < LEAN_REDUCED < LEAN_PROVED
      assumptions: [NodeID]          # Explicit dependency cone (every hypothesis this node relies on)
      regime_tags:                   # Hard domain boundaries to prevent illegal extrapolation
        dimension: int | "any"
        finiteness: "finite" | "discrete_inf" | "continuum"
        linearity: "linear" | "nonlinear"
        symmetry_group: string
      provenance: {skill_id, input_ids, param_hash, verification_receipt_uri}
  edges:                             # Typed hyperedges
    - type: REDUCES_TO | FALSIFIES | WITNESSES | APPROXIMATES | OBSTRUCTS | SPECIALIZES
      from: [NodeID]
      to: NodeID
      verified_by: receipt_uri
  and_or_frontier:                   # Open proof/discovery subgoals
    - goal_id: NodeID
      status: OPEN | SOLVED | FALSIFIED | PRUNED
      and_children: [[NodeID]]       # List of alternative decompositions (OR of AND-sets)
  global_constraints:                # Persisted negative knowledge shared across ALL branches
    falsified_signatures: Set<Hash>
    known_obstructions: [NodeID]     # e.g., "supercritical scaling", "Gribov obstruction"
  dead_ends: Set<(skill_id, input_hash, param_hash, failure_tag)>
  budget_ledger: {wall_sec_left, tool_calls_left, tokens_left}
```

### Skill Selection

Selection runs in two deterministic/scored stages:
1. **Hard Type + Precondition Filter:** Scan `and_or_frontier` (and relevant context nodes) to enumerate all `(skill, input_binding)` tuples whose `input_types` match, whose `preconditions` evaluate to `True`, and which are not in `dead_ends` or blocked by `global_constraints`.
2. **Expected Information Gain / Cost Ranking:** Score legal actions using a tiered priority policy:
   - **Priority 1 (Cheap Falsification & Sanity):** Always run fast checks (`small_case_enumeration`, `counterexample_search_smt`, `scaling_and_invariant_probe`) on any new `Conjecture` before spending budget trying to prove it.
   - **Priority 2 (High-Leverage Reductions / Leaf Discharge):** Favor actions that close an `OPEN` leaf in Lean or decompose a goal into strictly simpler subgoals (measured by AST complexity / regime simplification).
   - **Priority 3 (Exploration with Diversity Penalty):** Use UCB1 / MCTS over remaining open subgoals so the agent does not spend 100% of its budget hammering one stuck branch.

### State Passing and Merging

- The orchestrator snapshots the exact `Node` payloads referenced by `input_binding` and runs the skill inside an isolated sandbox.
- The skill returns a proposed `StatePatch` (new nodes, edges, and tool outputs).
- A deterministic `StateMerger` runs the skill's `verification_checks` and `invariants`:
  - If an invariant fails, the patch is **rejected** and logged as a skill bug/failure.
  - If verification passes, nodes are committed at the trust level certified by the receipt (capped by `output_types.max_trust_level`).
  - Unverified LLM proposals may only enter as `HEURISTIC_CLAIM` and cannot satisfy any `REDUCES_TO` or `SOLVED` edge.

### Dead-End Detection

A branch is flagged as a dead end when any of four deterministic triggers fire:
1. **Hard Falsification:** A `FALSIFIES` edge with a verified counterexample lands on a node. Propagation marks any AND-decomposition requiring that node as `FALSIFIED`.
2. **Obstruction Hit:** A skill emits an `Obstruction` node proving a precondition of the branch's strategy cannot hold (e.g., scaling check shows an energy norm is supercritical, blocking $L^2$ bootstrapping).
3. **Semantic Stagnation / Cycle:** Normalized AST or canonical signature of generated subgoals matches an ancestor node (circular reformulation) or repeats for $k$ steps without increasing `trust_level` or shrinking frontier size.
4. **Subgoal Budget Exhaustion:** Allocated slice of `budget_ledger` is spent without producing any verified node above `HEURISTIC_CLAIM`.

### Backtracking (Without Amnesia)

Because `ResearchState` is append-only, backtracking **never rolls back negative discoveries**. When a branch is marked `PRUNED(reason)`:
- Its open subgoals are removed from active search.
- Any `Counterexample`, `EmpiricalTable`, or `Obstruction` nodes produced on that branch are promoted into `global_constraints`.
- Sibling branches immediately see those constraints, preventing the planner from rediscovering the same false lemma or hitting the same wall twice.

### Candidate Result vs. Noise

Output is graded by a strict promotion ladder—never by LLM confidence scores:
- **Noise (Discarded/Quarantined):** Unchecked prose, `HEURISTIC_CLAIM` chains, circular reductions, or proofs relying on unverified assumptions.
- **Tier 1 — Empirical / Disproof Signal:** Reproducible counterexample falsifying a target or candidate lemma, or verified computational data uncovering a non-trivial invariant.
- **Tier 2 — Verified Conditional Reduction:** A formally checked proof that $H_1 \land \dots \land H_k \implies T$ where each $H_i$ passes a non-circularity check (strictly smaller/weaker than $T$) and a non-triviality check.
- **Tier 3 — Candidate Breakthrough (Proof or Disproof):** A closed AND-branch from accepted axioms to `target_root` (or a counterexample satisfying all hypotheses of `target_root`) with zero `sorry`s, passing an independent verifier AND an adversarial audit skill checking that definitions were not trivialized.

---

## 3. Coverage Map: Foundations of Mathematics and Physics

Domains are ordered by **logical and infrastructural dependency**. Remember: the breakthroughs below are the *extraction corpus* and *benchmark lineage*—not 1-to-1 skill names. Multiple breakthroughs share underlying operators (e.g., diagonalization, compactness + blow-up analysis, duality, gauge/symmetry reduction).

### Part A: Foundations of Mathematics

1. **Formal Logic, Proof Theory & Type Theory**
   - Frege & Hilbert: axiomatization of first-order predicate logic (separating syntax from semantics).
   - Gödel: completeness theorem (model construction) and incompleteness theorems (arithmetization + diagonal fixed point).
   - Gentzen: sequent calculus and cut-elimination (subformula property for consistency proofs).
   - Martin-Löf & Curry-Howard: dependent type theory (propositions-as-types, constructive verification).
   - Cohen: forcing (generic extensions to prove independence from ZFC).

2. **Set Theory, Order & Cardinality**
   - Cantor: diagonal argument and transfinite ordinal/cardinal arithmetic.
   - Zermelo: axiomatization (ZFC) and the well-ordering theorem.
   - Kuratowski-Zorn: maximal-element principles as global existence engines.
   - Suslin & Lusin: descriptive set theory (Borel/analytic hierarchies and regularity).

3. **Discrete Mathematics, Combinatorics & Elementary Number Theory**
   - Euclid & Fermat: prime factorization and infinite descent (well-ordering contradiction).
   - Euler: generating functions and analytic product identities (Euler product for $\zeta(s)$).
   - Ramsey & Erdős-Szekeres: unavoidable order in large discrete structures (pigeonhole/extremal thresholds).
   - Erdős: the probabilistic method (existence via non-zero probability without explicit construction).
   - Szemerédi: regularity lemma (structure-versus-randomness decomposition).

4. **Linear & Abstract Algebra**
   - Galois: field-extension / automorphism group correspondence (translating solvability to group structure).
   - Dedekind: ideals and recovery of unique factorization in rings of integers.
   - Emmy Noether: structural algebra via chain conditions (ascending chain / modules replacing brute computation).
   - Wedderburn-Artin: structure theory of semisimple rings and representation decomposition.
   - Lie, Killing & Cartan: continuous transformation groups linearized to Lie algebras and classified via root systems.

5. **Point-Set & Algebraic Topology**
   - Hausdorff, Heine-Borel & Tychonoff: axiomatic topology and compactness as a finiteness transfer tool.
   - Poincaré: fundamental group and homology (functorial algebraic invariants distinguishing spaces).
   - Brouwer: topological degree and fixed-point theorems.
   - Eilenberg-Steenrod: axiomatic homology/cohomology and cohomology ring products.
   - Serre: spectral sequences and fibration methods for computing homotopy groups.

6. **Real, Complex & Harmonic Analysis**
   - Cauchy & Weierstrass: $\epsilon$-$\delta$ rigorization, uniform convergence, and metric completeness.
   - Cauchy & Riemann: complex analyticity, contour integration, and analytic continuation.
   - Lebesgue: measure theory, $L^p$ completeness, and dominated convergence (interchanging limits and integrals).
   - Fourier & Calderón-Zygmund: frequency decomposition and singular integral $L^p$ boundedness.
   - Schwartz & Sobolev: distributions and weak-derivative function spaces (enlarging solution spaces to gain compactness).

7. **Functional Analysis & Operator Theory**
   - Hilbert & Schmidt: spectral theory of compact self-adjoint operators.
   - Banach, Hahn & Steinhaus: completeness pillars (Hahn-Banach separation, Uniform Boundedness, Open Mapping).
   - von Neumann: spectral theorem for unbounded self-adjoint operators and operator algebras.
   - Gelfand & Naimark: commutative Banach/$C^*$-algebra duality (algebras ↔ compact Hausdorff spaces).

8. **Differential Geometry & Global Analysis**
   - Gauss: Theorema Egregium (intrinsic curvature independent of ambient embedding).
   - Riemann: abstract smooth manifolds and metric tensors.
   - Élie Cartan: exterior differential forms, connections, and moving frames.
   - Chern & Weil: characteristic classes constructed globally from local curvature forms.
   - Atiyah & Singer: index theorem equating analytic Fredholm index with topological invariants.

9. **Partial Differential Equations & Calculus of Variations**
   - Hilbert & Tonelli: direct method in the calculus of variations (lower semicontinuity + weak compactness).
   - Lax-Milgram & Energy Methods: *a priori* estimates and coercivity for weak existence.
   - Schauder, De Giorgi, Nash & Moser: bootstrapping weak solutions to smooth regularity via scale-invariant Harnack/iteration inequalities.
   - Hamilton & Perelman: geometric flows, monotonicity formulas, non-collapsing, and blow-up/singularity analysis (Ricci flow with surgery).

10. **Probability, Ergodic Theory & Dynamical Systems**
    - Kolmogorov: measure-theoretic axioms of probability.
    - Lévy & Lindeberg: characteristic functions and Central Limit universality.
    - Itô: stochastic calculus and martingale methods for rough paths.
    - Birkhoff & von Neumann: ergodic theorems (time averages = space averages).
    - Kolmogorov, Arnold & Moser (KAM): small-divisor perturbation theory for near-integrable systems.

11. **Category Theory, Homological Algebra & Algebraic Geometry**
    - Eilenberg & MacLane: categories, functors, natural transformations, and universal properties.
    - Yoneda & Kan: Yoneda lemma and adjunctions as structural duality engines.
    - Grothendieck: derived functors, sheaf cohomology, and schemes (relativizing geometry via functor of points).
    - Weil & Deligne: étale cohomology and Weil conjectures (bridging arithmetic and topology).

---

### Part B: Foundations of Physics

1. **Classical Mechanics & Variational Principles**
   - Newton: separation of kinematics, inertial frames, and universal dynamical laws.
   - Euler, Lagrange & Hamilton: stationary action principles and phase-space symplectic formulation.
   - Emmy Noether: continuous symmetries of the action ↔ exact conservation laws.
   - Liouville & Arnold: complete integrability via action-angle variables.

2. **Electromagnetism, Relativity & Classical Gauge Theory**
   - Faraday & Maxwell: field unification and displacement current enforced by charge-conservation consistency.
   - Einstein & Minkowski: special relativity from symmetry invariance of physical laws (Lorentz/Poincaré geometry).
   - Weyl, Yang & Mills: promoting global internal symmetries to local gauge invariance (connections on principal bundles).

3. **Thermodynamics & Statistical Mechanics**
   - Carnot & Clausius: entropy and macroscopic irreversibility bounds.
   - Boltzmann & Gibbs: statistical ensembles, partition functions, and free-energy generating functionals.
   - Onsager: exact solution of the 2D Ising model via transfer matrices (proving phase transitions arise from finite-range interactions).
   - Landau: order parameters and spontaneous symmetry breaking.
   - Kadanoff & Wilson: Renormalization Group (coarse-graining, fixed points, relevant/irrelevant operators, universality).

4. **General Relativity & Gravitation**
   - Einstein: equivalence principle and diffeomorphism-invariant field equations constrained by Bianchi identities.
   - Schwarzschild, Kerr & Penrose: exact solutions and global causal structure (conformal compactification).
   - Penrose & Hawking: singularity theorems using Raychaudhuri focusing and global Lorentzian geometry.

5. **Quantum Mechanics**
   - Planck, Bohr & de Broglie: quantization and wave-particle correspondence.
   - Heisenberg, Schrödinger & Dirac: non-commuting observables as Hilbert-space operators, bra-ket unification, and relativistic spinors.
   - Feynman: path-integral formulation (connecting quantum amplitudes to classical action functionals).
   - Bell: sharp inequality turning philosophical locality into an experimentally falsifiable bound.

6. **Quantum Field Theory & High-Energy Physics**
   - Tomonaga, Schwinger, Feynman & Dyson: perturbative renormalization and absorption of UV divergences into physical parameters.
   - Anderson, Brout, Englert & Higgs: spontaneous gauge symmetry breaking and mass generation.
   - Gross, Wilczek & Politzer: 1-loop $\beta$-function and asymptotic freedom in non-abelian gauge theories.
   - Wilson: lattice gauge theory, gauge-invariant Wilson loops, and strong-coupling confinement criterion.

7. **Constructive QFT & Rigorous Mathematical Physics**
   - Wightman, Osterwalder & Schrader: axiomatic QFT and Euclidean-to-Minkowski reconstruction via reflection positivity.
   - Glimm & Jaffe: rigorous construction of $\phi^4_2$ and $\phi^4_3$ using phase-space cell expansions and cluster expansions.
   - Balaban: multiscale renormalization group establishing ultraviolet stability for 3D and 4D lattice Yang-Mills in finite volume.
   - Belavin, Polyakov, Zamolodchikov & Rattazzi et al.: conformal bootstrap (constraining non-perturbative spectra via unitarity/positivity and crossing symmetry).

---

## 4. Top Failure Modes and Concrete Testable Guards

| # | Failure Mode | How It Ruins the Repo | Concrete, Testable Guard |
| :--- | :--- | :--- | :--- |
| 1 | **Prose Cosplay ("Vibe Skills")** | Skills read like blog posts ("look for hidden symmetry") with no formal interface or executable check. Agents hallucinate compliance. | **Mutation CI Test:** Every skill's `verification_checks` must pass on valid fixtures and *fail* on empty, truncated, or randomly perturbed outputs. Skills without executable checks cannot merge. |
| 2 | **Historical Overfitting** | A skill only reproduces the exact historical example it was abstracted from (e.g., hardcoded to $\mathbb{R}$ or $2\times 2$ matrices). | **Held-Out Transfer Gate:** Every skill requires $\ge 2$ passing fixtures—1 historical replay and 1 different-domain or synthetically transformed problem—with zero problem-specific literals in `procedure`. |
| 3 | **Silent Hypothesis Smuggling & Trivialized Definitions** | Agent "proves" a hard conjecture by silently adding a strong hypothesis or defining a degenerate object (e.g., an empty QFT). | **Root Lock + Triviality Audit:** Target Lean signature is SHA-256 locked (`invariants` reject diffs). Definitions must pass a mandatory `witness_test` (known non-trivial model satisfies it; known degenerate counter-model fails it). |
| 4 | **Hallucinated Glue Between Valid Steps** | Step 1 and Step 3 are machine-verified, but Step 2 is an unchecked natural-language transition that contains a fatal logical error. | **Strict `StateMerger`:** No edge can elevate a node's `trust_level` without an executable `verification_receipt`. Free-text links are capped at `HEURISTIC_CLAIM` and cannot close an AND-OR branch. |
| 5 | **Infinite Reformulation Loops** | Agent alternates equivalent views (e.g., algebraic ↔ geometric, Fourier ↔ physical space) burning compute without progress. | **Canonical Signature Deduplication:** Every node is hashed after normalization; repeating a signature or exceeding $k$ steps without a trust-level/complexity improvement auto-triggers `PRUNED(CYCLE)`. |
| 6 | **Regime / Scaling Blindness (Toy-Model Illusion)** | Agent solves $d=2$, abelian $U(1)$, or fixed lattice spacing $a>0$, and falsely treats it as controlling $d=4$ non-abelian continuum. | **Mandatory `regime_tags` Barrier:** `StateMerger` blocks any `EXTRAPOLATES_TO` or `REDUCES_TO` edge crossing critical regime tags (`dimension`, `finiteness`, `abelian`) unless accompanied by a verified uniform-limit bound. |
| 7 | **Pretraining Memorization Leakage** | Agent appears brilliant on classical theorems only because the underlying LLM memorized textbook proofs, hiding broken composition mechanics. | **Obfuscated Eval Suite:** CI benchmarks alpha-rename concepts, invert conventions, modify constants, and inject subtly false variants (1:1 true-to-false ratio) so memorized proofs fail immediately. |
| 8 | **Type Proliferation & Disconnected Graph** | Contributors invent ad-hoc input/output schemas per skill; average skill cannot chain with any other skill. | **Central `TypeRegistry` + Connectivity Check:** All `TypeID`s live in one reviewed registry. CI computes the skill-composition graph and rejects any new skill with zero valid upstream producers or downstream consumers (unless marked `entry`/`terminal`). |
| 9 | **Catch-All Meta-Skills** | Overly broad skills ("Try Analogy", "Be Creative") match every state, flooding the search tree with low-signal noise. | **Precondition Specificity + Utility Pruning:** CI rejects any skill whose `preconditions` match $>25\%$ of a diverse negative-control state set. Nightly benchmarks quarantine skills whose solve-rate contribution per dollar is below baseline. |
| 10 | **Premature Full Formalization Deadlock** | Requiring full Lean 4 proof terms during early exploration burns 99% of budget formalizing dead ends and broken conjectures. | **Tiered Verification Gating:** Cheap falsification and numeric/symbolic probes (`NUMERICALLY_TESTED`, `SYMBOLIC_VERIFIED`) are scheduled strictly ahead of Lean discharge (`LEAN_PROVED`). Lean formalization fires only on conjectures surviving falsification. |

---

## 5. Concrete Test: Applying the Skill System to the Yang-Mills Mass Gap

Be clear about three distinct engineering phases that people routinely conflate:
- **Phase A — Formalizing the Statement in Lean:** Expressing the exact Clay Millennium problem in Lean 4 (existence of a 4D quantum Yang-Mills theory for any compact simple gauge group $G$ satisfying Wightman or Osterwalder-Schrader axioms with spectral gap $\Delta > 0$). Even this phase is currently incomplete in Mathlib (requiring substantial libraries for tempered distributions, gauge bundles, reflection-positive measures, and Poincaré unitary representations).
- **Phase B — Building the Floor:** Reproducing known rigorous partial results and computational infrastructure inside the state graph (lattice regularization, lattice reflection positivity, strong-coupling mass gap, 1-loop asymptotic freedom, 2D exact YM, finite-volume UV stability).
- **Phase C — Finding a Proof or Disproof:** Constructing a new mathematical argument that crosses the open barrier (uniform non-perturbative control from UV to IR as lattice spacing $a \to 0$ and volume $L \to \infty$, or a rigorous triviality/obstruction disproof).

### Step-by-Step Execution Trace

| Step | Phase | Skill Fired | Typed Input | Typed Output & Executable Check | Trust Level Achieved |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | A | `formalize_problem_lean` | Informal Clay statement (compact simple $G$, $\mathbb{R}^4$, mass gap $\Delta > 0$). | `LeanGoal` defining Wightman axioms + Hamiltonian spectral gap $\text{spec}(H) \subset \{0\} \cup [\Delta, \infty)$ + non-triviality clause (excludes free/empty theory). **Check:** `lean` typechecks target; triviality audit rejects 0-field model. | `LEAN_REDUCED` (target locked; axiom dependencies stubbed where Mathlib lacks infrastructure) |
| **2** | A/B | `euclidean_wick_reduction` | Minkowski `LeanGoal` (Step 1). | Euclidean `LeanGoal` (Osterwalder-Schrader axioms + exponential decay of connected gauge-invariant Schwinger functions) + `REDUCES_TO` edge referencing OS Reconstruction Theorem. **Check:** Signature alignment check + explicit assumption node for OS Reconstruction. | `LEAN_REDUCED` (conditional on formalized OS theorem) |
| **3** | B | `lattice_regularization` | Euclidean continuum `LeanGoal` + compact simple $G$. | `ToyModel`: Wilson lattice gauge theory on $\Lambda_{a,L} = (a\mathbb{Z})^4 \cap [0, L]^4$ with Haar measure $\prod dU_e$ and plaquette action $S_W(U) = \frac{1}{g_0^2} \sum_p \text{Re}\,\text{Tr}(1 - U_p)$. **Check:** Symbolic check verifies exact local gauge invariance and lattice reflection positivity. `regime_tags` explicitly mark `finiteness: finite`. | `SYMBOLIC_VERIFIED` |
| **4** | B | `scaling_and_rg_probe` | 4D YM action (Step 3). | `ScalingReport`: classical marginality in $d=4$; perturbative 1-loop $\beta(g) = -\beta_0 g^3$ with $\beta_0 = \frac{11}{3}\frac{C_2(G)}{16\pi^2} > 0$ (asymptotic freedom); dimensional transmutation scale $\Lambda_{\text{YM}} \sim a^{-1} e^{-1/(2\beta_0 g_0^2)}$. **Check:** CAS script verifies 1-loop Casimir sign for $SU(N)$; flags `CRITICAL_REGIME: UV_WEAK_IR_STRONG`. | `SYMBOLIC_VERIFIED` |
| **5a** | B | `cluster_expansion_bound` | Lattice model (Step 3) in regime $g_0 \gg 1$, fixed $a > 0$. | `Bound`: convergent strong-coupling polymer expansion proving Wilson loop area law and exponential decay of plaquette correlators ($m(a, g_0) > 0$) as $L \to \infty$. **Check:** Analytic convergence condition checked symbolically; `regime_tags` lock `g_0: strong, a: fixed`. | `SYMBOLIC_VERIFIED` (candidates for `LEAN_PROVED`) |
| **5b** | B | `lower_dim_specialization` | Lattice model restricted to $d=2$. | `ToyModel` exact solution via Migdal/character expansion ($Z = \sum_R d_R^{\chi} e^{-c_2(R) A}$), demonstrating exact area law and continuum limit in $d=2$. **Check:** Symbolic/numeric verification against finite lattice exact integration. | `SYMBOLIC_VERIFIED` |
| **5c** | B | `monte_carlo_empirical_probe` | $G = SU(2)$ lattice model (Step 3) for small lattices ($8^4, 12^4$). | `EmpiricalTable`: estimated $0^{++}$ glueball correlator decay and asymptotic scaling window consistency. **Check:** Reproducible simulation script with statistical error bars; strictly capped at `NUMERICALLY_TESTED`. | `NUMERICALLY_TESTED` |
| **6** | B | `multiscale_uv_rg_step` | Lattice model (Step 3) at weak bare coupling $g_0(a) \to 0$ as $a \to 0$ in fixed finite volume $L$. | `Reduction`: Balaban-style block-spin averaging, axial/Landau local gauge fixing, and small-field / large-field decomposition controlling UV stability uniformly in $a$ for fixed $L$. **Check:** Verifies perturbative contraction bounds in small-field region; emits explicit open subgoal for large-field / IR control. | `SYMBOLIC_VERIFIED` (partial; finite $L$ only) |
| **7** | C | **BLOCKED** | Continuum + infinite-volume limit ($a \to 0$ AND $L \to \infty$) simultaneously. | **Hard Halt.** See genuine obstructions below. | `OPEN` + verified `Obstruction` nodes |

### Where the Chain Genuinely Blocks (What Is Unknown)

At Step 7, the agent **cannot** close the proof because every known skill fails a verified precondition or triggers a known mathematical obstruction:

1. **The UV-to-IR Crossover Wall:** `multiscale_uv_rg_step` requires small running coupling $g(\mu) \ll 1$. Because of asymptotic freedom (Step 4), as the RG scale $\mu$ flows down from the cutoff $a^{-1}$ toward $\Lambda_{\text{YM}}$, $g(\mu)$ grows to $O(1)$. The small-field expansion loses contraction before reaching the infrared scales where the mass gap lives. Meanwhile, `cluster_expansion_bound` (Step 5a) only converges at fixed $a > 0$ and large bare $g_0$, failing to survive the $a \to 0$ continuum limit. Bridging weak-coupling UV stability to strong-coupling IR exponential decay uniformly in $(a, L)$ is completely open.
2. **Non-Perturbative Gauge Fixing (Gribov-Singer Obstruction):** In 4D non-abelian gauge theory, there is no global smooth gauge slice across the space of connections modulo gauge transformations. Any skill attempting global Faddeev-Popov perturbation or naive Landau-gauge bounds hits an `Obstruction` node in the large-field regime.
3. **Large-Field Entropy vs. Action Suppression:** Controlling the functional integral in the IR requires proving that the measure-theoretic entropy of large-field / topologically non-trivial configurations (instantons, monopoles, center vortices) is controlled while still generating a strictly positive mass gap $\Delta > 0$. No existing analytical estimate establishes both continuum existence and spectral gap simultaneously in 4D.
4. **No Known Order/Disorder Proof Mechanism in 4D Continuum:** Unlike 2D (no propagating transverse gluons) or 3D (super-renormalizable), 4D Yang-Mills is marginally asymptotically free. We do not yet know what mathematical structure—e.g., gauge-invariant loop-space dynamics (Makeenko-Migdal), stochastic quantization with regularity structures, or a completely new non-perturbative duality—will bridge the gap.

**What a useful system does at the block:** Rather than hallucinating a proof, the orchestrator commits the exact `Obstruction` nodes, halts wasted proof-discharge attempts on the blocked subgoal, and allows researchers to inject new experimental skills or attack **Tier 2 conditional reductions** (e.g., proving "if a uniform-in-$a$ log-Sobolev inequality holds at scale $\Lambda_{\text{YM}}$, then OS axioms + mass gap follow").

---

## 6. v1 Scope: Proving the Format Works Before Scaling

Do not start by cataloging 100 historical breakthroughs or touching physics. v1 must prove one thing: **that typed, machine-checked discovery skills composed over a shared state graph outperform raw LLM reasoning on genuine discovery tasks.**

### Exact Minimal Skill Set for v1 (9 Skills)

These 9 skills form a complete closed discovery loop (formalize → empirically probe → falsify → extract pattern/invariant → reduce → prove):

1. `formalize_problem_lean`: Locks a natural-language math task into a Lean 4 target signature + non-triviality check.
2. `small_case_enumeration`: Generates and executes a bounded Python enumerator over small instances ($n = 1 \dots k$) to collect exact data or concrete counterexamples.
3. `counterexample_search_smt`: Encodes candidate lemmas into Z3/SAT to falsify bad conjectures cheaply before proof attempts begin.
4. `invariant_and_monovariant_probe`: Searches over small-case traces for conserved quantities, monotone functions, or extremal witnesses.
5. `specialize_and_pattern_extract`: Restricts parameters, solves subfamilies, and proposes candidate closed-form bounds/characterizations (emitted as `HEURISTIC_CLAIM`, immediately queued for Skill 3).
6. `structural_reduction_lean`: Decomposes a `LeanGoal` $P$ into subgoals $Q_1, \dots, Q_m$ and formally proves $Q_1 \land \dots \land Q_m \implies P$ (allowing `sorry` only on leaf subgoals).
7. `extremal_or_descent_move`: Formulates a minimal-counterexample or extremal-element step and checks whether the induced reduction simplifies the measure.
8. `pigeonhole_or_induction_step`: Applies well-founded induction or finite pigeonhole decomposition with a machine-checked termination/cardinality bound.
9. `lean_proof_discharge`: Closes leaf subgoals in Lean 4 with zero `sorry`s using tactic search (`simp`, `omega`, `aesop`, LLM tactics).

*Why these 9?* Every skill has deterministic, fast, zero-ambiguity verification (Python, Z3, Lean 4). None require missing Mathlib analysis/QFT libraries. Together they test selection, state passing, falsification, backtracking, and formal proof assembly.

### v1 Acceptance Test

Build a held-out benchmark of **20 obfuscated/alpha-renamed discrete mathematics and elementary number theory problems** (10 true open-ended discovery/proof tasks and 10 plausible-looking *false* conjectures with subtle counterexamples, none copied verbatim from textbooks).

v1 passes if and only if:
1. **Falsification efficiency:** $\ge 80\%$ of false conjectures (8/10) are refuted with a machine-verified counterexample while consuming $< 30\%$ of the per-problem compute budget.
2. **Discovery & proof lift:** $\ge 60\%$ of true tasks (6/10) produce a zero-`sorry` Lean 4 proof passing independent verification and triviality checks, beating a raw LLM + Lean 4 baseline (same model, same token/wall-time budget, no skill graph) by at least $+20$ percentage points or $\ge 2\times$ lower cost per solved problem.
3. **Zero schema/trust violations:** $100\%$ of committed state transitions pass `StateMerger` invariants; zero hallucinated steps reach `LEAN_PROVED`.
4. **No deadweight skills:** All 9 skills fire and contribute to at least one verified solution or falsification across the 20-problem suite.

### One Worked End-to-End Example That Proves Usefulness

**Task (Open-Ended, Obfuscated):** Given integers $r, s \ge 1$, determine the *exact minimum* $N(r, s)$ such that any sequence of $N$ distinct real numbers contains either an increasing subsequence of length $r$ or a decreasing subsequence of length $s$, prove $N(r, s)$ suffices, and prove $N(r, s) - 1$ does not. *(The agent is NOT handed the formula $(r-1)(s-1)+1$.)*

**End-to-End Trace:**
1. `small_case_enumeration` computes exact thresholds for $r, s \in \{1, 2, 3, 4\}$ via exact search/DP, outputting an `EmpiricalTable` ($N(2,2)=3, N(2,3)=4, N(3,3)=5, N(3,4)=7$) plus explicit avoiding sequences of length $N-1$.
2. `specialize_and_pattern_extract` initially proposes a naive candidate bound (e.g., $r \cdot s - 1$).
3. `counterexample_search_smt` immediately tests $r=2, s=2$ and $r=3, s=3$, produces a verified counterexample falsifying $r \cdot s - 1$, and commits a `FALSIFIED` node to `global_constraints`.
4. Orchestrator backtracks cleanly (retaining the empirical table and falsified candidate); `specialize_and_pattern_extract` proposes $N(r,s) = (r-1)(s-1) + 1$ plus block-decreasing witness sequences of length $(r-1)(s-1)$.
5. `counterexample_search_smt` fails to falsify the new bound across bounded domains; `formalize_problem_lean` locks both the upper-bound theorem and the tightness theorem in Lean 4.
6. `invariant_and_monovariant_probe` inspects small sequences and attaches to each index $i$ the pair $(a_i, b_i)$ = (longest increasing subsequence ending at $i$, longest decreasing subsequence ending at $i$).
7. `structural_reduction_lean` reduces the upper bound to two leaf subgoals: (a) for all $i < j$, $(a_i, b_i) \ne (a_j, b_j)$; (b) if all $a_i < r$ and $b_i < s$, at most $(r-1)(s-1)$ distinct pairs exist (invoking `pigeonhole_or_induction_step`).
8. `lean_proof_discharge` closes both leaves and the tightness construction in Lean 4 with zero `sorry`s.

This proves genuine machine-assisted discovery—not theorem-proving on a handed-down answer—because it exercises hypothesis formation, automated falsification, constraint-preserving backtracking, invariant discovery, structural reduction, and formal proof in one closed loop.

### What NOT to Build in v1

- **Do NOT build a 100-skill historical encyclopedia.** Nine verified, composable skills beat 200 unexecuted YAML files.
- **Do NOT touch physics, PDEs, or QFT in v1.** You will spend 95% of your time fighting missing Mathlib formalization libraries instead of validating the discovery engine.
- **Do NOT build a custom web UI, visual graph editor, or community wiki.** CLI + JSON/YAML state dumps + CI dashboards are enough.
- **Do NOT train custom RL/policy networks yet.** Use deterministic filtering plus simple heuristic/bandit ranking over existing LLMs until the state representation and verifiers are battle-tested.
- **Do NOT build "LLM-as-a-judge" verifiers.** If a check cannot be verified by Lean, an SMT solver, a CAS, or deterministic code, mark the output `HEURISTIC_CLAIM`—never fake a green checkmark.

---

## Final Verdict

**Single biggest warning:** If you author this repository as one prose recipe per historical breakthrough instead of typed, executable operators guarded by mutation-tested verifiers, you will build a museum of hindsight bias that agents cannot compose and will effortlessly hallucinate past.

**Single strongest recommendation:** Build only the 9-skill executable v1 loop with strict Lean/Z3/Python verification gates and prove it beats a raw LLM baseline on obfuscated, falsification-heavy discovery tasks before writing a single skill for physics or Millennium problems.
