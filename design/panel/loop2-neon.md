Re-run after OpenRouter credits were restored (the earlier Loop 2 Neon call failed with HTTP 402; this replaces that failure record). First attempt at this re-run was truncated and was retried at a higher token budget; this is the complete retry.

**Reviewer:** Gemini 4 Neon — Loop 2 Hostile Review  
**Thesis:** Loop 1 turned an ungrounded prompt library into a statistically respectable compliance harness, while simultaneously strangling discovery generation—and left two mutually incompatible designs (`DIRECTION-V2.md` and `ARCHITECTURE.md`) where the latter quietly resurrected half the flaws Loop 1 claimed to kill.

---

## 1. Loop 1 Flaws That Survived Their Fixes

**S1. Split-Brain Resurrection of Self-Diagnosed Stuck-States (Surviving: F13) — [CRITICAL]**  
Loop 1 cut self-diagnosed stuck-states and banned LLM state classifiers, yet `ARCHITECTURE.md` Step 3 has Steward tag 1–2 signals (`S1 exception` through `S8 stable-quantity`) using a quoted line from a 200-word state note Steward *itself* just wrote in Step 2. That is self-diagnosis with citation theater. Meanwhile, `DIRECTION-V2.md` promises mechanical workspace predicates without defining how any mechanical predicate detects generative states like `resemblance` or `load-bearing assumption` before a move runs.  
**Fix:** Restrict routing preconditions strictly to harness-computed structural facts over the typed workspace (e.g., `has_instance_table`, `has_counterexample`, `has_unexplained_residual`, `active_representation_count`); drop semantic self-tags (`S3`, `S4`, `S6`) as routing keys entirely.  
**Test:** Replace Steward's prose state note with adversarial paraphrases while holding workspace objects fixed; router input features must remain bit-identical.

**S2. Free-Text Dead Ends Survived the Purge (Surviving: F15) — [HIGH]**  
`DIRECTION-V2.md` mandates scoped falsification witnesses, but `ARCHITECTURE.md` explicitly restores `"dead_ends": ["one line each"]` in the state note and `"ruled_out": "one free-text line"` in the attempt record. In a 4-move chain, one lazy free-text line ("modular invariants fail") injected into a 200-word summary permanently poisons later moves against slightly narrower or shifted invariants—creating false-negative blind spots mid-discovery.  
**Fix:** Delete free-text `dead_ends` and `ruled_out` from `ARCHITECTURE.md`; store only structured witness tuples `(claim_expr, scope_assumptions, witness_input, observed_failure)` rendered verbatim by the harness.  
**Test:** Seed a failed global invariant witness on $n \ge 1$ and verify the agent still proposes and succeeds on the narrowed invariant for even $n$ on a paired fixture.

**S3. Unsolved Multi-Move Credit Assignment and Broken Compositional Workspace (Surviving: F18) — [CRITICAL]**  
`DIRECTION-V2.md` ducks F18 by retreating to 1 card and 1 submission per episode, making multi-move discovery impossible in v1. `ARCHITECTURE.md` allows 4-move chains, but its Evaluator only refits router weights from *randomized first moves*, leaving moves 2–4 completely uncredited while an IPW estimator credits move 1 for whatever move 3 actually discovered.  
**Fix:** Keep a 2-to-3 move horizon even in early staged tests, pass typed workspace artifacts across moves without prose compression, and score cards by both immediate artifact production (move 1) and conditional marginal lift via fixed-continuation forks after move 1.  
**Test:** On a 2-stage fixture where `small-cases` generates a table and `invent-representation` extracts the rule, neither solo move succeeds, and attribution assigns enabling credit to move 1 and synthesis credit to move 2.

**S4. Operational Definition of Discovery Collapsed into Feature Engineering (Surviving: F1) — [CRITICAL]**  
`DIRECTION-V2.md` reduces discovery to a single assay: whether a representation gives a fixed downstream consumer incremental prediction or compute benefit over raw observations. That operationalizes *supervised feature extraction*, not discovery—it cannot distinguish finding a clever polynomial kernel from inventing a unifying mathematical object, a duality, or a boundary-breaking conjecture.  
**Fix:** Define a minimal multi-axis generative score across two distinct v1/v2 artifact contracts: (a) *out-of-distribution structural compression* (predicting held-out regime shifts, not just i.i.d. points) and (b) *conjecture/extremal discovery* (narrowing a hypothesis space or tightening an empirical bound on unseen instances).  
**Test:** A blind polynomial/feature-expansion baseline passes standard in-distribution prediction but fails the OOD regime-shift and bound-tightening contracts, while structural representations pass both.

**S5. In-Loop Referee Reintroduces Grader Leakage and Log Corruption (Surviving: F6, F9, X8) — [HIGH]**  
`ARCHITECTURE.md` Step 7 sends every hypothesis-type artifact mid-loop to a Referee that includes `engine/` checkers, while Loop 1 (X8) forbids final-test feedback before submission. If the in-loop Referee touches engine ground truth, generation collapses into oracle hill-climbing; if it does not, `ARCHITECTURE.md` never specifies what stops Steward from writing trivial 5-second self-probes that always pass. Worse, `ARCHITECTURE.md` reverted F6's SQLite harness store back to `attempts/log.jsonl` written at loop close.  
**Fix:** Enforce a strict two-tier boundary: in-loop empirical checks may execute *only* against public/observable problem instances and agent-generated test cases (cheap steering friction); the hidden-consequence Referee runs strictly post-submission, logged by the harness into SQLite before invocation.  
**Test:** X8 byte-equality CI test across `ARCHITECTURE.md`'s 4-move loop: mutating hidden evaluation instances must produce zero byte changes in any Step 7 Referee response or Step 1–9 agent trace.

**S6. Premature A Priori Merges and Unscorable Cards Survived (Surviving: F4, F16) — [MEDIUM]**  
Loop 1 (F16) explicitly banned a priori merges before prospective evidence and (F4) barred unscorable cards from routing. `ARCHITECTURE.md` silently merged `unify-two-fields` into `analogy` and `contradiction-as-exploration` into `vary-assumption` anyway, while retaining `thought-experiment` and `diagonal` in the 10-card starting deck despite having zero engine worlds capable of scoring them.  
**Fix:** Unmerge provisionally or freeze the starting deck strictly to cards that have a populated scorability row in `ENGINE.md`; move `thought-experiment` and `diagonal` to the unroutable backlog until their world families exist.  
**Test:** CI lint verifies every card in `routing.json` maps to $\ge 1$ executable world family where a reference trajectory beats loop-only.

**S7. Prose-Mutation Workflow Innovation Snuck Back Into Step 5 (Surviving: F20) — [HIGH]**  
Loop 1 cut Workflow Innovation from v1 because mutating prose steps has no semantics. `ARCHITECTURE.md` Step 5 resurrects it via a 10% roll allowing Steward to `chain`, `swap`, `invert`, or `drop a step` on prose cards mid-run—before the base cards have even beaten a generic baseline! "Invert a step" on natural-language instructions is unconstrained prose mutation, burning 10% of generation budget on ungrounded noise.  
**Fix:** Cut Step 5 (`Invent`) completely from the runtime loop until $\ge 3$ static cards beat control; when restored, allow only typed card-level chaining (`A -> B`), never intra-card prose inversion or swapping.  
**Test:** Runtime state machine rejects any non-registered card or ad-hoc recipe in v1; 0% of v1 budget is spent on unvalidated recipes.

**S8. The DSL Ontology Leak Remains Unsolved and Fatal (Surviving: X4) — [CRITICAL]**  
`DIRECTION-V2.md` honestly admits as Unresolved Flaw #1 that if representation grading requires a typed artifact DSL, the DSL syntax plants the ontology in the task. Yet the v1 build order proceeds straight to building that single representation assay without the executable-code escape hatch proposed in X4. If the DSL already contains the right operators, generation is reduced to syntax-guided search; if it doesn't, true representation invention scores zero.  
**Fix:** Make the v1 representation artifact **sandboxed, bounded-LOC pure Python** (e.g., an encoder/transform function $\phi(x)$ with strict AST/runtime limits) rather than a bespoke world-specific DSL, so the agent must invent structure from general-purpose primitives.  
**Test:** A grammar-only random/enumerative search over the allowed AST subset achieves $<5\%$ pass rate at matched compute, while genuine structural transforms pass.

---

## 2. New Flaws Created by Loop 1's Fixes (Anti-Generation Regressions)

**G1. One-Shot Frozen Submission Strangles Iterative Discovery (From F1/X8) — [CRITICAL]**  
To prevent oracle leakage, `DIRECTION-V2.md` collapsed the agent into a single-shot submission machine: inspect snapshot, run one card, submit once. Real discovery is never one-shot; it relies on cheap empirical friction—trying a representation on known instances, seeing an unexpected residual, diagnosing *why* it failed, and mutating the idea. Removing in-loop empirical iteration makes the system safer for grading while crippling its ability to generate non-trivial artifacts.  
**Fix:** Separate *observable workspace experimentation* (unlimited within compute budget on public instances and self-constructed edge cases via a sandboxed REPL) from the *single frozen final submission* evaluated on hidden consequences.  
**Test:** Ablation comparing 0-iteration single-shot vs. budget-matched in-loop empirical refinement on public instances shows significantly higher hidden-consequence pass rate with zero hidden-data leakage.

**G2. Sterilized Checklist Cards Destroy Analogical Triggering (From F8/Archive Trim) — [HIGH]**  
Cutting historical stories fixed pretraining recall (F8), but stripping cards down to 6 fields / 800 tokens of abstract imperatives ("list assumptions, negate one, derive consequences") leaves dry managerial checklists. Frontier LLMs do not unlock non-obvious generative moves from generic verbs; they unlock them via **structural exemplars** showing *how* a transformation bends a problem space. Sterile cards risk collapsing to the generic control and producing a false null on the entire Heureka hypothesis.  
**Fix:** Allow each card to include 1–2 ultra-compact **synthetic, domain-disjoint abstract micro-schemas** (pure toy structural transformations authored from scratch, zero historical names, zero overlap with eval generators) demonstrating the *shape* of the cognitive leap.  
**Test:** A/B pilot comparing sterile imperative cards vs. synthetic-schema cards (audited for zero generator n-gram/template overlap) on fresh worlds; keep schemas only if they beat sterile cards at equal token budget.

**G3. The 200-Word State Note Enforces Premature Summarization Amnesia (From ARCHITECTURE Trim) — [HIGH]**  
`ARCHITECTURE.md` caps the workspace state note at 200 words, rewritten from scratch every move while discarding prior transcripts. Discovery depends on noticing subtle anomalies, exact numerical ratios, boundary exceptions, and near-misses across steps. Forcing an LLM to compress its working memory into 200 words every move destroys the high-entropy residuals that trigger moves 2–4 (`anomaly`, `invariance`, `analogy`), guaranteeing bland, conventional outputs.  
**Fix:** Replace the 200-word prose rewrite with a **structured append-and-pin workspace** (harness-managed JSON slots for exact tables, exact counterexamples, and pinned candidate expressions up to a hard token budget, e.g., 2,500 tokens, with explicit eviction only by structured slot priority, never prose paraphrasing).  
**Test:** Multi-move anomaly-detection benchmark where the key clue is an exact boundary value from step 1; structured pinned workspace preserves recall of the boundary value across 3 moves while 200-word prose summarization loses it.

**G4. Unconditional Random Exploration Poisons Generation and Depresses Treatment Lift (From F11/Router) — [HIGH]**  
`DIRECTION-V2.md` ships a frozen uniform router, and `ARCHITECTURE.md` forces 25% uniform random card selection on move 1 (and locks Steward into running that card). Forcing an agent to execute `diagonal` or `extremal` on a snapshot where it makes zero structural sense wastes budget, fills working memory with junk artifacts, and systematically penalizes the treatment arm compared to a competent generic control that is free to think naturally.  
**Fix:** Never sample uniformly over *all* cards during generation; condition eligibility on strict mechanical preconditions (e.g., `small-cases` requires an executable instance generator; `anomaly` requires a recorded failed prediction), and restrict exploration randomization to *precondition-valid* cards, logging propensity accurately.  
**Test:** Compare precondition-gated exploration vs. unconstrained uniform routing on pilot tasks; precondition gating reduces `no_op_diff` / degenerate steps by $>50\%$ while keeping propensity $>0$ for every valid cell.

**G5. Single-Card v1 Isolation Creates False Negatives on Catalyst Moves (From D2 Staging) — [HIGH]**  
Testing one card (`invent-representation`) in total isolation assumes every discovery move must deliver standalone lift from a cold problem prompt. Many of the highest-leverage discovery moves are *second-stage catalysts*: `invent-representation` and `anomaly` require concrete computed tables and failed naive attempts before they have anything to compress or explain. Testing a catalyst move cold against a free-form generic prompt virtually guarantees a null result.  
**Fix:** Either test a minimal generative pipeline where a fixed exploratory warm-up (compute small cases / baseline fit) populates the workspace *before* both the card and control arms branch, OR test a 2-move sequence against a compute-matched control.  
**Test:** Paired contrast showing `invent-representation` lift conditional on a pre-populated observation table vs. cold raw prompt; verify whether cold-start failure is an artifact of missing upstream data.

**G6. Fixed-Consumer Compute/Prediction Gates Penalize Conceptual Breakthroughs (From F1/F2/X7) — [HIGH]**  
Requiring every discovered representation to beat raw inputs on immediate prediction or compute cost for a fixed downstream solver—with encoding/decoding charged—heavily biases generation toward cheap local hacks (linear projections, pairwise products) and actively rejects deep structural lifts (e.g., passing to a dual graph, quotient space, or generating function) whose setup cost exceeds a toy consumer's runtime budget.  
**Fix:** Amortize transformation cost across an entire *family* of query instances (measuring asymptotic/OOD generalization and sample efficiency across $\ge 2$ distinct consumers, per X7) rather than wall-clock time on one tiny problem, and include a *structural compression* track (MDL reduction on unseen test instances).  
**Test:** Benchmark fixture where the true structural transform (e.g., FFT / dual-graph / quotient invariant) has higher 1-instance overhead than raw features but dominates on sample efficiency and OOD generalization across a 100-instance batch.

**G7. Incompatible Dual Specifications Guarantee Broken Implementation — [CRITICAL]**  
`DIRECTION-V2.md` and `ARCHITECTURE.md` contradict each other on 7 core mechanisms (1 vs. 10 cards, frozen uniform vs. IPW bandit, SQLite typed blackboard vs. JSONL 200-word note, no innovation vs. Step-5 recipe roll, single-shot vs. 4-move loop, scoped witnesses vs. free-text `ruled_out`, engine offline vs. engine checkers in Step 7). Because neither document formally supersedes the other, any implementation will cherry-pick the easiest pieces—inevitably taking the weak logging of `ARCHITECTURE.md` and the cramped single-shot loop of `DIRECTION-V2.md`.  
**Fix:** Execute a hard merge immediately into one authoritative **Decision Manifest** (`DIRECTION-V2.md` component 5), explicitly deprecating `ARCHITECTURE.md`'s conflicting sections (Step 5 Invent, free-text `ruled_out`, JSONL, self-tagged signals, premature merges) while importing its multi-move loop and cheap in-loop public-instance probes.  
**Test:** CI schema validator checks that runtime config, card loader, and storage layer conform 100% to the single Decision Manifest; legacy architecture specs are moved to `archive/`.

**G8. Aggressive `flat_if` Stop Conditions Abort Slow-Burn Reframing Moves — [MEDIUM]**  
`ARCHITECTURE.md` attaches a `flat_if` abort rule to every card that kills the move if intermediate steps fail to produce a surviving artifact. Shallow empirical moves (`small-cases`) almost always produce passing partial artifacts immediately, whereas deep reframing moves (`vary-assumption`, `invent-object`) routinely fail on their first concrete instantiation before revealing the right invariant. Hard `flat_if` aborts create a structural selection bias favoring shallow moves.  
**Fix:** Replace binary `flat_if` aborts with **informative-failure continuation**: a move is `flat` only if it produces *zero workspace state delta* (no new counterexample, no new residual separation, no narrowed hypothesis); a refuted concrete attempt that yields a non-trivial counterexample witness counts as productive fuel for the next step.  
**Test:** Trace audit on reframing tasks confirms moves producing informative counterexamples are not tagged `flat` and successfully feed subsequent winning moves.

---

## 3. What All Three Models Missed Entirely in Loop 1

**M1. No Exploratory Compute Workbench Inside the Generation Loop — [CRITICAL]**  
All three models spent thousands of words on checkers, routers, and statistics while treating the discovering agent as a pure text-in, text-out reasoner. Mathematical and scientific discovery is an *active computational dialogue*: generating small-$n$ tables, computing spectra, testing candidate invariants on 1,000 random objects, plotting residuals, and hunting counterexamples via code. Without a first-class sandboxed REPL/CAS workbench as a core generative substrate (distinct from the Referee), moves like `small-cases`, `extremal`, `invariance`, and `anomaly` degrade into LLM arithmetic hallucination.  
**Fix:** Make a metered, sandboxed Python/SymPy/NumPy exploratory workbench mandatory in the runtime loop for both treatment and control arms, with outputs written directly into the harness's typed workspace tables (preventing transcription errors).  
**Test:** Ablation with vs. without exploratory workbench on sequence/graph-invariant worlds; verify zero hallucinated calculation entries in workspace tables.

**M2. Strictly Serial Single-Track Search Prevents Parallel Divergence and Cross-Pollination — [HIGH]**  
Both designs force a linear, single-trajectory context (1 card, or 1 linear chain of up to 4 moves). Discovery on deceptive landscapes is inherently branching: keeping 2–3 competing hypotheses or representations alive in parallel, subjecting them to cheap public falsifiers, and recombining partial insights prevents premature lock-in far more naturally than F28's clunky "clean-room wipe." Linear serial search lets the first mediocre idea consume the entire budget.  
**Fix:** Add a budgeted **branch-and-cull execution mode** (post-v1 baseline, or as an arm): spawn $k=2\text{--}3$ independent short-horizon move branches from the same workspace snapshot, evaluate cheap public-instance residuals, and synthesize or advance only the top surviving state(s) within the exact same total token budget.  
**Test:** At equal total token/tool budget, a 3-branch parallel-then-cull policy outperforms a 1-track serial chain on deceptive multi-local-optimum discovery worlds.

**M3. The "Checklist Lobotomy" Tax (Prompt-Induced Compliance Over Insight) — [HIGH]**  
No reviewer asked whether forcing a frontier model to obey a rigid 6-step procedure card *actively degrades* its reasoning compared to unscripted thinking. LLMs exhibit strong instruction-compliance bias: when told "Step 1: produce artifact A, Step 2: produce artifact B," they allocate attention to formatting compliance and often ignore an obvious breakthrough sitting right in front of them because it doesn't fit Step 2's template.  
**Fix:** Design cards as **cognitive operators with explicit escape hatches** (goal state, core structural transformation, key discriminating question, and an explicit rule: "if an unexpected anomaly or simpler invariant appears at any step, pivot immediately and record it"), rather than rigid bureaucratic fill-in-the-blank checklists.  
**Test:** Include a "shortcut-present" diagnostic task suite where the clean solution bypasses Step 3; measure compliance-tax rate (how often card-guided runs miss a shortcut that the generic control finds).

**M4. Unspecified Active-Query vs. Passive-Observation Interface — [HIGH]**  
Loop 1 treated every problem as a static "problem snapshot," ignoring the chasm between *passive data analysis* (fixed table given) and *active experimental discovery* (agent chooses which inputs, perturbations, or edge cases to query). Moves like `extremal`, `vary-assumption`, and `small-cases` are fundamentally *active-query* operators—they derive their power from choosing maximally informative experiments, not staring at a fixed prompt.  
**Fix:** Standardize two explicit world-interface tiers in the engine ABI: Tier 1 (passive observation + formal specification) and Tier 2 (budgeted active query oracle over the public domain, where the agent selects test instances/perturbations). Tag every card with which interface tier it exploits.  
**Test:** On a Tier-2 active-query world (e.g., hidden symmetry/boundary discovery), an agent using `extremal`/`small-cases` queries achieves higher information gain per query than uniform random querying.

**M5. Unmatched Test-Time Compute Against Native Reasoning Models (The CoT Redundancy Trap) — [CRITICAL]**  
None of the three models accounted for modern reasoning models (extended thinking / test-time compute) that *already* perform implicit `small-cases`, `extremal`, and `invariance` checks inside native chain-of-thought. If Heureka's cards merely verbalize moves a reasoning model already does natively, the entire library will lose to a compute-matched "think freely" control once thinking tokens are budgeted equally. Cards only create real discovery value when they trigger *out-of-distribution cognitive moves* that native CoT under-samples (e.g., radical representation lifting, dualization, systematic negation of implicit axioms).  
**Fix:** Make a **token-and-tool-matched unconstrained reasoning control** (including thinking tokens in the identical resource envelope) the primary control arm, and explicitly classify cards by *base-model blind-spot rate* (how rarely the base model attempts the move unprompted on pilot failures).  
**Test:** Blind trace-coding on 50 failed unconstrained-control episodes measures base-model move frequency; prioritize building and testing cards whose unprompted invocation rate on solvable failures is $<15\%$.

**M6. Zero Conceptual Accumulation Across Episodes (Bandit Learning ≠ Becoming Smarter at Discovery) — [MEDIUM]**  
Even in the future "self-learning" phase, Heureka only updates scalar router probabilities `(state, card) -> weight`. It never extracts, compresses, or stores *reusable discovered abstractions* (domain operators, structural lemmas, transformation templates) across problems. A bandit over 10 static text cards has a brutally low ceiling; a system that genuinely gets measurably smarter at discovery must compound *knowledge and operators*, not just tweak card probabilities.  
**Fix:** Design a post-v1 **Abstraction Library** slot (inspired by wake-sleep library learning): recurring high-leverage code/transform primitives discovered across solved worlds can be factored into parameterized helper moves, subject to the same holdout generalization gate as cards.  
**Test:** Sequential curriculum of related generated worlds: an agent with cross-episode operator extraction solves later compositional worlds at lower token cost than an identical agent with router-weight learning alone.

---

## 4. Attacking Disagreements D1 to D7 from the Generation Side

**D1. Primary Endpoint Shape — Synthesis Is WRONG — [HIGH]**  
The synthesis adopted Astra's "count of distinct qualifying artifacts per episode" while dropping Opus's filters. From a generation standpoint, *counting* qualifying artifacts inside a fixed episode budget incentivizes shallow breadth-spamming (emitting five cheap, barely-qualifying features or minor corollaries) rather than spending the budget to uncover one deep, unifying representation or tight conjecture.  
**Fix:** Make the primary endpoint **max-utility qualifying artifact per episode** (e.g., best OOD generalization/compression gain or tightest valid bound achieved by the final submission, scored 0 if non-qualifying), reserving artifact-count strictly for secondary diversity diagnostics.  
**Test:** Synthetic gaming fixture where a breadth-spammer emitting 5 weak passing features scores strictly lower than a deep agent emitting 1 high-compression generalizing representation.

**D2. Library Scope in v1 — Synthesis Is WRONG — [HIGH]**  
Astra's "ONE card, ONE assay" staging optimizes for causal neatness at the expense of generative realism. Discovery moves do not work in isolation: `invent-representation` needs empirical tables and anomalies first (`small-cases`), and testing one card on one generator creates a massive risk of both false negatives (catalyst move starved of input) and tunnel-vision overfitting to a single assay's quirks.  
**Fix:** Stage v1 as a **minimal 3-move generative triad** (`small-cases`/empirical probe, `invent-representation`, `vary-assumption`) evaluated across **2 structurally distinct world families** (e.g., representation-lift + rule/assumption-perturbation), testing solo and 2-step combinations against one shared control.  
**Test:** Pilot confirms at least one card wins on Family A and a different card (or 2-step sequence) wins on Family B, proving non-trivial move specialization rather than one-card prompt tuning.

**D3. Router in v1 — Synthesis Is PARTIALLY WRONG — [MEDIUM]**  
Freezing the router in v1 is right, but making it *uniform* is anti-generative. Uniformly applying cards to mismatched states injects artificial failure into the treatment arm and wastes pilot budget testing nonsensical `(state, card)` pairs—diluting the true generative signal of well-matched cards.  
**Fix:** Ship a **frozen precondition-gated router** in v1: deterministic mechanical workspace checks filter out structurally inapplicable cards first, then sample uniformly only across *eligible* cards (keeping clean propensities for offline counterfactual estimation).  
**Test:** Paired comparison on pilot snapshots shows precondition-gated frozen routing strictly lowers malformed/`no_op_diff` rates and tightens treatment-effect variance versus unconstrained uniform routing.

**D4. Yang-Mills Remedy — Synthesis Is RIGHT on Runtime, WRONG on Ambition Vacuum — [MEDIUM]**  
Cutting Yang-Mills from runtime cards and README claims is completely right—it was ungrounded prompt theater. However, purging ambitious open problems without substituting a real, uncontaminated frontier target invites the project to optimize endlessly for cute synthetic engine puzzles that never transfer to real discovery.  
**Fix:** Keep Yang-Mills permanently exiled from runtime and claims, and replace it in `DIRECTION-V2.md` with a concrete Stage-2 **Frontier Conjecture Bridge** (e.g., tightening open finite-combinatorics/extremal-graph bounds or mining new conjectures on fresh post-cutoff mathematical datasets with mechanical verification of counterexamples).  
**Test:** Bridge harness runs on one real open/held-out dataset (e.g., newly generated finite-group or graph-invariant tables) and outputs machine-checkable candidate bounds with zero reliance on synthetic generators.

**D5. Probe Design — Synthesis Is WRONG — [HIGH]**  
Astra's mechanism (total episode probe cap + random execution of rejected moves) gives unbiased *offline* estimates of false-reject rates, but *online* during generation it systematically starves slow-burn structural moves (`invent-representation`, `invent-object`, `analogy`) whose value is invisible to a 5-second local probe. Measuring how often you killed your best ideas does not stop you from killing them.  
**Fix:** Combine Astra's episode probe cap and reject-auditing with Neon's **protected deep-shot budget reserve (20–25% of episode compute)** explicitly shielded from early probe rejection whenever fast-probed moves stall twice.  
**Test:** On non-local reframing worlds where greedy local probes falsely reject the true structural transform $>70\%$ of the time, the deep-shot reserve arm beats the pure probe-gated arm at matched total budget.

**D6. Promotion Statistics — Synthesis Is WRONG — [HIGH]**  
Requiring strict full-process family-wise error rate (FWER) control across every candidate card or workflow treats a generative move deck like a lethal pharmaceutical trial. Under realistic LLM evaluation budgets, FWER drives statistical power toward zero, freezing the library permanently and eliminating the system's ability to discover genuinely better operators. In discovery generation, the cost of a mildly redundant card getting minor traffic in a regularized router is tiny compared to the cost of permanently missing a breakthrough move.  
**Fix:** Use a **two-stage canary promotion funnel**: screen candidates via BH-FDR ($q=0.10$) into a capped shadow/canary tier ($\le 10\%$ routing traffic), then promote to the main deck only upon replication on a fresh held-out batch (positive marginal portfolio coverage CI), with automatic retirement if empirical lift decays.  
**Test:** Monte Carlo simulation with 2 high-value operators hidden among 20 null candidates under a fixed 500-episode budget: canary+replication recovers $>3\times$ more true operators than strict FWER while bounding production regret to $<2\%$.

**D7. Skill Merging Rule — Synthesis Is WRONG — [MEDIUM]**  
Requiring proof of *paired practical equivalence* plus *zero lost marginal coverage across every stratum* before merging two cards is statistically unachievable at practical sample sizes. Every redundant card will survive forever, fragmenting exploration data across bloated `(state, card)` cells and starving the router of learning signal.  
**Fix:** Invert the burden of proof from "prove equivalence to merge" to **"prove marginal utility to stay"**: run periodic greedy forward-selection / leave-one-out ablation on logged paired runs; any card whose removal reduces best-of-budget portfolio yield by less than $\epsilon$ (upper 90% CI bound $< \delta$) is demoted to the archive.  
**Test:** Inject an exact behavioral paraphrase of an existing card into a 5-card deck; leave-one-out ablation retires one of the redundant pair within 100 paired episodes with zero drop in held-out portfolio yield.

---

## 5. Concessions (Loop 1 Points Genuinely Closed)

Provided `DIRECTION-V2.md` formally supersedes the conflicting regressions in `ARCHITECTURE.md`, I concede the following Loop 1 flaws are genuinely closed:

- **F5 (Self-graded outcomes):** Separating `self_report`, `check_result`, and blinded observations with provenance—and banning self-reports from all quantitative updates—cleanly kills fluency circularity.
- **F8 (Pretraining-recall contamination):** Removing historical stories from runtime cards and cutting the historical replay benchmark completely eliminates the recall-as-discovery confound.
- **F12 (Non-stationary skill pooling):** Pinning every attempt to `skill_sha` with zero inherited quantitative evidence on semantic edits cleanly solves silent version drift.
- **F17 & F25 (Archive/routing pollution):** Demoting `SEQUENCES.md`, ledgers, and coverage maps to the human-only archive and splitting `index.json` into CI-checked `routing.json` and `reference.json` closes routing contamination.
- **F21 & F22 (Supply chain & reproducibility):** Mechanism/author-level splits, blind hash-committed external tranches, and full run manifests separating deterministic offline rescoring from statistical LLM replication are solidly specified.
- **F23 & F24 (Attribution & scope creep):** Scoping every claim to the `(model, runtime, repo, budget)` tuple with machine-checked `CLAIMS.md`/`RESULTS.md` anchors and freezing non-math sciences until math passes eliminates vaporware.
- **F29 (Ungrounded question-fertility claims):** Cutting question-fertility claims from v1 until a dedicated downstream utility assay exists is the right scope boundary.
