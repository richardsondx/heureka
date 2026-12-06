Heureka failed because it treated agent guidance as a prose reading problem instead of an action and control problem. The redesign flips that premise. On day one, the system is just the bare baseline inside a locked, observable harness. Every new piece must prove it changes an executable choice, beats the baseline on fresh hard tasks, and pays zero tax on tasks the baseline already solves.

---

### 1. THE MINIMAL STARTING SYSTEM

On day one, zero Heureka material exists in the runtime. No skill files, no ledgers, no cards, no warnings, and no history are shown to the agent.

**What the agent gets:**
*   A short, neutral system prompt (under 350 characters) stating the task goal and the legal output schema.
*   The task specification: 2x2 Z2 gauge theory couplings, requested observables (ground energy, spectral gap, or both), and grading tolerances (energy within 5 percent, gap within 15 percent).
*   A strict JSON output schema containing only the runner's executable fields: `basis`, `truncation_k`, `local_method`, and `fit_form`, plus a mandatory structured `rationale` object (`chosen_rule`, `rejected_default_reason`, `expected_failure_mode`, capped at 60 words total).

**What the runner does:**
1.  **Enforces tool bans in code.** The runner calls the model API with tools hard-disabled, no code execution environment, and no external access. Any attempt to emit code blocks or tool syntax fails schema validation immediately. This replaces Run 3's failed honor system.
2.  **Blocks menu leaks.** Exact diagonalization and full Hilbert-space truncations are removed from the proposer's legal menu. The menu only allows genuine approximations. This prevents Run 1 Family 1's free-answer tie.
3.  **Protects the budget for hard tasks.** Before a run starts, the runner checks the remaining call ledger. It aborts pre-flight if remaining credit is below 1.2x the worst-case call count for the planned test. Inside every test, the discriminating Hard Set executes before the Tax Set. This prevents Run 1 Family 3's credit cutoff.
4.  **Enforces fresh seeds.** The runner pulls task seeds from a locked Seed Registry that marks every seed as `USED` the moment it is assigned. No seed is ever reused across tests.
5.  **Executes and grades deterministically.** For a valid JSON proposal, the runner executes the chosen approximation inside the local physics engine and grades the output against exact diagonalization (energy error <= 5 percent, gap error <= 15 percent). Invalid JSON counts as an automatic fail with zero retries.
6.  **Gates new candidates before testing.** Before any candidate component may enter the test queue, an automated intake script checks its Component Manifest. Every manifest must declare its target observable, required prerequisites (no blank fields allowed, fixing Run 1 Limit 5), and the exact runner field, gate, or action verb it modifies. Any component whose verbs do not map onto the runner schema is rejected on paper at zero model cost (fixing Run 1 Limit 4).

**What gets logged on every call:**
*   Run identity: `run_id`, git hashes of runner and prompt, proposer model ID, fixed temperature (`0`), and `candidate_id` (`baseline` on day one).
*   Task record: `task_id`, seed, family (`tax` or `hard`), Hamiltonian couplings, and exact diagonalization truth values.
*   Prompt telemetry: exact character count and SHA-256 hash of every prompt sent.
*   Decision record: raw model text, schema validity flag, tool-violation flag, exact chosen menu fields, and all three structured `rationale` fields. Logging rationales eliminates Run 4's guesswork between dilution and caution shift.
*   Score record: computed energy, computed gap, relative energy error, relative gap error, pass/fail status, states kept, call count, and token spend.

---

### 2. THE ONE-AT-A-TIME TEST QUEUE

Every test runs on the same locked proposer (fixed model ID, temperature 0, tools hard-disabled) using paired fresh seeds across arms.

Before testing begins, a baseline calibration sweep splits tasks into two pools:
*   **Tax Set (Family A):** Tasks where bare baseline passes at least 95 percent. Used to price regression tax.
*   **Hard Set (Families B and C):** Discriminating mirage, representation-tradeoff, and magnetic-gap tasks where bare baseline passes between 30 percent and 70 percent.

All tests below compare one candidate alone against the bare baseline. Keep and kill bars are exact complements so no result sits in a gray zone.

#### Test 1 (Tax-Pricing Audit): Pre-Choice Limits Prose vs. Length-Matched Placebo
*   **What it is:** The Run 4 limits text (4,220 characters) tested solely to price the tax of pre-choice prose on tasks the baseline already solves.
*   **Exact test:** 3 arms (Bare Baseline, Pre-Choice Limits Prose, Length-Matched Neutral Placebo) on 30 fresh Tax Set tasks. 1 call per task.
*   **Keep bar (only licenses moving to a Hard Set test):** 0 tasks lost out of 30, median energy error drift <= +0.005, median gap error drift <= +0.015, choice divergence <= 1 of 30 tasks, and 0 invalid proposals.
*   **Kill bar:** Any task lost (>= 1 of 30), OR median energy error drift > +0.005, OR median gap error drift > +0.015, OR choice divergence >= 2 tasks with higher error, OR >= 1 invalid proposal.
*   **Pass licenses:** Permission to run a Hard Set test.
*   **Kill action:** Enters the Negative Catalogue as a killed delivery pattern (`pre_choice_prose`). Comparing Limits Prose against Placebo records separate prices for dilution tax and caution-shift tax, verified via logged rationales.

#### Test 2: Two-Size Inspect Loop
*   **What it is:** Repaired two-call loop (draft, deterministic inspect on both a single plaquette and the full 2x2 lattice at visible couplings, commit).
*   **Exact test:** 2 arms (Bare Baseline vs. Two-Size Inspect) on 20 fresh Hard Set tasks plus 20 fresh Tax Set tasks. Baseline uses 1 call per task; candidate uses 2 calls per task.
*   **Keep bar:** Net gain >= +4 tasks (+20 percentage points) on the Hard Set (higher bar to pay for 2x calls), >= 4 baseline misses flipped to passes, 0 tasks lost on the Tax Set, Tax median error drift <= +0.005 (energy) and <= +0.015 (gap), and 0 invalid proposals.
*   **Kill bar:** Net gain <= +3 Hard tasks, OR < 4 baseline misses flipped, OR >= 1 Tax task lost, OR Tax error drift above cap, OR >= 1 invalid proposal.
*   **Pass licenses:** Eligible for default runtime on all 2x2 Z2 task families.
*   **Kill action:** Enters the Negative Catalogue with measured Hard gain, Tax price, and probe-miss rate.

#### Test 3: Limits as Post-Choice Witness Checks
*   **What it is:** Agent commits to its baseline proposal first, the runner executes a deterministic witness check on that proposal, and triggers a second revision call only when a named quantitative criterion fires.
*   **Exact test:** 2 arms (Bare Baseline vs. Post-Choice Witness) on 20 fresh Hard tasks plus 20 fresh Tax tasks. Baseline uses 1 call; candidate uses 1 call when no alarm fires and 2 calls when an alarm fires.
*   **Keep bar:** Net gain >= +3 Hard tasks if average calls <= 1.3 per task (or >= +4 Hard tasks if average calls > 1.3), >= 4 baseline misses flipped, 0 Tax tasks lost, Tax error drift <= +0.005 (energy) and <= +0.015 (gap), and 0 invalid proposals.
*   **Kill bar:** Misses the call-adjusted Hard gain bar, OR < 4 baseline misses flipped, OR >= 1 Tax task lost, OR Tax error drift above cap, OR >= 1 invalid proposal.
*   **Pass licenses:** Eligible for default runtime on task regimes covered by the witness check.
*   **Kill action:** Enters the Negative Catalogue with measured false-alarm rate and Tax price.

#### Test 4: Gating the Shift (Default-Lock Criterion)
*   **What it is:** Runner locks the default local method (`single_plaquette electric`) on balanced and magnetic tasks unless the proposal cites and satisfies a named quantitative regime criterion.
*   **Exact test:** 2 arms (Bare Baseline vs. Default-Lock Gate) on 20 fresh Hard tasks plus 20 fresh Tax tasks. 1 call per task for both arms.
*   **Keep bar:** Net gain >= +3 Hard tasks, >= 4 baseline misses flipped, 0 Tax tasks lost, Tax error drift <= +0.005 (energy) and <= +0.015 (gap), and 0 invalid proposals.
*   **Kill bar:** Net gain <= +2 Hard tasks, OR < 4 baseline misses flipped, OR >= 1 Tax task lost, OR Tax error drift above cap, OR >= 1 invalid proposal.
*   **Pass licenses:** Eligible for default runtime on balanced and magnetic estimation families.
*   **Kill action:** Enters the Negative Catalogue with exact count of blocked valid shifts versus blocked bad shifts.

#### Test 5: Wired Named Remedy (`magnetic_z` Keep 0 or 1 Trigger)
*   **What it is:** Replaces prose naming of `magnetic_z` keep 0 or 1 with a wired executable menu rule triggered when magnetic-to-electric coupling passes a fixed threshold.
*   **Exact test:** 2 arms (Bare Baseline vs. Wired `magnetic_z` Rule) on 20 fresh Hard tasks (magnetic-heavy slice) plus 20 fresh Tax tasks. 1 call per task.
*   **Keep bar:** Net gain >= +3 Hard tasks, >= 4 baseline misses flipped, 0 Tax tasks lost, Tax error drift <= +0.005 (energy) and <= +0.015 (gap), and 0 invalid proposals.
*   **Kill bar:** Net gain <= +2 Hard tasks, OR < 4 baseline misses flipped, OR >= 1 Tax task lost, OR Tax error drift above cap, OR >= 1 invalid proposal.
*   **Pass licenses:** Eligible for default runtime only on tasks exceeding the magnetic coupling threshold.
*   **Kill action:** Enters the Negative Catalogue; distinguishes whether the physics remedy itself fails or its trigger threshold is wrong.

#### Test 6: Cost Caps as Guidance (Proposer States Budget)
*   **What it is:** Adds an explicit states-kept cap and per-state cost readout inside the proposer's menu to make representation choice a concrete tradeoff against brute-force truncation.
*   **Exact test:** 2 arms (Bare Baseline vs. States-Budget Menu) on 20 fresh Hard tasks plus 20 fresh Tax tasks. 1 call per task. Both arms are graded by the exact same physics checker.
*   **Keep bar:** Net gain >= +3 Hard tasks, >= 4 baseline misses flipped, 0 Tax tasks lost, Tax error drift <= +0.005 (energy) and <= +0.015 (gap), and 0 invalid proposals.
*   **Kill bar:** Net gain <= +2 Hard tasks, OR < 4 baseline misses flipped, OR >= 1 Tax task lost, OR Tax error drift above cap, OR >= 1 invalid proposal.
*   **Pass licenses:** Eligible for default runtime across all estimation families.
*   **Kill action:** Enters the Negative Catalogue with measured truncation-starvation tax on Tax Set tasks.

#### Test 7: Executable 6-Field Card (`invent-a-representation`)
*   **What it is:** The compressed 6-field representation card, stripped of narrative prose and mapped directly to legal basis and truncation fields.
*   **Exact test:** 2 arms (Bare Baseline vs. 6-Field Card) on 20 fresh Hard tasks plus 20 fresh Tax tasks. 1 call per task.
*   **Keep bar:** Net gain >= +3 Hard tasks, >= 4 baseline misses flipped, 0 Tax tasks lost, Tax error drift <= +0.005 (energy) and <= +0.015 (gap), and 0 invalid proposals.
*   **Kill bar:** Net gain <= +2 Hard tasks, OR < 4 baseline misses flipped, OR >= 1 Tax task lost, OR Tax error drift above cap, OR >= 1 invalid proposal.
*   **Pass licenses:** Eligible for default runtime on representation-choice tasks.
*   **Kill action:** Enters the Negative Catalogue with measured mirage rate and Tax price.

#### Test 8: Obstruction Flag for Magnetic Gap (Limit 3 as Executable Veto)
*   **What it is:** Replaces Limit 3 prose with an executable runner flag that marks truncated bases invalid for the magnetic-gap observable in the obstruction regime and exposes a legal non-truncated fallback route.
*   **Exact test:** 2 arms (Bare Baseline vs. Obstruction Flag) on 20 fresh Hard tasks (magnetic-gap slice) plus 20 fresh Tax tasks (energy-only slice). 1 call per task.
*   **Keep bar:** Net gain >= +3 Hard tasks on gap grading, >= 4 baseline misses flipped, 0 Tax tasks lost on energy-only tasks, Tax error drift <= +0.005 (energy) and <= +0.015 (gap), and 0 invalid proposals.
*   **Kill bar:** Net gain <= +2 Hard tasks, OR < 4 baseline misses flipped, OR >= 1 Tax task lost, OR Tax error drift above cap, OR >= 1 invalid proposal.
*   **Pass licenses:** Eligible for default runtime only on tasks requesting the spectral gap.
*   **Kill action:** Enters the Negative Catalogue with measured spillover tax on energy-only tasks.

#### Test 9: Action-Space Expansion (One Wired Physics Move from Limit 4)
*   **What it is:** Adds one concrete executable solver move from the physics skills (a deterministic coupling-limit or flow estimator) directly into the runner's JSON menu, with zero skill prose.
*   **Exact test:** 2 arms (Bare Baseline Menu vs. Expanded Menu) on 20 fresh Hard tasks plus 20 fresh Tax tasks. 1 call per task.
*   **Keep bar:** Net gain >= +3 Hard tasks, >= 4 baseline misses flipped, 0 Tax tasks lost, Tax error drift <= +0.005 (energy) and <= +0.015 (gap), and 0 invalid proposals.
*   **Kill bar:** Net gain <= +2 Hard tasks, OR < 4 baseline misses flipped, OR >= 1 Tax task lost, OR Tax error drift above cap, OR >= 1 invalid proposal.
*   **Pass licenses:** Permanently expands the legal action menu, which also unlocks future testing of control rules tied to that move.
*   **Kill action:** Enters the Negative Catalogue with selection rate (showing whether the agent picked the new move or ignored it) and Tax price.

#### Test 10: Structured Failure Lookup (Regime-Keyed Veto)
*   **What it is:** Feeds back only machine-matched failure records for the same coupling regime and observable as a single structured `blocked_prior_choice` field, never as prose history.
*   **Exact test:** 2 arms (Bare Baseline vs. Structured Failure Veto) on 20 fresh Hard tasks plus 20 fresh Tax tasks. 1 call per task.
*   **Keep bar:** Net gain >= +3 Hard tasks, >= 4 baseline misses flipped, 0 Tax tasks lost, Tax error drift <= +0.005 (energy) and <= +0.015 (gap), and 0 invalid proposals.
*   **Kill bar:** Net gain <= +2 Hard tasks, OR < 4 baseline misses flipped, OR >= 1 Tax task lost, OR Tax error drift above cap, OR >= 1 invalid proposal.
*   **Pass licenses:** Eligible for default runtime only in regimes with verified failure records.
*   **Kill action:** Enters the Negative Catalogue with measured false-veto rate and caution-shift tax.

---

### 3. INTERACTIONS

No component is ever combined with another until both have passed their solo Keep bars on fresh seeds. Killed or untested components are barred from interaction testing.

**How a pair gets tested:**
Every eligible pair `(A, B)` runs a 4-arm test on the same fresh paired seeds (20 fresh Hard tasks plus 20 fresh Tax tasks):
1.  Bare Baseline
2.  Single A alone
3.  Single B alone
4.  Pair A + B

**Pre-registered Keep Bar for a pair (all must hold):**
*   **Incremental Hard gain:** Pair beats the better single (`max(A, B)`) by at least **+2 net tasks (+10 percentage points)** on the Hard Set.
*   **Call-budget adjustment:** If Pair increases average calls per task by more than +0.5 above `max(A, B)`, it must beat `max(A, B)` by at least **+3 net tasks (+15 percentage points)**.
*   **Zero new Tax:** Pair loses **0 tasks** on the Tax Set, and its median energy/gap error drift stays within **+0.005 / +0.015** of Bare Baseline.
*   **Format safety:** **0 invalid proposals** out of 40.

**What happens when a pair fails while both singles passed:**
The failure is classified into one of three buckets, logged in the Negative Catalogue, and resolved automatically:
1.  **Redundant pair:** Pair beats `max(A, B)` by 0 or +1 tasks with 0 Tax loss. Both singles solve the same tasks. The runner keeps only the single with higher Hard score (or lower call cost on a tie) in the default runtime. The pair is logged as `REDUNDANT_PAIR`.
2.  **Antagonistic pair:** Pair scores worse than `max(A, B)` on the Hard Set, OR breaks any Tax Set task or error bar. The pair is killed and logged as `ANTAGONISTIC_PAIR` with its measured interference cost. A mutual-exclusion rule is written into the runner manifest so A and B can never be active at the same time. The higher-scoring single enters the default runtime. The other single is restricted to any disjoint task slice where it uniquely beats the winner.
3.  **Cost-inefficient pair:** Pair gains +1 or +2 Hard tasks but misses the +3 call-adjusted bar. The pair is logged as `COST_INEFFICIENT_PAIR`. Only the better single enters runtime.

A third proven single `C` is tested against a passing pair `(A + B)` using the exact same incremental bar (+2 net tasks over the pair, 0 Tax loss).

---

### 4. THE NEGATIVE CATALOGUE

The Negative Catalogue is a first-class, version-controlled registry (`negative_catalogue.jsonl`) checked automatically by the runner before any test or deployment. If a proposed runtime component matches a killed `component_hash` or killed `delivery_pattern` (such as pre-choice prose warnings), intake blocks it automatically.

**What every entry records:**
*   `entry_id`, `component_name`, and exact git commit hash of the tested code/prompt.
*   `component_type`: `prose_delivery`, `control_loop`, `gate`, `menu_rule`, `card`, `action_move`, or `pair_interaction`.
*   `failure_class`: `NO_EFFECT`, `POSITIVE_TAX`, `ERROR_INFLATION`, `FORMAT_FAILURE`, `REDUNDANT_PAIR`, `ANTAGONISTIC_PAIR`, or `COST_INEFFICIENT_PAIR`.
*   `measured_tax`: exact Tax Set tasks lost out of N, median energy error delta, median gap error delta, and choice-divergence rate from baseline.
*   `measured_hard_delta`: net Hard Set tasks gained or lost, baseline misses flipped, and baseline passes broken.
*   `mechanism_diagnosis`: cause backed by rationale logs and placebo comparison (`dilution`, `caution_shift`, `ignored_in_prose`, `probe_blindness`, `action_mismatch`, or `pair_interference`).
*   `test_provenance`: `run_id`, proposer model ID, seed-batch ID, task families, and call count.
*   `missing_prerequisites`: structural conditions absent during the test (for example, "tested before two-size inspect joined runtime" or "tested before flow move existed in schema").

**How an entry can ever be overturned:**
An entry can never be overturned by rerunning the same component on new seeds or by polishing its prose. Overturning requires a formal Overturn Ticket backed by one of three material changes:
1.  **Executable rewrite:** A killed prose component is rebuilt into a wired runner gate, trigger, or menu action.
2.  **Prerequisite upgrade:** A condition listed in `missing_prerequisites` has independently passed its own bar and entered the default runtime. (For example, if Two-Size Inspect passes and joins the runtime, a 6-field card previously killed by small-case mirages may be retested as a single against the new baseline.)
3.  **Environment shift:** The proposer model changes or the benchmark moves to a new physical system (such as a 3x3 lattice or a non-Z2 model) where the old provenance no longer holds.

**The Overturn Bar (stricter than initial entry):**
The retest runs on a larger fresh set (30 fresh Hard tasks plus 30 fresh Tax tasks, paired seeds against the current default runtime) and must achieve:
*   **Hard Set:** Net gain >= **+5 tasks (+16.7 percentage points)** for 1-call (or >= **+6 tasks** for 2-call), with >= **6** baseline misses flipped.
*   **Tax Set:** **0 tasks lost** out of 30, median energy error drift <= **+0.003**, and median gap error drift <= **+0.010**.
*   **Validity:** **0 invalid proposals** out of 60.

If it clears the overturn bar, the old Negative Catalogue entry is marked `SUPERSEDED` (never deleted, preserving its measured tax history) and the new component enters runtime. If it fails a second time, it is marked `PERMANENTLY_KILLED` for that model and problem class.

---

### 5. THE ARCHIVE, LEDGERS, AND HISTORY

All existing Heureka prose artifacts are quarantined into an offline `/archive/` folder. The runtime engine has zero read access to `/archive/`. These files serve human engineers during offline research, never the agent during execution.

*   **DISCOVERIES (87-discovery ledger):** Becomes an offline idea backlog for engineering new executable solver moves (like coupling limits or flows) to propose for the runner's action menu.
*   **Gap ledger:** Becomes a benchmark design spec. It tracks which physical observables and regimes the current menu cannot solve, guiding engineers to build non-ceiling Hard Set tasks and new solver primitives.
*   **Limits ledger:** Becomes a candidate gate spec. Engineers translate individual limits into deterministic post-choice witness checks or quantitative regime thresholds before submitting them to the test queue.
*   **Sequences (sequence tables):** Becomes a candidate state-machine spec for multi-call runner workflows (such as draft, probe, gate, commit), testable only as wired code.
*   **The Hub:** Removed from runtime on day one. Routing across unproven components is dead weight. It stays dormant as a design spec for a deterministic dispatcher, testable only after at least two proven components pass on disjoint task slices.

**Promotion Rule (Archive -> Test Queue -> Runtime):**
1.  An engineer selects one atomic mechanism from `/archive/` and translates it into code, a menu field, or a structured schema trigger.
2.  The engineer submits a Component Manifest listing its target observable, exact prerequisites (no blanks), and the executable choice it modifies.
3.  The automated intake gate verifies every verb maps to the runner schema and verifies no match against active Negative Catalogue kills.
4.  The component runs its one-at-a-time trial on fresh paired seeds and must pass every numerical Keep bar (Hard gain, 0 Tax loss, 0 format errors).
5.  Upon passing, it enters `/runtime/` strictly scoped to the task families it passed on.

**Demotion Rule (Runtime -> Archive + Negative Catalogue):**
Whenever the proposer model changes, the runner menu changes, or a new component enters runtime, the system runs a **Canary Ablation Audit** (20 fresh Hard tasks plus 20 fresh Tax tasks comparing current runtime against current runtime minus each active component). An active runtime component is immediately demoted back to `/archive/` and logged in the Negative Catalogue if any condition triggers:
1.  **Tax emergence:** Removing the component recovers >= 1 Tax Set task, OR cuts median Tax error by > 0.005 (energy) or > 0.015 (gap).
2.  **Obsolescence:** Removing the component costs <= 1 Hard Set task (meaning the newer model or runtime now solves those tasks without it).
3.  **Stability break:** The component causes >= 1 invalid proposal or schema conflict.

---

### 6. THE FIRST WEEK

Total Week-1 call budget is capped at **1,000 proposer calls**. Every run checks credit reserves pre-flight and runs Hard Set tasks before Tax Set tasks.

*   **Day 1: Harness Lock and Baseline Calibration (100 calls)**
    *   *Run 0A (10 calls):* Security and schema check. Confirm API tools are hard-disabled, run an adversarial prompt trying to force exact diagonalization (must fail cleanly), confirm exact diagonalization is absent from the menu, and verify structured rationale logging.
    *   *Run 0B (90 calls):* Bare baseline 1-call sweep across 30 candidate Tax tasks, 30 candidate Mirage/Representation tasks, and 30 candidate Magnetic-Gap tasks (fresh seeds). Confirm Tax Set passes >= 95 percent and Hard Set families sit in the 30 to 70 percent baseline pass range. Discard any ceiling families immediately.
*   **Day 2: Test 1, Tax-Pricing Audit (90 calls)**
    *   *Run 1 (90 calls):* 3 arms (Bare Baseline, 4,220-char Pre-Choice Limits Prose, Length-Matched Placebo) on 30 fresh Tax Set tasks. Measure exact dilution tax versus caution-shift tax from logged rationales. Log killed prose pattern in the Negative Catalogue.
*   **Day 3: Test 2, Two-Size Inspect Loop (120 calls)**
    *   *Run 2 (120 calls):* Bare Baseline (40 calls) vs. Two-Size Inspect (80 calls) on 20 fresh Hard tasks (run first) plus 20 fresh Tax tasks.
*   **Day 4: Test 3, Limits as Post-Choice Witness Checks (120 calls max)**
    *   *Run 3 (up to 120 calls):* Bare Baseline (40 calls) vs. Post-Choice Witness (40 initial calls plus up to 40 revision calls when alarms fire) on 20 fresh Hard tasks plus 20 fresh Tax tasks.
*   **Day 5: Tests 4 and 5, Cheap 1-Call Control Rules (160 calls)**
    *   *Run 4 (80 calls):* Bare Baseline (40) vs. Default-Lock Gate (40) on 20 fresh Hard plus 20 fresh Tax tasks.
    *   *Run 5 (80 calls):* Bare Baseline (40) vs. Wired `magnetic_z` Keep 0/1 Rule (40) on 20 fresh Hard (magnetic-heavy) plus 20 fresh Tax tasks.
*   **Day 6: Tests 6 and 7, Budget Cap and Executable Card (160 calls)**
    *   *Run 6 (80 calls):* Bare Baseline (40) vs. States-Budget Menu (40) on 20 fresh Hard plus 20 fresh Tax tasks.
    *   *Run 7 (80 calls):* Bare Baseline (40) vs. 6-Field Executable Card (40) on 20 fresh Hard plus 20 fresh Tax tasks.
*   **Day 7: First Interaction Test or Promotion Freeze (250-call reserve)**
    *   *Subtotal through Day 6:* 750 calls used, 250 calls reserved.
    *   *If 2 or more singles passed during Days 3 to 6:* Run 8 executes a 4-arm Pair Test of the top two passing singles on 20 fresh Hard plus 20 fresh Tax tasks (160 calls for two 1-call singles, or 240 calls if one is a 2-call single). Promote the winning configuration to become the Day-8 default runtime.
    *   *If exactly 1 single passed:* Promote that single immediately to become the Day-8 default runtime. Use 80 calls of the reserve to run Test 8 (Limit 3 Obstruction Flag) against the new default.
    *   *If 0 singles passed:* Keep the bare baseline as the default runtime, spend zero additional calls, publish all Week-1 Negative Catalogue entries, and begin Week 2 by implementing Test 9 (wiring a new physics move from Limit 4 into the runner schema).
