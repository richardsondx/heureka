**The historical catalogue and the discovery system need separate acceptance tests.** A source can establish that a mathematician tried a move. It cannot establish that an agent facing a similar obstruction should try it next. Keep those claims in different tables, and be prepared to ship the catalogue without the system.

### 1. Hindsight bias

**(a) Verdict: FATAL.** This is fatal to selection *from the historical corpus*. Adding famous failures improves the history, but a failure worth writing about is no more representative than a success worth writing about. A prospective experiment can support a selection claim; it does not retroactively validate the historical ranking.

**(b) Solution.** Use two records with no shared success counter:

- `HistoricalEpisode(source, date, passage, move, attribution, competing_accounts)`. Set `attribution` to `contemporaneous`, `retrospective`, or `editorial_reconstruction`. Store documented failure modes here; `none_documented` means unknown, not safe.
- `Trial(task_family, state_snapshot, observable_features, eligible_moves, assigned_move, assignment_probability, agent_version, budget, seed, milestone_test, result, cost)`. Write the assignment **before** execution. Timeouts and abandoned trials stay in the denominator; infrastructure errors get a separate status and a published count.

Agree with Opus on generating the denominator. Go further: at sampled stuck states, **fork the same snapshot** and randomly assign eligible moves, including “continue without a skill.” Give each branch the same remaining budget. Define success by a task-level milestone fixed before assignment, not by whether the move completed its own checklist.

**(c) Cost.** Roughly two engineer-weeks for snapshotting, assignment and logging if an agent runner exists. The recurring cost is running several continuations rather than one; sample decision points rather than forking every step.

**(d) Evidence.** Freeze the resulting selector and compare it with the best *fixed* move chosen on development data. On new task families, the lower bound of a paired 95% interval for its gain in verified outcomes must exceed zero. Beating random alone would show that some moves are better, not that the system knows **when** they are better.

### 2. Tacit knowledge

**(a) Verdict: FIXABLE.** “Find a deep analogy” contains no usable test of depth. But a file need not encode taste to earn its keep: it can tell an agent how to reject a plausible bad analogy before wasting its proof budget.

**(b) Solution.** Require `input_types`, `required_witness`, `probe`, `budget_cap`, `pass_artifact`, `reject_artifact`, `inconclusive_action`, and `near_miss` for every skill. For analogy transfer, the agent must supply a source theorem, a proposed correspondence, and the specific hypothesis the correspondence needs to preserve. Run a probe on target examples **not used to construct the correspondence**. A witnessed violation kills that transfer, not every possible analogy between the domains. Surviving finite tests licenses a proof attempt, not a theorem. Cap the probe at 10% of the task budget; return `inconclusive` if the required test cannot be run within it.

Agree with Opus on contrast cases. Match each positive case with a near miss that has the *same surface cue* but breaks a needed hypothesis. Test the card against both a cheap cue (“think like Weil”) and a version with the discriminating probe removed.

**(c) Cost.** About one to three mathematician-days per card in a tool-supported domain, plus integration time for any new probe. Delete cards that have no implementable probe or action.

**(d) Evidence.** On unseen matched cases, the full card reduces compute spent on invalid transfers **and** improves final verified progress at equal budget over the cheap cue. If removing the probe preserves the gain, do not credit the probe; if the cue performs as well, ship the cue.

### 3. Grouping may be an illusion

**(a) Verdict: FIXABLE.** Overlap is not itself fatal: a solution can generalize an object at one step and extract an invariant at another. The illusion arises when the annotator can choose the step, the label and the explanation after seeing the answer.

**(b) Solution.** Fix the unit to a *decision episode*. One curator marks the pre-move state and the next observed operation before labeling begins. Three independent annotators label 100 such episodes using frozen definitions of the form `observable_trigger + operation + expected_artifact`; permit `other` and `insufficient_record`. Hide names, later outcomes and editorial labels. Separately, give predictors **only the pre-move state**: recognizing an operation after it happens is not predicting it.

Pre-register Opus’s 0.6 Fleiss’ kappa floor for primary operation labels. A label applicable to over 30% of episodes enters a specificity audit: remove it if it cannot discriminate even among states in the same subfield. Compare held-out move prediction with a topic-only classifier; also test matched versus mismatched cards *within* topic. After a taxonomy revision, retest on fresh episodes, not the 100 used to repair it.

**(c) Cost.** Several curator-days and roughly 15–25 hours per annotator for a first pass. Cross-topic sampling is essential; adding annotators will not repair a corpus in which every algebra episode has one label and every geometry episode another.

**(d) Evidence.** Labels clear the agreement floor, state features improve held-out prediction over topic alone, and matching the card improves verified outcomes over same-topic mismatches. If only agreement passes, the taxonomy is a usable index, not a discovery mechanism. Remove the hierarchy and route directly to cards if cards work without it.

### 4. Runtime placebo

**(a) Verdict: FIXABLE.** Fluency, citations and even correct explanations of why a move fits are not capability gains. This objection is testable without building the full catalogue, but 200 problems are not guaranteed to distinguish a five-point effect from noise.

**(b) Solution.** Freeze a ten-card prototype and run Opus’s six arms: base, equal-length generic placebo, routed cards, shuffled bodies, random eligible card, and base with extra samples. In the shuffled arm preserve the router’s selected ID and prompt layout but substitute another card’s body. Charge retrieval, routing, tool use and retries to one budget ledger. In the extra-samples arm specify how an answer is selected **without** an oracle.

Use paired tasks, blind grading and these tiers:

| Tier | Initial scope | Primary score |
|---|---|---|
| Technique selection | ~200 private or demonstrably post-cutoff tasks, checked for close variants | Solved within budget |
| Constructed mathematics | ~50 private domains, held out by generator family, with hidden nontrivial targets | Fraction of targets reached with checked evidence, averaged by domain |
| Frontier bounds | ~20 tasks with frozen incumbent bounds and independent certificate checkers | Certified improvement over incumbent, reported per task |

Before unblinding, fix the contrasts, multiplicity correction and interval method; cluster by task family, not sampled transcript. Use a disjoint pilot to estimate power. Log pre-move probabilities, Brier scores, time to abandonment and historical citations as diagnostics only. A public problem appearing after a nominal cutoff is not by itself a contamination guarantee.

**(c) Cost.** Thousands of runs, several engineering weeks, and substantial independent mathematical work on private tasks and checkers. Stage spending: run a pipeline smoke test first and defer frontier runs until the first two tiers justify them.

**(d) Evidence.** Require at least +5 percentage points for routed cards over placebo on tier 1 with an interval excluding zero; require a positive corrected contrast on tier 2 and superiority to shuffled, random and extra-sampling controls on the pre-registered primary comparisons. Report the base comparison too. A wide interval is inconclusive, not a pass. No frontier claim without a checked frontier improvement; no capability claim from better calibration or more impressive transcripts alone.

### 5. Parent hub prose becomes horoscopes

**(a) Verdict: FATAL.** Prose synthesis is not a defensible control layer. Even passing the shuffled-advice matching test proves little: advice can mention the correct polynomial in every sentence and still recommend the wrong operation.

**(b) Solution.** Delete free-form advice from the execution path. Implement `route(state, remaining_budget) → [(card_id, estimate, interval, supporting_trial_ids)], action`. Start with a few reproducible features, such as `counterexample_available`, `finite_instances_evaluable` and `last_failed_obligation_type`. Compute feature-by-move estimates from prospective trials only. Back off sparse cells to a pooled estimate; display counts and uncertainty rather than manufacturing a precise local rate. Include `continue`, `switch` and `stop` as actions. On development runs reserve, for example, 20% of choices for randomized exploration and log their probabilities.

Agree with Opus on abandonment rules, but **test abandonment as an intervention**: fork at a failed probe and compare switching now with one more fixed-budget block on the current move. A failed probe is not automatically evidence that switching pays.

**(c) Cost.** About one engineer-week for a table router once trials exist. Obtaining enough repeated observations per cell costs more; limit feature combinations rather than filling sparse cells with prose.

**(d) Evidence.** On fresh families the frozen router beats random and the best fixed card at equal compute. An ablation with identical initial choices but no switching measures the control layer’s separate contribution. If routing fails, ship searchable cards, not a hub.

### 6. Invented workflows are renamed recombinations

**(a) Verdict: FIXABLE.** Recombination is not the defect; promotion without evidence of marginal value is. A candidate can beat either parent separately merely by getting enough budget to run both.

**(b) Solution.** Quarantine each `Candidate(parent_ids, executable_steps, branch_conditions, budget, generation_id, frozen_hash)`. Compare it against each parent, a budget-matched parent portfolio that can try both, and the current production router. Before revealing results, freeze the candidate batch and generate a private test set from unused families. Record paired wins **and losses**. Apply Holm correction across candidates; independently replicate survivors on another fresh batch. Never feed individual gate tasks back into mutation.

For a *coverage* promotion, require replicated wins on tasks where neither parent produced a verified result across the registered seed budget, plus positive net gain over the portfolio. A practical cap for a prototype is ten active cards: once full, a candidate must beat the system with the displaced card still installed. No automatic write-back.

**(c) Cost.** One to two engineer-weeks after the evaluation harness exists. Testing scales with candidate count, parent count and seeds; cap nominations per generation before paying for trials.

**(d) Evidence.** With the candidate installed, the capped system solves more fresh tasks at equal compute, with a corrected interval excluding zero and the gain replicated. Publish the total number nominated alongside the number promoted. If no candidate passes the pre-budgeted campaign, disable generation rather than relaxing the gate.

### 7. Discovery versus verification is a false split

**(a) Verdict: WRONG — the split is wrong; Opus is right.** A failed proof obligation can identify the next useful question more precisely than a skill label can. Keeping proof exposition outside the product is reasonable; keeping proof attempts outside the loop is not.

**(b) Solution.** Give tools a common return type: `CheckResult(claim_id, status, certificate_or_witness, failed_obligation, assumptions_used, cost)`. Allowed statuses include `proved`, `refuted`, `bounded_cases_passed`, `unresolved` and `tool_error`. Route on results: a counterexample triggers witness minimization and hypothesis revision; an unmet proof obligation becomes a candidate lemma; passed finite cases may trigger a proof attempt. A timeout never becomes a refutation. Keep final evaluation checkers and hidden targets inaccessible to the discovery loop.

**(c) Cost.** Roughly one to two weeks for adapters to an existing finite-model checker and proof checker in one domain. Supporting arbitrary informal mathematics is not part of that estimate.

**(d) Evidence.** From identical failed states, compare agents receiving the full witness with agents receiving only `failed`, at the same total compute. Require higher independently verified recovery within budget. This isolates the value of *diagnostic feedback*, rather than rewarding access to more verifier calls.

### 8. Yang–Mills is a missing-machinery problem

**(a) Verdict: FATAL.** The mass gap is not a credible acceptance test, and the project has no evidence that move selection is its limiting factor. Nor can a successful experiment on finite algebra establish transfer to constructive field theory.

**(b) Solution.** Replace the end-goal claim with a versioned `Claims` table: `claim, domain, agent_version, baseline, budget, held_out_families, verifier, measured_effect, exclusions`. Release text may assert a capability only by citing a passing row. Start with ten deep cards; expand toward thirty only when an error audit identifies uncovered decision states and prospective tests show added value. List Yang–Mills as out of scope, not as the top rung of a roadmap. Any future QFT effort needs a domain expert, a named technical subproblem, an independently acceptable proof criterion and its own baseline.

**(c) Cost.** A day to change project scope and release policy. A credible QFT study is a separate research project, not the cost of writing another card.

**(d) Evidence.** A reader can reproduce each advertised improvement and identify exactly where it was measured. If all passing rows concern private finite structures, the headline says *private finite structures*. That is successful scope control, not partial evidence toward the mass gap.

### 9. Missed point: the benchmark author can bake the answer into the problems

The same team writes ten cards, invents ten kinds of “new mathematics,” and congratulates the router for discovering which drawer each problem came from. Nothing leaked from training. The experiment is still circular.

**(a) Verdict: FIXABLE.** Fresh randomness prevents memorizing instances; it does not prevent memorizing the designer’s idea of mathematics. Even perfect blind grading and a shuffled-card control can certify a real advantage on a world designed to need the cards.

**(b) Solution.** Commission a sealed external task tranche. Authors receive domain, difficulty, tool and verification constraints, **not** the cards, taxonomy, router features or selection hypotheses. Require task provenance, family IDs, independent checking and a task-rejection log. Commit hashes of the external families and the system before either side sees the other. Include tasks where direct work is appropriate; do not require authors to nominate an intended clever move. Run the same budget-matched arms and report internal and external effects separately. Never repair a card on the tranche and count the repaired result as external validation.

**(c) Cost.** At least two independent mathematical authors plus a checker reviewer; several person-weeks for a useful tranche. A small external pilot can expose circularity, but a transfer claim needs enough independent families for a meaningful interval.

**(d) Evidence.** The frozen system beats placebo and extra sampling on independently designed families, with a family-level interval excluding zero. If the gain appears only on house-generated tasks, report precisely that. Do not pool the two sets to rescue significance.

### 10. Build first, in order

**1. The blind evaluation harness and sealed external task pilot (§§4, 9).** Build the scorekeeper before the ten cards: task commits, checkers, paired runs, budget ledger, blind assignment and a cheap-cue baseline. This tells you whether you can measure the outcome at all and prevents card authors from quietly choosing the exam. If extra sampling wins, a large historical harvest, a hierarchy and a mutation engine are all unnecessary for the capability project.

**2. The replayable decision-and-verification log (§§1, 7).** Implement state forks, pre-action assignments, typed check results and independent terminal scoring. This makes a denominator and records what the agent actually learned at a dead end. The same infrastructure later tests applicability, switching and candidate workflows; without it, each of those becomes a separate expensive experiment built on incomparable transcripts.

**3. Ten executable cards and the smallest table router (§§2, 5).** Pick cards with distinct probes, explicit kill conditions and plausible same-topic near misses. Run the six-arm test before paying for 100 historical annotations or a single generation of mutations. If cards help but routing does not, keep the cards and delete the hub. If neither beats cheap cues and extra samples, stop: depth of historical scholarship may still justify a catalogue, but scaling it is not a solution to the failed engineering test.
