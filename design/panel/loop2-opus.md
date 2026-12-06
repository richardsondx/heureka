Re-run after OpenRouter credits were restored (the earlier Loop 2 Opus call failed with HTTP 402; this replaces that failure record).

# Loop 2 Hostile Review: Opus 5.5

## Verdict first

The improved design has one problem that outranks all the others: **two governing documents describe two different systems.**

- **DIRECTION-V2** is the Loop 1 design: a frozen router, one card, one assay, a harness-written log, and no self-diagnosis.
- **ARCHITECTURE.md** says it predates DIRECTION-V2. It reinstates most of what Loop 1 cut: a learned router, a 10-card deck, an in-loop invention step, a log written by the agent in JSONL, state tags the agent chooses itself, free-text ruled-out lines, and a router prior "shrunk toward the historical prior."

DIRECTION-V2 names a "decision manifest" as the single source of truth, but the manifest does not exist yet. So nothing currently decides which document the build follows. Most "surviving" Loop 1 flaws survive through ARCHITECTURE.md, not through DIRECTION-V2.

Even DIRECTION-V2, taken alone, has a deciding test that cannot attribute a win to the move. The control is not given the artifact type. There is no placebo card. The card's author sees the assay before writing the card. A pass would therefore show that the card helps the agent comply with the format, not that the move helps discovery.

Ranking key: **T1** = a pass on the deciding test would be uninterpretable, or the build follows the wrong design. **T2** = it corrupts later stages or the claims. **T3** = local damage.

---

## 1. Ranked flaw list

Each flaw is tagged: **[S]** a Loop 1 flaw that survived its fix, **[N]** a new flaw created by a Loop 1 fix, **[M]** a flaw all three models missed.

### T1: threatens the deciding test itself

**1. Two Constitutions [N]** (re-opens F6, F8, F11, F13, F15, F16, F17, F20)

How it fails: a builder who follows ARCHITECTURE.md ships all of the following.
- Exploration at 0.25 and 0.1, with inverse-propensity refits (contradicts F11).
- A router "shrunk toward the historical prior" (contradicts F8 and F17: history must carry zero routing weight).
- Step 5, "Invent", with a 0.1 invention roll (contradicts F20).
- Step 11, where Steward writes its own attempt record into `log.jsonl` (contradicts F6).
- Steward choosing its own S1 to S8 tags (contradicts F13).
- `ruled_out: one free-text line` (contradicts F15).
- Two a priori merges (contradicts F16 and D2).

The trim table even lists "separate forked trials" as merged away, which removes the control fork that F10 required.

Fix:
- Write the decision manifest now, as a machine-readable allowlist with one row per requirement: `id, status, supersedes, test_id`.
- Rewrite ARCHITECTURE.md as a projection of the manifest, or move it to `archive/`.
- Add a `supersedes` column that maps every ARCHITECTURE component to the F-ids it violates.

Test:
- A CI job builds the runtime and asserts that the set of files and config keys it loads equals the manifest allowlist.
- A grep-level lint fails the build if any runtime-loadable file contains `explore`, `invent`, `historical prior`, `ruled_out` as free text, or an agent-writable log path.
- Planting a 0.25 exploration constant in `router.json` must fail CI.

**2. Format-Compliance Confound [N]**

How it fails: the one card in v1 is the representation card. The endpoint is whether a submission "qualifies under the representation-use contract." The card tells the agent to produce a representation. The "competent generic instruction" may not.

The card can therefore win purely on admissibility: the control submits a conjecture or a restatement, which scores zero, and the card arm submits something representation-shaped. That is instruction-following, not discovery.

Fix: both arms receive the identical artifact contract, type spec, examples of admissible syntax, and submission template. The only difference between arms is the move procedure.

Test:
- Report the admissibility rate per arm separately from the qualification rate given admissibility.
- Preregister that the primary effect must hold on the conditional-on-admissible rate as well as on the intention-to-treat rate.
- If admissibility differs by more than 5 points between arms, the run is declared confounded and authorizes nothing.

**3. No Placebo Card: Structure versus Move [N]**

How it fails: Loop 1 F7 listed placebo, shuffled, and random-valid arms. DIRECTION-V2 cut the test to two arms. A numbered, step-structured card can beat a generic paragraph through structure, length, or "think in stages" scaffolding alone, whatever move it encodes.

Fix: add a third arm, a structure-matched placebo card.
- Same token length, the same number of steps, each step producing a named artifact.
- The procedure encodes an irrelevant move, for example the small-cases procedure applied to a representation task.
- It is frozen under the same firewall as the real card.

Test: the claim "the move helps" requires card > placebo with a preregistered margin, not just card > control. If card ≈ placebo > control, publish that scaffolding helps and the move does not.

**4. Firewall Inverted by Build Order [S: X1, X2]**

How it fails: Build order step 2 builds the assay and its cheat fixtures. Step 3 then authors the card. So the card is written by people who have just built the grader and the hand-sorted cheats. X1's requirement ("card hash-frozen before the assay generator is authored, or authored blind") is violated by the build order itself. X2 survives as well: no authoring budget is logged for the control.

Fix:
- Swap the order. Card, control, and placebo are hash-committed before any assay code is written.
- Alternatively, keep the order but have the card written by a person or model session with no access to `engine/` or EVAL.md, through a logged read-permission boundary.
- Give control and card equal, logged authoring time.

Test:
- Commit timestamps: `card_sha` is committed before the first `engine/repr-assay` commit, or the access log shows zero reads of `engine/` by the card author.
- An n-gram and embedding overlap audit between the card and the generator grammar falls below a null band computed from cards for unrelated assays.

**5. Referee as In-Loop Oracle [S: X8, F9]**

How it fails: in ARCHITECTURE.md, step 7 sends every hypothesis to the Referee before building on it, and the Referee returns "the evidence (a counterexample, a metric)". The probe runner executes scripts Steward writes. If the Referee or probe runner touches the same checker or instance pool that grades the final submission, the agent hill-climbs on the grader. DIRECTION-V2 says "submits once", ARCHITECTURE says "check every artifact"; this is Flaw 1 again, at the worst possible point.

Fix: split the services physically.
- An exploration service: observations drawn from the public world and the public tape only.
- A qualification service: hidden instances, called exactly once, after the submission hash is locked.
- Probe scripts get only the exploration service.

Test: X8's byte-equality test, extended to probes. Hold the public world and tapes fixed and change only the hidden qualification instances. Every pre-submission byte, including all probe stdout and Referee responses, must be identical. This runs in CI for the representation assay before the pilot.

**6. Single-Consumer and DSL Lock-in [S: X7, X4]**

How it fails: DIRECTION-V2 specifies "a fixed consumer" in the singular. X7 required at least two structurally distinct consumers. A representation tuned to one consumer's inductive bias, for example a feature order a particular regressor likes, qualifies as discovery. X4's grammar-only baseline audit is also absent from build order step 2. If a blind syntax search over the admissible representation language solves the assay, the assay measures search, not insight.

Fix: add to build order step 2:
- (a) Two consumers from different families, for example a sparse linear model and a small decision-tree or program learner, with qualification requiring benefit on both.
- (b) A grammar-only enumerator run at the same compute as the agent.

Test:
- The hand-built fixture pack includes an encoding tuned to consumer A. It must fail on consumer B.
- The grammar-only baseline qualification rate must be at or below the preregistered ceiling, for example under 0.1 of the control rate. Otherwise the assay is not fit for purpose and is rebuilt before any agent runs.

**7. Cue Is the Card [M]**

How it fails: the model already knows every move in the deck ("try small cases", "change representation"). Any card effect may come entirely from naming the move, not from the six-step procedure. Nobody in Loop 1 proposed separating the cue from the procedure, yet that is the library's whole value claim over a one-line prompt.

Fix: add a name-only arm. The control plus a single sentence names the move ("Consider inventing a new representation of the data"), at padded matched length.

Test: the library claim requires full card > name-only. If they tie, the published result is "a one-line cue suffices," and the 800-token card format is cut.

**8. Rewrite Treadmill [N]**

How it fails: "A null with adequate precision retires or rewrites the card." Each rewrite gets a fresh confirmation run at the same alpha. After k rewrites the familywise false-positive rate is about 1 − (1 − α)^k, and the team learns the assay from every null. That is the X2 leak, repeated.

Fix:
- Preregister a rewrite budget: at most 2 rewrites per assay.
- Split alpha across the attempts (α/3 each), or use an alpha-spending plan.
- Each rewrite is authored under the Flaw 4 firewall, with no access to pilot transcripts beyond aggregate scores.
- After the budget is exhausted, the assay is retired as "the move does not help here."

Test: simulate 3 rewrite rounds under the null with an author who adapts to transcripts. The process-level false-positive rate must be at or below the stated α.

### T2: corrupts the stages after v1, or corrupts the claims

**9. The Moment Is Never Tested [M]**

How it fails: the bet in DIRECTION-V2 is a move "given to an agent at the right moment." v1 gives the card unconditionally at the start. A pass validates "card helps" and says nothing about the triggers, the state features, or routing, which are the core of the library thesis. A later router will be built on triggers that were never shown to matter.

Fix: the v1.5 gate, before any router work, is a timing experiment. For the same card, three arms:
- (a) injected when its observable trigger fires,
- (b) injected at a random matched step,
- (c) injected at the start.

Test: trigger timing must beat random timing with an interval excluding zero. Otherwise cut the trigger fields from the card format and drop the "right moment" claim.

**10. Self-Tagged State [S: F13]**

How it fails: ARCHITECTURE step 3 has Steward choose signals, with quoted evidence it selects itself, and "tag the closest one and mark it weak" when nothing fits. Quoted evidence is a rationalization the agent writes; it does not make the tag computable. F13 required mechanically computed predicates and explicitly rejected LLM classification.

Fix: every signal becomes a harness function over the typed workspace. For example, `S1 = exists(instance where prediction != observation)`. Each function can return `unknown`, which maps to the uniform fallback. Agent-written tags are dropped.

Test: recompute the signals from stored workspace snapshots offline. The values must be identical, with zero agent involvement. A unit test injects a workspace with an anomaly row and asserts S1 = true.

**11. 200-Word Note versus Typed Workspace [N]**

How it fails: F18's fix was a typed blackboard with instances, tables, and witnesses. ARCHITECTURE replaces it with a state note of at most 200 words that Steward rewrites each move. This is lossy, controlled by the agent, and fatal to signals like "no instance table exists." Counterexample witnesses get paraphrased and lost.

Fix:
- The workspace is a harness-owned typed store. The agent appends to it through typed tool calls.
- The context window shows a rendered summary.
- Facts are immutable once checked.

Test: a fixture where move 1 produces a counterexample witness and move 3 needs it. The witness must survive byte-identically and appear in move 3's rendered context.

**12. Non-Stationary First-Move Credit [S: F11, F18]**

How it fails: the inverse-propensity refit estimates the value of the first move under the continuation policy. But the continuation (moves 2 to 4) is chosen by the same router, and that router is being refit. The estimand drifts each version. Shrinking toward the historical prior also smuggles history back in.

Fix: post-v1 only.
- Freeze a uniform continuation policy for all refit data.
- Estimate per (router version, `card_sha`).
- The prior is uniform, never historical.

Test: a simulation with equal cards and a continuation that changes between versions. The refit must certify no difference at its stated error rate.

**13. Selective Grading Holes [N]**

How it fails: two holes in ARCHITECTURE's outcome scheme.
- `unrated` attempts are excluded from learning. If ungradeable attempts are more common for some cards, for example analogy on external tasks, the denominator is biased.
- `partial` ("an intermediate artifact passed") rewards producing cheap checkable intermediates, a Goodhart target (X3 again).

Fix:
- Report the unrated rate per card as an outcome in its own right. Analyze with unrated counted as fail and as missing, and require the result to hold under both.
- Drop `partial` from any endpoint.

Test: a simulated card with no true effect and a higher unrated rate must not appear to win under the locked analysis.

**14. Invention Roll Returns [S: F20]**

How it fails: ARCHITECTURE step 5 lets a 0.1 roll compose recipes in production, and the Evaluator promotes recipes seen on 3 problems at α 0.01 with a cap. This is the flooding and promotion problem F20 cut. Its candidates are retrievable in production, because they execute in the live loop.

Fix: delete step 5 from the runtime. Recipe composition exists only as an offline, batch-frozen experiment.

Test: the manifest CI from Flaw 1 fails if `candidate_recipe` is ever non-null in a production attempt record.

**15. Free-Text Dead Ends [S: F15]**

How it fails: `dead_ends` (one line each) sits in the state note and steers every later move in the attempt. `ruled_out` is free text in the log. This is the overgeneralization channel F15 closed.

Fix: use the scoped witness tuple `(claim, assumptions, world_version, witness, strength)`, stored by the harness. Only exact-scope matches are shown as blocks; everything else is shown as advisory.

Test: F15's original test, run against the ARCHITECTURE loop rather than a spec.

**16. Analogy Merge Drops the Dictionary [S: F27]**

How it fails: unify-two-fields was merged into analogy a priori. The 6-field card format has no slot for an executable dictionary, and no harness commutation check exists in the Referee spec. Poetic analogies pass as artifacts.

Fix:
- Add `artifact: dictionary` with harness-sampled commutation checks, as Loop 1 specified.
- Undo the a priori merge pending D7 evidence.

Test: the constant-map fake and the dictionary-only fake must fail non-degeneracy.

**17. Question Artifact Resurrected [S: F29]**

How it fails: `target_artifact_type` includes "question", and the handoff delivers "the strongest ungrounded question." No usefulness test exists. F29 cut question claims.

Fix: remove "question" from the admissible types until the finite-world question-usefulness assay exists. The no-artifact terminal state is `no_artifact`.

Test: schema validation rejects `type: question` in v1 attempt records.

**18. Phantom Loop 2 [M: provenance]**

How it fails: DIRECTION-V2 asserts that Loop 2 "finished with one model voice" with 14 flaws, and cites `panel/loop2-synthesis.md`. That file predates or replaces this review. The design text therefore claims incorporation of findings that this panel has not produced. Readers cannot tell which fixes respond to which flaw.

Fix: every design change carries a flaw id and the review file it came from. Any DIRECTION text referencing a review that is not in the repository at the cited hash fails CI.

Test: a link checker over flaw ids and review files, with hash pinning.

### T3: local damage

**19. Difficulty Not Calibrated [M]**

How it fails: the endpoint is binary, with one submission per episode. If the control's qualification rate is near 0 or near 1, no affordable n resolves the margin. The pilot prices the spend, but nothing targets the difficulty.

Fix: tune the generator parameters on a disjoint calibration set, using a third model (not the evaluated model), so the expected control rate is 0.3 to 0.6. Freeze the parameters before the pilot.

Test: the pilot's control rate falls inside the band. Otherwise the confirmation run does not start.

**20. One Draw per Task [M]**

How it fails: the pairing is on tasks, but sampling variance at temperature above 0 is not separated from task variance. With one episode per arm per task, sampling noise gets attributed to arm differences.

Fix: at least 2 episodes per arm per task, with a mixed model using task as a random effect and generator family as the cluster.

Test: the analysis reports within-task variance. The power simulation uses the pilot's measured within-task and between-task components.

**21. Silent Endpoint Switch [N]**

How it fails: D1's synthesis was "count of distinct qualifying artifacts." DIRECTION-V2 switched to a binary single submission without recording the change. The switch is defensible, but undocumented supersession is exactly what the manifest exists to prevent.

Fix: add a manifest row: "D1 superseded: binary single-submission for v1; count endpoint deferred with X6 portfolio."

Test: covered by the manifest CI in Flaw 1.

**22. Archive Pointers in Cards [S: F8, minor]**

How it fails: the `sources` field ("one line of archive pointers") puts famous names, such as Cantor or Galois, into runtime context. That cues pretraining recall.

Fix: strip `sources` from the runtime render and keep it in the archive copy of the card.

Test: the rendered card contains no proper nouns from the ledger name list.

---

## 2. The open disagreements D1 to D7

**D1 (endpoint): the synthesis is right on the filters but stale.**
- Neon is right to reject Opus's two filters. The K=64 baseline-novelty filter is a stochastic moving target. The paired control arm already does its job properly: novelty relative to what the agent would produce anyway is exactly the card-minus-control difference.
- Astra's count endpoint invites splitting one insight into five near-duplicate artifacts.
- The binary single-submission endpoint DIRECTION-V2 actually adopted is better for v1, but it has to be recorded (Flaw 21).
- **Position:** binary for v1, plus Flaw 2's admissibility decomposition.

**D2 (scope): the synthesis is right about one assay and wrong about attribution.**
- Staging one card is correct for cost.
- It is wrong that a one-card null is "attributable to one cause." Without Flaws 3 and 7 a pass is not attributable either.
- Opus and Neon's real point stands: a one-card null retires a card, not the thesis, so the library can survive forever on rewrites.
- **Position:** one assay, but four arms (control, name-only, placebo card, card). Add a library kill rule: if the first two independently authored cards both fail against placebo with adequate precision, the multi-card library thesis is retired, not rewritten.

**D3 (router): the synthesis is right, and it is violated.**
- The frozen router is correct.
- The settlement is meaningless while ARCHITECTURE ships exploration and refits.
- Opus's post-win design (Thompson sampling) also conflicts with ARCHITECTURE's fixed-propensity inverse-propensity scheme. Thompson propensities are random and must be logged per decision, or computed by Monte Carlo.
- **Position:** frozen uniform in v1, enforced by Flaw 1's CI. After a win, use a fixed-propensity epsilon design over a frozen uniform continuation (Flaw 12), not Thompson, because the clean estimand matters more than regret at this scale.

**D4 (Yang-Mills): the synthesis is acceptable, but cut it entirely.**
- An "aspiration" entry in reference material has zero benefit and nonzero cost, because it invites future claims.
- Astra's "labeled illustration" adds nothing an engine example cannot.
- **Position:** delete it from the repository except as a sentence in the claims table's out-of-scope list. Low stakes, so this should not consume more panel time.

**D5 (probes): the synthesis is right, but it is aimed at the wrong question.**
- In v1 there is one card and no gating, so probe-gating is moot.
- The live probe issue is Flaw 5: probes as a grader leak.
- Neon's 25 percent deep-shot reserve is a fix for a probe-gated router that does not exist yet.
- **Position:** defer probe gating entirely. In v1, probes are exploration-service scripts with cost charged to the episode budget and logged.

**D6 (promotion statistics): the synthesis is right.**
- Benjamini-Hochberg controls the expected false-discovery proportion among promoted candidates. A production router needs a bound on the probability of any false promotion per release, because one bad card degrades every routed episode.
- Neon's niche-dominance gate is still worth keeping as a necessary condition alongside full-process control.
- ARCHITECTURE's "α 0.01 per candidate with a cap" is not full-process control unless the cap and alpha are set so that cap × 0.01 is at or below the release target. Make that explicit.

**D7 (merging): the synthesis is right in principle, unbuildable in practice, and already violated.**
- Two-one-sided equivalence tests on binary outcomes need large n. At engine scale nothing will ever certify as equivalent, so nothing merges.
- Meanwhile ARCHITECTURE applied two merges with no evidence at all.
- **Position:** replace it with portfolio ablation. Drop card X from the frozen uniform deck and test non-inferiority of portfolio performance at a preregistered margin, for example −2 points. Non-inferior means X is cut or merged.
  - This tests marginal coverage directly with one comparison.
  - It is cheaper than pairwise equivalence.
  - It answers the question that matters.
- Undo the two a priori merges until the ablation runs.

---

## 3. Conceded closed

These Loop 1 flaws are closed, as long as DIRECTION-V2 rather than ARCHITECTURE governs:

| Flaw | Closed by |
|---|---|
| F2 | Naming rule cut |
| F3 | Behavior-scored on hand-sorted fixtures (assuming the fixture pack includes the two-encodings case) |
| F14 | Mechanical failure codes |
| F22 | Run manifest and offline rescore |
| F24 | Science expansion frozen |
| F25 | Routing and reference split |
| F26 | State machine and terminal outcomes |
| F30 | Yang-Mills out of the runtime and the claims |
| X5 | Moot in v1: no adjudicators on the engine assay |
| X6 | Explicitly deferred |

F5, F6, F12, and F17 are closed in DIRECTION-V2 only. They reopen the moment ARCHITECTURE.md is built, which is why Flaw 1 ranks first.
