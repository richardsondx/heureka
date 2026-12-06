# Loop 1 Cross-Examination: Opus 5.5 (hostile reviewer)

My Loop 1 list stands unless noted below. The other two lists changed my position in four places:

- **Astra #4 (ground-truth non-identifiability) and Astra #7 (answer channels).** I treated "hidden ground truth" as the solution. It is part of the problem. A planted rule is neither unique nor sealed.
- **Neon #11 (clean-room reframing).** I had treated context carry-over as harmless. Neon gives a plausible mechanism for fixation. I now want it tested as a randomized arm, not adopted by default.
- **Astra's smallest version.** It is smaller than anything I proposed, and I adopt it as the v1 scope. Below I flag one weakness in it that Astra did not.

---

## (1) ACCEPTED

### From Neon

| # | Flaw | Accepted as stated, or with amendment |
|---|---|---|
| 1 | Self-grading poisons learning | Accept the flaw. The fix is amended: a single `external_signal` boolean is too coarse, so I use Astra #8's typed event split. |
| 2b | Historical stories in runtime cards anchor the model into surface cosplay | Accept as the default: cut them. Anchoring is an empirical claim, so story-vs-no-story is also one randomized component contrast. |
| 3 | Forced naming rewards lexical novelty | Accept the cut. The Operational Difference Gate needs Astra's cheat fixtures (see Rejections). |
| 6 (partial) | Prose triggers need typed workspace slots and pre/postconditions | Accept. The 2–3-step chaining is rejected (see below). |
| 8.1 | 117 coverage rows pollute `index.json` | Accept. |
| 8.2 | Self-diagnosed stuck states | Accept. Astra #21 adds an observability test, which I adopt. |
| 8.3 | n=5 demotion is noise lock-in | Accept. |
| 9.1 | Historical coverage expansion is a sunk cost | Accept. |
| 9.2 | Replay test is vacuous for LLM "programs" because of pretraining contamination | Accept. |
| 10.1 | Tool and compute parity across all arms | Accept. |
| 10.3 | Kappa belongs to prospective artifact judgments, not historical tagging | Accept. |
| 10.4 | Contamination of a literature-drawn tranche | Accept. |
| 12 | Analogies need an executable dictionary plus a commutation check | Accept. Amendment: the harness samples the known facts, not the agent, otherwise the agent cherry-picks two that happen to commute. |
| 13 | Freeze sciences; drop the "never a private skill set" rule | Accept. |
| 14 | Mechanically computed failure tags; the agent cannot observe causal failure types | Accept. Astra #24 is the same point. |
| 15 | Scoped falsification witnesses instead of free-text "ruled-out" | Accept. Merged with Astra #25, which adds scope and strength fields. |
| 16 | Yang-Mills in `WORKFLOW.md` is in-context training on grandiose prose | Accept the cut from runtime context, not just the relabel Astra proposes. |
| 17 | Question generation has no mechanism or test | Accept: cut it from v1 claims. |

### From Astra

| # | Flaw | Note |
|---|---|---|
| 1–7, 9 | All accepted | Astra #1 (no executable discovery endpoint) and Astra #4 (planted rule is not unique ground truth) are the strongest items across all three lists. |
| 8 | Self-grading wired into learning | Accept. Typed events with provenance. |
| 10 | No common oracle across output types | Accept. |
| 11–14 | Forks may not be forks; budget matching; confounded controls; benchmark supply chain | All accepted. Neither Neon nor I had fork integrity (#11) or the comparison manifest (#13). |
| 15 | Router updates are biased and noisy | Accept the frozen uniform router. |
| 16 | Path and stage dependence | Accept. |
| 17 | Probes are a hidden selection stage | Accept the total cap and random execution of rejected moves. |
| 18 | Reproducibility ends at world seeds | Accept: run manifest; rescore vs rerun. |
| 19 | The winning unit is ambiguous | Accept. |
| 20–22 | Schemas, observable triggers, state machine with termination rules | Accept. |
| 23 | Append-only JSONL is not an experiment store | Accept the mechanism: corrupted denominators are real. Downgrade cost to S: SQLite with pre-allocated IDs is enough. |
| 24–27 | Failure taxonomy, scoped exclusions, cut mutation, promotion gate | Accept. |
| 30–32 | Hypothesis-only namespace for history; freeze expansion; price maintenance | Accept. |

---

## (2) REJECTED, with mechanism

### Neon

**Neon 2a: "every skill must execute a CAS/Python transformation before the LLM writes synthesis."**
- Moves like assumption-variation and representation-change often have no computable instance until the new representation exists. A compute-first mandate forces them to start by enumerating the old representation.
- That biases the library toward the enumerable worlds Neon itself warns about in #4.
- My version: tools are available to every arm. A card may instruct computation, but the harness does not mandate an order.

**Neon 3 (gate as written): the Operational Difference Gate is gameable.**
- *Separation*: satisfied by an instance-ID feature.
- *Compression of ≥3 cases*: satisfied by a disjunction.
- *Out-of-sample prediction*: undefined when the hidden rule is not identifiable (Astra #4).
- I keep the gate only with an artifact-language bound, a description-length cap, and Astra #2's adversarial fixture pack that must fail.

**Neon 4: four world classes, with routing stratified by class.**
- The world class is not observable at deployment. A router keyed on it uses a label that leaks the answer type.
- "Hidden bijection" and "disguised functor" worlds score the agent against the planted transform. Equivalent alternative transforms then fail, which is the identifiability error again.
- My version: one assay in v1. Additional classes are added only once each passes Astra #9's difficulty ladder and #4's identifiability check. Results are reported by class; routing uses observable features only.

**Neon 5: a priori taxonomy refactor (cut 3, merge 6 into 3, add 4).**
- It adds four untested operators before any card has beaten a control.
- It contradicts Neon's own #9, which says merges should be decided by data.
- A priori merging destroys the very contrast the merge test needs.
- My version: backlog only.

**Neon 6: 2–3-operator chains in v1.**
- Chains make credit assignment unidentifiable without Astra #16's fork-after-first-move design.
- Chains enter only as a sequence claim, tested against single moves at equal total budget.

**Neon 7: failure-trace-conditioned offline synthesis.**
- This still mutates prose in prompt space. Conditioning on failures picks *which* prose to write, not semantics.
- The ≥5 shared-bottleneck trigger relies on a typed bottleneck detector that does not exist yet.
- My version: cut, per Astra #26.

**Neon 7.3: Benjamini-Hochberg FDR in the promotion gate.**
- BH controls the expected fraction of false discoveries among promotions. A false promotion enters production routing and contaminates every later attempt, so release needs family-wise or full-process error control (Astra #27).
- BH is acceptable only for a screening stage that feeds a replicated release test.
- The "solves tasks zero existing skills solved" coverage criterion is a max over stochastic runs. With enough attempts, it promotes luck unless the coverage wins are replicated on fresh seeds.

**Neon 8.4: optimize "max breakthrough score per budget" with contextual Thompson sampling.**
- The tail-utility motive is right. But a max over samples grows with the number of samples, so it rewards whichever arm takes more shots unless a non-oracle selector is fixed (Astra #12).
- Bandit learning on adaptively collected data is exactly the bias Astra #15 describes.
- In v1 there is one card, so there is nothing to route.

**Neon 9.3: merge skills when task-score correlation exceeds 0.85.**
- Score vectors across tasks are dominated by task difficulty: every skill passes the easy tasks and fails the hard ones. So r > 0.85 will hold for nearly every pair.
- Use paired discordance on difficulty-residualized outcomes instead.

**Neon 10.2: reserve 25% of each episode for unpruned deep runs.**
- This is an arbitrary carve-out.
- Astra's mechanism (total probe cap plus random execution of rejected moves to estimate false-reject rate) measures probe cost directly. Operator-specific probes are allowed if they pass that measurement.

**Neon's smallest version.**
- Six operators, three world classes, a bandit router and four arms is not small.
- It cannot produce a clean "no", because a null result has too many possible causes.

### Astra

**Astra 28: salvage the replay test with typed scripts and a historical substitution dictionary.**
- The "facts available at the historical starting point" are themselves reconstructed in hindsight.
- Any LLM-executed replay is contaminated by pretraining (Neon 9.2).
- The replay still yields no prospective gain. Cut it; history lives in the hypothesis-only namespace (Astra #30).

**Astra 29: refined multi-label kappa and order agreement on historical annotation.**
- Once history carries no runtime weight, this measurement buys nothing.
- That spend should go to blind external task authoring (Astra #5).

**Astra 5: keep Yang-Mills as a labeled illustration.**
- A walkthrough in `WORKFLOW.md` is loaded into context, so it is part of the treatment whatever its label. Cut it from runtime files.

**Astra's assay: a weakness Astra did not flag.**
- The binary-relation co-clustering task is a known problem class, solvable by spectral co-clustering or NMF. With tool parity, a generic agent can simply write the standard algorithm.
- A null result may then mean "the card adds nothing over competent coding." That is a valid "no", but it says nothing about non-algorithmic moves.
- Fix:
  1. Add the standard algorithm as a harness-run baseline.
  2. State in the claims table that the result covers only "construction within a fixed language, against a tool-equipped agent".
  3. Make the card's ability to beat the standard algorithm the reported secondary.

---

## (3) CONFLICTING FIX PAIRS and the winner

| # | Conflict | Winner | Reason |
|---|---|---|---|
| C1 | Neon contextual bandit (8) vs Astra frozen uniform router (15) | **Astra** | No evidence yet of effect heterogeneity across states. Adaptive data biases every estimate. A router is built only after a static card wins and different cards win on different observable states. |
| C2 | Neon 6–10-operator refactor (5) vs Astra one card | **Astra for v1** | One null result must be attributable to one cause. Neon's taxonomy stays a gated backlog. |
| C3 | Neon trace-conditioned synthesis (7) vs Astra cut mutation (26) | **Astra** | No typed workflow graph means no defined edit semantics. |
| C4 | Neon BH FDR niche gate (7.3) vs Astra full-process error control (27) | **Astra for release** | Production contamination is family-wise harm. BH is permitted only at screening, followed by a replicated release test. |
| C5 | Neon: cut replay, merge by r > 0.85 (9) vs Astra: operationalize replay (28) | **Neon's cut, Astra-style statistics** | Replay is cut. Merges use paired discordance, not raw correlation. |
| C6 | Neon operator-specific probes plus 25% deep reserve (10.2) vs Astra total cap plus random rejected runs (17) | **Astra mechanism** | Operator-specific probes are admissible only if their measured false-reject rate pays for itself. |
| C7 | Neon kappa on prospective artifacts (10.3) vs Astra refined historical agreement (29) | **Neon** | History carries no runtime weight. |
| C8 | Neon 4 world classes with routing by class (4) vs Astra one assay plus observable triggers (21) | **Astra** | Routing on an unobservable class label is leakage. Classes are reporting strata only. |
| C9 | Neon mandatory compute-before-synthesis (2a) vs Astra card as static treatment with identical tools (13) | **Astra** | Tools stay identical across arms. Mandated ordering is a design choice that biases the library, not a parity requirement. |
| C10 | Neon clean-room reset by default (11) vs Astra hash-identical fork snapshots (11) | **Both, as a separate arm** | A sanitized snapshot is a different visible state, so it is a treatment. Run it as a randomized arm with its own hash, never as the default. |
| C11 | Neon tail/max-utility objective (8.4) vs Astra one preregistered primary endpoint (3) | **Astra primary** | Best-of-k under a fixed non-oracle selector and budget can be a preregistered secondary. |
| C12 | Neon chains in v1 (6) vs Astra one-step plus fork credit (16) | **Astra** | Credit assignment. |
| C13 | Neon `external_signal` boolean (1) vs Astra typed event provenance (8) | **Astra** | A boolean cannot represent "checked but unadjudicated" or "undecidable." |
| C14 | Neon cut Yang-Mills from runtime (16) vs Astra keep as labeled illustration (5) | **Neon** | Context is treatment. |
| C15 | Neon placebo and random-operator as headline arms vs Astra competent generic prompt as primary control (13) | **Astra primary** | Beating a damaged control is weak evidence. Placebo and random-operator remain secondary diagnostic arms. |

---

## Flaws all three lists missed (visible only from the combination)

1. **Card authors see the assay.**
   - Astra firewalls tasks, but neither list firewalls the treatment. A representation card written by the people who designed the co-clustering generator will encode the planted mechanism, which leaks the answer through the card.
   - Fix:
     1. Hash-freeze the card text before the assay generator is authored, or have the card written by someone blind to the generator.
     2. Audit the card for n-grams that match the generator's grammar.

2. **Asymmetric prompt-engineering effort.**
   - The "competent generic prompt" control will receive less iteration than the treatment card.
   - Fix:
     1. Give control and card equal, logged authoring budgets, or fix the control before the pilot.
     2. Make any pilot-driven card edit trigger a fresh pilot. Pilot data must never tune the card and then calibrate power.

3. **Visible gates are Goodhart targets.**
   - Neon's Operational Difference Gate and Astra's artifact contract both tell the agent the pass criteria. The agent will emit the minimal artifact that passes.
   - Fix: publish only the admissibility conditions. Keep a sampled subset of the consequences hidden and scored after submission.

4. **The artifact DSL predetermines which skills can win.**
   - Both lists' typed-artifact fixes (Neon's workspace, Astra's restricted DSL) fix the representational vocabulary. A "representation-change" move that steps outside the DSL scores zero by construction, so the assay cannot detect the capability the project is named for.
   - Fix:
     1. Declare the claim scope as "within language L".
     2. Schedule a second assay whose artifact is sandboxed executable code with a size bound, so the language is open.

5. **LLM adjudicators.**
   - Neon's "blind external evaluator" and Astra's "adjudicators" will in practice be models. Same-family judges share the generator's biases.
   - Fix:
     1. Adjudicators come from a different model family than the agent.
     2. Calibrate them against a human-scored sample.
     3. Report the agreement interval, and fail closed if it falls below threshold.

---

## (4) MERGED FIX LIST I would sign (priority order)

1. **Artifact contract per task.** Typed submission, admissibility conditions, hidden consequences, size/description-length bound, and a single frozen submission (Astra 1).
2. **Adversarial cheat-fixture pack.** Alias, tautology, empty antecedent, lookup table, disjunction, instance-ID feature. All must fail before any treatment run. This replaces the naming rule (Astra 2 plus Neon 3).
3. **Identifiability check.** Score behavior on an explicit domain. Fixtures with two consistent rules, two encodings and two extremizers must all score correctly, including "not identifiable" (Astra 4).
4. **Answer-channel firewall.** Split observation service, world store and evaluator; strip metadata; sandbox artifacts; metadata-only baseline must sit at chance (Astra 7).
5. **Independent exhaustive tiny-world oracle.** Differential and metamorphic tests, plus seeded checker bugs that the suite must catch (Astra 6).
6. **Self-report firewall.** Typed events `self_report / check_result / downstream_observation / adjudication`. A test injects 100 fake wins and no ranking may move (Astra 8, Neon 1).
7. **Treatment firewall.** Card hash-frozen before the assay generator is authored; author blind to generator; equal logged authoring budget for the control (new).
8. **Preregistered single primary contrast.** Card vs competent generic prompt; clustered paired analysis; power simulated on pilot; "inconclusive" allowed; no card edits after pilot without a new pilot (Astra 3, 13; new).
9. **Execution parity.** Identical tools, scratchpad, turns, metered resource envelope and non-oracle selector across arms. The harness runs a standard-algorithm baseline (Astra 12, Neon 10.1).
10. **Difficulty ladder.** Lookup, brute-force, standard-algorithm and constructive-reference baselines; at least one informative stratum frozen before trials (Astra 9).
11. **Fork integrity.** Hashed full snapshots, canary isolation, frozen eligibility, intention-to-treat logging (Astra 11).
12. **Run manifest.** Offline rescore vs statistical rerun distinguished; transactional SQLite store with pre-allocated IDs (Astra 18, 23).
13. **Runtime cleanup.** Strip historical stories, Yang-Mills and all coverage rows from runtime files and `index.json`; history goes to a hypothesis-only namespace with zero routing weight (Neon 2b, 8.1, 16; Astra 30).
14. **Typed schemas and a state machine.** `Task/Snapshot/Card/Invocation/Artifact/CheckResult/Outcome`, a terminating state machine with capped handoffs, and `no_artifact` as a valid outcome (Astra 20, 22).
15. **Mechanically computed failure tags only.** No runtime introspective taxonomy (Neon 14, Astra 24).
16. **Scoped falsification witnesses** `(claim, assumptions, world/version, witness, strength)`. Only an exact scope match is a hard block (Neon 15, Astra 25).
17. **Partially hidden gate criteria.** A sampled subset of consequences is withheld and scored post-submission (new).
18. **Cuts from v1:** mutation layer, router learning, all sciences except math, question generation, historical replay and annotation-agreement work (Neon 7, 9, 13, 17; Astra 26, 28, 29, 31).
19. **Locked external tranche.** Blind authors, fresh unpublished problems, results reported separately and never pooled (Astra 5, 14; Neon 10.4).
20. **Claims-table scope rule.** The system is `(model, runtime, repo, budget)`. The claims table states "within language L". It refuses "learned", "cross-model" and "question generation" wording without the matching test (Astra 19, new).
21. **Adjudicators.** From a different model family, human-calibrated, fail closed (new).
22. **Unlocked only after card 1 wins:** clean-room reset and story-vs-no-story as randomized arms (Neon 11, 2b).
23. **Unlocked only after a static-card win, for any second card:** typed preconditions on observable workspace features, with annotator-reproducible eligibility (Neon 6, 8.2; Astra 21).
24. **Router, only after state-dependent heterogeneity is shown:**
    - Starts as a frozen uniform router.
    - Demotion requires n ≥ 25 externally scored trials.
    - Merges require paired discordance on difficulty-residualized outcomes.
    - A bandit is allowed only with a logged exploration floor and evaluation on independent snapshots.
    - (Neon 8; Astra 15.)
25. **Promotion, only once mutation is restored on typed workflow graphs:**
    - BH screening only; release requires full-process error control and replicated niche/coverage wins at equal budget.
    - (Neon 7.3; Astra 27.)
26. **Second assay with an open, sandboxed executable artifact language.** It tests representation invention outside the DSL and is the precondition for any "invents representations" claim (new).
27. **Sequence (A→B) claims.** Tested only via fork-after-first-move at equal total budget (Astra 16, Neon 6).
28. **Maintenance bill of materials and CI-generated derived docs.** Spending staged behind go/no-go gates (Astra 32).
