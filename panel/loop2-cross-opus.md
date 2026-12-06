Re-run after OpenRouter credits were restored (the earlier Loop 2 cross-examination calls failed with HTTP 402; this replaces that failure record).

# Loop 2 Cross-Examination (Opus 5.5)

**Conventions.** Each entry below is one merged cluster with a **K-id**. It lists its source ids:
- **A#**: Astra's ranked flaws. **A-P** is Astra's preamble on the 220 attempts.
- **O#**: Opus's numbered flaws. **O-D#** is Opus's position on disagreement D#.
- **N-S#, N-G#, N-M#**: Neon's survived, new, and missed flaws. **N-D#** is Neon's position on D#.

Each cluster gets one verdict: **ACCEPT**, **REJECT**, **PARTIAL** (the problem is accepted but the proposed fix is not), or **DEFER** (the problem is real but has no bearing on v1). Each verdict carries its reason in one or two sentences. Contradictions between hunts are flagged inline as **⚔** with the side I take.

**A premise conflict that governs everything below.** Astra explicitly declined to treat the old repo documents as evidence against the agreed fixes. Opus and Neon treat ARCHITECTURE.md as a live, competing specification. Both positions are partly right:
- Astra is right that an old document does not show a fix fails.
- Opus and Neon are right that an unretired document is a live build risk, because nothing yet decides which document the build follows.

I resolve this by accepting the spec-authority flaw once (K1). The resurrections that exist only in ARCHITECTURE (K2–K8) are accepted as **deletion rows in K1's manifest**, not as evidence that the Loop 1 fixes failed.

---

## A. Spec authority and the ARCHITECTURE.md resurrections

**K1. Two Constitutions / no authoritative manifest.** Sources: O1, N-G7, A14, O18, and the documentation half of O21.
- **ACCEPT.** Every hunt independently found that no single artifact decides what gets built. This is the precondition for every other fix being real.
- A14 adds bookkeeping errors: nine announced X-flaws but eight listed, a wrong F17→F19 pointer, and D3 listed as both open and settled.
- O18 adds that DIRECTION cites a review file that may not exist at the cited hash.
- **⚔ N-G7 versus O1/A14 on what to import from ARCHITECTURE.** Neon wants to import ARCHITECTURE's multi-move loop and in-loop public probes. Opus and Astra want ARCHITECTURE archived. **I side with archiving and importing nothing into v1.** Each import would need its own manifest row and test, which A2 shows we cannot afford before the first observation.
- **Fixes I accept:** O1's allowlist CI, including the planted-constant failure test, and A14's requirement-ID manifest with supersession status. O18's hash-pinned link check is an S-cost addition.
- **One caveat:** O1's grep lint for strings like `explore` and `invent` will produce false positives in archive and test paths. Scope it to runtime-loadable paths only.

**K2. Self-tagged state.** Sources: O10, N-S1.
- **ACCEPT.** The agent tagging S1–S8 with self-chosen quotes is LLM classification, which F13 banned.
- In v1 there is no router (A2), so the v1 fix is simple deletion.
- For post-v1 I accept N-S1's restriction to structural predicates: semantic states like `resemblance` cannot be computed and must not be used as routing keys.
- O10's offline-recompute test and N-S1's paraphrase-invariance test are complementary. Keep both.

**K3. Lossy 200-word prose state note.** Sources: O11, N-G3.
- **ACCEPT.** The rewritten note destroys exact witnesses. The typed, harness-owned append store is already the F18 fix.
- O11's byte-identical witness test is the cleaner of the two tests. N-G3's 2,500-token pin budget is a parameter, not a flaw.

**K4. Invention roll returns (Step 5).** Sources: O14, N-S7.
- **ACCEPT.** This is a direct F20 violation.
- Delete it from the runtime. O14's `candidate_recipe` non-null CI check is a sufficient test.
- N-S7's restoration condition ("≥3 static cards beat control") belongs to K26's lifecycle, not to v1.

**K5. Free-text dead ends and `ruled_out`.** Sources: O15, N-S2.
- **ACCEPT.** These are identical findings, and the scoped witness tuple is the agreed fix.
- N-S2's test (a seeded global witness must not block a narrowed invariant) is the better test because it is behavioral.

**K6. A priori merges and unscorable cards in the deck.** Sources: O16, N-S6.
- **ACCEPT.** The merges violate F16. Keeping `thought-experiment` and `diagonal` in the deck violates F4.
- O16 adds that the analogy merge loses the executable-dictionary artifact.
- In v1 the deck has one card, so the fix is deletion from runtime and a backlog entry.
- N-S6's scorability-row lint is the right gate when a deck is restored.

**K7. Question artifact resurrected.** Source: O17.
- **ACCEPT.** This violates F29. Schema rejection of `type: question` costs S.
- Neon conceded F29 as closed, which is true only under DIRECTION. This entry is the ARCHITECTURE-side gap.

**K8. `flat_if` aborts bias toward shallow moves.** Source: N-G8.
- **DEFER (accept the problem, post-v1).** With one card and no chain, nothing aborts mid-chain in v1.
- When chains return, N-G8's "flat means zero workspace delta" rule is the right definition. It depends on K3's typed workspace to be computable.

---

## B. Instrument and endpoint

**K9. Treatment and endpoint miss each other; discovery reduced to feature engineering.** Sources: A1, N-S4, and the amortization half of N-G6.
- **ACCEPT A1.**
- **PARTIAL on N-S4/N-G6.** All three agree the answer-checking contracts do not measure representation utility. A1 is the only executable repair: a fixed consumer, a representation versus identity comparison, decoding charged, and validation on hand-built fixtures first.
- N-S4 is right that the claim must be labelled "representation utility for this consumer," not "discovery." A1's closing wording already does this, so I take N-S4 as a **claim-scope** constraint.
- **Reject for v1** Neon's conjecture/extremal second contract. It doubles the L-cost item before the first contract is validated.
- **Accept into A1's contract** N-G6's amortization of decoding cost over a declared family of query instances. Without it, a charged-decoding rule systematically penalizes high-setup transforms. Keep this to one contract parameter, not a second track.

**K10. Yield has no stable unit; the endpoint switched silently.** Sources: A6, O-D1, O21, N-D1.
- **ACCEPT A6's binary per-episode endpoint**, with a locked reference state at episode start and no "distinct discoveries" wording.
- O21's point that the switch from count to binary was never recorded belongs in K1's manifest.
- **⚔ N-D1 (max-utility continuous) versus A6/O-D1 (binary).** N-D1 attacks the count endpoint, which DIRECTION-V2 had already dropped, so half of it is stale.
- Its live residue is that a binary endpoint discards the magnitude of utility. **I side with binary primary plus raw utility as a locked secondary**, which A7 already requires.
- A continuous primary would be dominated by tail variance at pilot n, and no hunt specified its noise model.
- **Accept O-D1's admissibility decomposition** (see K11).

**K11. Treatment not identified; control not competent; format-compliance confound; unmatched test-time compute.** Sources: A3, O2, N-M5, plus A-P on the prototype.
- **ACCEPT.** All three hunts converge here.
  - **A3:** the arms must differ in one declared slot only, and no arm may call the white-box solver.
  - **O2:** the control must receive the identical artifact contract and template. Otherwise the card wins on admissibility.
  - **N-M5:** thinking tokens must sit inside the same resource envelope.
- **Accept O2's split reporting:** admissibility rate separately from qualification-given-admissible.
- **Reject O2's fixed 5-point confound threshold as arbitrary.** Preregister the threshold from pilot variance instead.
- **Reject N-M5's "<15% unprompted-move rate" card-selection rule for v1.** Blind trace-coding of move use is itself an unvalidated classifier, in the same family as K2.

**K12. Firewall inverted by build order.** Sources: O4, and the authorship half of A3.
- **ACCEPT.** O4 catches a defect in Astra's own build order too: Astra builds the instrument in step 2 before any blind card authoring.
- The fix is a card and control hash-committed before the first assay commit, or authored by a session with logged zero access to `engine/`.
- **⚔ Overlap audit.** O4 uses n-gram and embedding overlap as a test. A3 uses overlap only as a warning, because it cannot detect conceptual leakage. **I side with A3.** O4's "null band from unrelated assays" passes a card that encodes the generator's concept in new words.
- Accept equal, logged authoring time for the control (X2) as a record, not as proof of competence. A3's blind-reviewer rejection of straw controls is the competence test.

**K13. Move attribution arms: placebo structure, name-only cue, compliance tax.** Sources: O3, O7, N-M3.
- **ACCEPT the problem; DEFER the arms to `conditional_on_claim`.** A two-arm win shows "this card beats this control." It does not show that the move, rather than scaffolding or the cue, does the work. N-M3's compliance tax is the opposite failure, where structure hurts, and the same comparisons detect it.
- **⚔ O-D2 (four arms in v1) versus A2/A5 (one card, one control, priced power).** Four arms roughly double the episodes for a fixed per-contrast precision on an already rare binary bit.
- **I side with Astra for the primary run**, with one binding rule: the claim text may say only "card > control." Any "the move helps" or "the card format is necessary" claim requires O3/O7's arms.
- N-M3's "escape hatch" is card-authoring guidance. It goes into the frozen card if the blind author chooses it, and needs no infrastructure.

**K14. Sterile cards / structural exemplars.** Source: N-G2.
- **REJECT for v1; DEFER as a later A/B arm.** Synthetic exemplars in the treatment reopen the generator-leak channel that K12 closes. Neon's own audit test is the n-gram overlap that A3 shows is insufficient.
- The concern that sterile cards could produce a false null is legitimate. It is addressed by A5 (pricing a null) and by restricting claims to the tested card, not the hypothesis.

**K15. Population: one family cannot support family-level claims; replication structure.** Sources: A4, O20, the two-family half of N-D2.
- **ACCEPT A4.** The v1 population is fresh draws from one fixed generator version, with no family-general interval.
- **PARTIAL on O20.** O20 says single draws let sampling noise "get attributed to arm differences." That is wrong: under paired randomization, within-task noise enters the error term, not the bias.
- Within-task replicates are optional and usually cost more per unit of precision than additional tasks. A4's rule that replicates must not inflate the task count is the correct guard.
- O20's "generator family as cluster" with one family is unestimable and contradicts A4.
- **⚔ N-D2's two families in v1.** I side with A4: a second family is a second instrument requiring its own K9 validation.

**K16. Power, difficulty, and the worth-building decision are disconnected.** Sources: A5, O19.
- **ACCEPT.**
  - **A5:** a minimum worthwhile absolute gain, a spend cap, a `do_not_launch` simulation output, and an `unresolved` branch that unlocks nothing.
  - **O19:** tune difficulty so the control rate falls in roughly 0.3–0.6, using a different model on disjoint calibration draws.
- These are complementary. Calibration feeds the power simulation.
- **One caveat on O19:** a calibrating model weaker or stronger than the evaluated model may miss the band. A5's pilot gate catches this, so keep O19's gate as A5's precondition.

**K17. Finite hidden tests are unreliable labels.** Source: A7.
- **ACCEPT.** Unique and important. Secrecy (X3/X8) does not give measurement precision.
- Exhaustive scoring in small worlds, paired hidden draws across arms, and boundary-fixture misclassification tolerance are all testable as specified.

**K18. An independent oracle can implement the wrong question; verdict storage is lossy.** Source: A8.
- **ACCEPT.** Differential testing catches implementation bugs, not shared misreadings of the contract.
- Witness cases written in observable terms, raw typed verdicts as primary data, and whole-version invalidation on a checker fault are all well-defined.
- This **contradicts Opus's concession that F3 is closed.** I side with Astra that F3 survives in this narrower form.

**K19. Consumer lock-in.** Sources: the consumer half of O6, the multi-consumer half of N-G6, and the X7 part of A11.
- **PARTIAL.** A representation tuned to one consumer's bias is a real risk.
- **⚔ O6 (two consumers required, benefit on both) versus A1 (two consumers only if claiming robustness).** I side with A1 plus scoped claims: one consumer in v1, and the claim names it.
- O6's test, "a consumer-A-tuned encoding must fail on B," is not guaranteed true (A11). Report consumer-specific effects instead.

**K20. DSL ontology leak / grammar-only baseline.** Sources: the grammar half of O6, N-S8, and the X4 part of A9 and A11.
- **ACCEPT the problem; take Astra's side on the fix.** All three treat the risk of planting syntax in the task as fatal if it happens. Astra builds it in as a stop condition in build step 2.
- **⚔ N-S8 (bounded Python in v1) versus A9 (defer sandboxed executables as a new platform, L).** I side with Astra: a bounded DSL plus O6's grammar-only enumerator at matched compute.
  - Python does not remove the leak. It moves it into the consumer's interface.
  - Python also makes the grammar-only baseline nearly vacuous, because random AST search rarely compiles anything useful, so N-S8's own "<5%" test passes trivially.
- Per A11, a failure of the enumerator means "the enumerator is weak," not "the grammar is clean." Use the result as a necessary audit, not a certificate.

---

## C. Isolation, budget, and tests

**K21. In-loop Referee or traces leak qualification.** Sources: A9, O5, N-S5.
- **ACCEPT.** This is a three-way convergence: exploration and qualification state must be partitioned, with qualification called once after the submission lock.
- **⚔ Test form.** O5 and N-S5 use X8's literal byte equality, including probe output. A9 notes this is untestable against live, nondeterministic providers.
- **I side with A9:** run the noninterference test on a replayed model and tool tape, run capability-denial tests on live interfaces, and keep hash commitments on the evaluator side.
- N-S5's JSONL-versus-SQLite point is a K1 deletion row.

**K22. Equal budget and ITT leave degrees of freedom; selective grading holes.** Sources: A10, O13.
- **ACCEPT.** This covers a resource vector with a tariff, an arm-blind incident policy, and refusal scored as zero.
- O13 adds `unrated`-as-outcome, analyzed both ways, and dropping `partial` from every endpoint.
- N-M5's thinking-token charge (K11) is the same envelope.

**K23. Proposed acceptance tests cannot prove their fixes.** Source: A11.
- **ACCEPT.** This applies to Opus's and Neon's hunts at least as much as to Loop 1. Section 4 below applies it.

**K24. Prototype result mislabeled.** Source: A-P.
- **ACCEPT.** The 0.94 versus 0.22 figure is a gap between two white-box strategies. Relabel it a solver control and keep it as a regression fixture.
- Neither Opus nor Neon engaged the prototype at all. See section 4.

---

## D. Scope, sequencing, and post-v1 machinery

**K25. No executable critical path; specification overload.** Source: A2.
- **ACCEPT.** This is the single most important v1 decision. It needs the states `harness_ready`, `experiment_eligible`, `claim_supported`, and `deployable`, and a dry run with zero prior wins and no router.
- **⚔ Neon contradicts it across N-G1, N-G5, N-M1, N-S3, N-D2, and N-D3**, which together would put a multi-move loop, a workbench, a 3-card triad, two families, and gated routing into v1.
- **I side with Astra.** Each Neon addition is a plausible generative improvement, but none has a validated instrument to show it improves anything. Adding them first guarantees that the first informative observation never arrives.

**K26. Routing, promotion, merging lifecycle, and multi-move credit.** Sources: A13, O-D6, O-D7, N-D6, N-D7, O12, N-S3, and the D3 parts of O and N.
- **ACCEPT the cut from v1.** All three agree there is no learned router in v1.
- **⚔ D6.** O-D6 wants full-process (FWER-style) release control. N-D6 wants a BH screen, a canary tier, and replication.
  - These are reconcilable. Neon's funnel is acceptable *if the replication stage carries the release error budget* that A13 and O-D6 demand.
  - N-D6's "FWER drives power to zero" holds only if every screening candidate is FWER-gated, which nobody proposed.
  - **Ruling:** the release gate controls a declared release error budget. Screening may use FDR. The canary tier's routed traffic counts as a release.
- **⚔ D7.** O-D7 and N-D7 both replace pairwise equivalence with leave-one-out portfolio ablation, a near-identical independent convergence. A13 does not specify merging.
  - **I accept the ablation framing as the post-v1 rule.** Pairwise TOST at engine-scale n never certifies anything, so nothing would ever merge.
- **O12:** a non-stationary continuation policy corrupts first-move credit. Accept: freeze a uniform continuation and use a uniform prior, never a historical one.
- **N-S3 (keep a 2–3 move horizon in early tests): REJECT for v1.** Its attribution test (enabling versus synthesis credit) is a research problem, not an acceptance test.
- **O-D3 (fixed-propensity epsilon over Thompson): accept for the post-win design.** Propensity logging is simpler and the estimand is cleaner.

**K27. Rewrite treadmill; library kill rule.** Sources: O8, O-D2's kill rule, and the repeated-challenge point in A13.
- **ACCEPT.** Rewriting the card after each null and re-running at the same alpha inflates error at the process level.
- A rewrite budget with alpha spending, firewall-authored rewrites, and the rule "two independently authored cards fail against placebo → retire the library thesis" are all cheap and testable by simulation.
- This is the only falsification rule for the thesis itself that any hunt proposed.

**K28. The "right moment" is never tested; precondition-gated routing.** Sources: O9, N-G4, N-D3.
- **DEFER (accept the problem, post-v1).** O9 is right that a start-of-episode card says nothing about triggers.
- The timing experiment (trigger versus random matched step versus start) is the correct gate before any router work.
- N-G4/N-D3 precondition gating is accepted for the post-v1 router, with propensities logged within eligible sets. It is moot in v1 because there is one card and no routing.
- **Neon's framing is wrong in one respect:** N-G4 claims DIRECTION-V2 forces uniform random card use. With one card, nothing is sampled.

**K29. Probes.** Sources: A12, O-D5, N-D5.
- **ACCEPT the cut from v1.** Astra and Opus agree.
- **⚔ N-D5's 20–25% deep-shot reserve.** This is Neon's own Loop 1 position re-argued. It assumes a probe-gated router that v1 does not have.
- **Reject for v1.** When restored, test it as A12 specifies: randomize whole probe-policy episodes, with no fixed entitlement.

**K30. One-shot submission and no exploratory workbench.** Sources: N-G1, N-M1.
- **PARTIAL.** Neon misreads DIRECTION: "submit once" constrains *qualification calls*, not exploration.
- The real point is that the v1 harness must define the tool set. If both arms lack computation, small-cases-style work becomes arithmetic hallucination, and a null means nothing.
- **Accept** a metered public-instance sandbox for both arms, wired through K21's exploration service and charged under K22.
- **Reject** N-G1's ablation as a v1 requirement. Its test ("significantly higher pass rate") is an outcome, not an acceptance test.

**K31. Catalyst move starved by a cold start.** Source: N-G5.
- **ACCEPT, cheaply.** A fixed, harness-computed warm-up (for example an observation table) shared verbatim by both arms before branching costs S.
- It removes a plausible false-null mechanism without adding a second card.
- Prefer it over Neon's "2-move sequence" alternative, which reintroduces K26's credit problems.

**K32. Active-query versus passive-observation interface.** Source: N-M4.
- **PARTIAL.** The v1 task ABI must declare which interface it uses, because "original observations" in A1's consumer contract depends on it. Declaring the tier costs S.
- **Defer** building Tier 2 active-query worlds, and defer the information-gain test.

**K33. Branch-and-cull search.** Source: N-M2.
- **REJECT as a flaw.** This is a feature proposal, and its test is a performance claim.
- At most it is a future arm under K25's `conditional_on_claim` status.

**K34. No cross-episode abstraction accumulation.** Source: N-M6.
- **REJECT for this loop.** Router learning is already cut. Proposing a library-learning subsystem is scope expansion that contradicts the F24 freeze, which Neon itself conceded.

**K35. Archive pointers in rendered cards.** Source: O22.
- **ACCEPT.** This is a minor residual F8 leak. Strip `sources` at render time, and test that the rendered card contains no ledger proper nouns.
- It also contradicts Neon's concession that F8 is fully closed.

**K36. Yang–Mills and the frontier bridge.** Sources: O-D4, N-D4, Astra's closing note.
- **ACCEPT "Yang–Mills out of the runtime and claims"** as consensus.
- **REJECT N-D4's Frontier Conjecture Bridge.** It replaces one ungrounded ambition with another before any instrument exists.
- O-D4's "a sentence in the out-of-scope list" is the cheapest compliant form.

---

## 1. Distinct flaw count after merging

**36 clusters (K1–K36).** Of these:
- **24 ACCEPT:** K1–K7, K9 (taking A1), K10–K12, K15–K18, K20–K27, K31, K35.
- **6 PARTIAL:** K19, K30, K32, K36, and the Neon halves of K9 and K15.
- **3 DEFER (problem accepted, post-v1):** K8, K13 (the arms), K28.
- **4 REJECT:** K14, K33, K34, and the frontier-bridge half of K36.

Counting rules:
- **K36** is split: Yang–Mills removal ACCEPT, bridge REJECT.
- **K9** and **K15** are ACCEPT on Astra's formulation and PARTIAL on Neon's add-ons.
- The **ARCHITECTURE deletion rows K2–K8** are counted as separate flaws because each has a distinct test. If a synthesis counts them as K1 sub-items instead, the total is **29**.

## 2. Flaws I believe all three models accept

1. **K1:** one authoritative manifest, with ARCHITECTURE.md retired or projected from it.
2. **K21:** strict separation of the exploration and qualification services; no hidden-instance feedback before the lock.
3. **K11:** a competent, envelope-matched control that differs from the treatment in one declared slot. This includes the identical artifact contract (O2) and thinking tokens inside the budget (N-M5).
4. **K20:** syntax planted in the assay is a stop condition, and a grammar-only baseline is required. The disagreement is only about the artifact language.
5. **K4, K5, K6, K2:** no invention roll, no free-text dead ends, no a priori merges, and no self-tagged routing state in the runtime.
6. **K26 (v1 part):** no learned, adaptive, or promoting router in v1.
7. **K10 (negative part):** the synthesis's "count of distinct artifacts" endpoint is wrong. All three replace it.
8. **K36 (YM part):** Yang–Mills stays out of the runtime and claims.
9. **K9 (problem part):** the answer-checking contracts do not measure representation utility.

Astra does not explicitly endorse K2–K6 because it did not attack ARCHITECTURE. Its A2 rule ("no router, probe policy, … learning database imported") and A14 entail them.

## 3. Disagreements that remain open

1. **v1 scope (K25 versus Neon's G1, G5, M1, S3, D2, D3).** Astra and I hold to minimal one card, one control. Neon wants a generative pipeline. I have conceded only K30's sandbox and K31's warm-up.
2. **Number of arms (K13).** Opus wants four arms in v1. Astra and I want two arms with scoped claims, with placebo and name-only arms conditional on any "the move helps" claim. This is unresolved until A5's power simulation shows whether four arms are affordable.
3. **Artifact language (K20).** A bounded DSL (Astra and Opus) versus bounded Python (Neon).
4. **Consumers (K19).** One consumer with a scoped claim (Astra) versus two required (Opus, Neon).
5. **Endpoint shape (K10).** Binary (Astra, Opus) versus max-utility (Neon).
6. **Release statistics (K26/D6).** Process-level control (Opus, Astra) versus a canary funnel (Neon). The reconciliation I propose is untested by its proponents.
7. **Probe reserve (K29).** Cut (Astra, Opus) versus a protected deep-shot budget (Neon).
8. **Router form after v1 (K28).** Uniform (Opus) versus precondition-gated (Neon). I lean gated, with logged propensities.
9. **Card exemplars (K14).** Sterile cards versus synthetic exemplars. I reject exemplars for v1. Neon has not conceded.
10. **Status of Loop 1 concessions.**
    - Opus says F3 is closed; Astra (A8) says it survived.
    - Neon says F8 is closed, while O22 shows a leak and Neon's own G2 proposal reopens one.
    - Neon says F21 is closed; Astra (A4) says author- and mechanism-disjoint confirmation may be impossible.
    These concessions conflict and must not be counted as consensus.
11. **Overlap auditing (K12).** Opus uses it as a test; Astra uses it only as a warning.

## 4. Flaws in the hunts themselves

- **Double-counting.**
  - Opus spends about nine entries (O10–O17, much of O5) on resurrections that are all "ARCHITECTURE still says X." Neon spends about seven (S1, S2, S5, S6, S7, G3, G8) on the same.
  - Both also restate K1 itself: O1, O18, and O21 for Opus; G7 for Neon.
  - Any synthesis that counts acceptances per hunt id will overweight K1-derived items roughly threefold.
- **Attacking a superseded state.**
  - N-D1 argues against the count endpoint that DIRECTION-V2 had already dropped.
  - N-G4 attributes uniform card forcing to DIRECTION, which has one card and nothing to sample.
  - N-G1 misreads "submit once" as "no exploration."
- **Restating Loop 1 positions.** N-D5 (the deep-shot reserve), N-D6, and N-D7 re-argue Neon's Loop 1 stances rather than attacking the fixes. O-D3 and O-D7 partly do the same for Opus.
- **Untestable or outcome-valued acceptance tests**, the exact failure mode A11 names:
  - N-G1, N-G2, N-M2, N-M4, N-M6, N-D2, and N-D6 ("recovers >3×") state hoped-for results, not pass/fail harness checks.
  - N-S3's attribution of enabling credit is unsolved methodology.
  - N-S8's "<5%" grammar test is vacuous on a Python AST.
  - O6's "must fail on consumer B" is not guaranteed true.
  - O4's embedding null band cannot detect conceptual leakage.
  - O5 and N-S5's live byte equality cannot be executed against nondeterministic providers.
  - O20 contains a statistical error: randomization does not attribute sampling noise to arm effects.
- **Arbitrary thresholds presented as tests.** O2's 5 points, O19's 0.3–0.6 band (defensible but unjustified), O8's two rewrites, and N-M5's 15%.
- **Coverage gaps.**
  - Opus and Neon ignore the prototype entirely, so only Astra (A-P) prevents the 0.94 figure being cited as evidence.
  - Astra, by design, did not inspect ARCHITECTURE, so its hunt under-reports the K2–K8 deletion rows. Its own build order also contains the firewall inversion that O4 found.
- **Scope inflation in a flaw hunt.** Neon's section 3 (M1–M6) is mostly feature proposals: workbench, branching, active query, abstraction library. Only M3 and M5 identify ways the current design could produce a wrong answer.
