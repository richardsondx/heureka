# Steward Discovery Architecture (Minimal, Provable Design)

Design principle: Steward is one LLM agent running in a bounded multi-step session. Every runtime component must directly change Steward's next action while staying inside a small context window. History curation, learning, and benchmarking live offline.

---

## 1. Components

Steward (the runtime LLM controller) interacts with five small runtime components. One offline component handles learning, promotion, and proof.

**Runtime components (touched during a session):**
1. **Workspace (`state.json`)**: Holds the active problem, surviving artifacts, ruled-out dead ends, and remaining step/token budget so Steward can chain moves without loading raw history.
2. **Router (`router.py` + `weights.json`)**: Maps the current discrete state tags and prior tried moves to a ranked top-3 shortlist of Move IDs (plus a stall flag allowing ad-hoc mutation) using empirical success weights.
3. **Move Library (`moves/*.json`)**: Stores 8 to 10 compact, 5-field Move Cards defining concrete generative operators and a falsification probe template, loaded one card at a time on demand.
4. **Probe Runner (`probe.py`)**: Executes a fast, sandboxed empirical test (Python script, domain simulator, or benchmark oracle) on a generated artifact to return an external reality signal instead of a self-grade.
5. **Trace Logger (`traces.jsonl`)**: Appends one structured JSON record per step and one summary record per closed session for offline updates and auditing.

**Offline component (runs between batches, never in Steward's runtime context):**
6. **Eval and Update Harness (`eval_harness.py`)**: Runs Steward across synthetic non-brute-forceable worlds and sealed external discovery benchmarks, updates `weights.json` from grounded outcomes only, and gates promotion or pruning of Move Cards.

*(How new sciences enter: add a domain simulator/checker adapter to `Probe Runner` if Python alone is insufficient, add a sealed benchmark suite for that science to `Eval and Update Harness`, and let `Router` learn per-domain weights empirically. Domain-specific Move Cards enter only through the offline promotion gate below.)*

---

## 2. Data Flow Between Components

All records are flat JSON objects. No freeform markdown tables or narrative logs move through the runtime.

1. **Caller / Eval Harness -> Workspace (`ProblemSpec`)**
   ```json
   {
     "problem_id": "str",
     "domain": "math | physics | ...",
     "prompt": "str",
     "budget_steps": 8,
     "budget_tokens": 24000,
     "oracle_handle": "optional endpoint or null"
   }
   ```
2. **Workspace -> Steward and Router (`StatePacket`)**
   ```json
   {
     "problem_id": "str",
     "domain": "str",
     "state_tags": ["1 to 2 tags from fixed 6-tag vocabulary"],
     "artifacts": [{"id": "a1", "type": "object|representation|hypothesis|question", "summary": "str", "probe_status": "survived|ungrounded"}],
     "dead_ends": ["one-line summary of refuted/trivial attempt"],
     "tried_moves": ["move_id"],
     "steps_left": 5,
     "tokens_left": 16500
   }
   ```
   Fixed 6-tag vocabulary (keeps the Router dense instead of sparse): `no_foothold`, `noisy_data`, `rigid_frame`, `blocked_assumption`, `isolated_anomaly`, `partial_bridge`.

3. **Router -> Steward (`MoveShortlist`)**
   ```json
   {
     "candidates": [{"move_id": "str", "score": 0.62}],
     "allow_mutate": false
   }
   ```
4. **Move Library -> Steward (`MoveCard`, fetched only for the chosen move)**
   ```json
   {
     "id": "vary-assumption",
     "version_hash": "sha256_prefix",
     "triggers": ["blocked_assumption", "rigid_frame"],
     "operators": ["list 2 to 4 concrete transformation instructions"],
     "artifact_type": "object | representation | hypothesis | question",
     "probe_template": "short instruction for writing a fast falsification or sanity script"
   }
   ```
5. **Steward -> Probe Runner (`ProbeRequest`)**
   ```json
   {
     "artifact_type": "hypothesis",
     "artifact_body": "str",
     "probe_code": "python snippet or oracle query (or null if genuinely untestable)"
   }
   ```
6. **Probe Runner -> Workspace and Trace Logger (`ProbeResult`)**
   ```json
   {
     "status": "survived | refuted | trivial | error | untestable",
     "evidence": "compact stdout, counterexample, or metrics (capped at 500 chars)",
     "runtime_ms": 140
   }
   ```
7. **Steward -> Trace Logger -> Eval Harness (`TraceRecord` and `SessionSummary`)**
   - `TraceRecord` (per step): `{session_id, step_num, model_id, state_tags, move_id, move_hash, ad_hoc_recipe, artifact, probe_result, tokens_used, timestamp}`.
   - `SessionSummary` (per session): `{session_id, problem_id, domain, step_ids, best_artifact_id, stop_reason, total_tokens, external_score}`.
8. **Eval Harness -> Router and Move Library (`OfflineUpdate`)**
   - Updated `weights.json`: regularized success rates per `(domain, state_tag, move_id)` computed strictly from sessions with grounded outcomes (excluding `untestable` and self-graded steps).
   - `LibraryDiff`: promoted candidate Move Cards or pruned redundant cards, each tied to a benchmark report ID.

---

## 3. Steward's Runtime Loop

One pass through steps 2 to 9 is a single move. Multi-skill discovery chains emerge naturally across passes because each pass operates on the updated Workspace.

1. **Initialize session**: Load `ProblemSpec` into `Workspace` (`state.json`) with empty `artifacts`, empty `dead_ends`, and full step/token budgets.
2. **Classify current state**: Read `StatePacket` (never raw prior transcripts). Output 1 or 2 `state_tags` from the fixed 6-tag vocabulary and a one-sentence tension statement describing what is currently unknown or broken.
3. **Query Router**: Pass `(domain, state_tags, tried_moves)` to `Router`. Receive `MoveShortlist` (top 3 moves ranked by regularized empirical success weight plus a small exploration bonus). `Router` sets `allow_mutate = true` only if the last 2 steps ended in `refuted`/`trivial` or all shortlisted moves were already tried for the current state.
4. **Load move into context**: Steward picks one `move_id` from `MoveShortlist` and loads ONLY that single `MoveCard` from `Move Library`. If `allow_mutate` is true and Steward elects to innovate, it loads two shortlisted cards (or one card to invert/drop a step) and writes a 3-line `ad_hoc_recipe` string describing the mutation.
5. **Generate discovery artifact**: Follow the card's `operators` (or `ad_hoc_recipe`) against `StatePacket` to produce ONE concrete discovery artifact (`object`, `representation`, `hypothesis`, or `question`) plus a `probe_code` snippet following `probe_template` that tries to break or trivialize the artifact.
6. **Execute probe**: Send `ProbeRequest` to `Probe Runner` with a strict sandbox timeout (default 5 seconds). Receive `ProbeResult`.
   - If `status == "error"`, allow at most one quick code-fix retry; if it errors again, set `status = "untestable"`.
7. **Update Workspace**:
   - If `survived`: save artifact and compact evidence into `Workspace.artifacts`.
   - If `refuted` or `trivial`: append a one-line summary of the counterexample or dead end to `Workspace.dead_ends` and discard scratchpad details.
   - If `untestable`: save artifact marked `ungrounded` (available for human handoff if it is a sharp question or conceptual frame, excluded from automated Router training).
   - Record `move_id` in `tried_moves` for the current `state_tags`, and decrement `steps_left` and `tokens_left`.
8. **Log step**: Append one `TraceRecord` to `traces.jsonl`.
9. **Check stop condition**: Stop if (a) a surviving artifact satisfies the problem's exit/oracle criteria, (b) `steps_left == 0` or `tokens_left` is exhausted, or (c) 3 consecutive steps returned `refuted`/`trivial` with no new surviving artifact. Otherwise, return to Step 2 so Steward can chain the next move onto the new Workspace state.
10. **Close attempt**: Select the highest-value surviving artifact (or strongest ungrounded open question if none survived), write `SessionSummary` to `traces.jsonl`, return the artifact to the caller, and clear transient context.

---

## 4. What Is Deliberately NOT in the Architecture

Every cut below removes a component that either does not change Steward's next action, burns finite context on placebo text, or corrupts learning with ungrounded self-grades.

1. **`PARENT-HUB.md` (7 meta-patterns, prose choosing table, "what historically came next" table, trap detectors, manual cross-science labels) -> Cut.**
   Prose routing turns into horoscopes and encodes hindsight bias (`P(move | historical success)` instead of `P(success | move, state)`). Replaced by the numeric `Router` table (`weights.json`) and empirical per-domain weights.
2. **`DISCOVERIES.md` (87-item ledger) and `SEQUENCES.md` (mined 3+ move sequences) -> Demoted to offline archive.**
   Historical stories do not steer runtime action, and 3-occurrence historical sequences fall below chance floors. Multi-move chaining is handled natively by Steward's multi-step Workspace loop.
3. **`COVERAGE-MATH.md`, `COVERAGE-PHYSICS.md`, `sciences/` starters, and `ADDING-A-SCIENCE.md` -> Demoted to archive.**
   Curating historical breakthroughs by discipline does not make the agent smarter. Adding a science now means adding a `Probe Runner` adapter (if needed) and a sealed benchmark suite in `Eval Harness`.
4. **18-field skill `SCHEMA` (worked stories, power ratings, source breakthroughs, next skills, known failures, candidate fields 14-18) and 129-entry `index.json` -> Cut and compressed.**
   Long stories waste context tokens and create placebo risk; 129 index entries guarantee sparse routing data. Replaced by 5-field Move Cards and a 6-tag state space (around 50 to 60 total routing cells). Overlapping cards among the original 12 are merged or pruned via ablation.
5. **10-step `WORKFLOW.md` prose checklist and `INNOVATE.md` (promotion after 2 productive uses) -> Cut.**
   Promoting invented workflows after 2 self-graded uses floods the library with renamed recombinations. Runtime innovation stays ad-hoc (`ad_hoc_recipe`), and permanent promotion happens strictly offline after passing a quarantined budget-matched A/B gate.
6. **`SELF-LEARNING.md` (all 6 online rules: 20-attempt aggregation, 5-attempt re-ranking, 3-repeat trap detectors, 3-flat flags, index-vs-move error attribution, automated prose edits) -> Cut.**
   Re-ranking after 5 self-graded attempts amplifies noise and locks in confabulation. Replaced by offline, batched, empirical-Bayes weight updates in `weights.json` (requiring >= 30 grounded trials per cell before shifting strongly away from uniform priors).
7. **`FAILURES.md` (16-field self-graded attempt record with `worked/partial/flat/blocked` and 10-type failure taxonomy) -> Cut.**
   Self-graded outcomes and fine-grained failure labels create false rigor. Replaced by `TraceRecord` with external `ProbeResult` statuses and a compact per-session `dead_ends` list.
8. **Engine as a runtime component and hard-coded skill-guided tests (`ENGINE.md` prototype's 0.94 vs 0.22 test) -> Demoted out of runtime and rebuilt inside `Eval Harness`.**
   Hard-coded strategies do not test an LLM agent, and small-case engine worlds let search masquerade as discovery. The engine becomes strictly an offline test generator redesigned with out-of-distribution generalization checks.
9. **Formal proof verification hierarchy -> Deliberately excluded.**
   Steward's core job is generating new objects, representations, hypotheses, and questions. `Probe Runner` provides fast empirical falsification (testing small cases, edge cases, invariants, or sanity scripts) to separate real leads from confabulation without turning Steward into a theorem prover.
10. **Bit-exact LLM replay -> Cut.**
    Hosted LLMs do not reliably support bit-exact replay across snapshots. The architecture guarantees deterministic replay of `Probe Runner` scripts and statistical replication across seeded evaluation batches instead.

---

## 5. How Effectiveness Would Be Proved

Proof requires beating compute-matched controls on tasks that cannot be solved by brute-force search or training-data memorization.

### Benchmark Tranches (Both Required)
1. **Tranche A: Non-brute-forceable Procedural Worlds (Engine v2, >= 100 held-out seeds per eval)**
   - Procedurally generated hidden-structure problems (recovering a compact invariant, coordinate transform, or structural rule for sequences, graphs, or dynamical systems).
   - **Anti-brute-force rule**: Steward's `Probe Runner` can inspect only small instances (for example, size `n <= 12`), while the hidden grading oracle scores the final artifact on out-of-distribution larger or shifted instances (`n = 100..500`). Memorizing or brute-forcing small cases scores 0.
2. **Tranche B: Sealed External Discovery Tasks (30 to 50 real math and science problems)**
   - Real discovery tasks (formulating a conjecture, finding a simplifying representation, identifying an anomaly class or conserved quantity) drawn from recent/obscure papers or isomorphic re-skinnings of classic problems so recall fails.
   - Strictly sealed: never used to tune prompts or update `weights.json`.
   - Graded by hidden executable property tests where possible, plus blind expert rubrics (graders do not know which arm produced the output) scoring three binary gates: non-trivial, survives hidden counterexamples, and genuinely reduces problem complexity.

### Comparison Arms (Equal Model, Equal `Probe Runner`, Equal Token/Step Budget)
1. **Arm 0 (Compute-Matched Base)**: Same LLM + Workspace + Probe Runner + plain discovery prompt. No Move Library, no Router.
2. **Arm 1 (Placebo Control)**: Same as Arm 0, plus an equal-token block of generic advice ("think broadly, test assumptions, look for patterns"). Controls for prompt-length and pep-talk effects.
3. **Arm 2 (Random-Move Control)**: Same Move Library as Steward, but `Router` picks uniformly at random regardless of `state_tags` or `weights.json`. Controls for whether state-based routing actually adds value over structured move prompts alone.
4. **Arm 3 (Full Steward)**: Move Library + trained `Router` (`weights.json` trained only on separate training seeds) + stall-triggered `ad_hoc_recipe` mutation.

### Primary Metric and Candidate Promotion Gate
- **Primary metric**: **Grounded Discovery Rate (GDR)**, the fraction of tasks whose final artifact passes the hidden generalization/property check (Tranche A) or hidden check + blind rubric (Tranche B) within budget.
- **Secondary metric**: Tokens spent per grounded discovery.
- **Candidate move promotion gate**: An `ad_hoc_recipe` mined from `traces.jsonl` is promoted into `Move Library` only if adding it to Arm 3 beats Arm 3 on held-out tasks at equal budget with Holm-Bonferroni correction across all candidates tested in that cycle.

### Stop Criteria (What Results Make You Stop or Cut)
1. **Stop the entire Move Library approach if**: Arm 3 fails to beat **both** Arm 0 (Base) and Arm 1 (Placebo) by at least **+10 percentage points** in GDR with a 95% bootstrap confidence interval excluding 0, OR if Arm 3 wins only on Tranche A (synthetic worlds) while showing <= 0 gain on Tranche B (sealed real tasks). That proves the skills are placebo or overfit to toy worlds.
2. **Cut the Router (keep a flat Move Library only) if**: Arm 3 beats Arms 0 and 1, but fails to beat Arm 2 (Random-Move Control) at `p < 0.05` (paired test) after training `weights.json` on >= 200 grounded training sessions. That proves state-based routing is noise.
3. **Prune Move Cards if**: Leave-one-out ablation shows removing a Move Card causes no drop in GDR (or two cards show interchangeable selection and outcome lift). Keep shrinking until every surviving card measurably pulls its weight.
4. **Cut runtime mutation (`ad_hoc_recipe`) if**: Across 3 consecutive offline eval cycles (at least 300 sessions), zero candidate recipes pass the quarantined promotion gate.
