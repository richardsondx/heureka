# Hostile Review, Round 2 — Gemini 4 Neon

---

## JOB A: Attack on Opus Round 2

### Where Opus is simply right (one line each)
- Self-assigned `worked` labels ("produced and used in the same loop") are circular and unfalsifiable.
- `ADDING-A-SCIENCE.md` enforces cross-science universality by procedure and therefore manufactures its own confirming evidence.
- `PARENT-HUB.md` Pattern 4 is falsified by its own cited instances (parallel postulate, Continuum Hypothesis), and the "seven situations" table lists nine rows.
- `INNOVATE.md`'s promotion gate ("produced something" twice, no parent comparison, no deletion/cap) guarantees candidate bloat and lucky false promotions.
- `SEQUENCES` mines post-hoc narrative order over un-deduplicated ledger entries.
- The Yang-Mills worked loop misstates the obstruction (no 4D interacting continuum theory exists yet) and closes with an unfalsifiable tautology.
- The "discovery only, no verification" rule contradicts `WORKFLOW.md` step 7 and `FAILURES.md`'s outcome scale.
- Unversioned skill IDs corrupt statistics once skill bodies are edited.

---

### Where Opus is wrong, overreaching, self-contradictory, or smuggling assumptions

#### A1. Opus's "single deciding test" (Section 5) is statistically incoherent and cannot decide the question it claims to decide.
- **Broken sign-test math:** Opus sets a pre-registered pass of "at least 8 net paired task wins (sign test, $p < 0.05$)" on 48 tasks. A sign test's p-value is a function of the *number of discordant pairs* $N_d = W + L$, not total $N = 48$ or net difference $W - L$. At $W = 28, L = 20$ (net $+8$, $N_d = 48$), two-sided exact binomial $p = 0.312$ (one-sided $p = 0.156$); net $+8$ reaches two-sided $p < 0.05$ only when $N_d \le 12$. Opus also specifies "at least 3 seeds per task" without defining how 3-seed task scores in $\{0, 1/3, 2/3, 1\}$ map to binary sign-test wins.
- **Violation of family clustering:** Opus places 48 tasks across 6 families (8 tasks per family) and applies a task-level sign test that assumes 48 independent Bernoulli trials. Tasks drawn from the same generator family are positively correlated, inflating Type I error well above $\alpha = 0.05$.
- **Confounded Arms B and C:** Arm B is a "static book: the same instances and skill descriptions as plain prose, token-matched," while Arm C is a "frozen runtime with the typed programs" where selection is "either the model picks from 4–6 cards, or uniform random choice." If Arm C uses uniform random selection of 1 program while Arm B provides prose for all 4–6 skills, the comparison confounds *retrieval/selection* with *program vs. prose format*. If Arm C loads 1 program and Arm B is truncated to match its tokens, Arm B loses coverage; if Arm C loads all 6 programs, single-skill utilization is no longer being tested.
- **Opus dropped its own mandatory controls:** In Section 1.4, Opus criticized Neon for omitting a no-library/extra-sampling arm. In Section 5, Opus's deciding test omits both **compute-matched extra sampling** and **shuffled/mismatched program bodies**. If Arm C beats Arm B by 8 tasks simply because imperative program syntax induces more structured Python tool calls than plain prose does—independent of mathematical content—Opus's test certifies a formatting artifact as mathematical discovery capability.

#### A2. Opus smuggles in a silent redefinition of "discovery" via "independent mechanical consumer" (Bottom line, 1.1(a), Section 5).
- Opus declares that every fix fails without an independent mechanical consumer, then narrows the domain to enumerative and transfer-matrix combinatorics checked by direct enumeration.
- **Mechanism of goalpost shift:** A mechanical consumer can grade *solutions to pre-specified computable queries* or *proofs of pre-stated propositions*. It cannot mechanically grade the core generative products this repo claims to target: whether a newly invented definition (ideals, cohomology, entropy) is fertile, whether a new question opens a stuck frontier, or whether a reframing unlocks downstream work not yet specified. Opus does not prove that generative discovery is measurable by direct enumeration; Opus quietly swaps "generative discovery" for "computable problem-solving on pre-formulated tasks" and declares everything outside that swap invalid.
- **Unproved domain uniqueness:** Opus asserts that Astra's combinatorics domain "is the only candidate in the record with an independent consumer that can be checked by direct enumeration." False. Finite group theory (GAP/Magma small-group libraries), graph theory/extremal combinatorics (SAT/ILP/nauty), symbolic algebraic identities (SymPy/Sage), and formal lemma verification (Lean) all provide independent mechanical consumers. Opus asserts uniqueness without argument.

#### A3. Opus smuggles in an unexamined assumption that "a second, blind model instance" validates the failure taxonomy (1.1(d)).
- Opus claims the Barnum-label taxonomy is "Fixable only by having a second, blind model instance label failures and computing kappa before any failure type feeds routing."
- **Mechanism of failure:** Two instances of the same LLM (or two LLMs trained on overlapping corpora) share the same post-hoc rationalization priors, sycophancy patterns, and Barnum-label heuristics. High Cohen's kappa between two blind LLM instances measures *shared model bias*, not correspondence to actual causal failure modes. Opus rejects human historian consensus as "reconstruction squared" (1.6(c)) while accepting LLM-to-LLM consensus as ground-truth validation.

#### A4. Opus contradicts itself on exploration vs. optimistic priors and fabricates Interaction Effect #2 (Section 3, Row 2).
- In Section 3 Row 2, Opus calls "Routing on log stats × Mutation layer" **Fatal** because "Astra's Laplace-smoothed rate gives a 0-for-0 candidate $(0+1)/(0+2) = 0.5$," causing the router to prefer untested candidates over validated moves at $0.05\text{–}0.15$.
- **Factual fabrication:** Neither the current repo files (`PARENT-HUB.md`, `SELF-LEARNING.md` Rule 2 requires $\ge 5$ real attempts; Rule 6 quarantines candidates) nor Astra's Round 1 solution (§5 uses pooled back-off; §6 quarantines candidates with zero automatic write-back) puts 0-for-0 unpromoted candidates into a Laplace-smoothed router.
- **Self-contradiction:** In Section 1.2(c), Opus attacks the router for starvation ("untried moves never accumulate the evidence needed to displace them"). In Section 3 Row 2, Opus declares an optimistic initial estimate for untried moves "Fatal" because it directs initial traffic to them. That is the exact mechanism of optimistic exploration (UCB / optimistic initialization) that resolves 1.2(c).

#### A5. Opus commits a basic Markov/bigram math error in Section 1.6(e).
- Opus attacks `"Infinitude of primes"` appearing in both `contradiction-as-exploration → invent-a-new-object` and `invent-a-new-object → invariance-hunting` as "Internal double-assignment: One three-step story is being counted toward two transition statistics."
- **Mechanism of error:** A length-3 trajectory $A \to B \to C$ mathematically contains two ordered transitions, $(A, B)$ and $(B, C)$. Counting both bigrams is standard transition-matrix estimation, not double-assignment.

#### A6. Opus overreaches on sparsity (1.2(a)), multiple comparisons (1.1(h), 3.#9), replay memorization (1.3(b)), and logging cost (1.1(h)).
- **Strawman Cartesian sparsity (1.2(a)):** Multiplying $10 \times 12 \times 10 \times 12 = 14,400$ independent tabular cells attacks an unfactored contingency table nobody is forced to estimate independently; additive or low-rank parameterizations across `(feature, move)` and `(failure_type, next_move)` do not require filling 14,400 separate cells.
- **Category error on multiple comparisons (1.1(h), 3.#9):** Opus claims firing a trap detector after repeated failures across $12 \times 10 = 120$ cells "guarantees false alarms by chance." A trap detector is not a null-hypothesis significance test against $H_0: p = 0$. If `analogy-transfer` genuinely fails via `surface-analogy` at a 40% rate, hitting 3 occurrences is not a Type I familywise error across 120 cells; the actual failure is using denominator-free absolute counts (see Job B), not missing Bonferroni correction.
- **Unproved "every famous replay will pass" (1.3(b)):** Opus asserts that masking endpoints fails completely because "the answer is in the weights," so "every famous replay will pass." LLMs routinely fail to recognize famous constructions under structural obfuscation/renaming into unfamiliar formalisms, and Opus never tests or proves 100% recall under isomorphic masking—while simultaneously ignoring that its own combinatorics benchmark (Section 5) relies on transfer-matrix and generating-function patterns that are equally saturated in model weights.
- **Inflated per-line write cost (1.1(h)):** Claiming a 12-field JSON record ("several hundred tokens") is "often comparable to a short attempt itself" assumes a Discovery Loop attempt (mapping, tension, generative steps, invention, small-case play) takes a few hundred tokens—an unproved claim off by an order of magnitude for any real mathematical rollout.

#### A7. Opus reviewed a stale snapshot and missed `SELF-LEARNING.md` entirely (1.1(f), 2.3, Section 4).
- Opus dismissed the self-learning loop as "vapor" and "unspecified" because `SELF-LEARNING.md`, `SCHEMA.md`'s `known failures` field, and `WORKFLOW.md` step 10 were absent from Opus's bundle. Consequently, Opus left the entire actual self-learning specification untouched.

---

## JOB B: Attacks Missed by Opus Across Both Rounds

### B1. Mechanical Failures Inside `SELF-LEARNING.md` and Its Wiring

#### 1. Free-text grouping keys break every single aggregation rule (Rules 1–5).
- `SELF-LEARNING.md` aggregates by `distinct domains`, `distinct stuck states`, `different problems`, and `same stuck state` (Rules 2, 3, 4).
- Yet `FAILURES.md` defines `problem` as free text ("a short statement of the problem, plus its domain"—not even a separate `domain` key) and `stuck state` as free text ("copied from the skill's field 5 wording **where possible**").
- **Mechanism of breakage:** Under exact string matching, minor phrasing variations (`"every approach stalls on the same assumption"` vs. `"all approaches share one blocking assumption"`) shatter every `(skill, stuck_state)` cell into $n=1$ singletons, so Rules 2 ($\ge 5$ attempts) and 4 (3 consecutive flats) never fire; simultaneously, paraphrasing the same problem (`"Yang-Mills mass gap, physics"` vs. `"4D gauge gap, mathematical physics"`) satisfies Rule 3's `"2 different problems, 2 different domains"` from a single problem. Under LLM-based semantic clustering, cluster boundaries drift non-deterministically between 20-attempt batches, breaking reproducibility and invalidating cited attempt IDs.

#### 2. Rule 5 creates a blame-laundering loophole that permanently inflates skill worked rates.
- `SELF-LEARNING.md` Rule 5 states that attempts labeled `misread-stuck-state` or `wrong-move` are counted against `index.json` wording and "**not against the skill's worked rate for its true stuck states**."
- **Mechanism of breakage:** Because the failing agent picks its own failure type from overlapping categories, any failed run can be attributed to `wrong-move` or `misread-stuck-state` rather than `inert-object` or `flat-imitation`. LLMs exhibit strong deference to prestigious canonical frameworks ("the Euclid/Galois move is sound; my selection was wrong"). Failures are systematically laundered out of the skill's denominator, keeping failing skills looking artificially healthy while Rule 5 thrashes `index.json` trigger wording every 3 failures.

#### 3. Rules 1 and 3 promote untested post-mortem guesses from failed runs into canonical runtime instructions—with zero rate threshold and zero forgetting.
- **Unverified prescription injection:** Rule 1 copies `"what the record says to try instead, taken from the records' next try fields"` directly into skill files' `known failures` sections; Rule 3 copies `"the counter-move the records support"` into `PARENT-HUB.md` trap detectors. In `FAILURES.md`, `what to try next` is written *at the end of the failed run, before that next try has ever been executed or tested*. `SELF-LEARNING.md` thus compiles unverified post-mortem speculation from failed agents into authoritative instructions for all future agents.
- **Guaranteed total saturation (no denominator, no decay):** Rule 1 fires at raw count $\ge 2$ per `(skill, failure_type)`; Rule 3 fires at raw count $\ge 3$ across 2 problems and 2 domains—regardless of total attempts. Even a 1% failure rate triggers permanent warnings once 200–300 attempts accumulate. Over time, all 10 failure types inevitably exceed count 3, bloating `PARENT-HUB.md` into a permanent dump of all 10 taxonomy definitions. Although the intro claims aggregation "can keep, extend, or reverse" changes, Rules 1–6 define **zero threshold or mechanism to delete, merge, or reverse** any Known Failures entry or Trap Detector.

#### 4. Rule 4's consecutive-flat trigger is trivially defeated by `partial` outcomes, ignores `blocked`, and suffers from asymmetric 1-shot clearing.
- Rule 4 flags a skill only on "3 flat outcomes in a row, with no worked or partial outcome between them" on the same stuck state, and clears the flag on **one** later `worked` outcome.
- **Mechanism of breakage:** Any LLM trivially produces a `partial` outcome ("a question that sharpened the problem without opening it"), resetting the streak to zero. A skill recording `flat, flat, partial, flat, flat, partial` (0% worked across 6 runs) never triggers a flag. Whether `blocked` resets or skips the streak is undefined. Conversely, a skill with 12 `flat` outcomes and 1 lucky self-graded `worked` outcome clears its warning completely, erasing a 92% failure record from `index.json`.

#### 5. Rule 2 has no scalar ranking function, uses an absurd cost unit, and breaks `PARENT-HUB.md`'s 2-slot table geometry.
- Rule 2 ranks skills by "measured worked rate **and** cost" after 5 attempts. No utility formula trades off rate against cost (40% at 10 steps vs. 25% at 4 steps is undefined).
- `SELF-LEARNING.md` computes cost as **mean steps run**, even though steps are non-uniform across skills: a 3-step skill burning 40,000 tokens looks twice as "cheap" as a 6-step skill burning 2,000 tokens.
- `PARENT-HUB.md`'s choosing table has only 2 skill columns (`first move`, `if that stalls, then`). Rule 2 gives no mechanism for how a skill outside those 2 slots ever accumulates 5 attempts on that stuck state, nor how "showing both history and attempts side by side" fits into a 2-column table without destroying `UTILIZATION.md`'s brevity constraint.

#### 6. Unowned LLM-driven aggregation creates silent drift, 19-attempt lag, and multi-agent file corruption.
- A deterministic script cannot write prose warnings "in the discoverer's terms" (Rule 1), identify "the earliest step where the failure was visible in hindsight" (Rule 3), or rewrite trigger-sign prose (Rule 5). An LLM must edit `skills/*.md`, `PARENT-HUB.md`, and `index.json` every 20 attempts—injecting unreviewed, unversioned prose drift into runtime files with no rollback check.
- Waiting 20 attempts allows an agent on a single hard problem to repeat the exact same failure 19 times before any warning or trap fires.
- `FAILURES.md` mandates strictly sequential, non-reused IDs (`att-0001`, `att-0002`) in one append-only file `attempts/log.jsonl`, while `WORKFLOW.md` envisions concurrent/multiple agents. Parallel runs immediately collide on attempt IDs and race on aggregation writes.

#### 7. Active contradictions across `UTILIZATION.md`, `WORKFLOW.md`, `PARENT-HUB.md`, and `SELF-LEARNING.md`.
- `UTILIZATION.md` Step 4 still logs only to a "working log" matching `WORKFLOW.md` Step 9 and never mentions Step 10, `FAILURES.md`, or `attempts/log.jsonl`. An agent following `UTILIZATION.md` feeds zero records to `SELF-LEARNING.md`.
- `WORKFLOW.md` now mandates **two redundant logging steps** (Step 9 working log AND Step 10 JSONL attempt log) on every single pass, duplicating fields with no link between them.
- `PARENT-HUB.md` ("How intuition grows") still prescribes adding a selection pattern to the hub table after **3 repetitions**, directly contradicting `SELF-LEARNING.md` Rule 2's threshold of **5 real attempts**.

---

### B2. Core Design Flaws Missed in Both Rounds

#### 8. The mandatory "Invention Step" (`SCHEMA.md` field 9) penalizes negative/simplifying discoveries and incentivizes definition-spamming.
- `SCHEMA.md` field 9, `PARENT-HUB.md` Pattern 2, and `FAILURES.md` enforce that any run failing to create and name a new thing is automatically `flat` / "imitation."
- **Mechanism of failure:** Major mathematical breakthroughs frequently *eliminate* spurious objects, collapse two structures into one, exhibit a counterexample, or prove an obstruction—creating no new object or notation. Penalizing non-creation as `flat` pressures LLM agents to wrap routine intermediate expressions in coined working names ("the Pre-Limit Spectral Functional"), manufacturing `inert-object` bloat while punishing simplification.

#### 9. Bureaucratic prompt-interference degrades mathematical reasoning inside fixed attention budgets.
- `WORKFLOW.md`'s 10-step ritual requires emitting a frontier map, tension statement, trigger justification, numbered move log, verbatim self-question answers, coined object name, hypothesis paragraph, consequence table, Step 9 log, and Step 10 JSONL record in one pass.
- **Mechanism of failure:** Beyond raw token cost, forcing the model to sustain high-compliance meta-commentary across 10 administrative sections dilutes attention over the actual symbolic equations and edge cases (lost-in-the-middle interference). The model spends reasoning capacity verifying schema compliance rather than executing deep algebraic or structural search.

#### 10. Cross-session "compounding" collapses under lossy compression of `ruled-out` state.
- `WORKFLOW.md` claims future agents "start from the failure list instead of rebuilding it" using 2-sentence problem descriptions and 1-line `what was ruled out` entries (`FAILURES.md`).
- **Mechanism of failure:** Stripping local definitions, sign conventions, auxiliary hypotheses, and scratchpad derivations makes it impossible for Agent B to verify whether its candidate actually matches the edge case that killed Agent A's attempt. Agent B either falsely prunes a valid variant because Agent A's summary was overly broad, or re-derives Agent A's work from scratch to check its scope—erasing the claimed compounding gain.

#### 11. Human-ergonomic survivorship bias in the 12 moves themselves (beyond routing bias).
- Both rounds focused on historical bias in *selection frequencies*, missing that the *move repertoire itself* encodes 17th–19th century human working-memory constraints ("thought experiments," hand-computed small cases, informal analogies).
- **Mechanism of failure:** Constraining an AI agent to human paper-and-pencil heuristics systematically excludes non-human generative moves where silicon agents have decisive advantage (large-scale symbolic invariant regression, SAT/SMT extremal synthesis, automated counterexample-guided conjecture refinement, tactic-space mining).

#### 12. `WORKFLOW.md`'s "one mutation at a time" rule makes `combine` and `remove` structurally broken.
- Combining two 6-step prose skills strictly without reordering, deleting duplicate setup steps, or adapting variable references produces redundant 12-step Frankenstein workflows; cleaning up duplicates violates "one mutation at a time." Deleting an intermediate step (`remove`) leaves downstream steps referencing objects that were never constructed.

---

### B3. Flaws in Astra's Round 1 Solutions File

#### 13. Astra's state-forking experiment (§1) hides an exponential compute explosion and conditions every trial on a polluted failure prefix.
- Astra prices snapshotting and forking at "two engineer-weeks" plus "running several continuations." With 10 eligible moves + 1 no-skill branch = 11 continuations per sampled stuck state, even 2 decision points per task explode into 11–121 full trajectories.
- **Prefix-pollution confound:** Forking at a "stuck state" means every branch inherits the exact failed scratchpad and dead-end assumptions of whatever prefix produced the stall. Resulting win rates measure *recovery from a specific polluted context*, not unconditional move applicability—and child forks inherit parent trajectory correlations that Astra's paired 95% CI does not account for.

#### 14. Astra's 10%-budget `preflight_probe` mandate (§2) amputates deep conceptual moves and deadlocks when held-out target examples do not exist.
- Requiring every card to run a target-domain probe capped at 10% of task budget—and deleting cards without one—eliminates every genuine discovery move whose object (a cohomology theory, a dual representation, a Lyapunov functional) cannot be cheaply probed *before* it is constructed.
- Requiring target examples "not used to construct the correspondence" permanently forces `inconclusive` whenever a problem concerns a unique structure (a single group, manifold, or equation) or when computing even one concrete instance exceeds 10% of budget.

#### 15. Astra's combined evaluation stack (§§3, 4, 6, 9) is economically unbuildable and mathematically underpowered under its own clustering rule.
- Astra simultaneously demands 100 blind-annotated episodes (3 annotators), 200 private Tier-1 tasks, 50 private procedurally constructed domains with checkers (Tier 2), 20 frontier tasks (Tier 3), a 6-arm sweep, a separate external mathematician-authored sealed tranche, AND disjoint fresh family batches replicated twice with Holm correction for every mutation cycle—pricing this at "several person-weeks."
- Under Astra's own requirement to cluster intervals **at the family level** and apply Holm correction across candidates (and across up to 10 possible displacement swaps under §6's 10-card cap), detecting a 5-percentage-point lift requires dozens of *independent fresh families* per promotion cycle. The 10-card 1-for-1 displacement rule also breaks cross-card chaining synergies and multiplies gate cost by $10\times$.

#### 16. Astra's feature router (§5) quietly reimports unvalidated classification noise.
- Astra's `route(state, remaining_budget)` keys on features like `finite_instances_evaluable` and `last_failed_obligation_type`. Outside a single narrow formalized domain, extracting those features from informal mathematics requires an LLM classifier—reintroducing the exact `misread-stuck-state` error without any specified extractor or inter-rater reliability gate.

---

### B4. Flaws in Neon's Round 1 Solutions File

#### 17. Neon's `SchoenfeldControlLayer` hard-kill at `token_budget = 2000` (§5) aborts non-trivial mathematical reasoning before execution begins.
- Modern reasoning models routinely consume 2,000–8,000 tokens parsing a hard problem, establishing notation, and drafting a first verification script. A mandatory hard-kill at 2,000 tokens if a programmatic `milestone_check` shows `no_progress` systematically kills every multi-step construction and trains the contextual bandit to select only shallow, fast-emitting heuristics.

#### 18. Neon's `LightweightOracleLoop` (§7) turns LLM translation bugs into false refutations and collides with Neon's own Analytic Number Theory scope (§8).
- **False-refutation machine:** Auto-translating informal conjectures into Python/SymPy/Z3 scripts (Tier 1) is itself an error-prone LLM step. Quantifier bugs, off-by-one errors, or precision failures emit bogus `RefutationObject`s that `StateExtractor` uses to kill valid conjectures and trigger spurious `AddHypothesis` mutations. Tier 2 (20 random rational/integer test points) fails on constrained inequalities where sampling feasible points is as hard as the problem, and on asymptotic inequalities valid only for $n \ge N_0$. Tier 3 (critic seeing *only* the draft step) hallucinates refutations by omitting ambient hypotheses.
- **Scope self-contradiction (§8 vs. §7):** Neon locks scope to **Analytic Number Theory** as a domain where Tier-1 small-case fuzzing ($n = 1\dots 15$, 100 small cases) "works cleanly." Analytic number theory is famously dominated by astronomical small-case mirages (Mertens conjecture, Skewes's number, Chebyshev bias), meaning Tier-1 small-case checks systematically *certify false conjectures* in Neon's chosen showcase domain.

#### 19. Neon's compute estimates (§1, §9), bandit architecture (§1 vs. §5), and Jaccard pruning rule (§3) are mathematically broken.
- **10x–50x compute undercount:** Neon's uniform sweep (25 skills × 150 problems = 3,750 rollouts at up to 24k tokens = up to 90M tokens) is priced at "$500–$1,000," and §9's 2-hour calibration sweep (25 skills × 120 problems = 3,000 rollouts) is priced at "$150"—ignoring frontier reasoning-model output token rates and API concurrency limits by at least an order of magnitude.
- **Schema/bandit mismatch:** §1 updates per-bucket $\text{Beta}(1, 3)$ counts across 5 buckets, while §5 runs Contextual Thompson Sampling/LinUCB over a 16-feature vector (`12-value enum × 15 features`) whose cells cannot be populated by 150 calibration problems.
- **Pathological Jaccard pruning (§3):** Merging any pair of skills with solve-vector Jaccard $> 0.80$ on a 60-problem probe bank falsely collapses completely distinct moves whenever both solve the same easy subset and both fail the hard subset.

#### 20. Neon's MathOverflow/Polymath mining (§1), anonymized cards (§4), and Cross-Model Transfer Gate (§9) undermine their own stated goals.
- **Hindsight laundering in §1:** MathOverflow posts polished proofs, not raw dead-end trajectories, and Polymath comprises ~16 meandering threads. Using an LLM to extract `{misleading_cue, exact_breakdown_step}` and mandating $\ge 3$ entries per skill forces post-hoc fabrication of the exact hindsight bias §1 declared fatal.
- **Self-handicapping anonymization (§4):** Stripping all mathematician and theorem names removes high-density semantic pointers into pretrained math knowledge without preventing latent recognition of famous constructions—artificially handicapping Arm C against generic prose that uses standard terminology.
- **Lowest-common-denominator gate (§9):** Requiring positive marginal lift on *both* a frontier model $M_A$ and a weaker open-weights model $M_B$ rejects advanced skills that only $M_A$ can execute, while failing to filter shared training-corpus blind spots present in both models.

---

## Five Most Damaging Points (Ranked, One Line Each)

1. **`SELF-LEARNING.md` poisons its own runtime by copying untested post-mortem `what to try next` guesses into skills and trap detectors, using rate-free count thresholds with no forgetting, and laundering skill failures out of worked rates via Rule 5.**
2. **Opus's "independent mechanical consumer" quietly replaces generative discovery (inventing fertile objects, definitions, and questions) with pre-formulated computable answer-checking, testing a different project than the repo claims to build.**
3. **Free-text keys (`stuck state`, `problem`, `domain`), unowned LLM prose rewrites, and sequential-ID append races make `SELF-LEARNING.md`'s aggregation rules non-reproducible, easily fragmented into $n=1$ singletons, and vulnerable to silent behavioral drift.**
4. **Opus's "single deciding test" is statistically invalid and under-controlled: "8 net wins of 48 (sign test, $p<0.05$)" ignores discordant-pair count $N_d$ and family clustering, confounds selection with format across Arms B and C, and omits extra-sampling and shuffled-body controls.**
5. **Both Round 1 solution architectures collapse under their own mechanics: Astra's 10%-budget probes amputate deep conceptual moves while its evaluation stack is unbuildably large, and Neon's 2,000-token hard-kill and error-prone auto-translated oracles abort real reasoning and certify small-case mirages in analytic number theory.**
