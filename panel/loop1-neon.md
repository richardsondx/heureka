### Ranked Flaw Analysis (Ordered by Threat to Measurable Discovery Gain)

---

#### 1. Self-Grading Feedback Loop Poisoning (`FAILURES.md` + `SELF-LEARNING.md`)
* **Damage mechanism:** Outside the engine, outcomes are self-graded as `worked` if *"output was produced and used by later work in the same loop,"* and `SELF-LEARNING.md` uses these records every 20 attempts to re-rank hub routing, create trap detectors, and flag skills. Because an autoregressive LLM naturally references its own prior tokens in subsequent steps, verbose, unfalsifiable skills (`invent-a-new-object`, `unify-two-fields`, `thought-experiment`) will self-grade as `worked` at high rates even when generating pure slop, while reality-contact skills (`extremal-play`, `small-cases-pattern-hunting`) expose failures and score lower. The learning loop will actively **make the agent worse**, promoting hallucination-friendly skills and suppressing falsifiable ones.
* **Concrete fix:** Enforce a hard data firewall in `SELF-LEARNING.md`: **CUT self-graded runs from all routing, ranking, trap-detector, and warning-flag updates.** Add a required boolean field `external_signal: true | false` to `log.jsonl`. Only records where `external_signal == true` (scored by the simulation engine's independent checker, by predictive accuracy on held-out generated instances, or by a blind external evaluator on real problems) may enter the aggregation pipeline. Self-graded real-world logs remain read-only provenance traces.

#### 2. Prose-Only Prompt-Mode Collapse & Historical-Story Anchoring (Skill Schema)
* **Damage mechanism:** The 12 skills are prose recipes with self-questions and historical discovery stories. Running prose instructions inside an LLM's forward pass cannot reliably push the model out of its pretraining distribution—it produces plausible literary variations of memorized tropes rather than genuine novelty. Worse, embedding famous historical breakthrough stories directly inside runtime skill files anchors the model into **surface cosplay** of Cantor/Galois/Noether rather than engaging the actual structure of the live problem.
* **Concrete fix:**
  1. **Substrate requirement:** Every runtime skill must specify a **mandatory externalized transformation** executed on concrete problem instances (e.g., a Python/CAS scratchpad generating $n=1\dots k$ tables, automated edge-case perturbations, axiom-drop finite model search, matrix/graph dualization) *before* the LLM writes any conceptual synthesis. Novelty comes from colliding LLM framing with surprising out-of-distribution outputs from computed instances.
  2. **CUT historical worked stories from runtime skill prompts.** Move all historical narratives to reference/archive files; keep only one compact, domain-neutral `input_structure -> operator -> output_artifact` schema inside the loaded skill file.

#### 3. Forced-Invention Theater ("Naming as Novelty") (Skill Schema + Loop Step 5)
* **Damage mechanism:** Requiring every run to *"create a named new thing; a run creating nothing counts as imitation"* directly optimizes for **lexical novelty** (coining impressive nouns like *"twisted $\kappa$-obstruction"*) rather than structural novelty. LLMs excel at inventing plausible terminology that performs zero operational work, turning Step 5 into a jargon generator and guaranteeing inert objects.
* **Concrete fix:** **CUT** the "must create a named new thing" rule. Replace it with an **Operational Difference Gate** on every candidate artifact. An artifact counts as non-imitation *if and only if* it exhibits at least one measurable structural diff on concrete instances:
  * **Separation:** assigns different values/behaviors to two instances previously indistinguishable under current features.
  * **Compression:** maps $\ge 3$ superficially distinct instances/cases into one shared invariant or formula.
  * **Out-of-sample prediction:** predicts a non-trivial property of an unseen larger/extreme instance not used during construction.
  * **Computational leverage:** reduces the cost/branching of computing a target property on test instances.
  Naming is optional and happens *only after* the operational diff is recorded.

#### 4. Simulation Engine Goodharting Toward Toy Pattern-Matching (Engine Design + Prior Agreed Fixes)
* **Damage mechanism:** The simulation engine generates hidden sequence rules, small graphs, finite structures, and small extremal problems with hidden ground truth. Such worlds overwhelmingly reward inductive curve-fitting and combinatorial search (`small-cases-pattern-hunting`, `extremal-play`, `invariance-hunting`), while offering near-zero signal for conceptual reframing moves (`vary-a-sacred-assumption`, `invent-a-representation`, `unify-two-fields`, `contradiction-as-exploration`). Tuning hub routing, pruning skills, and promoting candidates on these worlds will Goodhart the entire repo into a glorified OEIS sequence-guesser while starving genuine paradigm-shifting moves.
* **Concrete fix:** Partition the simulation engine into **four explicitly distinct world classes** and stratify all routing and evaluation metrics by world class (never a single global average):
  1. *Inductive/Extremal worlds* (existing finite structures, sequences, extremal bounds).
  2. *Representation-Shift worlds* (problems computationally intractable or algebraically opaque in their presentation representation that collapse to simple/polynomial structure under a hidden bijection, Fourier/spectral transform, or quotient; scored by held-out instance solvability/compression).
  3. *Axiom-Relaxation / Model-Discovery worlds* (rigid or over-constrained rule systems where relaxing one structural constraint yields a non-degenerate family with rich invariants; scored by non-triviality + predictive structure of discovered model family).
  4. *Cross-Domain Isomorphism worlds* (two syntactically disguised worlds sharing a structural functor where transporting a known invariant from World A solves unseen instances in World B).

#### 5. Skill Taxonomy Category Errors: Outcome Labels Disguised as Moves & Missing Core Operators (Skill Library)
* **Damage mechanism:** The 12 skills mix three incompatible levels of abstraction:
  * *Vague outcome wishes:* `invent-a-new-object`, `unify-two-fields`, `invent-a-representation` describe *what you want at the end*, not a generative mechanism (like telling an agent "find a breakthrough").
  * *Hyper-narrow tricks:* `diagonal-invention` is a very specific self-reference construction sitting next to mega-categories.
  * *Heavy overlap:* `small-cases-pattern-hunting` and `extremal-play` (admitted by the hub to be "one instinct"), `anomaly-hunting` and `contradiction-as-exploration`, `analogy-transfer` and `unify-two-fields`. This explains why 24/87 breakthroughs are already multi-fit and guarantees routing ambiguity.
  * *Missing high-leverage generative operators:* even within math, the library lacks **dualization/inversion**, **decomposition/factorization into irreducibles**, **quotienting/symmetry-modding**, **deformation/continuous interpolation**, and **random/typical-object probing**.
* **Concrete fix:** Refactor the library so every skill is a **mechanism-level operator** with disjoint `{input_artifact_type, transformation_rule, output_artifact_type}` signatures:
  * **CUT** outcome-label skills (`invent-a-new-object`, `unify-two-fields`, `thought-experiment`).
  * **MERGE** `small-cases-pattern-hunting` + `extremal-play` $\rightarrow$ `boundary-and-small-instance-probing`; `anomaly-hunting` + `contradiction-as-exploration` $\rightarrow$ `counterexample-driven-refinement`; `analogy-transfer` + `unify-two-fields` $\rightarrow$ `structure-preserving-transfer`.
  * **GENERALIZE** `diagonal-invention` $\rightarrow$ `self-referential-obstruction`.
  * **ADD** operational mechanisms: `quotient-and-invariant-extraction`, `dualize-or-invert`, `decompose-into-irreducibles`, `parameterize-and-deform`.

#### 6. Single-Skill Tunnel Vision & Missing Discovery Workspace State (`WORKFLOW.md` + `UTILIZATION.md`)
* **Damage mechanism:** Forcing the agent to *"pick ONE move by trigger match"* and *"load ONE skill file at a time"* without a structured persistent state breaks multi-step discovery. Real generative breakthroughs emerge from **chaining partial artifacts** (generating instances $\rightarrow$ spotting an anomaly $\rightarrow$ quotienting out symmetry $\rightarrow$ proposing a representation). Passing only free-form prose history across isolated single-skill runs loses precise witnesses, mixes verified facts with speculative chatter, and forces premature commitment to one move before prerequisite artifacts even exist.
* **Concrete fix:** Introduce a first-class **Discovery Workspace (Blackboard) JSON state** persisted across moves with typed slots:
  `{raw_problem, instances[], computed_tables[], anomalies[], active_assumptions[], representations[], invariants[], hypotheses[], counterexample_witnesses[]}`.
  Replace prose triggers with **typed preconditions/postconditions** over workspace slots (e.g., `counterexample-driven-refinement` is eligible only when `anomalies[]` or `counterexample_witnesses[]` is non-empty). Allow 2–3-step operator chains that read/write the shared workspace before evaluating an episode.

#### 7. Broken Innovation/Mutation Layer: Blind Prose Mutation Meets an Impossible Promotion Gate (`WORKFLOW.md` + Prior Agreed Fix)
* **Damage mechanism:** Two opposing flaws ensure this layer produces either noise or complete paralysis:
  1. *Runtime trigger & operators:* Mutating a workflow via syntactic text edits (`combine`, `reorder`, `transfer`, `invert`, `remove`) whenever *"the loop stalls twice"* confounds problem difficulty with workflow failure and performs an unguided random walk in prompt space (`invert` or `remove` usually degrades prompts; `combine` bloats them).
  2. *Prior agreed promotion gate flaw:* Requiring a candidate skill to beat *each parent AND a budget-matched portfolio of parents, on fresh problems, replicated, with Holm correction* is statistically fatal for discovery. A specialized generative operator (e.g., a duality transform) will rarely beat a general parent portfolio on *global average*, and Holm-Bonferroni correction across multiple candidates drives the rejection threshold so extreme that genuine breakthroughs get discarded.
* **Concrete fix:**
  1. **CUT** ad-hoc mutation after 2 stalls on a single problem. Trigger candidate synthesis offline *only* when $\ge 5$ distinct failed attempts share a recurring typed workspace bottleneck (e.g., all existing operators fail when transitioning from `computed_tables[]` to `representations[]` on symmetric objects).
  2. Replace blind syntactic mutations with **failure-trace-conditioned operator synthesis**: feed the 5 shared failure traces to synthesize the specific missing transformation.
  3. Replace the global-dominance + Holm promotion gate with a **Niche-Dominance / Portfolio-Coverage Gate**: a candidate promotes if it either (a) beats the parent portfolio *within its declared precondition stratum* on held-out tasks, or (b) expands **portfolio coverage** (solves $\ge k$ held-out tasks at equal total budget that *zero* existing skills solved), using Benjamini-Hochberg FDR control rather than Holm-Bonferroni.

#### 8. Hub Routing Pathology: Polluted Index, Self-Diagnosed Stuck States, $n=5$ Noise Lock-In, and Mean-Rate Bias (Parent Hub + `index.json` + `SELF-LEARNING.md`)
* **Damage mechanism:** Four compounding routing errors:
  1. `index.json` mixes **117 historical coverage items** with **12 executable skills**, polluting retrieval and wasting attention on non-executable narratives.
  2. Routing relies on **self-diagnosed prose stuck states**, but a stuck LLM is notoriously bad at diagnosing *why* it is stuck (e.g., mistaking a bad representation for a missing assumption).
  3. Re-ranking skills after just **$n=5$ attempts** per stuck state guarantees severe statistical noise lock-in (a 65% skill easily goes 1/5 by chance and gets permanently demoted).
  4. Optimizing routing by **mean `worked` rate** actively destroys discovery: discovery is heavy-tailed, where a high-variance move with a 15% breakthrough rate beats a safe move with a 60% trivial-partial rate.
* **Concrete fix:**
  1. **CUT** all 117 historical coverage entries from `index.json`; keep only executable skills + typed workspace signatures.
  2. Replace self-diagnosed stuck states with **machine-computed workspace state vectors** (e.g., `has_instances`, `has_unexplained_anomaly`, `hypothesis_count`, `search_branching_factor`, `all_prior_invariants_failed`).
  3. Replace greedy `n=5` re-ranking with **Contextual Thompson Sampling / UCB** selecting a **diverse portfolio of top-$k$ moves**, optimizing **tail/max breakthrough utility** (best artifact score achieved per budget, not mean partial rate), enforcing a minimum exploration floor ($\ge 15\%$) and requiring $n \ge 25$ stratified external-signal trials before demoting or flagging any skill.

#### 9. Historical Retrofitting Fallacy & the Broken "Replay Test" (Coverage Layer + Prior Agreed Fix)
* **Damage mechanism:**
  1. Mapping 87 math + 107 non-math historical breakthroughs into 12 buckets is a massive sunk-cost distraction built on post-hoc rationalized survivorship myths; it contributes zero direct generative lift to an agent on unseen problems.
  2. **Flaw in prior agreed fix (Replay Test):** *"Two discoveries share a skill only if the same program, after renaming domain objects, replays both without smuggling the answer"* is either vacuous or impossible. If the "program" is an LLM prompt, pretraining memorization allows almost any vague prompt to "replay" famous historical discoveries (contamination disguised as validation). If the "program" is a deterministic symbolic algorithm, almost no two genuinely cross-domain breakthroughs share a renaming-invariant program.
* **Concrete fix:**
  1. **CUT** the historical coverage expansion (keep $\le 15$ crisp math examples strictly as human design documentation, removed from runtime).
  2. **CUT** the historical Replay Test. Replace it with a **Prospective Functional Equivalence Test on Fresh Synthetic Worlds**: run every skill across the 4-class engine suite; merge two skills if their task-level score vectors have correlation $r > 0.85$ with no world stratum where one beats the other; prune any skill that fails to win (or add portfolio coverage) in at least one stratum.

#### 10. Flaws in the Prior Agreed Evaluation Harness (Six-Arm Test, Probe Cards, Fleiss Kappa)
* **Damage mechanism:** Three silent failure modes inside Item 10's agreed fixes:
  1. **Missing tool/compute parity in the 6-arm test:** If the `full repo` arm implicitly invokes structured iteration, scratchpad execution, or multi-step artifact checking while `base` and `placebo` only get single-shot prose prompting, the benchmark will falsely attribute generic compute/tool gains to the skill library.
  2. **10%-budget probe cards bias against deep reframing:** Cheap probes capped at 10% of budget work for `small-cases` but systematically kill `representation-change` or `structure-preserving-transfer`, where constructing a non-trivial bijection or dictionary consumes 40–60% of budget before producing a single witness.
  3. **Fleiss kappa $\ge 0.6$ & $<30\%$ specificity audit on historical corpus:** Optimizing inter-rater agreement on retrospective history labels rewards superficial keyword boundaries without testing prospective generative utility.
  4. **Benchmark contamination & binary-solve blindness:** Any "sealed external tranche" drawn from published literature risks frontier-LLM memorization; scoring only binary "solved" ignores whether the agent actually discovered a transferable object/conjecture vs. brute-forcing an answer.
* **Concrete fix:**
  1. Enforce **strict execution parity** across all 6 arms (identical computational scratchpad, workspace memory, turn count, and token budget; only the skill instructions/routing differ).
  2. Replace the flat 10% probe-card cap with **operator-class-specific structural probes** (e.g., for representation-change: verify isomorphism on 3 small test operations rather than requiring problem solution at 10% budget) AND reserve 25% of episode budget for unpruned deep-shot runs.
  3. Move Fleiss kappa ($\ge 0.6$) strictly to **prospective trigger/artifact evaluation** (agreement on whether a generated artifact satisfies the Operational Difference Gate), not historical story tagging.
  4. Construct the sealed external tranche exclusively from **newly generated parametric worlds + freshly authored unpublished problems** (with isomorphic relabeling tests), scored on a 3-part discovery vector: *(a) out-of-sample predictive accuracy on $N \gg n_{\text{train}}$, (b) transfer speedup on a sibling task using the invented object, (c) non-triviality/compression ratio*.

#### 11. Semantic Fixation: No Context-Reset or Orthogonal Branching Mechanism (`WORKFLOW.md`)
* **Damage mechanism:** Once Step 1 (*map the known*) frames a problem in one vocabulary/coordinate system, keeping that narrative in the context window traps every subsequent skill run inside the same mental model. Switching skill files while keeping the failed framing in context produces superficial variations of the same dead end.
* **Concrete fix:** Add **Clean-Room Reframing Branching** to the loop: when pivoting after a failed hypothesis or launching a portfolio of 2–3 skills, spawn each branch with a **sanitized context** containing *only* `{raw_problem, computed_tables[], counterexample_witnesses[]}`—explicitly stripping all prior prose explanations, failed framing narratives, and previously coined terminology.

#### 12. Unguarded Analogy & Unification Producing Poetic Slop (`analogy-transfer`, `unify-two-fields`)
* **Damage mechanism:** LLMs effortlessly generate poetic, surface-level analogies (*"this combinatorial bottleneck resembles a phase transition"*) that sound profound but transport zero operational structure, hijacking downstream steps. Listing `surface-only analogy` in the failure taxonomy after the fact does nothing to prevent it during generation.
* **Concrete fix:** Require any `structure-preserving-transfer` run to emit an **Executable Dictionary** `{source_obj -> target_obj, source_op -> target_op, source_relation -> target_relation}` and pass a **2-Fact Commutation Check** before proposing any new hypothesis: translate at least two *already-known* source relations through the dictionary and check that they hold on concrete instances in the target workspace. Failure immediately aborts the analogy as `surface-only` before it contaminates the workspace.

#### 13. Premature & Dogmatic Cross-Science Expansion (`ADDING-A-SCIENCE.md`)
* **Damage mechanism:**
  1. **Scope bloat:** Queuing 107 breakthroughs across physics, astrophysics, chemistry, and biology before the math engine beats a placebo baseline splits effort across non-functional documentation.
  2. **Epistemic dogma ("never a private skill set"):** Formal math discovery (where you can freely relax axioms or invent objects by stipulation) is structurally different from empirical science (constrained by noisy measurement, scale regimes, causality, and physical intervention). Core empirical discovery moves—**dimensional/scaling reduction, discriminative experiment/perturbation design, causal confounder ablation, regime/order-of-magnitude separation**—are NOT mere "instances" of the 12 math skills. Forcing them into math labels destroys operational specificity.
* **Concrete fix:** **CUT** physics, astrophysics, chemistry, and biology queues completely until the math system passes its 6-arm and sealed-tranche bars. When empirical sciences are later added, **CUT** the "never a private skill set" rule; split the library into `substrate-universal operators` (shared) and `oracle-specific operators` (formal/deductive vs. empirical/interventional).

#### 14. 10-Step Loop Bureaucracy & Unobservable Introspective Failure Taxonomy (`WORKFLOW.md` + `FAILURES.md`)
* **Damage mechanism:** Running 10 mandatory steps plus filling out a 12-field log with a 10-type introspective failure taxonomy consumes 40–60% of the agent's context and compute budget on meta-commentary rather than exploring the problem. Moreover, a stuck agent **cannot observe** most of the 10 failure types (without knowing the solution, it cannot distinguish `wrong move` from `right move wrong domain surface` or `misread stuck state`), filling `FAILURES.md` with confabulated diagnoses.
* **Concrete fix:** Compress the runtime loop to **4 execution phases**: (1) *Select & Parameterize Operator* (from workspace state), (2) *Execute Concrete Transformation / Computation*, (3) *Run Operational Difference & Stress Test* (unseen/extreme instances), (4) *Commit Typed Artifact & Witness to Workspace*. **CUT** the 10-type introspective taxonomy from the runtime agent; compute failure tags mechanically from execution traces (`no_op_diff`, `failed_stress_test`, `degenerate_trivial`, `commutation_failed`, `budget_exceeded`).

#### 15. Over-Broad "Ruled-Out Commitments" Creating Permanent False Dead-Ends (`FAILURES.md`)
* **Damage mechanism:** Treating `what was ruled out` as *"commitments a retry must explicitly override"* causes premature search-space amputation. LLMs are highly deferential to negative constraints in context; if one clumsy attempt rules out *"spectral invariants"* when only unnormalized adjacency eigenvalues failed on non-regular graphs, the agent permanently avoids the winning path.
* **Concrete fix:** **CUT** free-text "ruled-out commitments." Replace them with **scoped falsification witnesses** stored in `workspace.counterexample_witnesses[]` as `{exact_claim, exact_assumptions, concrete_counterexample}`. Retries are never barred from revisiting a method or domain; new candidate hypotheses simply must not contradict stored counterexamples.

#### 16. Yang-Mills Worked Example Normalizing Unvalidated Hand-Waving (`WORKFLOW.md` + README)
* **Damage mechanism:** Featuring an unsolved Millennium Prize problem as a worked example in `WORKFLOW.md` necessarily models **untested, grandiose prose** as a successful run of the Discovery Loop. In-context, this teaches the LLM that speculative essays count as discovery; externally, it undermines credibility and contradicts the Claims Table discipline.
* **Concrete fix:** **CUT** Yang-Mills from `WORKFLOW.md` and README target claims immediately. Replace the worked example with a complete, unvarnished trace from a fresh, mechanically checkable problem showing a failed initial operator, a stored counterexample witness, a clean-room pivot, and an artifact passing the Operational Difference Gate.

#### 17. Phantom "Question Generation" Goal (Project Goal vs. Loop/Engine)
* **Damage mechanism:** The project's top-level goal explicitly targets generating *"new objects, representations, hypotheses, **questions**,"* yet every skill, loop step, and simulation-engine world starts from a fixed target problem with hidden ground truth. Zero mechanisms or tests evaluate whether the agent can formulate fertile new questions.
* **Concrete fix:** Either **CUT** "generating new questions" from the v1 goal and Claims Table, OR add an explicit **Open-Sandbox Conjecture Mode** to the engine (give the agent a defined mathematical object family + computational oracle with *no* target question; score generated questions/conjectures mechanically on empirical survival over unseen cases, non-redundancy against trivial base properties, and surprisingness/compression).

---

### The 3 Flaws Most Likely to Kill the Project

1. **Self-Grading Feedback Loop Poisoning (#1):** If self-graded "used in later steps" runs feed hub re-ranking and trap detectors, the system will systematically evolve *away* from real discovery toward eloquent self-referential hallucination.
2. **Prose-Only Prompt-Mode Collapse + Forced-Invention Theater (#2 & #3):** Without a mandatory computational/instance substrate and an Operational Difference Gate, the skill library is just fancy prompt engineering that produces coined jargon and memorized textbook tropes—failing the placebo and compute-matched sampling arms outright.
3. **Simulation Engine Goodharting Toward Toy Pattern-Matching (#4):** Even if the engineering works cleanly, tuning routing and skill evolution exclusively on small hidden-rule/graph worlds will optimize a narrow curve-fitter while killing the conceptual reframing moves that define actual scientific discovery.

---

### The Smallest Version That Survives This List

Build **v0.1 strictly in mathematics**—no other sciences, no 200-entry historical ledger, no prose hub, no ad-hoc mutation layer, no Yang-Mills:

1. **A 6-Operator Core Skill Set** (mechanism-level, disjoint signatures, zero historical stories in runtime prompts):
   * `boundary-and-small-instance-probing`
   * `counterexample-driven-refinement`
   * `quotient-and-invariant-extraction`
   * `representation-change`
   * `dualize-or-invert`
   * `axiom-relaxation`
2. **A Typed Discovery Workspace + Computational Scratchpad** (`instances`, `tables`, `anomalies`, `representations`, `invariants`, `hypotheses`, `counterexample_witnesses`), with every skill executing concrete Python/CAS transformations on instances before LLM synthesis, plus **Clean-Room Context Reset** when pivoting or branching.
3. **The Operational Difference Gate** replacing forced naming (artifact must separate cases, compress a family, predict an unseen larger instance, or reduce computational cost) and a **4-Phase Loop** with mechanically computed failure tags.
4. **A 3-Class Simulation Engine** (at least *Inductive/Extremal*, *Representation-Shift*, and *Axiom-Relaxation* worlds—10 seeded generators each, plus a small freshly authored unpublished math tranche) with independent mechanical scoring of out-of-sample prediction and transfer leverage.
5. **Contextual Bandit Portfolio Router** (Thompson Sampling over workspace state features, exploring top-2 diverse operators per episode, updating **only** from external engine/held-out signals, optimizing max breakthrough score).
6. **Tool-Parity 4-Arm Benchmark** (`base + scratchpad`, `placebo + scratchpad`, `random-operator + scratchpad`, `full workspace + bandit router`) run at equal compute/turn budgets.

**Ship gate:** Do not add a 7th skill, a mutation layer, or a second science until this minimal core reliably beats `placebo + scratchpad` and `random-operator + scratchpad` across *all three* world classes, not just inductive pattern-matching.
