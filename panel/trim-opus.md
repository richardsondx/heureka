# Opus Trim Audit (Claude Opus 5.5)

> Re-run note: this audit was produced on 2026-12-04 after OpenRouter credits were restored, replacing the earlier credit-limit failure note. Verbatim model output follows.

# Heureka Trim Audit: Independent Auditor Report

**Scope:** ARCHITECTURE.md (merged), DIRECTION-V2.md, and the Opus, Neon, and Astra drafts.
**Bottom line:** Astra's shape is right for v1. Build Astra's two-call runner and offline assay. Graft three safeguards from DIRECTION-V2 onto it: validate the assay with hand-built artifacts, set a spend cap, and keep the claims discipline. Archive most of ARCHITECTURE.md as a roadmap, not a build spec.

---

## 0. Status problem to fix first

ARCHITECTURE.md is stale, and it competes with DIRECTION-V2 as a source of truth.

- It says the Astra draft is missing. That draft now exists.
- It was written before DIRECTION-V2, and DIRECTION-V2 overrules its core: no learned router, one card, frozen uniform selection.
- Most of its seven "unresolved disagreements" are about the router, the 10-card deck, or candidate statistics. These disappear in a one-card v1.

Two live design documents that disagree is itself accretion. **Action:** move ARCHITECTURE.md to `archive/` and label it "v2+ roadmap, conditional on v1 passing." Do not keep editing it.

---

## A. Trim list

Reason codes:
- (a) does not change the agent's next action
- (b) cannot be built reliably
- (c) duplicates another mechanism
- (d) untestable
- (e) costs more than it returns

### A1. Routing and selection

| Item | Source | Action | Reason | Argument |
|---|---|---|---|---|
| Numeric Router, `router.json`, `route.py`, IPW refit, shrinkage, pseudo-counts | ARCH, Opus, Neon | **Cut** | (e), (d) | The data requirement is out of reach (worked example below this table). The refit would do nothing for thousands of attempts, and its outputs could not be told apart from noise when it did. |
| Fixed state-tag vocabulary (8 signals or 6 tags) and the quoted-evidence rule | ARCH, Opus, Neon | **Cut** | (a), (b) | With one card there is nothing to select, so tags change nothing. The tags are also the agent diagnosing its own stuck state, which DIRECTION-V2 itself forbids. Quoting evidence does not make a self-diagnosis observable. |
| Trigger field on cards | ARCH, Opus, Neon | **Cut for v1** | (a) | The caller requests a representation, so the trigger is always "yes." A field that is always yes selects nothing. |
| Explore probabilities (0.25 first move, 0.1 later) and propensity logging | ARCH, Opus | **Cut** | (c) | They exist only to feed the router refit. Astra is right: randomize the experiment arms, not Steward's next action. |
| Top-3 shortlist with Steward picking | Neon | **Cut** | (d) | It reintroduces unlogged choice. The merged design already rejected it for that reason. |
| Per-domain router weights | Neon | **Cut** | (e) | It multiplies an already-starved cell count by the number of sciences. |
| Typed workspace "observable features" used for selection | DIRECTION-V2 | **Cut** | (a) | Selection is frozen and uniform over one card in v1. Computing selection features for a selector that does not exist is pure cost. |
| Opus stop rule 4 (cut a card after 60 explored first moves) and Neon's leave-one-out ablation of 10 cards | Opus, Neon | **Demote to roadmap** | (e) | These are meaningful only after the deck exists, and each needs a full trial per card. |

**Why the router cannot learn at this scale.** Take 10 cards, 8 signals, about 3 eligible cards per state, and 0.25 exploration on the first move:
- A given (signal, card) cell receives roughly 0.25 × 1/8 × 1/3 ≈ 1% of attempts as explored samples.
- Reaching the 30-sample floor therefore takes about 2,900 attempts per cell. At 60k tokens per attempt, that is about 175M tokens.
- Even at 30 samples, a success rate near 0.5 has a standard error of about 9 points. The refit could not separate cards differing by less than about 25 points.

### A2. Runtime loop

| Item | Source | Action | Reason | Argument |
|---|---|---|---|---|
| Up-to-4-move loop with state-note rewrite each move | ARCH, Opus, Neon | **Cut for v1** (replace with Astra's construct, inspect, commit) | (e), (d) | Multi-move chains contaminate attribution. If move 3 succeeds, the first-move IPW credits move 1, so even the refit's own math is biased. Rewriting the problem summary also spends budget without producing an artifact. |
| Invent step (chain, swap, invert, drop; 0.1 invention roll) | ARCH, Opus | **Cut** | (d), (e) | A recipe must recur 3 times, then win a 30-problem test at alpha 0.01, against parents that are themselves untested. It will essentially never promote, and while waiting it injects noise into every attempt. |
| `ad_hoc_recipe` and the `allow_mutate` stall flag | Neon | **Cut** | (c), (d) | Same reasoning as the invent step. |
| Runtime Referee with exact checkers over engine worlds, called on every hypothesis mid-run | ARCH, Opus | **Cut** and split in two | (b), (c) | Mid-run access to a hidden-truth checker is an oracle. The agent can search against it, which is exactly the brute-force failure Opus's own section 5.0 tries to prevent. Keep deterministic execution of the artifact on visible data at runtime (Astra's inspect step). Keep grading offline. |
| Self-check at runtime (Opus) and Probe Runner with agent-written falsification code (Neon) | Opus, Neon | **Merge into Astra's inspect step** | (c) | Both steer and neither grades. Astra's version is the reliable one: the harness evaluates the map on two visible objects. The agent does not write the test of its own work. |
| `flat_if` stop condition | ARCH, Opus | **Cut for v1** | (a) | A fixed two-call runner already stops. |
| Neon's stop after 3 consecutive refutations | Neon | **Cut** | (c) | Moot under a fixed call budget. |
| Hand-off requiring at least two testable consequences | ARCH, Opus | **Cut for v1** | (a), (d) | The v1 submission is the map. Nobody grades the stated consequences, so they are prose. |
| Best-of-n resampling in the compute-matched base arm | Opus | **Cut** | (b) | Something has to pick the best sample. That is either self-grading or oracle peeking. Match on cost instead, as Astra does. |

### A3. Cards and deck

| Item | Source | Action | Reason | Argument |
|---|---|---|---|---|
| 10-card starting deck | ARCH, Opus | **Demote to archive** (9 cards go to roadmap) | (e), (d) | Ten untested cards plus a selector is eleven untested claims. One card can fail cleanly. Ten cannot fail cleanly. |
| 6-field (Opus) and 5-field (Neon) card schemas | ARCH, Opus, Neon | **Cut for v1** (card = id + version hash + one paragraph of instruction) | (a) | Trigger, flat_if, probe_template, and sources do no work when there is one card and a fixed runner. |
| `sources` field loaded into prompts | ARCH, Opus | **Demote to authoring metadata** | (a) | Archive pointers do not tell Steward whether its map collapses two cases. Keep provenance in the authoring file, not the runtime text. |
| `cards.json` trigger index (always resident, about 400 tokens) | ARCH, Opus | **Cut** | (a) | There is nothing to index. |
| Card merges (unify into analogy, contradiction into vary-assumption) | ARCH, Opus | **Demote to roadmap** | (a) | These are correct as editing but irrelevant to v1. |

### A4. Records and stores

| Item | Source | Action | Reason | Argument |
|---|---|---|---|---|
| State note / `StatePacket` / typed workspace (8 slots) | ARCH, Opus, Neon, DIRECTION-V2 | **Cut** (replace with Astra's `draft` record) | (e), (b) | Eight typed slots kept by the agent is a bookkeeping job the agent will do badly, and nothing grades it. One draft object (map, visible pair, prediction, observed collision) is the only memory v1 needs. |
| Step record with signals, eligible list, propensity, explored flag | ARCH, Opus | **Cut** | (c) | It is router plumbing. Astra's `event` record covers what remains. |
| Five-value outcome scheme (worked, partial, flat, blocked, unrated) | ARCH, Opus | **Replace** with Astra's `score` record (delta, status valid/invalid/unassessed) | (c) | "Partial" requires grading intermediate artifacts, and v1 has none. |
| Mechanical failure tags (no operational difference, failed stress test, degenerate, budget, timeout) | DIRECTION-V2 | **Cut to the invalid flag plus cost** | (e) | With two calls and one map, "invalid map" and "budget exceeded" are the only failures that change any decision. |
| Scoped ruled-out records where an exact scope match blocks a retry | DIRECTION-V2 | **Cut** | (b), (a) | Exact scope matching of mathematical claims is unbuildable in general. In a two-call runner nothing retries across attempts anyway. |
| "Transactional attempt store" | DIRECTION-V2 | **Demote to append-only JSONL with content hashes, written by the harness** | (e) | Transactions solve concurrency problems v1 does not have. |
| `SessionSummary` with `domain`, `external_score`, `best_artifact_id` | Neon | **Cut** | (c) | It duplicates Astra's `submit` and `score` records. |
| Bit-exact LLM replay | old repo | **Cut** (already cut; confirm) | (b) | Keep Astra's `output_ref` so the actual model output is stored. Re-scoring the stored output is the only replay needed. |

### A5. Learning, evaluation, and governance

| Item | Source | Action | Reason | Argument |
|---|---|---|---|---|
| Evaluator as a component or service (`eval/` with refit, gate, and trial runner) | ARCH, Opus, Neon | **Merge into one frozen analysis script** | (c), (e) | With no weights to refit and no candidates to gate, the "Evaluator" is a join between submissions and scores plus a preregistered test. That is a script, not a component. |
| Candidate-recipe gate, Holm versus single-test debate, cap on candidates per quarter | ARCH, Opus, Neon | **Cut** | (a) | No candidates exist. Settling the statistics now settles nothing. |
| Decision manifest as a requirements tracker ("every requirement, status, supersedes, test") | DIRECTION-V2 | **Merge into Astra's experiment manifest plus RESULTS.md** | (c), (a) | A document tracking the status of other documents is how this repo accreted. The runtime allowlist is the runner code itself. The experiment manifest (hashes of instructions, model, consumer, split, analysis plan) is what actually pins behavior. |
| Engine as the "only source of outcome labels" (seqrule and other existing generators) | DIRECTION-V2, Neon, Opus | **Demote to regression fixture** | (c) | The v1 instrument is the representation-use assay, not the old worlds. Keep the existing checkers as tests of the harness. |
| Opus 5.0 budget-locked and representation-locked worlds, Neon's n ≤ 12 visible / n = 100..500 hidden split | Opus, Neon | **Merge into the assay design** | (c) | Same idea as Astra's visible-train / hidden-test split by generating mechanism. One mechanism, not three. |
| Random-routing arm (A2) | ARCH, Opus, Neon | **Cut** | (c) | With one card, random routing and full routing are the same arm (Astra is right). |
| 4-arm sealed external tranche (60 problems × 3 runs × 4 arms, two blind graders) | Opus | **Demote** (see A6 on transfer) | (e) | It is the most expensive item in the whole design, and it is aimed at a deck v1 will not ship. |
| Neon rubric gate "genuinely reduces problem complexity" | Neon | **Cut** | (d) | Blind experts will not agree on that phrase. Astra's "expert obtains the specified result using the representation" is testable. |
| Neon's +10-point bar versus Opus's +5 | ARCH unresolved item 3 | **Resolve: power-based +5** (Astra's method) | (d) | A margin with no power calculation is a number someone picked. Size the test to detect 5 points at 90% power from development-family variance. |
| RESULTS.md and the claims table | ARCH | **Keep, and merge with DIRECTION-V2's "claims we are not making" list** | (c) | One file, one line per claim. |

### A6. Archive, expansion, and process

| Item | Source | Action | Reason | Argument |
|---|---|---|---|---|
| DISCOVERIES, COVERAGE-*, SEQUENCES, PARENT-HUB, sciences/, ADDING-A-SCIENCE, old 18-field files | all | **Archive and freeze**: no further authoring | (a) | Every design agrees these do not touch runtime. What remains is ongoing curation effort, which is also cost. |
| Physics "mapped and queued," the plug-in procedure, empirical-science moves | DIRECTION-V2, Opus 5.5, Neon | **Cut from the roadmap entirely** | (d), (e) | There is no instrument even for math yet. Planning physics now invites accretion. |
| Bridge experiment (conjecture mining on post-cutoff data) | DIRECTION-V2 | **Demote to roadmap** | (e) | It is valid only after the generated and transfer gates. |
| Further panel or review loops (re-running Loop 2 reviewers, more architecture rounds) | DIRECTION-V2 | **Cut until the assay validation has run** | (e) | The next unit of information comes from building the assay and sorting hand-built artifacts, not from a fourth model opinion. This audit should be the last design round before code. |
| Fleiss kappa annotation study | old repo | **Keep archived** | (e) | Already demoted. Confirm it stays there. |

---

## B. Must-not-cut list

| Item | Why cutting it kills the project or its testability |
|---|---|
| **1. The representation-use assay** (frozen consumer: depth-2 tree on raw coordinates versus raw plus submitted features; delta on hidden rows; invalid maps score 0) | Without it there is no outcome. Everything else is prose that cannot be graded. DIRECTION-V2 correctly calls this risk fatal. |
| **2. Assay validation before any agent runs:** hand-built good representations must score high; aliases, lookup tables, and tautologies must score near zero | If the instrument cannot tell a known-good map from a cheat, a null means nothing and a win is not evidence. Astra's draft omits this step, and it must be grafted back in. |
| **3. The competent generic control**, same runner, one replacement slot in the model adapter | A card that only beats "no instruction" proves nothing a user could not get by asking well. This control is the counterfactual that matters. |
| **4. Matched cost, metered by the harness** (including input tokens; card cost within 5% of generic) | Without it, any win can be explained as "the card arm spent more." |
| **5. Submission lock:** one frozen submission, no best-of, no retries, all assigned attempts counted | Without it, selection effects and quietly excluded failures inflate the result. |
| **6. Experiment manifest with hashes, preregistered analysis, split by generating mechanism, sealed families from a separate team** | Without it, the result is tunable after the fact and the test is not a test. |
| **7. Harness-written, append-only log with `output_ref`** | If the agent writes its own record, self-grading returns through the back door. Without stored outputs, nothing can be re-scored. |
| **8. The one card (`redescribe/1`) and the inspect step** | The card is the thing under test. Inspect is what makes it executable: it shows real feature vectors for two visible objects. Without inspect, the experiment reduces to comparing prompt wording. Both arms get inspect. |
| **9. Kill criteria and spend cap:** a priced pilot; if the decision cannot be resolved within the cap, stop; "fail any gate: stop, do not add a router to explain away failure" | This is what prevents the next accretion cycle. Cutting it guarantees the project grows its way around a null result. |
| **10. Claims discipline:** RESULTS.md plus the "claims we are not making" list | A narrow true result will otherwise be described as "Steward is smarter at discovery." |
| **11. Retraction of the 0.22 vs 0.94 engine result** | It must never resurface as a baseline, prior, or power estimate. |

---

## C. Verdict on the deepest disagreement

**Astra is right for v1. The merged 10-card, router, runtime-referee design is a v3 architecture being built before v1 has a single measured effect.**

The reasons:

1. **Unknowns multiply.** The merged design's success requires all of the following at once:
   - at least one card helps;
   - the cards differ in effect;
   - the agent's self-tags track the states where they differ;
   - the router learns that mapping from roughly 1% exploration rates;
   - multi-move chaining does not wash out attribution.

   A null result cannot say which link failed. Astra's design has one link. A null retires the card; a pass is interpretable.

2. **The router cannot learn at plausible scale.** The arithmetic in A1 shows about 2,900 attempts per cell just to reach the floor, and the floor itself is too noisy to rank cards. DIRECTION-V2's rule is correct: a router may be proposed only after different cards have been shown to win on different observable states. That condition cannot hold before two cards have each passed.

3. **The runtime referee is a leak, not a safeguard.** A mid-run checker with access to hidden truth turns discovery into search against an oracle. Astra's separation is the correct principle: execute the artifact at runtime on visible data, and grade its usefulness offline.

4. **Multi-move chaining corrupts the merged design's own statistics.** Its IPW refit credits the first move for outcomes produced by later moves.

**Where Astra is weak, and must be patched:**
- It drops DIRECTION-V2's hand-built validation of the assay (cheats must sort correctly).
- It drops the explicit spend cap.
- Its transfer tranche is expensive and is specified as sealed before generated results. That means authoring it up front.

**What evidence would change my answer:**
- **Toward a deck (still without a router):** a uniform-random draw from several cards beats the generic control while every single card alone is null. That would mean the value lies in variety of moves, and Astra's design cannot detect that case. It would justify a deck with uniform selection, still not a router.
- **Toward a router:** two cards that each pass individually, plus a prospective crossover. Card A beats card B on one observable, harness-computed feature, and B beats A on another, in fresh tasks.
- **Toward in-loop checking:** a pilot shows one-shot submissions sit at a floor effect (both arms near zero delta). Even then, the fix is more visible-data inspection, never hidden-oracle access.
- **Against Astra's first card, not its shape:** the assay fails its hand-built validation within the pilot budget. In that case, switch to a card whose checker already exists and already passes hand tests (the existing engine checkers). Use anti-brute-force small-visible / large-hidden splits. Do not fall back to the merged architecture.

---

## D. Cross-cutting calls

### D1. Things every design keeps that should still be cut or demoted

1. **The separate placebo arm.** Every design keeps it, Astra included, and it costs a third of the run budget. Its job is to control for instruction length. Do that directly instead: make the generic control length-matched to the card using substantive generic guidance, and drop placebo as a separate arm (reason (c)). Keep placebo only if length-matching the generic arm cannot be done without making the generic arm itself padded. Decide this in the pilot.
2. **The "extracted from historical breakthroughs" identity at runtime.** Astra's card is a generic construction procedure, and its historical provenance does no work. Every design still frames the project as history-derived. Cut that framing from all claims. If the card passes, the claim is "this instruction helps," not "history teaches moves." That second claim needs the archive-grouping evidence nobody has.
3. **Live maintenance of the archive.** Every design keeps it "for authors." Freeze it. Nobody should author v1's second card until v1's first card passes, so curation now is pure cost.
4. **The full sealed external tranche as a v1 prerequisite.** Opus, Neon, and Astra all keep it in v1. Here is a cheaper way to keep it honest:
   - Before unsealing generated results, commit the hashes of the task-owner specifications: the families, the downstream question for each task, and the grading protocol.
   - Author and grade the full expert tranche only if the generated gate passes.

   Commitment prevents results from shaping the tranche. Deferring the build avoids spending expert time on a card that may fail first.

### D2. Cuts that all three drafts got wrong

1. **They dropped validation of the instrument itself.** None of the three drafts requires known-good and known-cheat artifacts to sort correctly before agents run. Only DIRECTION-V2 has it, and it is the single most important pre-agent test. Restore it as build step zero.
2. **They dropped a hard spend cap and kill-for-infeasibility.** Opus and Neon have none. Astra has a power calculation and "report a pilot" but no money ceiling. DIRECTION-V2's priced pilot (smallest worthwhile gain, maximum spend, precision, all stated before confirmation runs) must be restored.
3. **They dropped a floor and ceiling check on the control.** None of the drafts checks in the pilot that the generic arm neither saturates the assay nor sits at zero. If generic already achieves near-maximum delta, the test cannot show a card effect, and the project should learn that before paying for confirmation runs.

---

## Resulting v1 (everything else archived)

```
manifest.json    experiment pin (hashes: instructions, model, runner, consumer, split, analysis plan)
card/redescribe-1.txt   one paragraph
control/generic.txt     length-matched competent instruction
runner.py        construct, inspect (harness-evaluated on visible pair), commit; meters cost; writes events
assay/           grammar interpreter, frozen consumer, hand-built good/cheat fixtures
analysis.py      preregistered paired test, family-clustered intervals
log/events.jsonl harness-written, append-only, with output_ref
RESULTS.md       one line per claim, plus the claims-not-made list
archive/         everything else, frozen
```

**Build order:**
1. Assay, plus hand-built validation.
2. Priced pilot with the floor and ceiling check.
3. Commit the transfer-tranche specifications.
4. Generated-family gate.
5. Transfer gate, only on a pass.

Nothing else gets designed until step 4 has a result.
