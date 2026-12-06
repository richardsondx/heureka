# Neon Trim Audit (Gemini 4 Neon)

> Re-run note: this audit was produced on 2026-12-04 after OpenRouter credits were restored, replacing the earlier credit-limit failure note. Verbatim model output follows.

# HEUREKA SYSTEM DESIGN — INDEPENDENT TRIM AUDIT

**Audit Scope:** `ARCHITECTURE.md` (merged design), `DIRECTION-V2.md`, and the three architecture drafts (`Opus`, `Neon`, `Astra`).  
**Bottom Line:** The merged architecture is building a self-improving multi-move routing platform before proving that a single discovery move beats a plain prompt. Strip v1 down to Astra’s core skeleton (one card, two-call runner with visible execution, offline mechanical assay), keep `DIRECTION-V2`’s priced pilot and anti-cheat contract verification, and cut the remaining scaffolding—including over-engineered evaluation pieces that even Astra kept.

---

## A. Master Trim List

Reason codes: **(a)** does not change the agent’s next action; **(b)** cannot be built reliably; **(c)** duplicates another mechanism; **(d)** untestable; **(e)** costs more than it returns.

### A.1 Cuts from `ARCHITECTURE.md`, Opus, and Neon

| Item & Source | Action | Reason | Justification |
|---|---|---|---|
| **Numeric Router (`router.json` / `weights.json`, `route.py`), in-loop exploration (`0.25`/`0.10`), and offline IPW refit** (`ARCHITECTURE`, Opus, Neon) | **CUT** | **(e)** | Warming up 60–80 `(signal, card)` cells at 30 explored trials per cell requires ~7,000–9,600 grounded attempts before routing even stabilizes. Building a contextual bandit to choose among cards that have not been shown to beat a generic prompt is pure premature engineering. |
| **Historical prior (pseudo-count 10) in router refitting** (`ARCHITECTURE`, Opus) | **CUT** | **(b)** | The architecture itself admits history only provides `P(move \| success)`, not `P(success \| move)`, with a 28% multi-fit rate. Shrinking empirical weights toward a hindsight-biased prior re-injects the exact distortion the project claims to eliminate. |
| **Top-3 shortlist with Steward choosing the final card** (Neon) | **CUT** | **(b)** | Letting the LLM choose unlogged among three shortlisted cards destroys the selection propensity denominator required for unbiased offline evaluation. It breaks the statistical guarantee Neon’s own eval harness needs. |
| **Fixed stuck-signal / state-tag vocabulary (Opus S1–S8, Neon 6 tags) and LLM self-tagging** (`ARCHITECTURE`, Opus, Neon) | **CUT** | **(b)** | Asking an LLM to diagnose why it is stuck via 1–2 tags and a quoted line is uncalibrated introspection that invites rationalization. Without a router, the tags also fail test **(a)** because nothing downstream acts on them. |
| **10-card starting deck (Opus/Merged), 8–10 card deck (Neon), and trigger index (`cards.json`)** (`ARCHITECTURE`, Opus, Neon) | **DEMOTE** (cut 9 cards to backlog; keep 1) | **(e)** | Shipping 10 cards in v1 confounds “do discovery moves help?” with “which move fits which problem?” and multiplies authoring and testing costs tenfold. Validate one move first; archive the other nine until the first passes. |
| **`sources` field inside runtime cards** (`ARCHITECTURE`, Opus) | **CUT** | **(a)** | Putting historical pointers like “Euler partitions, Gauss sums” inside a runtime card does not specify an operation and risks anchoring the model on memorized textbook proofs instead of the active problem. Provenance belongs in authoring files, never in the runtime prompt. |
| **Multi-move chaining loop (up to 4 moves in Merged/Opus, up to 8 steps in Neon) and rewritten 200-word general state note** (`ARCHITECTURE`, Opus, Neon) | **CUT** | **(e)** | Repeatedly summarizing state into prose and chaining unvalidated moves burns context and token budget on bookkeeping while compounding errors across steps. A two-call construct-inspect-commit loop tests the core hypothesis cleanly without multi-step drift. |
| **Runtime workflow invention: Step 5 `candidate_recipe` (`0.1` roll, chain/swap/invert/drop) and `ad_hoc_recipe` stall mutation** (`ARCHITECTURE`, Opus, Neon) | **CUT** | **(e)** | Mid-run card recombination plus a dedicated offline promotion gate (3 recurrences, 30-problem head-to-head trials, alpha 0.01 or Holm-Bonferroni) builds an R&D pipeline for mutating cards that are not yet proven to work. Cut it completely until multiple static cards survive ablation. |
| **Runtime Referee / oracle checking inside the loop** (`ARCHITECTURE`, Opus) | **CUT** | **(b)** | Giving Steward an in-loop referee leaks test-side signal into generation, turning “discovery” into iterative hill-climbing against an oracle. On real problems where no runtime referee exists, the loop collapses anyway. |
| **Arbitrary-Python `Probe Runner` (`probe.py`, `probe_code` with 5s timeout & 1 retry)** (Neon, `ARCHITECTURE`) | **CUT** | **(b)** | Having Steward write and debug ad-hoc Python falsification scripts mid-run wastes turns on syntax errors, sandbox edge cases, and tautological tests that pass anything. A deterministic total interpreter executing a constrained artifact on visible data is faster, safer, and non-gameable. |
| **Runtime `self-check` fallback for external tasks and `unrated`/`ungrounded` status machinery** (Opus Step 7, `ARCHITECTURE`, Neon) | **CUT** | **(a)** | An LLM checking its own output on an external problem is confabulation with a status label attached. Deterministic execution on visible examples provides honest feedback without pretending to issue a grade. |
| **Separate `Evaluator` service (`eval/`, `eval_harness.py`)** (`ARCHITECTURE`, Opus, Neon) | **MERGED** (into a frozen batch scoring script) | **(c)** | Once router refitting and candidate-recipe promotion are cut, an “Evaluator” component is just an over-scoped wrapper around a single deterministic script that joins submissions to the offline assay and prints confidence intervals. |
| **4-arm proof test (A2 Random Routing, A3 Full Steward) and Holm-Bonferroni / candidate portfolio gating** (`ARCHITECTURE`, Opus, Neon) | **CUT** | **(c)** | With one card and no router, Random Routing and Full Steward are identical, and there is no candidate portfolio to correct across. Collapsing to a clean paired comparison eliminates wasted compute. |
| **A0 best-of-n resampling asymmetry** (Opus) | **CUT** | **(b)** | Comparing a 4-move structured loop against best-of-n resampling introduces an unmeasured search-vs-refinement confound even at matched tokens. Keep identical turn structure, tools, and token limits across arms. |
| **`RESULTS.md` as a separate maintained claim-tracking component** (`ARCHITECTURE`, Opus) | **MERGED** (into batch analysis output) | **(c)** | Maintaining a separate claims ledger duplicates the preregistered analysis output tied to the experiment manifest and creates another file that drifts out of sync. |
| **Legacy repo material (`DISCOVERIES.md`, `COVERAGE-*.md`, `SEQUENCES.md`, `PARENT-HUB.md`, `sciences/`, `ADDING-A-SCIENCE.md`, `panel/`, 18-field schema, retracted `0.22` vs `0.94` engine result)** (`ARCHITECTURE`, all drafts) | **DEMOTE** (to archive; ban from runtime & priors) | **(a)** | Confirming the consensus cut: historical ledgers, horoscope meta-patterns, and hard-coded author-solver baselines do not improve Steward’s next action and actively corrupt evaluation if treated as evidence or priors. |

### A.1 Cuts from `DIRECTION-V2.md`

| Item & Source | Action | Reason | Justification |
|---|---|---|---|
| **8-slot Typed Workspace (`instances, computed tables, anomalies, active assumptions, representations, invariants, hypotheses, counterexample witnesses`)** (`DIRECTION-V2`) | **CUT** | **(e)** | An eight-compartment typed database is leftover plumbing from a multi-move loop that `DIRECTION-V2` itself already cut for v1. A one-card, one-submission runner needs only an immutable problem packet and one draft object. |
| **Pre-move “observable workspace features” selection layer** (`DIRECTION-V2`) | **CUT** | **(a)** | `DIRECTION-V2` specifies frozen uniform selection over one card in v1, so computing observable workspace features to drive move selection literally changes nothing. |
| **Scoped failure library (“exact claims with assumptions and concrete witness; exact scope match blocks retry”) and 5 mechanical failure tags** (`DIRECTION-V2`) | **CUT** (keep only simple trace error codes) | **(b)** | Exact-scope matching of mathematical assumptions to block retries is brittle to build and completely unused in a single-submission v1 runtime. Keep simple mechanical status flags (`valid`, `syntax_error`, `constant_map`, `timeout`) for offline debugging only. |
| **“Decision manifest” as a requirements/governance document loaded by the runtime** (`DIRECTION-V2`) | **MERGED** (into Astra’s technical hash `manifest`) | **(c)** | Mixing a human project-management tracker (“status, what it supersedes”) with a runtime allowlist creates procedural bloat. Pin the experiment with a flat content-addressed JSON manifest of file/model/split hashes instead. |
| **“Adding sciences” plug-in procedure requiring historical foundation coverage maps** (`DIRECTION-V2`) | **DEMOTE** (to archive / cut) | **(d)** | Prescribing how physics, chemistry, and biology will onboard before a single math card passes is premature specification. Worse, requiring discipline coverage maps contradicts `DIRECTION-V2`’s own rule that coverage maps are hindsight documentation. |
| **“Bridge experiment” (conjecture mining on post-cutoff math data)** (`DIRECTION-V2`) | **CUT** (for v1; mismatch with v1 card) | **(d)** | Conjecture mining evaluates a different artifact type (conjectures) than the v1 representation card, so it cannot test whether the v1 card transfers. Any v1 transfer test must evaluate representations. |

### A.2 Cuts from Astra’s Draft

| Item & Source | Action | Reason | Justification |
|---|---|---|---|
| **Blind human-expert transfer gate powered for `+0.05` with 2 independent experts per output and different experts per arm** (Astra; also weaker versions in Opus/Neon/`ARCHITECTURE`) | **CUT** (replace with automated non-generated transfer tranche for v1) | **(e)** | Detecting a `+0.05` binary gain with family clustering and 4 timed blind PhD mathematicians per problem requires hundreds to thousands of expert hours—making the gate practically unrunnable for v1. Test v1 transfer on real, non-generated datasets/problems with a fixed mechanical downstream consumer first, and reserve human-expert trials only for large-effect follow-ups. |
| **Placebo arm (“generic instruction plus length-matched neutral material restating the interface”)** (Astra; also Opus/Neon/`ARCHITECTURE`) | **CUT** (for v1’s ~65-word card) | **(e)** | Astra’s card is ~65 words, so padding the generic prompt with ~30–50 words of neutral filler does not test a serious prompt-length confound—it burns 33% of your experimental budget testing a trivial token delta (and likely degrades the control). A placebo arm only makes sense if cards exceed ~300+ tokens. |
| **Restricting deterministic `Inspect` (Step 3) to only 2 visible objects** (Astra) | **CUT** (the 2-object cap; keep local execution) | **(e)** | The interpreter already parses and executes the map in microseconds, so restricting feedback to two examples artificially cripples error detection (like spotting a constant or degenerate feature) for zero cost savings. Return both the selected pair’s vectors and a compact summary across all visible training examples (without touching hidden rows or the consumer). |

---

## B. Must-Not-Cut List

These eight items must survive into v1. Cutting any one of them kills either the project’s core hypothesis or the validity of its test.

1. **One Executable Move Card (`redescribe/1`, with a single replacement slot in the runner):** This is the entire experimental intervention. Without isolating one clean, self-contained move behind an identical harness slot, you cannot tell whether structured discovery moves do anything at all.
2. **A Competent Generic Control Arm (matched model, decoding, tools, visible data, turns, and cost ceiling):** Without a strong, realistic generic prompt (“design the most useful features you can...”) at equal compute, any positive score merely measures base LLM capability rather than card lift.
3. **An External, Mechanical, Anti-Cheat Offline Assay (Representation-Use Contract):** Scoring a submitted representation by the incremental gain it gives a frozen downstream consumer on held-out data—with decoding/syntax limits enforced—is the only thing separating discovery from LLM self-grading. Validating the assay on hand-built cheats (aliases, constant maps, tautologies, lookup tables) *before* running any LLM is mandatory; if the ruler cannot catch cheats, every downstream result is garbage.
4. **Strict Separation of Visible Execution (`Inspect`) from Hidden Evaluation (`Assay`):** Letting Steward run its candidate map on visible examples gives genuine operational feedback (syntax errors, collisions, degeneracy) without leaking hidden test labels or consumer scores. Cutting execution leaves the agent blind; merging it with the assay turns discovery into oracle hill-climbing.
5. **Bounded, Deterministic Total-Interpreter Artifact Grammar (for the v1 mechanical assay):** Constraining v1 representations to a small, total expression grammar guarantees fast, safe, reproducible execution with zero sandbox timeouts, arbitrary-code exploits, or environment-induced variance corrupting the primary metric.
6. **Independently Authored, Sealed Family Splits + Family-Clustered Confidence Intervals:** Testing on new random seeds of a generator the card authors saw only measures overfitting to a puzzle template. Sealed test families authored independently—with uncertainty clustered at the family level—are the only defense against repeating the retracted `0.22` vs `0.94` self-deception.
7. **Content-Addressed Experiment Manifest & Harness-Written Append-Only Trace Log:** Pinning exact hashes of prompts, runner, consumer, model snapshot, decoding settings, limits, and analysis plan—and logging every assigned attempt including invalid/empty outputs—prevents silent prompt drift, survivor bias, and post-hoc rationalization.
8. **Priced Pilot + Hard Pre-Committed Stop Rules (including an external non-generated transfer gate):** Running a small priced pilot first checks assay difficulty (no floor/ceiling saturation), variance, and spend before committing to confirmation runs. Hard stop rules (retire the card on a well-powered null; refuse general discovery claims without non-generated transfer) prevent the project from explaining away failure by bolting on more architecture.

---

## C. Verdict on the Deepest Disagreement

**The Disagreement:** Astra’s stripped-down design (1 card, 2-call runner, visible execution only, offline assay, no router, no runtime referee) versus the merged architecture’s platform (10 cards, state-tag vocabulary, learned IPW router, 4-move loop, runtime referee/probe runner, offline evaluator service).

### Verdict: Astra is decisively right for v1.

The merged architecture solves v3 problems before proving v1 exists. Specifically:
- **Zero proven base signal:** Not a single card has beaten a competent generic prompt yet. Building a 10-card deck, an 8-tag taxonomy, an IPW router, and an ad-hoc workflow inventor assumes cards work *and* have distinct domains of advantage—two completely unproven premises.
- **Data-starved routing:** The merged router needs ~30 explored samples across 60–80 cells (~7,000–9,600 grounded attempts at 25% exploration) just to leave its prior. That is an order of magnitude more compute than needed to test whether the core thesis is dead on arrival.
- **Oracle contamination:** Putting a referee inside a 4-to-8-step runtime loop blurs discovery with iterative search against an oracle, and breaks completely on real problems where no referee exists. Astra’s separation of local execution (runtime) from utility grading (offline) is both cleaner science and closer to real discovery.

*(Two surgical adjustments to Astra for v1: expand `Inspect` from 2 visible objects to a compact diagnostic over all visible training rows, and replace the impossibly expensive 4-expert-per-problem human transfer gate with a real, non-generated computational benchmark tranche for v1.)*

### What Evidence Would Change This Verdict?

1. **Evidence that would force revisiting Astra *within v1*:** A priced pilot showing that (a) the integer-vector + depth-2 tree grammar is saturated or degenerate (Generic already approaches ceiling, or the grammar is too cramped for representation shifts to beat simple arithmetic), *or* (b) >70% of genuine representation improvements only emerge after 3+ iterative inspect-and-revise cycles on visible data. Even then, the fix would be widening the assay grammar or adding 1–2 inspect turns—**still** not adding 10 cards or a router.
2. **Evidence that unlocks a second card:** `redescribe/1` beats Generic by the preregistered margin (95% family-clustered CI > 0) at matched cost on *both* sealed generated families and a non-generated external transfer tranche.
3. **Evidence that unlocks the Router (and state tags):** At least 2–3 cards independently pass their own assays, *and* a mixed-task trial demonstrates a **real crossover interaction**—Card A reliably beats Card B on problem class X while Card B beats Card A on problem class Y, such that an oracle selector meaningfully beats uniform choice and every single card. Without a crossover, a router adds variance and cost for zero gain.
4. **Evidence that unlocks multi-move chaining and runtime probes:** Single-card runs plateau on harder tasks where feeding Card A’s artifact into Card B beats both single cards at matched token budget, *or* the project moves to a hypothesis/conjecture card where running fast counterexample checks on visible data is integral to the move itself (still never leaking hidden evaluation data).

---

## D. Blind Spots Across All Designs

### D.1 What All Designs Keep That Should Still Be Cut

1. **Keeping the Historical Breakthrough Archive as an Architectural Component / Authoring Pipeline (kept by `ARCHITECTURE.md`, `DIRECTION-V2`, Opus, Neon, and Astra):**  
   Every single document preserves the historical archive as the official source from which cards are authored or revised. Cut it out of the system design entirely (leave legacy markdown in git history if desired, and delete `Archive` as a component/layer). Extracting moves from 19th-century math biographies already yielded a 28% multi-fit rate and vague abstractions; future cards and revisions should be engineered from *observed LLM failure modes on real benchmarks*, not historical storytelling.
2. **Blind Human-Expert Grading as a v1 Release Gate (kept by `ARCHITECTURE.md`, Opus, Neon, and Astra; echoed in `DIRECTION-V2`):**  
   All three architecture drafts assume that proving external transfer requires hiring pairs of blind human subject experts to grade (or solve withheld problems with) hundreds of model outputs. Cut this from v1. It is financially unrealistic, slow, and prone to underpowered inconclusive results. Use real, non-generated mathematical and scientific datasets (e.g., post-cutoff tabular/symbolic/combinatorial tasks with a fixed mechanical downstream solver or predictor) as the v1 transfer gate, and only commission blind human-expert trials if an automated transfer test succeeds first.
3. **The Placebo Arm for Short Cards (kept by `ARCHITECTURE.md`, Opus, Neon, and Astra; rightly dropped by `DIRECTION-V2`):**  
   All three drafts insist on a length-matched neutral filler arm. That made sense when the old system loaded 3,000 tokens of hub prose; for a 65-word v1 card, padding the generic control with 40 words of interface-restating fluff wastes a third of the experiment budget testing a non-existent confound. Cut the placebo arm unless card length grows past ~300 tokens.

### D.2 Cuts All Three Architecture Drafts Got Wrong

1. **Stripping Compact Worked Examples and Explicit Anti-Patterns (`known failures`) Out of Runtime Cards:**  
   Opus, Neon, and Astra all aggressively purged worked stories and known-failure fields from the old 18-field schema, reducing cards to bare abstract imperatives (culminating in Astra’s 65-word `redescribe/1`). They threw the baby out with the bathwater by conflating *historical biographies* (“how Gauss did it”) with *compact operational demonstrations and degeneracy guardrails*. Without one tiny, domain-neutral worked example showing a non-trivial structural redescription (~80 tokens) and 2–3 sharp anti-patterns (“do not emit linear rescalings, aliases, or threshold hacks”), LLMs given abstract 5-sentence instructions routinely fall back into the same generic behavior as the control arm—creating a high risk of a **false negative** that kills a real move simply because the card was starved of operational clarity.
2. **Cutting Structured Mechanical Failure Categories for Offline Diagnosis:**  
   Opus, Neon, and Astra all discarded `FAILURES.md`’s taxonomy because Steward should not grade itself, leaving only coarse pass/fail verdicts, raw invalid rates, or free-text `dead_ends`. Cutting *self-assigned* runtime failure labels was right, but discarding *mechanically computed offline failure buckets* (which `DIRECTION-V2` wisely tried to preserve: e.g., syntax error, constant/degenerate feature, duplicate of raw input, valid-but-zero-lift, harmful negative delta) leaves card authors blind when a pilot returns a null result. Keep a 4–5 bucket deterministic failure classifier in the offline analysis script so you know *why* a card failed before deciding whether to revise or retire it.
