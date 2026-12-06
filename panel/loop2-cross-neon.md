Re-run after OpenRouter credits were restored (the earlier Loop 2 cross-examination calls failed with HTTP 402; this replaces that failure record).

# Loop 2 Cross-Examination — Gemini 4 Neon

**Review scope note:** Astra reviewed the post-Loop 1 synthesis and 220-attempt prototype; Opus and Neon reviewed `DIRECTION-V2.md` (which had prematurely incorporated Astra's solo Loop 2 review) alongside the conflicting `ARCHITECTURE.md`. Every raw flaw ID across all three hunts (14 Astra + 22 Opus + 22 Neon = 58 entries) is evaluated below with a mechanical disposition (`ACCEPT`, `REJECT`, or `MERGE -> <ID>`) and mapped to canonical clusters (`C1`–`C42`).

---

## 1. Per-Flaw Cross-Examination

### A. Astra's Flaws (`Astra-1` to `Astra-14`)

- **`Astra-1` (Treatment and endpoint still miss each other, F1/F4/F9) — ACCEPT [C1].** The prototype checkers reward bare answers rather than downstream representation utility, making the reported 0.94 vs. 0.22 gap uninformative for discovery. I accept the flaw while flagging below (`Neon-S4`) that a naive i.i.d. fixed-consumer assay is itself too narrow a replacement.
- **`Astra-2` (Specification has no executable critical path) — ACCEPT [C2].** Bundling routing, multi-card decks, probes, and adjudicators into v1 creates a multi-subsystem build before the first informative observation. Separating `harness_ready`, `experiment_eligible`, and `claim_supported` is essential engineering hygiene.
- **`Astra-3` (No identified card effect in actual execution path, F7/F8/X1/X2) — ACCEPT [C3].** Swapping hard-coded white-box procedures is not a card contrast, and a straw control or leaked generator access invalidates any lift. Freezing a single declared prompt slot behind an authorship firewall with blind control review is mandatory.
- **`Astra-4` (One family cannot supply family-cluster power, F7/F21/D2) — ACCEPT [C4].** Seeds from one generator cannot estimate between-mechanism variance, and Astra rightly exposes that D2's "one card, one assay" does *not* make a null attributable to a single cause. Scoping v1 claims strictly to fresh draws from one named generator version is honest and necessary.
- **`Astra-5` (Feasibility, power, and "worth building" are disconnected) — ACCEPT [C5].** Running confirmation without a prespecified minimum worthwhile effect, spend cap, and discordant-pair sensitivity analysis invites spending the whole budget on an unresolved confidence interval. Separating calibration, power pilot, and locked confirmation prevents sunk-cost tuning.
- **`Astra-6` (D1's "yield" has no stable unit) — ACCEPT [C6].** "Count of distinct qualifying artifacts" invites container-packing, aliasing, and workspace resubmission gaming. I accept the flaw fully, though I note a fix contradiction below between Astra/Opus's binary endpoint and Neon's continuous max-utility endpoint.
- **`Astra-7` (Finite hidden tests can be unreliable labels even without leaks) — ACCEPT [C7].** Secrecy (X3/X8) does not guarantee grading precision; noisy finite hidden samples blur the qualification boundary and inflate misclassification error. Freezing paired hidden draws, bounding boundary misclassification error, and retaining raw utility alongside the pass bit is a sharp catch.
- **`Astra-8` (An "independent oracle" can independently implement the wrong question, F3/F9) — ACCEPT [C8].** Differential tests catch coding bugs but not shared misunderstandings of the contract, and collapsing verdicts into legacy `FAILURES` buckets destroys auditability. Witness-based behavioral specs and storing typed raw verdicts offline are strictly better.
- **`Astra-9` (Replayable traces can themselves leak qualification, F6/F9/F22/X8) — ACCEPT [C9].** Public IDs, hashes, and error logs can leak hidden-test state, and X8's literal byte-equality test breaks on live nondeterministic LLM APIs unless executed over a replayed model/tool tape. I accept the trace-isolation and replay-tape fix, while disagreeing below with Astra's deferral of sandboxed Python submissions (X4).
- **`Astra-10` ("Equal budget" and ITT leave two degrees of freedom, F6/F10/F26) — ACCEPT [C10].** Leaving instruction tokens, cached context, reasoning tokens, failed tool calls, and infrastructure outages unpriced breaks budget parity and lets censoring bias ITT denominators. A hard resource vector plus arm-blind incident disposition is mandatory.
- **`Astra-11` (Several proposed acceptance tests cannot prove their fix) — ACCEPT [C11].** Loop 1 turned scientific outcomes (recall inference from ties, grammar-enumerator failure, second-consumer transfer) into brittle pass/fail CI assertions. Separating deterministic CI invariants from empirical audits and signed prose review cleans up broken verification logic.
- **`Astra-12` (D5 probes can become an unfunded second experiment) — ACCEPT [C12].** Probe-gating is moot in a single-card v1 and its false-reject threshold conflates probability with resource cost. Cutting probe-gating from v1 is right—provided it is not conflated with cutting the agent's in-loop exploratory workbench on public instances (`Neon-M1`).
- **`Astra-13` (D3/D6/D7 specify evidence labels, not a release decision) — ACCEPT [C13].** Cutting adaptive routing, automated promotion, and merging from v1 avoids premature lifecycle complexity before one card is validated. I accept the v1 cut while disagreeing below on post-v1 D6 (FWER vs. canary funnel).
- **`Astra-14` (The amendment itself has no authoritative migration record) — ACCEPT [C14].** Multiple competing documents, dangling IDs (X1–X8 announced as nine), and unarchived legacy specs let builders cherry-pick incompatible designs. A machine-checked Decision Manifest driving the runtime allowlist is the top governance prerequisite.

---

### B. Opus's Flaws (`Opus-1` to `Opus-22`)

- **`Opus-1` (Two Constitutions [N]) — MERGE -> `Astra-14` [C14].** Specializes and concretizes `Astra-14` on the exact `DIRECTION-V2.md` vs. `ARCHITECTURE.md` split, showing how `ARCHITECTURE.md` silently reinstates F6, F8, F11, F13, F15, F16, F17, and F20. Archiving `ARCHITECTURE.md` and enforcing the Decision Manifest in CI closes both entries together.
- **`Opus-2` (Format-Compliance Confound [N]) — ACCEPT [C15].** If the representation card specifies the target artifact format while the generic control does not, the card can win purely on schema admissibility rather than discovery. Giving both arms identical artifact contracts/templates and decomposing admissibility vs. conditional qualification is a crucial catch.
- **`Opus-3` (No Placebo Card: Structure versus Move [N]) — ACCEPT [C16].** Collapsing Loop 1's F7 arms down to card vs. prose control confounds move content with numbered-step scaffolding and token length. A structure-matched placebo card is required before claiming the *move itself* drives lift (staged to respect budget—see Contradictions).
- **`Opus-4` (Firewall Inverted by Build Order [S: X1, X2]) — MERGE -> `Astra-3` [C3].** Identifies the exact implementation failure of `Astra-3`'s X1/X2 firewall inside `DIRECTION-V2.md`'s build order (authoring the assay and cheat fixtures in step 2 before authoring the card in step 3). Freezing the card/control before assay authoring or enforcing a logged read-permission boundary fixes both.
- **`Opus-5` (Referee as In-Loop Oracle [S: X8, F9]) — ACCEPT [C17].** Distinct from `Astra-9`'s passive trace side-channels: `ARCHITECTURE.md` Step 7 explicitly hands mid-loop artifacts to an engine Referee, enabling direct grader hill-climbing. Physically splitting a public exploration service from a one-shot post-lock qualification service closes this completely.
- **`Opus-6` (Single-Consumer and DSL Lock-in [S: X7, X4]) — ACCEPT [C18].** Dropping X7 to one consumer allows inductive-bias gaming, and omitting X4's grammar-only baseline lets syntax-guided search masquerade as representation discovery. Both dual structurally distinct consumers and a compute-matched blind enumerator ceiling belong in assay validation.
- **`Opus-7` (Cue Is the Card [M]) — ACCEPT [C19].** Frontier models already know named heuristics; if a one-line cue ("consider inventing a new representation") matches an 800-token procedure, the entire card-library format has zero incremental value. A name-only arm is an essential, cheap falsifier of the library thesis.
- **`Opus-8` (Rewrite Treadmill [N]) — ACCEPT [C20].** Retiring and rewriting cards after nulls at unadjusted $\alpha$ inflates familywise false positives and leaks assay structure across iterations. Capping rewrites (e.g., $\le 2$) with alpha spending and transcript-blind re-authoring closes the sequential leakage loop.
- **`Opus-9` (The Moment Is Never Tested [M]) — ACCEPT [C21].** Giving a card unconditionally at episode start validates static prompting, not the core "right move at the right moment" routing thesis. A v1.5 timing gate (trigger-fired vs. random-step vs. start-injected) is required before investing in trigger schemas or routers.
- **`Opus-10` (Self-Tagged State [S: F13]) — ACCEPT [C22].** `ARCHITECTURE.md` Step 3 restores LLM self-diagnosis under the guise of quoting its own 200-word note, directly violating F13. All routing signals must be deterministic harness predicates over typed workspace state, with semantic self-tags dropped.
- **`Opus-11` (200-Word Note versus Typed Workspace [N]) — ACCEPT [C23].** Replacing F18's typed blackboard with an agent-rewritten 200-word prose summary destroys exact counterexample witnesses and breaks mechanical state checks. A harness-owned append-and-pin typed store with rendered context views is strictly necessary.
- **`Opus-12` (Non-Stationary First-Move Credit [S: F11, F18]) — ACCEPT [C24].** Refitting first-move IPW weights while moves 2–4 follow a changing router makes the estimand drift across versions, and shrinking toward the historical prior violates F8/F17. Multi-move refits require a frozen uniform continuation policy, version-pinned cells, and a uniform prior.
- **`Opus-13` (Selective Grading Holes [N]) — ACCEPT [C25].** Excluding `unrated` episodes biases card denominators when ungradeability varies by move, and `partial` credit creates an obvious X3 Goodhart target for cheap intermediates. Dropping `partial` and running both unrated-as-fail and unrated-as-missing sensitivity checks closes both holes.
- **`Opus-14` (Invention Roll Returns [S: F20]) — ACCEPT [C26].** `ARCHITECTURE.md` Step 5 resurrects live 10% prose-mutation rolls and premature promotion before base cards even beat control. Deleting Step 5 from the runtime and keeping recipe composition offline-only restores F20.
- **`Opus-15` (Free-Text Dead Ends [S: F15]) — ACCEPT [C27].** `ARCHITECTURE.md`'s one-line `dead_ends` and free-text `ruled_out` entries re-open the exact overgeneralization channel F15 closed. Enforcing harness-stored scoped witness tuples `(claim, assumptions, world_version, witness, strength)` is required.
- **`Opus-16` (Analogy Merge Drops the Dictionary [S: F27]) — ACCEPT [C28].** Merging `unify-two-fields` into `analogy` without an executable dictionary slot or harness commutation check allows poetic analogies to pass as artifacts. Restoring `artifact: dictionary` with non-degeneracy commutation checks closes F27.
- **`Opus-17` (Question Artifact Resurrected [S: F29]) — ACCEPT [C29].** `ARCHITECTURE.md` re-admits `"question"` as a target artifact type with no usefulness assay, violating F29. Schema validation must reject `type: question` until a dedicated question-utility assay exists.
- **`Opus-18` (Phantom Loop 2 [M: provenance]) — ACCEPT [C30].** `DIRECTION-V2.md` cited an unfinished solo review as "Loop 2 finished with one model voice," breaking audit traceability between flaws and design edits. Hash-pinned provenance links from every manifest change to committed review artifacts prevent phantom consensus.
- **`Opus-19` (Difficulty Not Calibrated [M]) — ACCEPT [C31].** Binary endpoints near 0 or 1 destroy statistical power regardless of sample-size pricing. Calibrating generator difficulty on a disjoint set into a 0.3–0.6 control band before the pilot is essential—though the band must be verified on the target model's pilot rather than relying solely on a third model whose reasoning profile may differ (`Neon-M5`).
- **`Opus-20` (One Draw per Task [M]) — REJECT.** Statistically mistaken: with one paired draw per task ($m=1$), temperature sampling noise is already captured in the paired-difference variance and does *not* falsely bias arm estimates. At a fixed total episode budget $B = T \cdot m$, splitting budget into $m \ge 2$ draws across half as many independent tasks strictly *reduces* power whenever between-task treatment variance is nonzero; replicate draws are an optional variance-decomposition diagnostic, not a validity requirement.
- **`Opus-21` (Silent Endpoint Switch [N]) — MERGE -> `Astra-14` [C14].** Undocumented supersession of D1's count endpoint by `DIRECTION-V2`'s binary single-submission is a direct instance of missing Decision Manifest migration tracking (`Astra-14`).
- **`Opus-22` (Archive Pointers in Cards [S: F8, minor]) — ACCEPT [C32].** Rendering the `sources` field (famous names like Cantor or Galois) into runtime context reintroduces pretraining-recall cues. Stripping `sources` from runtime renders and linting against proper-noun archive lists is a trivial, clean fix.

---

### C. Neon's Flaws (`Neon-S1`–`S8`, `Neon-G1`–`G8`, `Neon-M1`–`M6`)

- **`Neon-S1` (Split-Brain Resurrection of Self-Diagnosed Stuck-States, F13) — MERGE -> `Opus-10` [C22].** Identical F13 diagnosis of `ARCHITECTURE.md` Step 3; adds the useful refinement that `DIRECTION-V2` never defined mechanical predicates for semantic tags (`S3`, `S4`, `S6`), so those keys must be dropped rather than hand-waved.
- **`Neon-S2` (Free-Text Dead Ends Survived the Purge, F15) — MERGE -> `Opus-15` [C27].** Identical F15 diagnosis of `ARCHITECTURE.md`'s free-text `dead_ends` and `ruled_out` fields poisoning narrowed follow-up hypotheses.
- **`Neon-S3` (Unsolved Multi-Move Credit Assignment, F18) — MERGE -> `Opus-12` [C24].** Same F18 multi-move attribution flaw in `ARCHITECTURE.md`'s first-move-only IPW refit; note the staging tension below between Opus's post-v1 deferral and Neon's earlier multi-move horizon.
- **`Neon-S4` (Operational Definition of Discovery Collapsed into Feature Engineering, F1) — ACCEPT [C33].** Even after fixing `Astra-1`, scoring representations solely on i.i.d. prediction gain for one consumer rewards superficial feature engineering (polynomial kernels) rather than structural discovery. Requiring out-of-distribution regime-shift generalization or asymptotic/amortized compression separates structural lifts from local curve-fitting.
- **`Neon-S5` (In-Loop Referee Reintroduces Grader Leakage and Log Corruption, F6/F9/X8) — MERGE -> `Opus-5` [C17].** Same Step 7 in-loop Referee violation as `Opus-5` (its JSONL log reversion overlaps `Astra-14`/`Opus-1`).
- **`Neon-S6` (Premature A Priori Merges and Unscorable Cards Survived, F4/F16) — ACCEPT [C34].** While its F16 a-priori-merge critique overlaps `Opus-1`/`Opus-16`, `Neon-S6` uniquely flags that `ARCHITECTURE.md`'s 10-card deck retains `thought-experiment` and `diagonal` despite zero executable engine worlds capable of scoring them (F4). CI must verify every routable card maps to at least one scorable world family.
- **`Neon-S7` (Prose-Mutation Workflow Innovation Snuck Back Into Step 5, F20) — MERGE -> `Opus-14` [C26].** Identical F20 catch against `ARCHITECTURE.md` Step 5's 10% live prose-mutation roll.
- **`Neon-S8` (The DSL Ontology Leak Remains Unsolved and Fatal, X4) — MERGE -> `Opus-6` [C18].** Diagnoses the exact same X4 DSL lock-in flaw as `Opus-6`, differing on the remedy (sandboxed bounded-LOC pure Python vs. audited DSL—resolved in Contradictions).
- **`Neon-G1` (One-Shot Frozen Submission Strangles Iterative Discovery) — ACCEPT [C35].** Collapsing the agent into one-shot text generation to preserve X8 prevents iterative hypothesis testing, residual inspection, and refinement on known data. Separating unlimited-within-budget public-instance iteration from a single frozen final submission evaluated on hidden tests preserves both discovery realism and strict X8 isolation.
- **`Neon-G2` (Sterilized Checklist Cards Destroy Analogical Triggering) — REJECT.** On hostile re-examination, demanding synthetic micro-schemas inside v1 cards is premature prompt engineering before we even know whether procedural cards beat a one-line cue (`Opus-7`), and adding exemplars risks re-opening X1 conceptual leakage. Keep it as a strictly post-pilot hypothesis only if sterile procedural cards tie the cue arm.
- **`Neon-G3` (The 200-Word State Note Enforces Premature Summarization Amnesia) — MERGE -> `Opus-11` [C23].** Identical diagnosis of `ARCHITECTURE.md`'s lossy 200-word prose state note destroying exact boundary values and counterexamples across moves.
- **`Neon-G4` (Unconditional Random Exploration Poisons Generation) — ACCEPT [C36].** Sampling uniformly over *structurally inapplicable* cards injects artificial failures into the treatment arm and wastes pilot budget. Moot in single-card v1, but mandatory once $\ge 2$ cards exist: condition uniform sampling on deterministic mechanical preconditions and log exact conditional propensities.
- **`Neon-G5` (Single-Card v1 Isolation Creates False Negatives on Catalyst Moves) — ACCEPT [C37].** Testing a second-stage catalyst like `invent-representation` cold on raw problem text without computed tables or baseline residuals risks an artificial null. Crucially, this can be fixed *without* abandoning single-card v1: populate the shared initial workspace (or run a fixed pre-branch exploratory warm-up) identically for all arms before branching.
- **`Neon-G6` (Fixed-Consumer Compute/Prediction Gates Penalize Conceptual Breakthroughs) — MERGE -> `Neon-S4` [C33].** Charging encoding/decoding overhead on a single toy instance rather than amortizing across an OOD batch is the cost-accounting facet of `Neon-S4`'s feature-engineering collapse. Amortizing transform cost over multi-instance held-out batches closes both.
- **`Neon-G7` (Incompatible Dual Specifications Guarantee Broken Implementation) — MERGE -> `Astra-14` [C14].** Exact duplicate of `Opus-1` and `Astra-14` on the `DIRECTION-V2.md` vs. `ARCHITECTURE.md` conflict.
- **`Neon-G8` (Aggressive `flat_if` Stop Conditions Abort Slow-Burn Reframing Moves) — ACCEPT [C38].** Hard per-card aborts when intermediate steps fail to produce a passing artifact bias selection toward shallow empirical moves over reframing moves that generate informative counterexamples. Moot in single-card v1, but required in any multi-move loop: define `flat` as zero workspace state delta, not a refuted concrete attempt.
- **`Neon-M1` (No Exploratory Compute Workbench Inside the Generation Loop) — ACCEPT [C39].** Treating discovery as pure text-in/text-out forces LLM mental arithmetic and starves computational moves (`small-cases`, `invariance`, `anomaly`). Providing both treatment and control an identical, metered, sandboxed Python/SymPy/NumPy REPL over public observations (writing directly into typed workspace tables) is foundational.
- **`Neon-M2` (Strictly Serial Single-Track Search Prevents Parallel Divergence) — REJECT.** Parallel branch-and-cull is a search-algorithm upgrade, not a flaw in testing whether a discovery card helps an agent. Introducing tree search in v1 directly violates `Astra-2`'s critical path and confounds card effects with inference-time search mechanics; defer to post-v1.
- **`Neon-M3` (The "Checklist Lobotomy" Tax) — ACCEPT [C40].** Rigid 6-step fill-in-the-blank card templates induce instruction-compliance overhead that can cause frontier models to miss simpler shortcuts found by an unscripted control. Cards must be written as cognitive operators with an explicit pivot/escape hatch and audited on a shortcut-present diagnostic fixture.
- **`Neon-M4` (Unspecified Active-Query vs. Passive-Observation Interface) — ACCEPT [C41].** Static observation tables and budgeted active-query oracles support fundamentally different mathematical moves (`extremal` and `vary-assumption` are active-query operators). Declaring Tier-1 (passive) vs. Tier-2 (active public query) in the engine ABI prevents misapplying cards to incompatible worlds.
- **`Neon-M5` (Unmatched Test-Time Compute Against Native Reasoning Models) — ACCEPT [C42].** Modern reasoning models natively run implicit `small-cases` and `extremal` checks inside extended thinking; uncharged thinking tokens ruin budget parity (`Astra-10`), and cards duplicating native CoT will lose. Including thinking tokens in the shared envelope and prioritizing cards with low unprompted base-model invocation rates on pilot failures is critical.
- **`Neon-M6` (Zero Conceptual Accumulation Across Episodes) — REJECT.** Wake-sleep abstraction libraries are a separate Stage-3 research agenda, not a defect in v1's card-evaluation design. Demanding cross-episode operator synthesis before proving one static card beats control directly violates `Astra-2` (specification overload).

---

## 2. Explicit Contradictions Between Hunts

1. **Artifact Medium in v1 — Bounded DSL vs. Sandboxed Pure Python (`Astra-9` vs. `Neon-S8` & `Opus-6`):**
   - *Conflict:* `Astra-9` defers general executable submissions (X4) as L-cost platform work and keeps a bounded DSL for v1; `Neon-S8` says a bespoke DSL plants the ontology and demands bounded pure Python in v1; `Opus-6` keeps the DSL only if a grammar-only enumerator fails a strict ceiling.
   - *Position:* **Take `Neon-S8` + `Opus-6`'s enumerator audit.** A restricted pure-Python transform function $\phi(x)$ (AST-whitelisted math/array primitives, zero I/O, strict CPU/memory cap) is *easier* to standardize across worlds than custom per-family DSLs, removes ontology planting, and still gets validated against `Opus-6`'s blind enumerator ceiling.

2. **Episode Execution — Single-Shot vs. Iterative Public Workbench (`Astra-2`/`DIRECTION-V2` vs. `Neon-G1`/`Neon-M1`):**
   - *Conflict:* `Astra-2` trims v1 to a single-shot session with minimal tooling; `Neon-G1`/`M1` argue one-shot text-only reasoning strangles iterative discovery.
   - *Position:* **Take `Neon-G1`/`M1` behind `Opus-5`/`Astra-9`'s hard wall.** Giving both arms an identical metered REPL over *public* observations before one locked submission to the *hidden* Referee adds minimal infrastructure (one sandbox container) while preventing a false null caused by mental-arithmetic limits, with zero X8 leakage.

3. **v1 Scope & Arm Structure (`Astra-2` vs. `Opus-3`/`Opus-7`/`Opus-D2` vs. `Neon-D2`/`Neon-G5`):**
   - *Conflict:* `Astra-2` wants 2 arms (1 card vs. 1 control) on 1 family; `Opus` wants 4 arms (control, name-only, placebo, card) on 1 family; `Neon-D2` wanted a 3-card triad across 2 families.
   - *Position:* **Hybrid favoring `Astra-2` on scope, `Opus-7` on causal control, and `Neon-G5`/`M1` on warm-up.** Run **1 card on 1 family** in v1 (avoiding `Neon-D2`'s scope explosion), eliminate `Neon-G5`'s cold-start starvation by giving all arms a shared pre-populated workspace/REPL, and stage Opus's arms sequentially to protect `Astra-5`'s budget: run **3 arms first** (format-matched control per `Opus-2`, name-only cue per `Opus-7`, full card), and fund the structure-matched placebo (`Opus-3`) only if the full card beats the name-only cue.

4. **Consumer Count — One vs. Two (`Astra-1`/`Astra-11` vs. `Opus-6`/`Neon-G6`):**
   - *Conflict:* `Astra-1`/`Astra-11` prefer one fixed consumer unless claiming cross-consumer robustness and warn against treating second-consumer surprise as a CI build break; `Opus-6` and `Neon-G6` require $\ge 2$ structurally distinct consumers (X7).
   - *Position:* **Take `Opus-6` for evaluation, `Astra-11` for CI.** Two cheap, distinct consumers (e.g., linear + tree/symbolic learner) on OOD batches defeat single-consumer bias at low cost; record both scores empirically rather than asserting brittle CI failures if a valid transform helps one family more than another.

5. **Primary Endpoint D1 — Binary Bit vs. Max-Utility Continuous Score (`Astra-6`/`Opus-D1` vs. `Neon-D1`):**
   - *Conflict:* `Astra-6` and `Opus-D1` choose binary single-submission qualification; `Neon-D1` chooses continuous max-utility (0 if non-qualifying) to distinguish deep structural lifts from barely-passing features.
   - *Position:* **Binary primary (`Astra-6`) with `Opus-2` admissibility decomposition, plus continuous OOD utility (`Neon-D1`/`S4`) as preregistered co-primary/secondary.** Binary has clean power math and avoids outlier variance in small pilots; retaining continuous raw utility (`Astra-7`) preserves depth sensitivity without complicating the v1 go/no-go gate.

6. **Post-v1 Promotion Statistics D6 — Strict FWER vs. Canary + Replication (`Astra-13`/`Opus-D6` vs. `Neon-D6`):**
   - *Conflict:* `Astra-13`/`Opus-D6` require full-process FWER control over releases; `Neon-D6` argues FWER crushes discovery power and proposes BH-FDR screening into a capped ($\le 10\%$) canary tier followed by held-out replication.
   - *Position:* **Take `Neon-D6` for screening/canary traffic, `Opus-D6` for full-deck promotion.** Bounding canary traffic caps production regret while preserving screening power; requiring fresh held-out replication before main-deck release enforces `Astra-13`'s release discipline.

7. **Post-v1 Probe Design D5 — Cut vs. Deep-Shot Reserve (`Astra-12`/`Opus-D5` vs. `Neon-D5`):**
   - *Conflict:* `Astra-12`/`Opus-D5` cut probe-gating in v1; `Neon-D5` proposed a 25% protected deep-shot reserve.
   - *Position:* **Take `Astra-12`/`Opus-D5` for v1.** Probe-gating does not exist in a single-card v1; keep `Neon-D5`'s deep-shot reserve solely as an experimental arm if probe-gating is ever introduced post-v1.

8. **Card Content Style — Minimalist vs. Synthetic Micro-Schemas (`Opus-7`/`Opus-22` vs. `Neon-G2`):**
   - *Conflict:* `Opus-7`/`22` strip cards down and test whether a 1-line cue suffices; `Neon-G2` adds synthetic toy schemas to avoid sterile checklists.
   - *Position:* **Take `Opus-7`/`22`.** Adding exemplars before testing cue vs. procedural card risks X1 leakage; I rejected `Neon-G2` above accordingly.

---

## 3. Summary Accounting

### (1) Count of Distinct Flaws After Merging
- **Raw flaw entries evaluated:** 58 (14 Astra + 22 Opus + 22 Neon).
- **Rejected:** 4 (`Opus-20`, `Neon-G2`, `Neon-M2`, `Neon-M6`).
- **Merged into earlier canonical flaws:** 12 (`Opus-1`, `Opus-4`, `Opus-21`, `Neon-S1`, `Neon-S2`, `Neon-S3`, `Neon-S5`, `Neon-S7`, `Neon-S8`, `Neon-G3`, `Neon-G6`, `Neon-G7`).
- **Distinct accepted flaws:** **42** (`C1`–`C42`), which split cleanly into:
  - **29 active v1 design/methodology flaws** (`C1`–`C16`, `C18`–`C21`, `C30`–`C31`, `C33`, `C35`, `C37`, `C39`–`C42`), and
  - **13 `ARCHITECTURE.md` / post-v1 zombie regressions** (`C17`, `C22`–`C29`, `C32`, `C34`, `C36`, `C38`) that are neutralized immediately once `ARCHITECTURE.md` is archived under `C14`, and remain guardrails whenever multi-card/multi-move stages are restored.

### (2) Flaws All Three Models Accept
All three models converge (explicitly or via merged equivalents and D1–D7 alignment) on the following core defects:
1. **No single authoritative spec / Decision Manifest** (`C14`: `Astra-14`, `Opus-1`, `Opus-21`, `Neon-G7`).
2. **Prototype checkers measure bare answers, not representation discovery** (`C1`: `Astra-1`; extended by `Neon-S4` and accepted in Opus's concessions/review).
3. **Authorship firewall & control integrity** (`C3`: `Astra-3`, `Opus-4`; Neon concedes F8/X1 principles).
4. **Hard hidden-test / Referee noninterference** (`C9` & `C17`: `Astra-9`, `Opus-5`, `Neon-S5`).
5. **X4 DSL ontology lock-in risk** (`C18`: `Opus-6`, `Neon-S8`; flagged as stop-point in Astra's build order and `Astra-11`).
6. **D1's "count of distinct discoveries" endpoint is unstable/gameable** (`C6`: `Astra-6`, `Opus-D1`, `Neon-D1` all reject the count endpoint).
7. **D2's claim that a one-card null is single-cause attributable is false** (`C4` & `C37`: `Astra-4`, `Opus-D2`, `Neon-G5`/`D2`).
8. **D4 Yang-Mills stays permanently out of runtime and claims** (unanimous across all three).
9. **D3 router stays frozen in v1; no live learning or Step-5 invention** (`C2`, `C13`, `C26`: unanimous on frozen v1 and cutting live invention).
10. **All `ARCHITECTURE.md` Loop 1 regressions cannot ship** (`C22`–`C29`, `C32`, `C34`: Opus and Neon explicitly ban them; Astra's `C2`/`C13`/`C14` cut the entire unverified stack).

*(Notable two-way convergence worth flagging: on **D7**, Opus and Neon independently rejected TOST equivalence and converged on leave-one-out portfolio non-inferiority ablation.)*

### (3) Disagreements That Remain Open
1. **D1 exact v1 endpoint:** Binary qualification bit (`Astra-6`, `Opus-D1`) vs. continuous max-utility OOD score (`Neon-D1`), or binary primary + continuous secondary.
2. **D2 v1 scope and arm count:** Minimal 2-arm 1-card (`Astra-2`) vs. 4-arm 1-card (`Opus-3`/`7`/`D2`) vs. staged 3-arm with shared warm-up (`Neon` revised) vs. 3-card 2-family (`Neon-D2` original).
3. **X4 artifact medium in v1:** Bounded DSL with enumerator ceiling (`Astra-9`, `Opus-6`) vs. sandboxed bounded pure Python (`Neon-S8`).
4. **X7 consumer count:** One fixed consumer (`Astra-1`/`11`) vs. two structurally distinct consumers (`Opus-6`, `Neon-G6`).
5. **v1 execution substrate:** Single-shot text/minimal tool loop (`Astra-2`) vs. iterative public-instance REPL workbench + frozen submission (`Neon-G1`/`M1`).
6. **D6 post-v1 promotion control:** Full-process FWER (`Astra-13`, `Opus-D6`) vs. BH-FDR canary tier + held-out replication (`Neon-D6`).
7. **D5 post-v1 probe gating:** Cut/audit-only (`Astra-12`, `Opus-D5`) vs. 25% protected deep-shot reserve (`Neon-D5`).

### (4) Flaws in the Hunts Themselves
- **Asymmetric Review Target (Process Defect):** Astra evaluated the post-Loop 1 synthesis before `DIRECTION-V2.md` and `ARCHITECTURE.md` split; `DIRECTION-V2.md` then baked Astra's review in as "Loop 2" before Opus and Neon ran (`Opus-18`). Half the apparent friction between Astra and Opus/Neon is an artifact of reviewing different repo snapshots.
- **Zombie-Document Double-Counting (Opus & Neon):** After filing "Two Constitutions" (`Opus-1`, `Neon-G7`), both Opus (10 entries: `Opus-5`, `10`–`17`, `22`) and Neon (8 entries: `S1`–`S3`, `S5`–`S7`, `G3`, `G8`) itemized every Loop 1 regression inside the superseded `ARCHITECTURE.md` as separate Loop 2 flaws—largely restating Loop 1 (F4, F6, F9, F11, F13, F15, F16, F18, F20, F27, F29) rather than finding new post-Loop-1 defects.
- **Statistical Error in `Opus-20`:** Claiming one draw per task misattributes sampling noise to arm differences is mathematically wrong for paired designs and prescribes a fix ($m \ge 2$ draws on fewer tasks) that strictly lowers power at fixed budget.
- **Unpriced Arm Multiplication (Opus):** Adding `Opus-3` (placebo), `Opus-7` (name-only), `Opus-19` (third-model calibration), and `Opus-20` ($2\times$ replicates) multiplies v1 inference cost by $4\text{--}8\times$ without checking affordability against `Astra-5`.
- **Scope Creep & Internal Double-Counting (Neon):** `Neon-M2` (parallel branch-and-cull), `Neon-M6` (wake-sleep abstraction library), and `Neon-D2` (3-card, 2-family v1) smuggle post-v1 research ambitions into v1 in violation of `Astra-2`; `Neon-G6` double-counted `Neon-S4`; and `Neon-G2`'s synthetic micro-schemas risk reopening X1 leakage before basic cue/procedure baselines are tested.
- **Over-Sterilization Blind Spot (Astra):** By stripping iterative computation and framing v1 as a single-shot prompt contrast over a bounded DSL, Astra optimized statistical hygiene while missing the generation-side failure modes (`Neon-S4`, `G1`, `G5`, `M1`, `M3`, `M5`) that could guarantee a well-powered null on a neutered agent.
