## Design principle: check the implication the move is supposed to support

The unit of work should be a **scoped implication**, not “a move toward Yang–Mills.” For example: *under boundary conditions B, in physical sector S, certificate C gives a lower bound on the first excitation above the whole ground space*. A checker can reject that implication with one admissible counterexample. A pass on six lattices establishes six instances, not the implication.

Keep a root specification for each target group. It should distinguish construction of a nontrivial continuum theory, its axioms, identification of physical states and observables, and the spectral assertion. In particular, a decay estimate for one observable can miss a lighter state to which it does not couple. The root is useful for asking **what bridge is missing** from a result; it has no numerical score. The 45 pieces are an initial research agenda, not a decomposition known to imply the root.

## Runtime: keep the existing components

| Component | Change |
|---|---|
| Move Deck | Keep a small deck. Give each card typed inputs, a legal output and a stopping test. Useful cards include “resolve a degenerate sector,” “change variables and supply an inverse or error bound,” “derive a uniform estimate,” “construct a counterexample,” and “factor a failed certificate into sublemmas.” A card can emit a new mathematical object, not just select another card. |
| Router | Filter for compatible hypotheses, available checker and required obstruction receipts. In ordinary graded work use 50% matched comparisons, 25% unfinished promising chains and 25% randomized exploration among eligible tasks initially. Log selection probabilities. Reserve search slots separately; do not rank ungradeable ideas by simulated proof likelihood. Freeze the router within an experiment. |
| Agent loop | Read a task, relevant failures and a resource budget; commit a prediction or certificate schema; construct the artifact; submit it once to the referee. Debugging after a verdict is a new attempt. On failure, ask for the smallest failed obligation or a witness, not just another move. |
| Referee | Versioned, isolated validators for exact identities, certified spectral intervals, proof objects and benchmark predictions. Check gauge constraints, units, boundary conditions and theorem hypotheses as part of the interface. Return `pass / refuted / inconclusive / invalid`, the precise predicate tested, and an evidence hash. A timeout is not a refutation. |
| Attempt Log | Append task and parent-artifact IDs, arm, randomization probability, seeds, input and checker versions, budget and actual cost, obstruction receipts, precommitment, artifact, verdict, and witness. Include aborted and null attempts. Corrections supersede entries; nothing disappears. |
| Offline Evaluator | Use only referee-graded outcomes for learning. Produce scope-specific reliability and branch-comparison reports, not a universal move ranking. Do not update on prose, archive frequency, or guesses about proof quality. |
| Archive | Historical arguments stay offline. A curator can extract a typed benchmark, hypothesis or card into a new release after validation. The agent sees the released object, not the archive or a held-out solution. Historical silence supplies no negative examples. |

## Evidence ladder

| Rung | What a pass means |
|---|---|
| 0 | An identity, spectrum or witness is certified on a named small instance. |
| 1 | A structured finite task passes: e.g., a sector decomposition with multiplicities and spectrum matching on a specified suite. Truncation remains part of the statement. |
| 2 | A frozen predictor or error envelope passes a blind finite scaling challenge. **Empirical**, even when every test value is exact. |
| 3 | A stated mathematical implication is certified, for example a uniform bound on a restricted family or a theorem application on neighboring proved ground. Require a kernel-checked proof, an exact symbolic certificate with a sound validator, or a prevalidated theorem interface with checked hypotheses. Reading a paper is not a runtime checker. |
| 4 | The target statement. No verdict, promotion or reward. |

A label attaches to `(card version, artifact, predicate, scope, checker version)`. Display the highest valid rung **for that scope**, alongside evidence type. Rung 3 in a scalar theory does not subsume rung 1 in SU(2). New passes add labels. A checker bug quarantines dependent labels pending replay; an admissible counterexample retracts a universal label and triggers a dependency audit. Failure on a larger case preserves the smaller result and blocks the extension. Do not assign a card a permanent personal best.

## Inventory and slow formalization

Use this record, including for each of the imported 45 entries:

```text
id, revision, parent, root_obligation, plain_question,
typed_statement_or_null, quantifiers, model/group/sector/BC/dimension,
regulator/truncation, physical_units, coupling_trajectory, limit_order,
assumptions, required_inputs, proposed_output, bridge_to_parent_or_null,
target_rung, checker_id/version_or_null, acceptance_predicate, budget,
dependencies, relevant_obstructions, evidence_ids, status, supersedes
```

`status = draft | ungradeable | open | split | closed | reopened | retired`. Add a piece only with a distinct missing output and a named consumer; deduplicate equivalent statements. A draft gets one bounded specification attempt before parking as ungradeable if no test can be stated. Allow a cheap interface first (types, one example, one nonexample); spend formalization effort where two representations disagree or where an artifact has a consumer.

Split at an identifiable failed obligation. Record whether children are necessary, sufficient together, or merely leads. Close a parent only under its own acceptance predicate, possibly by checking a composition of child certificates. A blind trend test closes a trend task only. Scope changes create new revisions, not easier acceptance criteria for old attempts. Reopen on invalidated evidence; retirement means redundant or abandoned, not solved. Report closures by scope and list still-missing bridges. Never subtract child closures from “45” to estimate percent complete.

## Scaling: try to break the proposed certificate

1. Freeze the sector, Hamiltonian normalization, definition of gap above the vacuum space, continuum tuning prescription and physical reference scale \(\mu\). Record how \(\mu\) is determined **independently of the gap prediction**. With a transfer matrix, for example, use \(-\log(\lambda_{\rm exc}/\lambda_0)/(a_t\mu)\), not the bare eigenvalue difference. If there is no defensible matching of scales, run a regulator study explicitly labeled as such.
2. Predeclare axes \(a\mu\) and \(L_{\rm phys}\mu\), not just number of sites. Where feasible use at least three levels on each axis, halving spacing and doubling physical length, including off-diagonal corners. Check refinement at fixed physical size, volume growth at fixed spacing, and joint paths. Track any representation cutoff as a separate axis with its own error; do not treat group or dimension changes as points on a fitted curve.
3. On development cases commit the claimed envelope. For a lower-bound method record the proposed dimensionless bound \(b\), certified reference interval \([d_-,d_+]\) if available, and certificate slack, truncation error and cost at every point. For prediction record signed residual intervals and a frozen tolerance. Seal at least one finer row and one larger-volume column, or declare the full probe infeasible. Publish missing cells; no imputation.
4. Mark **finite-stage relative to this extension** if a valid held-out witness gives \(b>d_+\), violates a required certificate hypothesis, or puts the residual interval wholly outside the envelope. Record the first violating cell and axis. A bound falling below a predeclared positive floor defeats *that floor for that method*, not the gap. Overlapping intervals, exhaustion of compute and an apparent downward slope are inconclusive. Even nine passes give no uniformity theorem: the next task is to bound the worst-case slack over the whole parameter domain.

## Obstructions and invention

An obstruction entry is

```text
id, attempted_implication, assumptions, affected_output, scope,
witness_input, expected_predicate, observed_certificate, error_bounds,
minimal_known_trigger, alternative_explanations, replay_checker,
independent_check, status, affected_task_ids, bypass_tests
```

A failed proof line first becomes a **candidate**: perhaps a lemma is missing, not false. Confirm a counterexample by deterministic replay and an independent certificate or calculation checking the witness and hypotheses. Confirm a proof bottleneck more narrowly by checking that the specified certificate cannot discharge the obligation on that input; do not infer no other proof can. Minimize the witness if possible. For the pilot, the useful record is the mismatch between local estimates and splitting within the low-energy manifold, not the arms’ failure count alone. Preserve that record; audit its sector and spectrum before generalizing it.

Before the router releases a task, query records by mathematical signature (sector, approximation, required bound, limit), not just keywords. For each matching confirmed obstruction require `exclude by checked hypothesis`, `run witness as regression`, or `target this obstruction with predicted bypass`. Unmatched tasks log the query. A verified new obstruction is a reportable result alongside a closure; reproductions do not earn novelty credit.

For invention, reverse the failed interface: *what object would have made this obligation checkable?* In the magnetic example request an effective operator on the entire low-energy subspace with a validated remainder, rather than a better local excitation estimate. Permit generated transforms, norms, block decompositions, certificate languages and auxiliary lemmas. Store a candidate as `(domain, codomain, construction, semantics, validity conditions, inverse/intertwiner or error theorem, consumer, cost, regression tests)`. Sandbox executable artifacts; a new certificate language needs an independently trusted validator, not a grader supplied by its inventor.

Keep a **provisional tool** only if it passes semantic checks, handles its triggering witness and improves a frozen consumer outcome on an unseen admissible case against a matched no-tool arm (same total budget). Keep correctness and utility as separate labels. A novel definition with no consumer stays in the search log. Reuse on a second task family is required before adding a permanent deck card; none of this proves continuum relevance.

## Long chains: compare continuations, not intermediate eloquence

Log a dependency DAG of actually consumed artifacts. A checked endpoint gives its ancestors **provenance**, not fractional success points. Unfinished chains are censored for delayed utility, not scored as losses on every step.

At selected checkpoints fork from the same pre-artifact state: randomly allocate equal-budget continuations to “artifact available” versus “baseline substitute,” with descendants regenerated and the same frozen downstream policy. Charge construction cost to the tool branch when testing end-to-end utility. Predeclare one endpoint predicate and horizon (initially up to five submissions per continuation). Compute paired differences in endpoint pass indicators and cost; aggregate over independent starting instances, giving uncertainty by paired randomization where sample size permits. Zero endpoint success on both arms gives no evidence of differential benefit. Budget exhaustion counts as no endpoint **by that horizon**, not mathematical failure. For inseparable move sequences test the bundle. On unrandomized historical paths report dependency only. The evaluator can compute all of this from attempt and fork IDs; it cannot identify the value of an early move whose payoff has never been observed.

## First 100 attempts

One attempt is one budgeted submission to a frozen task checker (possibly a vector-valued suite), or one explicitly ungraded search submission. Freeze suite hashes, tolerances, per-pair resource caps and baselines first. Use feasible small exact instances; do not budget a fictional 4D continuum checker. Allocation:

| Attempts | Rung, tasks and arms | Decision |
|---|---|---|
| 1–12 | R0: four pilot sector/coupling cases, three arms each: baseline local estimate, scripted deck, deliberately sector-blind control. Independently validate reference multiplicities and gaps. | Is the pilot witness reproducible and does the checker reject the intended error? Quarantine on disagreement. |
| 13–32 | R0–1: ten matched magnetic-branch cases, local estimator versus whole-manifold effective operator, varying coupling and boundary/sector where defined. Score splitting and remainder, not just ground energy. | Does the proposed bypass work beyond its motivating case? |
| 33–48 | R1: eight paired representation tasks across finite \(Z_3\) and explicitly truncated SU(2) instances. Direct gauge-invariant basis versus generated block transform. Check intertwining, dimensions and spectral multiplicities. | Keep semantics-preserving transforms; identify truncation-specific identities. |
| 49–66 | R2: nine matched challenges, fixed-scale extrapolator versus error-envelope strategy, on withheld finite size/coupling panels. Include a negative-control family with a known closing gap. Use matched physical axes only if justified; otherwise label regulator-only. | Which envelopes break, and can either strategy avoid a false positive on the control? |
| 67–78 | R3: six paired theorem-interface tasks on proved neighboring models, direct certificate versus generated norm/lemma; include near-miss inputs requiring rejection of an inapplicable theorem. | Can the referee check hypotheses rather than recognize a theorem name? Which bridge remains when changing model? |
| 79–98 | Four five-submission continuations: two fresh matched starts, tool available versus substitute, randomized under the fork protocol. Target a blind R1 certificate or R2 envelope fixed per pair. Count tool construction within budget. | Pilot delayed-credit measurement and audit real artifact consumption; two pairs do not train a reliable router. |
| 99–100 | Ungraded root-directed search: one attempt to state the missing uniform estimate with quantifiers, one to expose a missing reconstruction or spectral-coverage hypothesis. | Add checkable children or park the proposals. No R4 success criterion. |

If validation fails or a R3 interface cannot be built, spend its reserved slots on checker diagnosis or specification, labeled as such, not on substitute “wins.” Release development and blind results separately. The pilot’s 14 versus 13 is reason to run comparisons, not evidence for a strategy advantage.

## FAKE COUNTERS

- **Ladder as altitude is fake.** A difficult exact result for the wrong theory can be less relevant than a tiny counterexample to a needed implication. Cut global promotion; show scope and the missing bridge next to every badge.
- **The shrinking inventory as progress meter is fake.** Splitting a hard piece creates arbitrarily many easy closures. Keep obligations and composition certificates; cut the percentage and any assumption that the initial list is exhaustive.
- **Scaling as a surrogate limit checker is fake.** Even a perfect finite panel is compatible with a collapse beyond the last point or along an untested trajectory. Use panels to disqualify envelopes and design uniform estimates. My three-by-three grid is itself fake if scale matching or certified errors are unavailable: publish the missing experiment instead.
- **A failure library as a list of forbidden moves is fake.** Wrong implementations and missing hypotheses become folklore; mandatory prose acknowledgments change nothing. Require replayable witnesses and executable bypass tests. Do not ban a card outside the witnessed scope.
- **An invention quota is fake.** It rewards renaming a basis, and requiring immediate blind utility for every idea would discard definitions before they have consumers. Cut novelty rewards; allow bounded ungraded incubation, and demand semantic and comparative tests only for promotion.
- **Backward reward spreading is fake.** Common setup steps inherit every success; a late lucky branch makes its entire ancestry look brilliant. Use forks for decisions worth paying for. Even forks measure policy- and horizon-specific utility, not intrinsic mathematical importance. Cut numerical attribution where forks are infeasible.
- **“Published mathematics as checker” is often fake.** A citation will not detect that reflection positivity or uniformity in volume was assumed rather than established. Admit only validated theorem interfaces; otherwise log a human-review or formalization task without a pass.
- **A learned router after 100 attempts would be fake precision.** These are correlated instances, different endpoints and very few independent forks. Keep the router frozen, retain randomized controls, and use the first batch to improve predicates and discover failures, not to fit a breakthrough predictor.

The strongest permissible claims are a certified instance, a scoped finite-suite result, a blind finite prediction, a verified restricted theorem, or a reproduced obstruction to a stated method. Each must name its assumptions and checker. Root hypotheses and possible proof paths may be published as ungraded mathematics for external scrutiny. Heureka must never call a finite-stage gap a continuum gap, absence of a detected obstruction a proof, a neighboring theorem a transfer, or a collection of referee passes a solution of the Clay problem.
