### 1. ARCHITECTURE

The core architectural trap to avoid is organizing the repo like a textbook (`algebra/`, `analysis/`, `topology/`). If skills are filed by mathematical subfield, an agent stuck on a PDE problem will only look inside `analysis/` and will never pull a move invented in algebraic topology.

To work at runtime, the repo must split into **four decoupled layers**:
1. **Coverage Map** (subject-based, for completeness tracking only—never used for runtime routing).
2. **Skill & Instance Library** (move-based, indexed by stuck-state signature and structural operation).
3. **Parent Hub** (compiled indices, diagnostic router, transition graph, and cross-skill meta-patterns).
4. **Invention Staging** (sandbox for agent-generated skill mutations before promotion).

#### Concrete Repo Structure

```text
discovery-repo/
├── coverage/
│   ├── domains.yaml              # MSC-style map of all math areas (later physics, etc.)
│   └── milestones.yaml           # Every foundational discovery, linked to instance_id (or status: UNMAPPED)
├── taxonomy/
│   ├── stuck_states.yaml         # Controlled vocabulary of structural impasses + observable symptoms
│   └── artifact_types.yaml       # Controlled vocabulary of outputs (dual_object, invariant, quotient, etc.)
├── skills/
│   └── <skill_id>/
│       ├── skill.yaml            # Executable runtime protocol (loaded by agent when selected)
│       └── patterns.yaml         # Compiled invariants/covariances extracted from its instances
├── instances/
│   └── <instance_id>.yaml        # Structured, step-aligned historical breakthrough record
├── hub/
│   ├── router.yaml               # Stuck-state features + discriminating questions -> ranked skill_ids
│   ├── transition_graph.yaml     # Directed edges: Skill A output_state -> Skill B input_state
│   ├── meta_patterns.yaml        # Cross-skill rules, domain-adaptation tables, move chains
│   └── runtime_index.json        # Auto-compiled compact index (<25k tokens) for fast agent lookup
├── inventions/
│   ├── logs/                     # Raw failed & successful mutation runs (never routed by Hub)
│   └── candidates/               # Mutated skills awaiting Transferability & Non-Redundancy checks
└── scripts/
    ├── validate_schema.py        # Enforces controlled vocabulary & step-slot alignment
    └── compile_hub.py            # Rebuilds runtime_index.json, skill patterns, and transition edges
```

#### Core Record Schemas and Linking

Every file links by strict string IDs (`skill_id`, `instance_id`, `stuck_id`, `milestone_id`).

*   **`coverage/milestones.yaml`** (ensures full-field coverage without polluting routing):
    ```yaml
    - milestone_id: grothendieck_spec_1957
      domain: algebraic_geometry
      era: 1957
      summary: "Affine schemes via prime spectrum of a commutative ring"
      mapped_instances: [inst_grothendieck_spec]   # empty = coverage gap
    ```

*   **`taxonomy/stuck_states.yaml`** (the runtime entry point):
    ```yaml
    - stuck_id: STUCK_NO_CLASSICAL_POINTS
      name: "Space lacks enough points or geometry breaks on degenerate objects"
      observable_symptoms:
        - "Distinct algebraic objects collapse to the same classical set of solutions"
        - "Nilpotents, singularities, or non-smooth objects break pointwise evaluation"
        - "You have a rich algebra of operations/observables, but no underlying space to visualize"
      candidate_skills: [dualize_space_to_observables, lift_to_resolution_space]
    ```

*   **`skills/<skill_id>/skill.yaml`** (kept lean so an agent can execute it cleanly in context):
    ```yaml
    skill_id: dualize_space_to_observables
    move_name: "Invert Space into an Algebra of Probes/Observables"
    unlocks: [new_geometric_object, duality_equivalence]
    breaks_stuck_states: [STUCK_NO_CLASSICAL_POINTS, STUCK_GEOMETRY_TOO_RIGID]
    trigger_signs:
      - "Pointwise definitions fail (e.g., derivatives don't exist, varieties ignore multiplicity)"
      - "A well-behaved algebra of functions/measurements exists on the bad object"
    preconditions:
      - "There is a class of test objects or maps into a tractable base object"
    steps:
      - id: S1
        action: "Stop defining the object by its elements/points; list all structure-preserving measurements (functions, functionals, homomorphisms) on it."
      - id: S2
        action: "Choose a minimal base target (e.g., R, C, a field, {0,1}) that separates the structures you care about."
      - id: S3
        action: "Declare the set of structure-preserving maps (or maximal/prime kernels of those maps) to be the NEW points."
      - id: S4
        action: "Induce geometry/topology on the new points solely from evaluation of the observables."
      - id: S5
        action: "Translate the original stuck operation (e.g., differentiation, gluing, limits) onto the observables via adjointness."
    self_questions:
      - "What is the weakest measurement that still detects the distinction I am losing?"
      - "If I throw away the original points entirely, what algebraic data remains?"
    invention_step:
      target_artifact: dual_space_or_generalized_object
      prompt: "Construct the explicit pairing <probe, object> -> base, define the new space as Hom(Algebra, Base) or Spec(Algebra), and rewrite the stuck problem solely in terms of the pairing."
    output_types: [new_object_class, reframed_problem]
    flat_imitation_modes:
      - name: "Trivial Renaming"
        sign: "New space is bijective to old points with no new structure or degenerate points added."
        check: "Name at least one object in the new space that could NOT be represented before."
      - name: "Unusable Probe Space"
        sign: "Chosen probes are too huge (all arbitrary functions) so algebraic structure vanishes."
        check: "Verify the probes form a closed algebraic structure (ring, algebra, lattice, vector space)."
    instances: [inst_gelfand_naimark, inst_grothendieck_spec, inst_schwartz_distributions, inst_stone_duality]
    ```

*   **`instances/<instance_id>.yaml`** (structured specifically for step-alignment and analogy retrieval, NOT prose history):
    ```yaml
    instance_id: inst_grothendieck_spec
    skill_id: dualize_space_to_observables
    milestone_id: grothendieck_spec_1957
    domain: algebraic_geometry
    before_state: "Classical varieties over algebraically closed fields via maximal ideals"
    stuck_symptom: "Nilpotents (like k[x]/(x^2)) and arithmetic rings (like Z) have no classical variety picture; pullbacks of maximal ideals aren't always maximal."
    dropped_assumption: "Points must be solutions with coordinates in a fixed field."
    step_trace:
      S1: "Focus on the coordinate ring R itself rather than the zero-locus."
      S2: "Allow maps into ANY field (residue fields k(p)), not one fixed base field."
      S3: "Define points as prime ideals of R (kernels of maps into fields)."
      S4: "Define Zariski closed sets V(I) via vanishing of ring elements at prime ideals; attach structure sheaf O_X."
      S5: "Ring homomorphisms f: R -> S contravariantly induce continuous maps Spec(S) -> Spec(R)."
    invented_artifact: "Affine scheme (Spec R, O_{Spec R})"
    cost_paid: "Topology becomes non-Hausdorff; points have varying residue fields and non-closed 'generic points'."
    ```

**Why this works at runtime:** The agent never reads the repo like a book. At runtime it queries `hub/runtime_index.json`, loads **1 skill file** (~800 tokens) and **2–3 aligned instance traces** (~600 tokens each) chosen from *different* domains than its current problem.

---

### 2. GROUPING

#### The Right Unit of Grouping
The right unit of grouping is the **Generative Operator**: a repeatable transformation defined by the triple:
`(Structural Impasse Geometry, Domain-Neutral Step Sequence, Invented Artifact Role)`.

*   **Too broad** ("use abstraction", "find symmetry", "generalize"): Different discoveries under this label require completely different construction steps. An agent cannot execute it.
*   **Too narrow** ("construct the Galois group of a separable polynomial"): Hardcodes one domain's nouns. It cannot transfer to a new problem.
*   **Right level**: "Turn the failure of a naive local/global construction into an algebraic invariant," "Dualize a space into an algebra of probes," "Deform a rigid object into a 1-parameter family with a trivial endpoint."

#### The 3-Part Membership Decision Rule
An editor or agent decides whether Discovery B belongs under Skill X (currently exemplified by Discovery A) by applying three concrete tests. **All three must pass.**

1.  **The Noun-Stripping Step-Alignment Test**: Strip all domain nouns from Skill X's numbered steps (`S1..Sn`). Map Discovery B onto `S1..Sn`.
    *   *Pass*: Every core step maps cleanly with no missing magic leap and no more than one degenerate/no-op step.
    *   *Fail*: You have to invent two or more unrecorded steps to make Discovery B work, or you skip the core invention step.
2.  **The Impasse Equivalence Test**: Compare the *structural* reason the problem was stuck before the move.
    *   *Pass*: Both faced the same structural obstruction (e.g., "pointwise operations fail on singular objects" or "local pieces cannot be glued consistently").
    *   *Fail*: They merely share a vague goal (e.g., "we need bigger number systems") or the same textbook chapter.
3.  **The Artifact-Role Swap Test**: State the structural role of Discovery A's invented object without domain nouns (e.g., "a quotient of a free formal structure by the blocking relation"). Does Discovery B's invented object play that *exact* structural role?
    *   *Pass*: Yes.
    *   *Fail*: No—it is built by a fundamentally different mechanism (e.g., equivalence classes of limits vs. algebraic quotients).

*   **Merge rule**: If two skills pass all three tests against each other and differ only in vocabulary, merge them and keep the vocabulary inside the `instances/`.
*   **Split rule**: If a skill's instances require branching "if you're in algebra do X, if you're in analysis do Y" inside the *core* steps (not just parameter choices), split it into two skills.

#### Positive Example (Genuine Shared Move)
*   **Gelfand-Naimark Duality (1943)** and **Grothendieck's $\text{Spec } R$ (1957)** (and **Schwartz Distributions, 1945**).
*   *Surface appearance*: Different fields—functional analysis ($C^*$-algebras) vs. algebraic geometry (commutative rings).
*   *Test result*:
    1.  *Step-alignment*: Both follow `S1–S5` of `dualize_space_to_observables` identically (discard points $\to$ take structure-preserving maps/kernels to a base $\to$ make them the new points $\to$ induce topology from evaluation).
    2.  *Impasse equivalence*: Both lacked a geometric space corresponding to a rich algebraic object (abstract commutative $C^*$-algebras had no given topological space; arbitrary rings like $\mathbb{Z}$ or $k[x]/(x^2)$ had no classical variety).
    3.  *Artifact role*: Both construct the space as the spectrum of characters/ideals paired with the algebra.
*   *Verdict*: **Same skill.**

#### Negative Example (Surface Resemblance Only)
*   **Constructing $\mathbb{R}$ from $\mathbb{Q}$ (Cauchy/Dedekind, 1872)** vs. **Constructing $\mathbb{C}$ from $\mathbb{R}$ (Cardano/Bombelli/Kronecker, 1545–1887)**.
*   *Surface appearance*: Both "invent missing numbers to fill holes where equations like $x^2 - 2 = 0$ or $x^2 + 1 = 0$ fail to have solutions." A naive grouper puts both under "Extend the number system."
*   *Test result*:
    1.  *Step-alignment*: **Fails.** $\mathbb{Q} \to \mathbb{R}$ requires a metric/order, forming infinite approximating sequences (Cauchy sequences or cuts), and modding out by vanishing distance. $\mathbb{R} \to \mathbb{C}$ uses no metric, no order, and no limits; it adjoins a formal symbol $x$ and takes the algebraic quotient $\mathbb{R}[x]/(x^2+1)$.
    2.  *Impasse equivalence*: **Fails.** $\mathbb{Q}$ fails *topological completeness* (Cauchy processes have no target); $\mathbb{R}$ fails *algebraic closure* (a polynomial ideal is irreducible of degree $>1$).
    3.  *Artifact role*: **Fails.** Completion via limits produces $\mathbb{R}$, $\mathbb{Q}_p$, and Hilbert spaces. Quotient adjunction produces $\mathbb{C}$, finite fields $\mathbb{F}_{p^n}$, and localization.
*   *Verdict*: **Different skills** (`metric_limit_completion` vs. `formal_quotient_adjunction`). Grouping them together destroys the executable steps.

---

### 3. PATTERN EMERGENCE

Vague prose ("look for hidden duality") happens when you ask an LLM to summarize free-text stories. You eliminate it by forcing **slot-level alignment and diffing** across structured instance files.

#### How Real Patterns Are Extracted
Because every instance under a skill fills the exact same fields (`stuck_symptom`, `dropped_assumption`, `step_trace.S1..Sn`, `invented_artifact`, `cost_paid`), pattern extraction computes three concrete diffs:

1.  **Within-Skill Invariants** (what holds across all instances $\to$ becomes the rigid skeleton of `skill.yaml`).
2.  **Within-Skill Covariances** (how a specific slot varies as a function of the input domain $\to$ becomes an **Adaptation Table**).
3.  **Cross-Skill Transitions & Obstruction Bridges** (where the `cost_paid` or `aftermath` of Instance A matches the `stuck_symptom` of Instance B $\to$ becomes the Hub's **Transition Graph**).

#### Concrete Form of a "Pattern" in This System
A pattern is **never a paragraph of advice**. Every pattern in the Hub takes one of **four concrete machine-actionable forms**:

1.  **Diagnostic Routing Rule** (in `hub/router.yaml`):
    ```yaml
    rule_id: ROUTE_POINTWISE_BREAKDOWN
    if_symptoms_any:
      - "derivative or limit fails on target objects"
      - "algebraic multiplicity vanishes under classical point evaluation"
    discriminating_question: "Can you pair your bad objects linearly or multiplicatively against a class of well-behaved 'test' objects?"
    if_yes:
      boost_skill: dualize_space_to_observables (+0.6)
      suppress_skill: metric_limit_completion (-0.3)
    if_no:
      boost_skill: lift_to_resolution_space (+0.5)
    ```

2.  **Slot-Adaptation Table** (in `skills/<id>/patterns.yaml` — tells the agent *how to instantiate* an abstract step in a new field):
    ```yaml
    skill_id: dualize_space_to_observables
    slot: S2_base_and_probes
    mappings:
      - input_structure: "Non-smooth functions on a manifold"
        probe_choice: "Compactly supported smooth test functions C_c^infty"
        base_target: "R or C"
        instance_ref: inst_schwartz_distributions
      - input_structure: "Commutative ring with nilpotents or mixed characteristic"
        probe_choice: "Ring homomorphisms into arbitrary fields (prime ideals)"
        base_target: "Residue fields k(p)"
        instance_ref: inst_grothendieck_spec
      - input_structure: "Commutative Banach/C*-algebra"
        probe_choice: "Multiplicative linear functionals (characters)"
        base_target: "C"
        instance_ref: inst_gelfand_naimark
    transfer_heuristic: "Match your probe's rigidity to the operation you want to preserve by adjointness (e.g., smooth probes preserve differentiation; ring homs preserve multiplication)."
    ```

3.  **Move-Chain Motif** (in `hub/transition_graph.yaml` — multi-step discovery idioms seen across fields):
    ```yaml
    motif_id: CHAIN_LOCAL_TO_GLOBAL_OBSTRUCTION
    sequence:
      - skill: localize_or_relax_constraints      # solve easily on small patches or toy limits
      - skill: obstruction_to_invariant           # package the gluing mismatch as a cocycle/group
      - skill: lift_to_universal_cover_or_bundle  # kill the invariant by enlarging the space
    historical_matches:
      - "Riemann surfaces / analytic continuation -> monodromy -> universal cover"
      - "Local PDE solutions -> sheaf/Čech cohomology -> global section obstructions"
      - "Local gauge fields -> holonomy/curvature -> principal bundles"
    ```

4.  **Trap / Anti-Gravity Detector** (in `hub/meta_patterns.yaml` — detects unproductive loops):
    ```yaml
    trap_id: TRAP_LOCAL_SYNTAX_TWEAKING
    trigger: "Agent has tried >=3 algebraic manipulations inside the same representation and the same obstructing term reappears in disguised form."
    override_action: "Ban same-representation skills for next turn. Force selection from category: [REPRESENTATION_CHANGE, OBJECT_INVENTION]."
    ```

#### How the Parent Hub Turns Patterns into Agent Intuition
"Intuition" for an AI agent means **changing which candidate actions it generates next, which questions it asks first, and which distant analogies sit in its working memory**. The Hub operationalizes intuition via three concrete mechanisms:
1.  **Active Narrowing**: Instead of dumping 50 skills into context, the Hub runs 2–4 binary `discriminating_questions` from `router.yaml` against the agent's current stuck state to prune 90% of the library.
2.  **Cross-Domain Analogy Priming**: When loading a skill, the Hub deliberately picks at least one instance from a **maximally distant domain** that shares the exact same `stuck_id` (e.g., showing Grothendieck's $\text{Spec } R$ to an agent stuck on a quantum field theory observable problem). This breaks domain tunnel vision.
3.  **Cost-Awareness**: Because every instance records `cost_paid`, the Hub tells the agent upfront what sacred assumption it should expect to sacrifice (e.g., "This move usually forces you to give up Hausdorff separation or pointwise values—do not panic and abort when that happens").

---

### 4. RUNTIME WORKFLOW

Suppose an agent is stuck on a problem (for example, trying to define a non-perturbative mass gap mechanism or construct a well-defined product of singular stochastic PDE solutions where naive multiplication diverges).

#### Step-by-Step Execution Loop

**Step 1: Stuck Detection & State Snapshot `[AGENT WORKSPACE]`**
The agent enters Discovery Mode on an explicit trigger (not a vague feeling):
*   3 consecutive attempts produced circular rewrites, divergences, or counterexamples to the current ansatz; OR
*   A concrete blocking obstruction has been isolated (e.g., "multiplying two distributions produces an ill-defined $\delta(0)$ divergence" or "weak-coupling perturbation series misses topological/non-perturbative sectors").

The agent emits a structured `ProblemState`:
```yaml
problem_goal: "Give intrinsic meaning to nonlinear products of singular objects (or isolate non-perturbative energy lower bound)"
current_objects: ["fields phi on R^d", "naive pointwise product", "divergent counterterms"]
exact_obstruction: "Pointwise operations fail at short distances; naive cutoffs break gauge/scale invariance."
failed_approaches: ["direct power series expansion", "standard Sobolev embedding"]
implicit_assumptions: ["objects live in a single fixed function space", "product must be defined pointwise"]
```

**Step 2: Stuck-State Diagnosis & Skill Routing `[PARENT HUB]`**
*   The Hub matches `exact_obstruction` and `failed_approaches` against `taxonomy/stuck_states.yaml`, `hub/router.yaml`, and `hub/meta_patterns.yaml` (Trap Detectors).
*   The Hub asks the agent 2–3 targeted `discriminating_questions` from the matched routing rules.
*   Based on the answers, the Hub returns a **Routing Packet**:
    *   **Top 2 Ranked Skills** (e.g., #1 `dualize_space_to_observables`, #2 `scale_coarse_graining_flow`).
    *   **1 Wildcard Skill** from a different move family (prevents mode collapse).
    *   **2–3 Priming Instances** per skill, at least one from a distant math field.

**Step 3: Skill Execution & Slot Adaptation `[INDIVIDUAL SKILL]`**
*   The agent loads `skill.yaml`, `patterns.yaml` (the Slot-Adaptation Table), and the selected `instances/*.yaml`.
*   It executes steps `S1..Sn` in order inside an isolated scratchpad, answering each `self_questions` entry explicitly before advancing to the next step.
*   At each step, it consults the Slot-Adaptation Table to translate the domain-neutral action into its problem's concrete objects.

**Step 4: The Invention Step `[INDIVIDUAL SKILL]`**
*   The agent executes `invention_step.prompt`. It **must** output a concrete mathematical candidate—not a wish list.
    *   *Bad output*: "We should define a better space where products make sense."
    *   *Required output*: An explicit candidate object, pairing, deformed equation, invariant, or reframed question (e.g., "Replace the field with a hierarchy of multi-scale jets/trees indexed by homogeneity, equipped with a re-centering group action—analogous to Taylor polynomials at a point").

**Step 5: Flat-Imitation Screen `[INDIVIDUAL SKILL]`**
*   Note: This is **not** proof verification. It is a purely structural check against the skill's `flat_imitation_modes` to catch superficial wordplay:
    *   *Did you only rename an existing object?*
    *   *Did your new construction actually change which operations are legal?*
    *   *Did it distinguish two cases that were previously collapsed, or bypass the exact `exact_obstruction` listed in Step 1?*
*   If it triggers a flat-imitation flag, the agent retries Step 4 once by explicitly dropping one item from `implicit_assumptions` in its `ProblemState`.

**Step 6: Output Packaging & Next-Move Decision `[INDIVIDUAL SKILL -> PARENT HUB]`**
*   The skill outputs a typed `DiscoveryArtifact` (`new_object`, `new_representation`, `new_invariant`, `new_conjecture`, or `reframed_question`) plus an updated `ProblemState_next` (including the **new obstruction** or `cost_paid` created by the invention).
*   Control returns to the **Parent Hub**, which inspects `hub/transition_graph.yaml` and chooses one of four transitions:
    1.  **Advance to Direct Exploration**: The obstruction is broken; exit Discovery Mode and work with the new artifact directly.
    2.  **Chain to Next Skill**: The old obstruction transformed into a *new, cleaner* stuck state (e.g., `dualize_space_to_observables` succeeded, but now you have an abstract algebra and need invariants $\to$ Hub routes to `obstruction_to_invariant`).
    3.  **Pivot**: The skill went flat even after retry $\to$ Hub loads Skill #2 from the Routing Packet.
    4.  **Enter Innovation Mode**: Top 2 skills and Wildcard all stalled on the same obstruction $\to$ Hub invokes the Workflow Mutation Engine (Section 5).

---

### 5. INNOVATION

Agents should not "invent new moves" by vague brainstorming. Because skills are structured step-graphs with typed inputs, preconditions, and invention slots, new workflows are generated by applying **five explicit Meta-Operators** to existing skills.

#### The 5 Workflow Mutation Operators

1.  **Serial Composition (Chaining with Adapter)**
    *   *Rule*: Take Skill A whose `output_types` / `cost_paid` creates a state close to Skill B's `breaks_stuck_states`. Wire `A.invention_step -> Adapter Step -> B.S1`.
    *   *Historical precedent*: **Deform into a 1-parameter family** (add viscosity $\epsilon \Delta u$ or heat flow) $+$ **Extract a monotonic energy/entropy invariant** $\to$ Hamilton/Perelman Ricci flow with entropy functionals.
2.  **Assumption Deletion (Precondition Excision)**
    *   *Rule*: Delete one item from `skill.preconditions` and the specific step relying on it; force a new patch step that preserves the remaining steps without that assumption.
    *   *Historical precedent*: Take `dualize_space_to_observables` (Gelfand-Naimark), **delete commutativity**. Points (characters) disappear, forcing you to keep the noncommutative algebra + Dirac operator as the geometry $\to$ **Connes' Noncommutative Geometry**.
3.  **Step Inversion (Reversing the Arrow)**
    *   *Rule*: Take a skill whose invention step computes `Artifact Y` from `Object X`. Invert it: prescribe `Artifact Y` freely, and construct a universal `Object X` realizing `Y`.
    *   *Historical precedent*: Invert "extract homotopy/homology groups from a space" $\to$ "given any group $G$, construct a space whose only homotopy group is $G$" $\to$ **Eilenberg-MacLane spaces $K(G, n)$** and classifying spaces $BG$.
4.  **Domain Transposition (Probe/Category Swap)**
    *   *Rule*: Keep steps `S1..Sn` intact, but force `S2` (the probe, metric, or scaling operator) into an alien mathematical category where it has never been instantiated.
    *   *Historical precedent*: Take **Wilson's Renormalization Group** (integrate out high-frequency modes and rescale in QFT/statistical physics) and transpose the multi-scale decomposition onto nonlinear singular PDEs $\to$ **Hairer's Regularity Structures** / paracontrolled calculus.
5.  **Cross-Fusion (Framing-Operator Swap)**
    *   *Rule*: Take the `stuck_states` and framing steps (`S1–S2`) of Skill A, and graft onto them the `invention_step` operator of Skill B.
    *   *Historical precedent*: Take the combinatorial/graph-theoretic framing of **extremal counting**, and graft onto it the **probabilistic random-object construction** operator $\to$ **Erdős's Probabilistic Method**.

#### Recording Lifecycle: Compounding Without Filling with Noise
Every invention goes through a strict **3-tier promotion pipeline** based purely on *generative utility and structural novelty* (never proof verification):

*   **Tier 0: `inventions/logs/<run_id>.yaml` (Raw Trace)**
    *   Records: `parent_skill_ids`, `mutation_operator`, `modified_steps`, `target_problem_state`, `generated_artifact`, `flat_imitation_result`.
    *   **Invisible to the Hub router.** Does not pollute runtime search.
*   **Tier 1: `inventions/candidates/<cand_id>.yaml` (Candidate Skill)**
    *   A Tier 0 log is promoted to Tier 1 **only if** it passes 3 concrete gates:
        1.  *Non-Redundancy Gate*: Fails the Section 2 Merge Rule against every existing core skill (the step graph genuinely changed, not just wording).
        2.  *Obstruction-Break Gate*: On the stuck problem that triggered Innovation Mode, it produced a concrete artifact that passed the flat-imitation checks *and* was not generated by the parent skills alone.
        3.  *Generalization Rewrite*: The agent strips all problem-specific nouns from the mutated steps to produce a clean `skill.yaml` draft with explicit `flat_imitation_modes`.
*   **Tier 2: `skills/<new_skill_id>/` (Core Skill)**
    *   A Tier 1 candidate is promoted to the Core Library **only after passing the Second-Problem Transfer Test**:
        *   It must successfully execute and generate a non-flat, obstruction-breaking artifact on **at least one independent second problem** in a different subfield, OR cleanly map onto **at least one previously unmapped historical discovery** in `coverage/milestones.yaml` (using the Section 2 3-Part Test).

#### What Distinguishes a Keeper from a Random Combination?
| Dimension | Random Combination (Noise) | Worth Keeping (Real Invention) |
| :--- | :--- | :--- |
| **Step Interface** | Awkward seam; Skill B ignores what Skill A built. | Skill A's output directly becomes the input material for Skill B's core step. |
| **Obstruction Resonance** | Produces a messy object that leaves the original impasse untouched. | Directly dissolves a specific `stuck_id` that both parent skills stalled on. |
| **Noun-Stripping** | Collapses into nonsense once you remove the specific problem's nouns. | Survives noun-stripping and transfers cleanly to a second, unrelated problem. |

---

### 6. V1

Do not build 100 skills before testing whether the runtime architecture actually beats an LLM reading prose math history. V1 should be a tight, end-to-end vertical slice designed to **prove or kill the core thesis** in weeks.

#### Minimal V1 Contents

**1. Six Core Skills (18 Structured Instances total — 3 per skill across distinct domains)**
Chosen to cover genuinely different move families and stress cross-domain routing:

1.  **`dualize_space_to_observables`** (Invert space into an algebra of probes)
    *   *Instances*: Gelfand-Naimark ($C^*$-algebras), Grothendieck's $\text{Spec } R$ (algebraic geometry), Schwartz Distributions (analysis/PDEs).
2.  **`obstruction_to_invariant`** (Package the exact reason a naive construction fails into an algebraic object)
    *   *Instances*: Poincaré fundamental group/homology (topology), Galois group of a field extension (algebra), Čech/sheaf cohomology (local-to-global patching in complex analysis/geometry).
3.  **`deform_into_continuous_family`** (Embed a rigid/hard object into a parameterized family with a trivial endpoint and track its evolution)
    *   *Instances*: Riemann's analytic continuation of $\zeta(s)$ (number theory/complex analysis), Morse theory / homotopy continuation (topology), Hamilton's Ricci flow (differential geometry).
4.  **`formal_quotient_adjunction`** (Adjoin a formal solution to a blocking relation and quotient out by the ideal/equivalence)
    *   *Instances*: Kronecker's $\mathbb{F}[x]/(p(x))$ / $\mathbb{C}$ (algebra), Localization of rings $S^{-1}R$ (commutative algebra), Grothendieck group $K_0$ completing a monoid into a group (K-theory).
5.  **`lift_to_untangled_space`** (Lift a multivalued, singular, or constrained problem into a higher-dimensional/auxiliary space where it becomes simple, then project back)
    *   *Instances*: Riemann surfaces / covering spaces (complex analysis), Desargues/Poncelet projective plane adding points at infinity (geometry), Hironaka/blow-up resolution of singularities or phase-space microlocal lifting (geometry/PDEs).
6.  **`minimal_extremal_counterexample`** (Assume failure, isolate a minimal/extremal breaking object, and exploit extremality to force rigid structure)
    *   *Instances*: Fermat's infinite descent on $x^4+y^4=z^2$ (number theory), Minimal counterexample / Kempe chains in the 5-color theorem (graph theory), Noetherian induction / minimal prime ideals (algebra).

**2. Minimal Taxonomy & Hub (3 Functions Only)**
*   `taxonomy/stuck_states.yaml`: 10–12 crisp, observable stuck states covering the 6 skills (with deliberate overlaps so routing isn't trivial).
*   **Hub Function 1 — `diagnose_and_route(problem_state)`**: Runs 2–3 discriminating questions from `router.yaml`, outputs top-2 skills + 1 cross-domain priming instance per skill.
*   **Hub Function 2 — `compile_patterns()`**: Builds each skill's Slot-Adaptation Table and `runtime_index.json` from the 18 instance files.
*   **Hub Function 3 — `mutate_on_stall(failed_skill, problem_state)`**: Implements just **two** mutation operators (Serial Composition and Assumption Deletion) to test Section 5 end-to-end.

#### The Concrete Prove-or-Kill Test

**Benchmark: 24 Stuck-Problem Tasks (Zero Overlap with the 18 V1 Instances)**
*   **16 Disguised Historical Breakthroughs**: Take 16 major breakthroughs *not* in V1 whose moves relate to the 6 skills or simple compositions/mutations of them (e.g., *Stone duality*, *p-adic numbers*, *Fourier's heat representation*, *Connes' noncommutative space* [tests Assumption Deletion!], *Eilenberg-MacLane spaces*, *Nash-Moser / implicit function deformation*, *Pontryagin duality*, *Gromov hyperbolic boundaries*, *Gaussian elimination/homological syzygies*).
    *   *Critical rule*: Present ONLY the **pre-discovery stuck state**, stripped of all modern names and reframed with neutral notation so the base LLM cannot simply retrieve the textbook solution from pretraining memory.
*   **8 Hard Open-Ended Formulation Tasks**: Real research bottlenecks (e.g., toy non-perturbative confinement models, singular PDE product formulations, combinatorics/graph-limit problems where standard invariants fail) where the goal is to propose a genuinely new object, representation, or invariant.

**Three-Way Controlled Comparison (Same Underlying Base LLM)**
*   **Baseline A (Raw LLM)**: Given the stuck problem + "You are stuck. Invent a new mathematical object, representation, or reframing to break the impasse."
*   **Baseline B (Static Book Control — the most important control)**: Given the stuck problem + Pólya's heuristics + raw prose summaries of the exact same 18 historical discoveries in context. *(Tests whether structured routing + executable skills actually beat just reading math history.)*
*   **Treatment (V1 Architecture)**: Runs the full Step 1–6 Runtime Workflow using the V1 Hub, Skills, Slot-Adaptation Tables, Flat-Imitation Screens, and Innovation fallback.

**Blind Scoring Rubric (Strictly Discovery Generation — No Proof Verification)**
Blind human mathematicians (or a calibrated multi-expert panel) score anonymized outputs from A, B, and Treatment on four concrete metrics:
1.  **Obstruction Break (0–3)**: Does the invented object/framing actually attack the specific structural impasse? (`0` = irrelevant/stuck in same frame; `3` = directly dismantles the blocking mechanism.)
2.  **Operational Concreteness (0–3)**: Is the new artifact defined sharply enough that a mathematician could immediately start computing or testing conjectures with it? (`0` = hand-waving prose; `3` = explicit candidate definition/pairing/invariant.)
3.  **Structural Isomorphism (0–3)** *(on the 16 disguised historical tasks)*: Does the generated move recover the genuine structural mechanism of the historical breakthrough (or an equally potent alternative)?
4.  **Flat-Imitation Rate (%)**: Fraction of runs that produce renamed variables or circular wish-list definitions ("define a nice space $X$ where the problem is easy").

**Explicit Prove / Kill Criteria**
*   **PROVE (Scale to full math)**:
    *   Treatment beats **Baseline B (Static Book Control)** by **$\ge 25\%$** on combined Obstruction Break + Operational Concreteness.
    *   Treatment cuts **Flat-Imitation Rate** by at least **half** compared to Baseline A.
    *   Hub `diagnose_and_route` places the right skill (as judged post-hoc by experts) in its top-2 shortlist on **$\ge 75\%$** of the 16 historical tasks.
    *   At least **2** of the stall-triggered Innovation runs produce a Tier-1 Candidate Skill that passes the Non-Redundancy and Obstruction-Break gates.
*   **KILL / REDESIGN**:
    *   If Treatment does **not** beat Baseline B (Static Book Control): the structured skill/hub machinery is dead weight—an LLM reading historical prose already extracts whatever transfer is possible.
    *   If Hub routing accuracy is **$< 55\%$**: `stuck_states.yaml` symptoms are too noisy to diagnose an impasse before knowing the answer; redesign the diagnostic taxonomy before adding more skills.
    *   If Flat-Imitation Rate stays **$> 40\%$** under Treatment: the skill steps are still too abstract (unit of grouping is too broad) and must be split into sharper operational moves.
