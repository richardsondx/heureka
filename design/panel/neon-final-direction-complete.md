perm_gen)` — tests whether applying symbol/color permutations from `perm_gen` to prefixes preserves both legal extensions and step weights up to `small_n`, returning either `invariant=True` or a minimal counterexample pair.
3. `probe_local_event_additivity(enum_fn, event_fn, small_n)` — evaluates whether a candidate local event indicator `event_fn(prefix, next_step)` decomposes the target global score (additively or multiplicatively) across all histories up to `small_n`, returning exact mismatch witnesses if non-decomposable.
4. `fit_exact_recurrence_and_gf(seq_dict, max_order, max_degree)` — runs exact rational linear-algebra and holonomic recurrence fitting over `fractions.Fraction` on small-case count tables, returning candidate polynomial/rational generating functions or recurrence equations alongside exact residuals on held-out small cases.

#### Clarifying What the 4 Move Cards Actually Are (Resolving Part 1 #1)
Drop the misleading label *"four versioned programs."* Because all five arms share the exact same executable Python utilities in `tools/` and the agent retains freedom to abandon a card, the 4 Move Cards are **versioned, schema-validated structured prompt templates (`cards/*.yaml`) with typed bindings, ordered tool-assisted procedures, and explicit stop/abandon triggers**—not hard-coded deterministic orchestrators. Each card follows one strict YAML schema (`card_schema@v1`) with fields: `card_id`, `version`, `sha256`, `typed_slots`, `procedure_steps`, `stop_and_abandon_triggers`, `known_limits`, `worked_dev_example`, and `near_miss_contrast`:

- **`boundary_retention@v1` (`C1`):** Bind `(prefix_type, naive_summary, extension_rule)` $\to$ call `find_extension_collisions` $\to$ synthesize minimal distinguishing boundary state $\to$ emit DP/transfer-matrix transition and readout. *Abandon trigger:* collision count grows exponentially with prefix length with no finite-width boundary signature at $n \le 7$.
- **`symmetry_quotient@v1` (`C2`):** Bind `(raw_state, candidate_perm_group)` $\to$ call `check_relabeling_invariance` $\to$ construct canonical orbit representatives and orbit-size transition weights $\to$ emit quotient DP. *Abandon trigger:* `check_relabeling_invariance` returns a counterexample for all natural label symmetries and no residual subgroup cuts state count by $\ge 2\times$ at small $n$.
- **`local_event_mark@v1` (`C3`):** Bind `(global_score, candidate_local_event)` $\to$ call `probe_local_event_additivity` $\to$ attach a formal weight variable $q$ to the verified local transition event $\to$ emit weighted transition update and polynomial/distribution extraction. *Abandon trigger:* score requires global non-local history inspection that fails decomposition for window width $w \le 3$.
- **`recurrence_to_series@v1` (`C4`):** Bind `(parameter_axes, small_case_table)` $\to$ call `fit_exact_recurrence_and_gf` $\to$ verify algebraic/functional equation on independent small cases $\to$ emit exact series coefficient extractor (`int`/`Fraction` recurrence or matrix power). *Abandon trigger:* zero exact fit up to `(max_order=6, max_degree=4)` and no decomposable structural split.

---

### Pinned Chooser Specification & Post-Hoc Diagnostic (Resolving Part 1 #4)
**[New finding]** Astra puts `selected_id@version` inside `Assignment` (recorded *before* execution) while simultaneously charging chooser tokens to Arms C, D, and E—and leaves unstated whether the chooser may return `no_card` (which would silently collapse C, D, and E into Arm B). Both ambiguities are fixed by separating selection into a pinned pre-run `ChooserEvent`:

- **Model & decoding:** Same pinned base model as the solver, `temperature = 0.0`, `max_output_tokens = 256`, JSON-mode schema `{"selected_card": "C1|C2|C3|C4", "runner_up": "C1|C2|C3|C4", "rationale_short": "<=30 words"}`.
- **Forced choice:** In the pilot, the chooser **must** pick one of `{C1, C2, C3, C4}` (no `no_card` exit at selection time; abandonment happens only inside the run).
- **Inputs & order randomization:** The chooser sees *only* the public task prompt, artifact signature, and `menu.txt` (four neutral functional one-liners, $25 \pm 3$ words each, **shuffled per `(task_id, seed)`** to remove positional bias).
- **Accounting:** The chooser executes once per `(task_id, seed)` and writes:
  ```text
  ChooserEvent(chooser_uuid, task_id, seed, chooser_hash, menu_order,
               selected_id@version, runner_up_id@version,
               input_tokens, output_tokens, elapsed_ms)
  ```
  The exact `input_tokens + output_tokens` and `elapsed_ms` are deducted identically from the starting budget of Arms C, D, and E on that `(task_id, seed)`.
- **Post-hoc Chooser Diagnostic (strictly after unblinding):** A domain expert blind to all arm outcomes inspects each task’s verified compact reference solution and labels its true best-fit card in `{C1, C2, C3, C4, NONE}`. We publish (a) chooser top-1 accuracy on card-covered tasks, (b) the fraction labeled `NONE`, and (c) stratified `(E - C)` and `(E - D)` scores on `chooser_matched` vs. `chooser_mismatched` tasks. This never alters the primary pass/fail verdict, but cleanly separates "bad cards" from "bad chooser" if E underperforms.

---

### Execution Loop, Abandonment Workflow & Single-Run Scope (Resolving Part 1 #6, #8, #11)
- **Uniform Iteration Rights Across All 5 Arms:** Every task ships with a mandatory **public toy-scale checker** `verify_public(artifact_path) -> {passed: bool, mismatches: list, elapsed_ms: int}` covering small parameter sets where the supplied naive enumerator finishes in $< 0.5\text{s}$. Every arm (A, B, C, D, E) receives the exact same tool sandbox (`tools/` + `verify_public`), identical total token ceiling (input + reasoning + output), identical tool-time and wall-time ceilings, and unlimited local redrafting within budget.
- **[New finding] Uniform Timeout Auto-Submission Rule:** Astra leaves unspecified what happens when an arm hits the token or wall-time ceiling before explicitly submitting. To prevent asymmetric timeout penalties between Arm A (multi-draft) and Arms B–E (looped), the runner enforces one deterministic rule across all arms: if the budget expires before `submit_artifact(path)` is called, the runner automatically submits the **most recent saved `artifact.py` that passed `verify_public`** (or records `status = no_submission`, score `0`, if none passed).
- **Exact Abandonment & Fallback Workflow (Arms C, D, E):**
  1. The agent may call `abandon_card(reason_code, short_note)` at any turn, where `reason_code ∈ {stop_trigger_hit, binding_impossible, tool_timeout, other}`.
  2. The runner writes an immutable `AbandonEvent(run_uuid, card_id@version, turn_index, tokens_spent, reason_code)` to `evidence/`.
  3. The runner removes the card template from the active working instructions (preserving the agent’s scratchpad, code files, and witnessed `verify_public` outputs) and injects the exact 4-line Arm B Loop-only prompt on the **remaining** token and time budget.
  4. **Zero chaining:** No second card is offered or loaded in v1.
  5. **Intention-to-treat:** The run’s final Consumer score remains permanently attributed to its pre-assigned arm (`C`, `D`, or `E`). Abandonment lets an agent escape a bad fit without laundering failures out of the denominator.
- **Zero Cross-Session Constraints (Fixing Part 1 #8):** Delete Astra’s residual sentence *"unresolved conflicting corrections disable the constraint."* In this architecture, `Correction` records exist **only** to amend runner/auditor defects in `evidence/` (e.g., invalidating a corrupted run after a checker bug). No solving agent has read permissions on `dev_store.db` or `eval_store.db`, and no `ruled-out` note ever persists across runs.

---

### Phase 2 Concrete Machine-Observable State Predicates (Resolving Part 1 #9)
Phase 2 learning is **not built or run** unless the Phase 1 pilot clears every funding gate. To eliminate vaporware before building, its routing state vector is pre-defined now as **five deterministic, zero-LLM Python predicates** executed on `(task_spec, baseline_enum_fn, public_cases)` under a strict `1.0 CPU-second` sandbox cap (pinned by `predicate_extractor_hash`):

| Predicate | Deterministic Computation | Discrete Output Domain |
|---|---|---|
| `p_param_arity` | Reads integer parameter count and output key type from the task’s public signature. | `{1D_LENGTH, 2D_LENGTH_STAT, MULTI_PARAM}` |
| `p_prefix_collision` | Runs `find_extension_collisions` on naive 1-step summary up to $n \le 6$ (max 500 prefixes). | `{ZERO, LOW (<10%), HIGH (>=10%), TIMEOUT}` |
| `p_label_symmetry` | Runs `check_relabeling_invariance` over adjacent symbol transpositions on the public alphabet. | `{FULL, PARTIAL, NONE, NA}` |
| `p_local_markov` | Checks whether incremental weight depends solely on `(last_k_symbols, next_symbol)` for $k \in \{1, 2\}$. | `{ORDER_1, ORDER_2, NON_LOCAL, NA}` |
| `p_rational_gf_fit` | Runs `fit_exact_recurrence_and_gf` on the primary 1D slice (`max_order=6, max_degree=3`). | `{LINEAR_REC, POLY_REC, NO_FIT, TIMEOUT}` |

- **How Phase 2 learns without instability:** On designated prospective **development** families only, the runner executes uniform random exploration ($p = 0.25$ across `{C1, C2, C3, C4}`). An offline deterministic script computes empirical-Bayes smoothed win rates per predicate marginal (no unfactored 4-way Cartesian table; zero LLM text edits; zero card mutations), outputting a frozen lookup policy `router@vN.json` that backs off to the **development-best fixed card** whenever support falls below 5 independent development families. At locked checkpoints, `router@vN.json` is evaluated on **fresh sealed families** against *both* the unchanged Phase 1 chooser and the single best fixed card at matched total cost (charging all dev exploration tokens to the learning arm).

---

### Science & New-Subfield Plug-In Gate (Replacing `ADDING-A-SCIENCE.md`, Resolving Part 1 #10)
`ADDING-A-SCIENCE.md` is permanently archived and banned from runtime use because it forces transfer by procedure. Any additional mathematical subfield (e.g., finite group theory, extremal graph synthesis, exact algebraic identities) or empirical science (e.g., reaction-network stoichiometry, discrete lattice models) may enter the active library **only** by passing this 5-point **Domain Admission Gate**:

1. **Independent Mechanical Consumer:** Supplies a deterministic containerized Consumer with exact (or formally interval-bounded) verification, hard CPU/RAM caps, and a naive baseline that fails the cap by $\ge 10\times$.
2. **Native-First Authoring (Zero Forced Transfer):** Domain authors construct 3–5 Move Cards native to the domain without being instructed to reuse combinatorics card names or structures. Any structural overlap with existing cards is tested post-hoc by blind binding comparison—never enforced during authoring.
3. **Verified Reference Solutions:** Every commissioned pilot task ships with a verified compact reference artifact that passes the Consumer within cap.
4. **Independent Pilot Clearance:** Clears the exact 5-arm pre-registered pilot protocol (Section 3) on $\ge 12$ blind-authored native families.
5. **Strict Scope Discipline:** Passing in Domain 2 licenses claims for Domain 1 and Domain 2 separately—never "mathematics covered," "cross-science law," or "universal discovery grammar."

---

## 2. Build Order (Dependency-Ordered Plan)

Execute strictly in order. Do not start Step $k+1$ until Step $k$’s exit gate passes in CI.

### Step 0: Repo Quarantine, Snapshot Pinning & Claims Cleanup
- **Produces:**
  - `archive/` containing the 12 prose essays, raw 87-row ledger, `PARENT-HUB.md`, `INNOVATE.md`, `SELF-LEARNING.md`, `ADDING-A-SCIENCE.md`, `sciences/`, and Yang–Mills material.
  - Rewritten `README.md` scrubbed of all prohibited claims (Section 4) and pinned to one git commit hash.
  - CI guard (`ci/check_isolation.py`) verifying zero imports or file references from `runner/` or `cards/` into `archive/`.
- **Exit gate:** CI passes; `archive/` is unmounted in the runner Dockerfile.
- **Proves:** Clean provenance and zero fallback leakage. **Proves nothing about agent capability.**

### Step 1: Sandbox Runner, Consumer, Budget Ledger & Dual Evidence Stores
- **Produces:**
  - Containerized Python 3.12 runner (`runner/cli.py`, `runner/sandbox.py`) enforcing hard CPU (`5.0s`/case), RAM (`512 MB`), allowlisted imports (`math`, `itertools`, `functools`, `collections`, `fractions`, `sympy`), token/wall-time caps, and the uniform timeout auto-submit rule.
  - Frozen deterministic Consumer (`eval/consumer.py`) + public toy-scale checker harness (`runner/verify_public.py`).
  - Two physically isolated SQLite stores (`evidence/dev_store.db`, `evidence/eval_store.db`) with disjoint OS permissions and runner-only writer implementing `ChooserEvent`, `Assignment`, `Attempt`, `AbandonEvent`, `Consumer`, and `Correction`.
  - 3 disposable development tasks (`dev_tasks/`) with passing compact references, failing slow baselines, and subtly wrong artifacts (off-by-one, float-rounding, hardcoded small-case table).
- **Exit gate:** Automated test suite confirms: (a) compact references score `1`, slow baselines fail cap (`0`), wrong artifacts return reproducible exact witnesses (`0`); (b) 8 parallel worker processes write UUID-keyed records with zero collisions; (c) an injected harness outage triggers clean paired-block rerun logging; (d) eval worker credentials cannot read or modify `dev_store.db` or `cards/`.
- **Proves:** Handoff measurement, sandboxing, and accounting work. **Proves nothing about skills.**

### Step 2: Shared Tools, 4 Move Cards, Length-Matched Prose, Chooser & Discrimination Replay (Fixing Part 1 #7)
- **Produces:**
  - `cards/tools/` implementing the 4 shared helper utilities with 100% deterministic unit-test coverage.
  - `cards/{C1..C4}@v1.yaml` validated against `card_schema@v1`, plus `cards/menu.txt` (4 neutral lines, $25 \pm 3$ words each).
  - `cards/prose/{C1..C4}@v1.md`: faithful static prose renderings containing the identical mathematical ideas, operations, worked example, and near-miss contrast. **[New finding]** Token counts measured with the pinned model’s exact tokenizer must match each corresponding YAML card within **$\pm 5\%$**, verified by a blind human reviewer for readability (no artificial padding or mangled prose).
  - Precommitted coherent derangement map $\pi$: `C1→C4, C2→C3, C3→C1, C4→C2`.
  - **Explicit Replay & Discrimination Test (Replacing Astra’s vague Step 2 replay):** For each card, author 2 internal dev fixtures + 1 **second-author held-out dev fixture** (never seen by the card author) + 2 near-miss contrast tasks. Run the **pinned LLM** across **3 seeds** on each held-out dev fixture under three conditions:
    1. *Full Card*,
    2. *Essential-Step-Ablated Card* (removing the core transformation step),
    3. *Same-Domain Wrong Card* ($\pi(c)$).
    - **Exit gate:** Full Card passes $\ge 2/3$ seeds on its held-out dev fixture AND strictly outperforms both the ablated card and $\pi(c)$ averaged across the 3 seeds; deterministic unit tests confirm every tool binding catches invalid types cleanly.
  - **Smoke-Run Pricing:** Execute 10 complete runs (2 dev tasks × 5 arms) to measure actual input/reasoning/output tokens, tool latency, and dollar cost. Lock the pilot token ceiling, wall-time ceiling, and total dollar budget cap in `pilot_manifest.json`.
- **Exit gate:** Freeze release SHA-256 hashes (`release_hash`, `card_hashes`, `prose_hashes`, `chooser_hash`, `tools_hash`).
- **Proves:** Implementability, prose parity, local discrimination on dev fixtures, and realistic pricing. **Does not prove out-of-sample agent advantage.**

### Step 3: Independent Blind Task Commissioning & Checker Audit
- **Produces:**
  - **12 primary private families** × 2 tasks = **24 primary sealed tasks** in finite weighted enumeration, authored by independent contributors who receive *only* the domain spec, artifact contract, and resource envelope—**never** `cards/`, `menu.txt`, or dev fixtures.
  - **2 easy/direct-suffices safety families** × 2 tasks = **4 safety tasks** (separate from the 12 primary families, fixing Part 1 #5).
  - **[New finding] Mandatory Commissioning Requirements per Task:**
    1. A **verified compact reference solution** (`ref_artifact.py`) that passes all hidden tests in $\le 1.0\text{ CPU-s}$ and $\le 128\text{ MB RAM}$ (5× safety margin inside the Consumer’s `5.0s / 512 MB` cap), proving compressibility exists.
    2. A **verified baseline gap**: the task’s supplied naive enumerator passes `verify_public` in $< 0.5\text{s}$ but **fails every hidden test case by $\ge 10\times$ the Consumer cap** (CPU timeout $\ge 50\text{s}$ or RAM $> 512\text{ MB}$), closing the slow-baseline/caching loophole.
    3. **Multi-axis hidden generalization**: hidden inputs vary at least two structural dimensions (e.g., length $n$ AND alphabet size/weight parameter/forbidden pattern parameter) using exact integer outputs (`int`), blocking lookup tables and 1D floating-point extrapolation.
    4. Independent **checker reviewer** sign-off verifying exactness, legal alternative representations, and zero family duplication (distinct generator mechanism and reference implementation per family).
- **Exit gate:** All 28 tasks sealed in `eval/`, manifest committed and hashed (`pilot_manifest.json` + SHA-256) prior to the first pilot run. Zero edits permitted after unsealing.

### Step 4: Execute the Single Sealed Pilot & Publish Full Audit
- **Produces:**
  - 280 isolated budgeted runs (`240 primary + 40 safety`) executed in randomized paired `(task_id, seed)` blocks, logged exclusively to `eval_store.db`.
  - Automated analysis report (`pilot_report.md` + raw `eval_store.db` export + outage/rerun ledger + post-hoc chooser diagnostic).
- **Exit gate:** Apply the pre-registered decision tree (Section 3). **Do not iterate on exposed families.**

### Step 5 *(Conditional — Only if Step 4 Clears All Funding Gates)*
- **Produces:**
  1. Independent replication on **12 brand-new blind families** (confirming stability outside the pilot sample).
  2. Phase 2 **Learning-vs-Frozen** experiment using the 5 deterministic state predicates (Section 1) on separate development families, evaluated at pre-registered checkpoints on fresh sealed families against both the unchanged Phase 1 chooser and the single best fixed card at matched total compute.

---

## 3. The Deciding Test (Pre-Registered Pilot Specification)

### Design Summary
- **Domain:** Finite weighted enumeration with exact integer distributions.
- **Primary Evaluation Pool:** $F = 12$ independent blind-authored families $\times 2$ private tasks $= 24$ tasks $\times 2$ paired seeds $\times 5$ arms $= \mathbf{240}$ **primary runs**.
- **Easy-Task Overhead Safety Panel:** $2$ families $\times 2$ tasks $= 4$ tasks $\times 2$ paired seeds $\times 5$ arms $= \mathbf{40}$ **safety runs** (kept strictly outside the 12-family primary denominator so ceiling ties do not break the breadth gate).
- **Total Budgeted Pilot Size:** $\mathbf{280}$ **runs**, priced and capped from Step 2’s smoke run before unsealing.

### The 5 Arms (Uniform Model, Tools, Checker & Budget Ceilings)
All 5 arms use the exact same pinned model, containerized Python 3.12 sandbox, 4 shared `tools/`, mandatory `verify_public` checker, unlimited local redrafting within budget, uniform timeout auto-submit rule, and identical total ceilings (e.g., `32,000` total tokens counting chooser + system + prompt + reasoning + tool I/O, `30s` cumulative tool CPU time, `180s` wall time—exact numbers locked after Step 2 smoke test).

| Arm | Condition | Exact Contrast Supplied |
|---|---|---|
| **A — Direct** | Task + artifact contract + `tools/` + `verify_public`. No loop scaffold, no cards. May spend all saved context/tokens on direct reasoning and extra independent drafts. | Strong no-library, compute-reallocation baseline. |
| **B — Loop Only** | Arm A + the concise 4-verb workflow scaffold (`inspect -> construct -> check_public -> submit`). No cards. | Isolates whether the workflow scaffold alone causes any lift. |
| **C — Static Prose** | Arm B + chooser-selected move rendered as **faithful, length-matched ($\pm 5\%$ tokens) static prose** containing the exact same math, steps, worked example, near-miss, and limits. May invoke `abandon_card`. | Tests whether structured Move Card formatting beats a good static guide containing the **identical advice**. |
| **D — Coherent Mismatched Card** | Arm B + the **complete, internally coherent deranged card** $\pi(c^*)$ (matching header, typed slots, steps, example, and contrast—fixing Part 1 #3). May invoke `abandon_card`. | Tests whether task-relevant card alignment matters beyond structured imperative layout and tool-calling syntax. |
| **E — Frozen Runtime** | Arm B + the chooser-selected structured Move Card $c^*$. May invoke `abandon_card`. | Treatment arm. |

### Execution Controls & Outage Policy
- **Randomization & isolation:** Within each `(task_id, seed)` block, execute `{A, B, C, D, E}` in a freshly randomized order inside fresh containers with zero shared state.
- **Intention-to-treat:** Abstentions, syntax/import errors, `abandon_card` fallbacks, tool misuse, and budget exhaustion stay in the assigned arm’s denominator as score `0`.
- **Harness outages:** API 5xx errors, container daemon crashes, or network/host faults (never agent code errors) are flagged `harness_outage`, logged publicly, and trigger a blind rerun of the **entire 5-arm paired block** for that `(task_id, seed)`. Publish exact outage and rerun counts.

### Scoring & Pre-Registered Pass/Fail Bars
1. **Run score:** $y_{arm, f, t, s} \in \{0, 1\}$ assigned exclusively by the frozen Consumer (all hidden test cases exact within `5.0s / 512 MB` $= 1$; any mismatch, exception, or cap breach $= 0$). No partial credit.
2. **Hierarchical family aggregation:** Average the 2 seeds within each task, average the 2 tasks within each family ($\bar{y}_{arm, f} \in \{0, 0.25, 0.50, 0.75, 1.00\}$), then weight the 12 primary families equally:
   $$\bar{y}_{arm} = \frac{1}{12} \sum_{f=1}^{12} \bar{y}_{arm, f}, \qquad \Delta_{E-X, f} = \bar{y}_{E, f} - \bar{y}_{X, f}, \qquad \bar{\Delta}_{E-X} = \frac{1}{12} \sum_{f=1}^{12} \Delta_{E-X, f}.$$
3. **Pilot Funding Gate (ALL four criteria must pass simultaneously):**
   - **Gate 1 — Pairwise Dominance:** $\bar{\Delta}_{E-X} \ge +0.10$ (+10 absolute percentage points) against **each** of $X \in \{A, B, C, D\}$.
   - **Gate 2 — Absolute Solve Floor [New finding]:** $\bar{y}_E \ge 0.35$ (prevents funding a runtime that beats everyone by +10pp while failing 88% of tasks).
   - **Gate 3 — Reachable Breadth Gate (Fixing Part 1 #5):** Across the 12 primary families, E strictly beats C ($\Delta_{E-C, f} > 0$) in **at least 7 of 12 families** AND loses to C ($\Delta_{E-C, f} < 0$) in **at most 2 of 12 families**. *(Even if 3 blind-authored families fall outside the 4 cards and tie, E still has 9 live families and needs 7 wins with $\le 2$ losses—strict enough to stop 1–2 outlier families from carrying the mean, yet mathematically reachable.)*
   - **Gate 4 — Easy-Task Non-Regression:** On the 4-task safety panel, $\bar{y}_E^{\text{safe}} \ge \bar{y}_A^{\text{safe}} - 0.10$.

### Statistical Treatment & Mandatory Reporting
- **[New finding] Exact Nonparametric Family-Level Inference:** For each contrast $X \in \{A, B, C, D\}$, compute:
  1. **Exact paired permutation p-value** across all $2^{12} = 4,096$ sign flips of the 12 family differences $\{\Delta_{E-X, f}\}_{f=1}^{12}$ (zero distributional assumptions; exact family clustering).
  2. **Family-level bootstrap 95% CI** (10,000 resamples of the 12 paired family vectors).
- **Power transparency:** Pre-register explicitly that $F=12$ is a **material-effect funding gate**, not a powered significance proof for modest gains (e.g., 7 wins / 2 losses / 3 ties clears Gate 3 while yielding two-sided permutation $p \approx 0.18$; 10 wins / 2 losses yields $p \le 0.04$). Never cite a Gate 1–4 pass as statistical proof of $p < 0.05$ unless the exact permutation test actually clears it.
- **Mandatory Full Publication:** Every family score table (all 12 primary + 2 safety families), ties, paired wins/losses, exact token and dollar costs per arm, `abandon_card` rates and post-abandon solve rates, seed-to-seed agreement, outage/rerun counts, and the post-hoc chooser accuracy diagnostic.

### Pre-Registered Decision Tree After Unblinding
- **All 4 gates pass:** Publish the scoped bounded-handoff result for this pinned release and model. Fund Step 5 (independent 12-family replication + Phase 2 learning-vs-frozen). Still **do not** add mutation, scale to 12+ cards, or add new sciences yet.
- **E fails Gate 1 against C (Prose), but C beats both A and B by $\ge 10\text{pp}$:** Kill structured Move Card authoring and the runtime; ship the static prose guide + historical archive.
- **E beats C but fails against D (Mismatched Card):** Structured tool-use formatting—not aligned mathematical content—drove the gain. Kill the card library and chooser; report the formatting finding honestly.
- **E fails against A or B:** Stop runtime development; use Direct or Loop-only as the baseline and keep the repo strictly as an offline historical archive.
- **E clears Gates 1, 2, 4 but fails Gate 3 (Breadth):** Report a concentrated narrow-family effect; do not roll out a general runtime or fund a router.
- **E fails Gate 1/2/3 AND post-hoc chooser diagnostic shows $< 50\%$ chooser accuracy while `chooser_matched` tasks show $\ge +15\text{pp}$ for E over C/D:** Do **not** declare a pass and do **not** rerun on exposed families. Authorize at most one follow-up hypothesis test fixing *only* the chooser on **12 brand-new sealed families**.
- **Checker defect, leakage, or broken token matching discovered:** Invalidate the pilot immediately, publish the failure post-mortem, and permanently retire the exposed 28 tasks.

---

## 4. Claims Discipline

Every public statement in `README.md`, release notes, or papers must map to an entry in `evidence/claims_registry.json`. CI fails any PR that adds a performance claim without a linked, immutable `eval_store.db` evidence hash naming `(release_hash, model, domain, family_ids, budget_caps, checker_hash, baseline, delta, exclusions)`.

| Stage | Claim | Allowed When | Evidence Required | Explicitly Disallowed |
|---|---|---|---|---|
| **0. Now (Post-Step 0)** | "Heureka is an offline archive of proposed historical reconstructions (12 essays, 87 unaudited rows) and an active test harness for 4 representation-building Move Cards in finite enumeration." | Immediately after Step 0 quarantine & README scrub. | Passing `ci/check_isolation.py` + pinned commit hash. | Any performance claim; "mathematics covered"; "most powerful moves"; "how mathematicians found theirs"; Yang–Mills; physics/biology/all sciences; self-learning or compounding. |
| **1. Post-Step 2 (Dev & Replay)** | "The 4 Move Cards, length-matched prose controls, shared tools, and Consumer pass schema validation and local discrimination on held-out development fixtures." | Step 1 and Step 2 exit gates pass in CI. | Unit tests, tokenizer $\pm 5\%$ parity report, 3-seed dev-fixture ablation/contrast log, smoke-run cost table. | Any claim of out-of-sample agent advantage, generality, or beating a static book/direct solving. |
| **2. Post-Step 4 (Pilot Passed)** | "On 12 blind-authored finite-enumeration families under `[budget]` with `[model]`, `cards@v1` improved budgeted independent handoff over Direct, Loop-only, length-matched Prose, and Mismatched Cards by `[deltas]` (`[CI]`, `[perm p]`)." | All 4 pre-registered pilot gates pass with zero leakage/checker invalidations. | Sealed `eval_store.db` export, full 12+2 family breakdown, chooser diagnostic, outage log. | Proof certification; open-ended mathematical fertility; universal discovery grammar; transfer to other models or math subfields; validation of the archived 12 prose essays; self-learning or compounding. |
| **3. Post-Step 5a (Replication Passed)** | "The `cards@v1` handoff advantage in finite enumeration replicates on an independent 12-family blind cohort (and/or second pinned model `[model_2]`)." | Independent fresh-family replication clears Gates 1–4. | Separate sealed `eval_store.db` hash on disjoint families (and separate row per model). | Compounding/learning claims; cross-domain transfer; superiority over unmeasured frontier methods. |
| **4. Post-Step 5b (Phase 2 Learning Passed)** | "Offline deterministic routing over 5 machine-observable predicates improves finite-enumeration handoff over both the frozen chooser and the best fixed card at matched total compute across successive checkpoints." | Learning arm beats *both* frozen chooser and best fixed card on fresh sealed families with dev exploration costs included, replicated across $\ge 2$ checkpoints. | Checkpoint comparison ledger, `predicate_extractor_hash`, `router@vN.json`, full training + eval token audit. | Automatic skill invention/mutation; LLM-classified stuck-state routing; unbounded open-problem compounding. |
| **5. New Domain Passed** | "Domain `[D]` native Move Cards pass the 5-arm budgeted handoff pilot on 12 blind families in `[D]`." | Domain `[D]` clears all 5 Domain Admission Gate requirements. | Independent `[D]` Consumer, native cards, sealed `[D]` pilot audit. | Forced cross-science equivalence; "all sciences covered"; extrapolating `[D]` results to unproven domains. |

---

## 5. Closing Verdict

**The Direction:** Quarantine the 12 historical essays, the ledger, and every self-learning/mutation/science-transfer document into an unmounted `archive/` immediately. Build one clean, containerized Python-artifact Consumer and run **one pre-registered, 280-run, 5-arm pilot** testing whether 4 structured Move Cards beat compute-matched Direct solving, Loop-only, length-matched Static Prose, and a Coherent Mismatched Card across 12 blind-authored finite-enumeration families. Let that single experiment decide whether a discovery-skills runtime deserves a second dollar of engineering—and build zero hubs, routers, or mutators until it passes.

**The Single Largest Remaining Risk:** **Base-model ceiling and tool-absorption collapse.** Modern frontier reasoning models already possess strong latent knowledge of transfer matrices, symmetry quotients, and generating functions—and giving **all five arms** identical access to `tools/` and `verify_public` (as experimental fairness strictly requires) means Arm A (Direct + extra drafts) or Arm C (Static Prose) may solve nearly everything Arm E solves. If that happens, the pilot will fail Gate 1—not because the experiment was flawed, but because **structured Move Cards add no marginal value over giving a strong model good tools and good prose.** Treat that outcome as a high-value scientific answer that saves months of wasted runtime engineering, rather than a reason to weaken the controls.
