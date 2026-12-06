### 1. Hindsight Bias
**(a) VERDICT:** **Fatal** (to learning selection from history). Published proofs erase failed branches and reverse the order of discovery, so historical extraction gives $P(\text{move} \mid \text{famous success})$ with zero denominator. You cannot calibrate move choice from sanitized success stories; history must be demoted to an unweighted move generator, and selection probabilities must be learned from live agent rollouts.

**(b) SOLUTION:** Build a `CounterfactualRolloutHarness` that decouples skill authoring from skill weighting.
1. Initialize every historically extracted skill with an uninformative Beta prior $\text{Beta}(1, 3)$ (no historical frequency weighting).
2. Run a 500-problem calibration corpus (procedurally generated + benchmark math problems). At each decision state $s$, fork $k=4$ candidate moves in parallel on the *identical* state to measure true counterfactual outcomes.
3. Log every branch into a `SelectionRollout` table: `(problem_id, state_vec[32], move_id, succeeded: bool, progress_delta: float, tokens_used: int)`.
4. Fit a calibrated contextual scoring model $f(\text{state\_vec}, \text{move\_id}) \to \hat{P}(\text{progress})$ using logistic regression with L2 regularization on the forked rollouts.

**(c) COST:** 2 engineer-weeks for the parallel rollout harness and calibration pipeline; ~$3k in API compute for 5,000 initial forked rollouts.

**(d) EVIDENCE:** On a held-out 100-problem set, the calibrated router's top-1 move achieves $\ge 15\%$ higher progress rate than uniform sampling over the same move menu, with calibration Brier score $< 0.20$.

---

### 2. Tacit Knowledge Evaporates
**(a) VERDICT:** **Fixable** (by killing prose skills). Opus is right that prose heuristics ("find a deep analogy") evaporate applicability judgment, and a cheap prompt can match prose cues. However, moves survive transcription when compiled into typed search operators with machine-checkable preconditions and fast automated falsification probes.

**(b) SOLUTION:** Replace markdown skill guides with a strict `ExecutableSkill` spec (YAML + Python module) requiring four mandatory fields:
1. `preconditions`: deterministic AST/structural predicates over the parsed problem (e.g., `has_finite_parameter`, `has_symmetry_group`, `inequality_goal`).
2. `binding_schema`: strict JSON schema forcing the agent to map concrete problem objects into the move's slots (e.g., `invariant_expr`, `source_obj`, `target_obj`, `map_def`) before writing any proof prose.
3. `fast_probe`: a sandboxed Python/SymPy/Z3 script (5-second timeout) that instantiates the bindings on small cases ($n \in \{1..6\}$) or boundary inputs to verify the move actually transfers nontrivial structure.
4. `abort_predicate`: hard boolean rule killing the branch immediately if `fast_probe` fails or returns trivial outputs (e.g., constant invariant).

**(c) COST:** 3–4 engineer-weeks to build the spec validator, sandboxed probe runner, and author 20 core `ExecutableSkill` modules.

**(d) EVIDENCE:** At matched token budget against (i) prose-only skills and (ii) a cheap `"think like Grothendieck"` baseline, `ExecutableSkill` cuts dead-end tokens on non-applicable moves by $\ge 40\%$ and raises solve rate by $\ge 8$ percentage points on held-out tasks.

---

### 3. Grouping May Be an Illusion
**(a) VERDICT:** **Fixable**. Top-down verbal labels ("generalize", "change representation") collapse into Barnum statements or MSC subfield clones. Groupings become real only when defined operationally by precondition overlap and empirical solve profiles, then gated by statistical CI checks.

**(b) SOLUTION:** Replace manual verbal taxonomy with `BehavioralClusteringCI`:
1. Represent each skill $m$ by a concatenated vector: its binary `preconditions` profile across 200 calibration problems + its binary pass/fail vector across those same 200 problems.
2. Cluster skills via hierarchical agglomerative clustering (Jaccard distance) to produce candidate groups.
3. Enforce four automated CI gates before merging any group into the repo:
   - *Specificity gate*: reject any group whose preconditions fire on $> 30\%$ of the calibration corpus.
   - *Topic-confound gate*: compute Normalized Mutual Information $\text{NMI}(\text{group\_id}, \text{MSC\_primary\_code})$; require $\text{NMI} < 0.40$.
   - *Reliability gate*: have 3 blind annotators (or 2 math PhDs + 1 distinct frontier model) assign 50 held-out problems to groups using only formal `preconditions` + `binding_schema` (no historical text); require Fleiss' $\kappa \ge 0.65$.
   - *Predictive gate*: a classifier predicting the winning group from problem features alone must beat the majority baseline by $\ge 20$ percentage points.

**(c) COST:** 1–2 engineer-weeks for the CI clustering/metrics script + ~20 hours of domain annotator review per 50-item audit.

**(d) EVIDENCE:** Pass/fail across all four gates: max coverage $\le 30\%$, $\text{NMI} < 0.40$, blind Fleiss' $\kappa \ge 0.65$, and out-of-sample group prediction $\ge +20$ points over baseline.

---

### 4. Runtime Placebo
**(a) VERDICT:** **Fixable** (via mandatory empirical gating; fatal if deferred). Opus is completely right that loaded skill prose inflates narrative polish without guaranteeing capability gains. The only cure is building the compute-matched 6-arm benchmark *before* scaling the repo past 20 skills.

**(b) SOLUTION:** Build `DiscoveryBench-6Arm` as an automated evaluation pipeline running six arms on identical compute budgets (total input+output tokens + tool wall-clock cost):
- **Arms:** A (base model), B (equal-length generic Polya/heuristic prose), C (full repo + router), D (repo with skill bodies randomly permuted across names), E (one random skill injected), F (base model with best-of-$N$ sampling matched to C's total cost).
- **Contamination-free tasks:**
  - *T1 (100 items)*: post-cutoff arXiv lemmas with proof strategy masked; scored on selecting the verified proof mechanism.
  - *T2 (50 domains)*: procedurally generated finite algebraic/hypergraph axiom systems (novel operator tables + axioms) where the agent must conjecture and prove nontrivial properties checked by Z3/Lean.
  - *T3 (30 problems)*: active extremal bounds (e.g., graph Ramsey/Turán/cap-set lower bounds) scored strictly on numeric bound achieved.
- **Diagnostics:** Compute Brier score on agent confidence, hallucinated-reference rate, and dead-end token fraction per arm.

**(c) COST:** 3–4 engineer-weeks to build the T1/T2/T3 generators and auto-graders; ~$3k per full 6-arm sweep.

**(d) EVIDENCE:** Hard go/no-go gate: C beats B by $\ge 5$ points on T1 ($p < 0.05$, McNemar's test), C beats both D and E by $\ge 4$ points on T1+T2, and C beats compute-matched F on T2+T3. Failure on any comparison freezes repo authoring until resolved.

---

### 5. The Parent Hub Is Where Slop Pools
**(a) VERDICT:** **Fatal** (for a prose meta-pattern hub). Summarizing diverse mathematical moves into prose converges mathematically to problem-independent horoscopes. The prose hub must be deleted and replaced with a quantitative router and an explicit abandonment controller.

**(b) SOLUTION:** Implement a deterministic/statistical `ControlRouter` service with three components and zero prose meta-advice:
1. `StateFeatureExtractor`: maps the current problem + proof state to a fixed 32-feature schema (e.g., `domain_finite`, `quantifier_depth`, `failed_moves_bitmask`, `consecutive_zero_delta_steps`, `has_counterexample`, `bound_gap_ratio`).
2. `BanditRouter`: Contextual Thompson Sampling over `(state_features, move_id) -> E[progress_delta / token_cost]`, initialized with weak priors and updated strictly from logged rollouts.
3. `AbandonmentController` (Schoenfeld control layer): deterministic state machine enforcing hard exit rules—abort active move if (i) 2 consecutive probe steps produce zero metric/verifier delta, (ii) move token spend exceeds $1.5\times$ its historical median winning cost, or (iii) embedding cosine similarity between consecutive proof states exceeds $0.92$ (loop detection).

**(c) COST:** 2 engineer-weeks to implement the feature extractor, Thompson sampler, and abandonment state machine.

**(d) EVIDENCE:** On T2+T3 at fixed token budget, `ControlRouter + AbandonmentController` beats static prompt-based hub routing by $\ge 10\%$ solve rate and cuts wasted tokens per solved problem by $\ge 25\%$. If any natural-language hint is ever emitted, it must pass Opus's 30-problem blind shuffle re-match test at $\ge 75\%$ accuracy (chance $= 3.3\%$).

---

### 6. Agent-Invented Workflows Are Renamed Recombinations
**(a) VERDICT:** **Fixable**. Letting an agent judge its own novelty guarantees bloat, routing dilution, and overfitting. Self-generated skills must be treated as untrusted code commits promoted strictly by behavioral marginal coverage on fresh held-out sets.

**(b) SOLUTION:** Build `SkillQuarantineCI` with five hard constraints:
1. *Budget cap*: hard ceiling of $N_{\max} = 50$ active skills in production.
2. *Quarantine*: agent-proposed mutations/recombinations write only to `quarantine/` and cannot be routed in production.
3. *Fresh validation*: each generation $t$ is tested on a newly generated T2/T3 validation batch $V_t$ (never reused across generations) at equal token budget against its parent skills $\{P_1, P_2\}$.
4. *Behavioral marginal-coverage gate*: compute $\Delta = \text{Solved}(S_{\text{new}}) \setminus (\text{Solved}(P_1) \cup \text{Solved}(P_2))$. Reject immediately if $|\Delta| = 0$ (behavioral rename, regardless of text novelty). Promote only if $|\Delta| \ge 3$ problems AND Holm-Bonferroni corrected McNemar $p < 0.05$ over best parent.
5. *Eviction*: when at $N_{\max}$, promoting $S_{\text{new}}$ requires deleting the active skill with the lowest unique solve contribution across the rolling benchmark.

**(c) COST:** 2 engineer-weeks for the quarantine CI runner and procedural T2 validation-split generator.

**(d) EVIDENCE:** Over 5 automated evolution cycles, active repo size stays $\le 50$, behavioral-subset promotion rate is $0\%$, and aggregate solve rate on a locked final test set improves by $\ge +3\%$ without routing latency degradation.

---

### 7. "Discovery, Not Verification" Is a False Split
**(a) VERDICT:** **Fatal** (for an open-loop agent). Stripping verification from the discovery loop removes the counterexample and proof-failure signal that actually generates concepts and selects the next move (Lakatos). Verification does not need to be the *end product*, but fast falsification must be wired inside the agent's runtime loop.

**(b) SOLUTION:** Embed a mandatory 3-tier `FalsificationOracle` inside the agent loop, feeding structured failure artifacts directly back into `ControlRouter`:
1. *Tier 1 (milliseconds)*: sandboxed Python/SymPy/NumPy fuzzer testing any conjectured identity, invariant, or bound against 100 small, random, and boundary instances.
2. *Tier 2 (seconds)*: Z3 SMT solver / Mace4 finite model finder checking structural claims and returning minimal counterexample models.
3. *Tier 3 (minutes, promotion only)*: Lean 4 kernel check on candidate proof skeletons for final output validation.
4. *Feedback wiring*: when Tier 1 or 2 refutes a conjecture, parse the minimal counterexample into a typed `CounterexampleWitness` object appended to `StateFeatures`, automatically unlocking repair moves (`RestrictDomain`, `AddHypothesis`, `SplitBoundaryCase`).

**(c) COST:** 3 engineer-weeks for the sandboxed Tier 1 (Python/SymPy) + Tier 2 (Z3) oracle harness and witness parser; Tier 3 (Lean) deferred to Phase 2.

**(d) EVIDENCE:** On T2+T3 at equal compute, the oracle-in-loop agent cuts false conjecture outputs by $\ge 60\%$ and increases verified nontrivial discoveries by $\ge 25\%$ relative to the verification-free agent.

---

### 8. Yang-Mills Is a Missing-Machinery Problem, Not a Move-Selection Problem
**(a) VERDICT:** **Fatal** (for the stated scope and end goal). Yang-Mills requires inventing new constructive 4D QFT analytical machinery, not picking a heuristic from a menu; invoking it destroys credibility and prevents falsification. Likewise, shallowly scraping "all of mathematics" produces noise worse than 30 validated skills in one tight domain.

**(b) SOLUTION:** Execute a hard scope cut to a 3-rung falsifiable roadmap and ban Millennium Problems and physics until Rung 2 passes:
- *Rung 1 (Months 1–4)*: Limit the entire repo to 30 deeply engineered `ExecutableSkill`s in **Extremal Combinatorics & Finite Graph Theory**, where Tier 1/2 Python/Z3 oracles are exact and open numeric bounds (Ramsey, Turán, cap sets, Erdős problems) give unambiguous scoring.
- *Rung 2 (Months 5–9)*: Add 20 skills in **Elementary/Algebraic Number Theory** and run a strict transfer test: freeze routing weights learned on Combinatorics and measure zero-shot gain on Number Theory.
- *Rung 3 (Month 10+)*: Target open Erdős problems and active extremal lower bounds that can be machine-verified and published.

**(c) COST:** 0 engineering cost (eliminates ~90% of wasted historical scraping); 1 week to curate the 30-skill combinatorics seed set and open-bound benchmark.

**(d) EVIDENCE:** Improve or match best-known constructive bounds on $\ge 2$ active extremal combinatorics problems, OR produce $\ge 5$ machine-verified novel lemmas rated non-trivial in blind review by 2 research combinatorists.

---

### SECTION 9: THE MISSED POINT — Multi-Step Credit Assignment Collapse
**THE ATTACK:** Both Richardson's repo and Opus's own `feature x move` bandit fix assume discovery is a 1-step classification task: observe state $s$, pick move $m$, log win/loss. Real mathematical discoveries are multi-step trajectories where the decisive move (constructing an auxiliary graph, lifting to a covering space, changing coordinates) temporarily makes the problem look *harder* and yields zero immediate solve, while a trivial closing move (induction, pigeonhole, Cauchy-Schwarz) gets the win 4 steps later. A 1-step outcome table systematically punishes deep preparatory moves and over-rewards mundane finishers, collapsing the agent into greedy myopic thrashing.

**(a) VERDICT:** **Fixable** (fatal only to a naive 1-step bandit). Ignoring temporal credit assignment will cause the router to starve every transformative move in the library.

**(b) SOLUTION:** Upgrade `ControlRouter` from 1-step bandit logging to **Tree-Structured Advantage Learning**:
1. Log full search trees (`SearchDAG`) rather than flat `(state, move, win)` tuples.
2. Compute verifiable intermediate potential rewards $\Phi(s)$ from the oracle (`SubgoalCountReduced`, `BoundTightened`, `CounterexampleSpaceShrunk`, `NewVerifiedLemma`).
3. Update move values backward along trajectories using discounted Monte Carlo / TD($\lambda$) return ($\gamma = 0.85$) computed as **counterfactual advantage** across forked siblings at node $s$: $A(s, m) = R(\text{subtree}_m) - \bar{R}(s)$, so preparatory moves inherit discounted credit from downstream wins.
4. Mine frequent 2-to-3 step high-advantage move chains from winning `SearchDAG`s and submit them as composite macro-skills through Point 6's `SkillQuarantineCI`.

**(c) COST:** 2–3 engineer-weeks to switch logging from flat rows to `SearchDAG` trees and implement discounted advantage updates.

**(d) EVIDENCE:** On a held-out multi-step T2 split requiring $\ge 3$ chained moves, trajectory-advantage routing solves $\ge 20\%$ more problems than 1-step terminal-win bandit routing and maintains positive selection weight on verified preparatory moves.

---

### SECTION 10: THE FAILURE LIBRARY VERDICT
**HARD JUDGMENT:** Necessary as raw telemetry, **useless as a standalone fix**. Logging every win and loss without strict causal normalization creates a high-dimensional write-only graveyard that poisons routing instead of improving it.

**What it does NOT fix among the 8 points:** It leaves **Point 2** (tacit knowledge—logging "analogy failed" doesn't teach binding), **Point 3** (garbage taxonomy—counting outcomes in Barnum buckets yields garbage stats), **Point 4** (placebo—you still need the 6-arm test), **Point 7** (verification—without an oracle you can't even label true failure vs. hallucinated win), and **Point 8** (Yang-Mills scope—10,000 failed QFT rollouts teach nothing) completely unsolved.

**Top 3 Failure Modes:**
1. *Attribution confounding (bad move vs. bad execution)*: If an LLM bungles the instantiation of the *right* move, logging it as a move failure wrongly penalizes the move in the router and spawns false trap rules.
2. *Sparsity and feature drift*: Free-text problem descriptions and custom bindings never repeat verbatim; nearest-neighbor retrieval over raw failure logs surfaces irrelevant traps and never reaches statistical power.
3. *Bandit starvation (self-fulfilling lockout)*: High-variance deep moves suffer early unlucky failures, get down-weighted or trap-blocked, and are never explored again—locking the agent onto safe, low-ceiling heuristics.

**Improved Design (Data Structure & Learning Loop):**
- **Data Structure (3 normalized tables):**
  1. `AttemptNode`: `(node_id, parent_node_id, problem_id, canonical_state_vec[32], move_id, skill_version, model_version, binding_json, probe_passed: bool, failure_type: ENUM{PRECONDITION_MISMATCH, BINDING_ERROR, PROBE_REFUTED, BUDGET_TIMEOUT, LOOP_DETECTED, VERIFIER_GAP}, witness_obj, delta_potential: float, tokens_used: int)`.
  2. `CounterfactualSiblingGroup`: `(parent_node_id, sibling_node_ids[])` — groups parallel branches from identical states so difficulty confounding cancels out.
  3. `TrapRule`: `(rule_id, state_predicate_conjunction, move_id, failure_type, support_n, empirical_fail_rate, expires_on_version)` — typed boolean predicates only, never prose warnings; activates only at `support_n >= 15` and `empirical_fail_rate >= 0.85`, and auto-invalidates on any `skill_version` or `model_version` bump.
- **Learning Loop (3 separated pathways):**
  1. *Decoupled credit*: `BINDING_ERROR` routes *only* to skill-schema/prompt revision and is excluded from router penalties. Only `PROBE_REFUTED`, `PRECONDITION_MISMATCH`, and post-binding `BUDGET_TIMEOUT` update `ControlRouter` advantage weights.
  2. *Anti-starvation exploration*: Enforce a 10% $\epsilon$-greedy floor + Thompson variance sampling, and run weekly forced counterfactual forks on the 10 least-sampled skills.
  3. *Automated skill-revision proposals*: A weekly batch job fits a shallow decision tree (depth $\le 3$) predicting `PROBE_REFUTED` from `canonical_state_vec` per skill; any leaf with $\ge 80\%$ fail rate and $n \ge 15$ auto-generates a candidate `precondition` or `abort_predicate` patch routed through Point 6's `SkillQuarantineCI`.

---

### FINAL RANKING
1. **Point 4 (`DiscoveryBench-6Arm` Harness)** — Survival gate: proves in month one whether loaded skills beat placebo and compute-matched sampling before you burn months scaling theater.
2. **Point 7 (In-Loop Tier 1+2 `FalsificationOracle`)** — Supplies the ground-truth refutation and progress signal without which discovery, routing, and the failure library are all blind.
3. **Point 2 (`ExecutableSkill` Spec with Preconditions & Fast Probes, scoped to Point 8's 30 Combinatorics skills)** — Converts vague prose heuristics into testable, machine-probed operators so the benchmark and router actually have real signal to operate on.
