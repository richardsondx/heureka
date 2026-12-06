**Decision: keep the historical archive. Retire the current agent runtime. Build one experiment on whether four executable moves help an agent invent a usable representation in enumerative combinatorics.** Do not build a better hub yet. There is no point learning which card to serve until serving the right kind of card has beaten prose, a mismatched card, and spending the same budget on mathematics.

The unit of success will be **a handoff**: an agent produces a representation not supplied in the task, and a separate, frozen consumer uses it to do something the supplied representation could not do within budget. This tests one kind of generative work. It does **not** measure the fertility of a new mathematical definition, establish how a historical discovery happened, or turn bounded checks into proofs.

## 1. The architecture to build

| Layer | What it holds | What the solving agent loads |
|---|---|---|
| **Archive** | Contributions, episodes, sources with passage locators, alternative reconstructions, the 12 prose essays, and disputed or missing attributions. Historical order and editorial order are different fields. | **Nothing.** No history fallback on a retrieval miss. |
| **Frozen move library** | Four versioned programs: **retain a boundary sufficient for the next update; quotient states by a relabeling that preserves transitions; mark a local event before aggregating; convert a recurrence into a series equation.** Each has typed bindings, implemented operations, an output contract, limits, three development fixtures and two close contrasts. | A short common menu, then **one** selected body with its development example and near miss. No skill chains in the first test. The agent remains free to abandon the card. |
| **Runner** | One entry point, one budget ledger, public scratch tools, a bounded artifact language, and a manifest pinning model, tools, prompts, cards, checker and split. Workflow: inspect the obstruction, try a construction, test it if useful, submit one artifact or abstain. | Task, artifact interface, budget, scratch tools and the assigned packet. No mandatory narrative of the reasoning process. |
| **Evidence store** | Assignment recorded before execution; immutable attempt, artifact and consumer events; versioned corrections; actual costs. Development and evaluation use separate stores and credentials. | No shared log. Within a run, the agent can inspect its own bindings and exact witnessed failures. It cannot read hidden checks, other agents’ attempts or evaluation outcomes. |
| **Independent evaluation** | Private task families, reference enumerators, a deterministic consumer, control packets, pre-registered comparisons and a claims register. | **Nothing beyond the public interface.** The consumer receives the artifact and task inputs, not the producer’s transcript, explanation or arm. |

For example, a task supplies a stream rule and an expensive way to enumerate scored histories. It asks for a compact representation that another program can use to compute the score distribution at new lengths and alphabet sizes. It does **not** ask for particular state names, a particular recurrence, or the first ten counts. A weighted transition system that forgets color identities can pass; so can a different admissible representation. A list of correct small answers cannot. The scorer checks exact hidden finite outputs **and** enforces the resource bound through the artifact interface. That distinction makes the task about generating a usable representation, not guessing a desired answer.

Use one event schema, with machine-populated fields rather than agent-authored bookkeeping:

```text
Assignment(run_uuid, split, task_id, family_id, state_hash, release_hash,
           arm, eligible_ids, selected_id@version, assignment_policy, probability, seed, budget)
Attempt(run_uuid, status, artifact_hash?, parent_artifact_hashes[], trace_ref,
        input_tokens, reasoning_and_output_tokens, tool_ms, elapsed_ms)
Consumer(run_uuid, artifact_hash?, checker_hash, status, witness_ref?, resource_use)
Correction(event_uuid, supersedes_event_uuid, reviewer, reason, replacement)
```

A witnessed discrepancy applies to the exact artifact, assumptions, input and checker version. `partial` is not a success. Invalid submissions, agent tool misuse, abstentions and budget exhaustion remain in the assigned-arm denominator. A harness outage is recorded separately and triggers a blind rerun of the **whole paired block** under a predeclared rule; publish outage and rerun counts. A missing prerequisite can explain a failure without making the assigned runtime look more successful.

## 2. Build order and the first decision

1. **First: build the consumer and the scorekeeper.** On disposable development tasks, require a reference artifact to pass, a correct-but-over-budget enumerator to fail, and subtly wrong artifacts to return reproducible witnesses. Test parallel logging, correction precedence, split isolation, budget enforcement and recovery from an injected outage. Measure a complete run before pricing the trial. **This proves the handoff is measurable and the accounting works; it proves nothing about skills.**
2. **Second: build the four cards and their controls.** Each operation must bind a value or return a specified failure. For boundary retention, for example, produce two histories with the same current summary and different legal extensions, propose a distinguishing feature, then emit an update and readout. A feature that simply stores the entire history fails the economy requirement. Run development replay, remove the essential operation, and try the close but wrong program. Have a second author supply a held-out fixture. Freeze the release, menu, prose renderings and comparison protocol. **This proves implementability and local discrimination, not an agent advantage.**
3. **Third: run the sealed pilot below, once.** No updates, candidate generation, prompt repairs or family exclusions after seeing an arm outcome. **This decides whether to fund the runtime, not whether mathematics has a universal discovery grammar.**

### Single first test

**Tasks.** Commission **12 independently designed generator families, two private tasks per family**, in finite weighted enumeration. Family means a distinct construction and reference implementation, not a renamed recurrence or another random seed. Independent authors get the domain, interface and resource envelope, not the cards, intended moves or their fixtures. Include tasks where direct work suffices. An independent checker reviewer verifies hidden exact cases, legal alternative outputs, and that the supplied baseline representation cannot perform the designated handoff within its cap. Commit families and rejection reasons before running. The stream example above is public and ineligible.

**Arms.** Two paired seeds per task; 24 tasks × 2 seeds × 5 arms = **240 budgeted runs**. Randomize arm execution order; isolate sessions. All arms have the same model, tools, total token ceiling, tool-time and wall-time ceilings, and one final submission. Count menu selection, context, reasoning, retries and any model-generated logging. No arm selects its final answer with the hidden checker.

| Arm | Condition | Contrast it supplies |
|---|---|---|
| **A — direct** | No loop or library. Can spend the saved context and compute on additional independent drafts; chooses its own submission using public checks. | Strong no-library, compute-reallocation baseline. |
| **B — loop only** | Short workflow and public interface; no cards. | Does the workflow alone account for the gain? |
| **C — static prose** | Loop plus the selected move, including its operations, example, contrast and limits, faithfully rendered as prose. | Is executable presentation worth more than a good book containing the **same advice**? |
| **D — mismatched program** | Loop plus another same-domain card’s body, substituted by a precommitted derangement under the selected header. Same typed layout, tools, size envelope and example policy as E. | Does a relevant body help beyond imperative syntax and structured tool use? |
| **E — frozen runtime** | Loop plus the selected typed program. | Treatment. |

For C/D/E, a frozen chooser sees **only** the task and the same short menu. Make its choice once per task-seed and reuse it in all three arms; charge the chooser cost to each. C and E expose the same mathematical content and examples, one packet each, matched in length before the trial. Give every arm access to the same operator implementations as ordinary tools. E does not secretly get a stronger enumerator. D tests **alignment of packet to choice**, not whether a mathematical technique is intrinsically bad. This experiment does not validate the chooser.

**Primary score and pass bar.** Score each run 0/1 for a successful independent handoff. Average the two seeds within each task, then the two tasks within each family, then weight the 12 families equally. Pre-register this **pilot funding gate**: E must beat **each** of A/B/C/D by at least **10 absolute percentage points** on the family-balanced score, and must strictly beat C in **at least eight of 12 families**. Publish every family difference, ties, paired wins and losses, costs, sensitivity to seed, and family-level uncertainty. This is a material-effect decision rule, **not** a claim of \(p<0.05\) or a powered demonstration of a ten-point population effect. Repeated seeds are not independent families. If 12 genuinely distinct families or the cost ceiling cannot be secured, do not substitute more seeds and call it the same test.

**Decision after unblinding:**

- **All gates pass:** report the observed bounded-task result for this release and model. Fund independent replication and the next experiment: learning versus frozen. Do not scale the archive or add mutation.
- **E fails against C:** stop program authoring. If prose is materially better than both direct and loop-only on this pilot, retain it as a static working guide; otherwise ship the archive only.
- **E clears C but fails against D:** an aligned mathematical procedure has not earned credit; stop the runtime. If E fails against A or B, use the simpler baseline instead. If only the breadth gate fails, report the concentrated effect; no general runtime rollout.
- **Wide uncertainty or marginal miss:** no funding pass, but not proof of zero effect. **Broken checker, leakage or broken matching:** invalidate the experiment, publish why, and do not recycle the exposed families.

A later compounding test has a different intervention. Start two copies of the passing frozen release. Give the learning copy only prospective randomized **development** assignments; use a deterministic offline update, with no card-text edits, to choose a fixed card per predeclared machine-observable state where supported, backing off to the development-best fixed card otherwise. At successive checkpoints compare it with the unchanged release **and the best fixed card** on new sealed families at matched total cost, including training and update costs. Neither copy learns from those test families. Pre-register the checkpoint contrasts and require replicated improvement as development evidence accumulates. A single winning updated snapshot is evidence for that update, not yet for compounding.

## 3. Point-by-point disposition: Opus round 2

**Verdict key:** **fatal** means the objection defeats the named mechanism or claim *as designed*, not the entire archive. **Fixable** means a narrower mechanism or test survives. **Wrong** rejects the inference; it does not necessarily rescue the component. The reviews describe different file snapshots. The decisions below do not pretend to be a checkout audit.

### O1.1 — Failure library

| Point | Verdict and reason | Build or cut |
|---|---|---|
| a. Self-assigned `worked` | **Fatal.** An agent can always keep using its own output. | Delete producer-assigned success. Only the independent, previously blocked, budgeted handoff earns a 1. |
| b. Wrong denominator | **Fatal** to learning selection from frontier anecdotes. Rare unverifiable positives cannot rank moves. | Separate historical and open-ended notes from prospective, scored assignments. Compute pilot rates only on the latter. |
| c. Permanent “ruled out” | **Fatal** to global pruning. A judgment about one binding is not a constraint on a class. | Store scoped replayable witnesses; other comments are advisory. Only an authorized correction supersedes an event; unresolved conflicting corrections disable the constraint. |
| d. Ten overlapping failure types | **Fatal** as causal routing labels. A blind second labeler tests reproducibility, not cause. | Cut the taxonomy from runtime. Keep optional notes and observable codes such as `invalid_binding`, `budget_exhausted`, `checker_error`. |
| e. Chain credit | **Fixable.** Artifact provenance is observable; causal credit for every ancestor is not. | One emitter per artifact, parent references, separate consumer events, one terminal score per assigned run. No propagated win counts. |
| f. Learning rules missing or anecdotal | **Wrong** that missing attachments establish vapor; **fatal** to the effectiveness claim. Neon identifies a more detailed snapshot, not a valid learner. | Pin a release and reconcile the files. Remove n=1, n=3 and batch prose write-back alike. Replace `SELF-LEARNING.md` with the gated experimental protocol above. |
| g. Three log formats | **Fixable.** Different operating instructions can silently omit the denominator. | One runner API; generate human-readable views from its events. CI runs every documented entry point and checks for exactly one assignment and terminal outcome. |
| h. Uncounted cost and false alarms | **Fixable.** Context and scans cost something; neither the token magnitude nor inevitable false alarms is established. | Meter actual costs including telemetry; serialize outside the model. Cut detector scans and growing runtime failure sections. |

**Keep** the blocked-versus-flat distinction for diagnosis, append-only corrections and measured cost. Do not turn “blocked” into a discretionary exclusion from system evaluation.

### O1.2 — Routing hub

| Point | Verdict and reason | Build or cut |
|---|---|---|
| Hub not built as proposed; success-only counts | **Fatal** to historical routing. Annotation co-occurrence supplies no conditional success rate. | Remove all historical counts from selection and delete `PARENT-HUB.md` from the runtime. |
| a. Sparse conditional rows | **Fatal** to the proposed transition table at pilot scale, not to every possible factored estimator. | No failure-type × next-move cells. Start with the common menu; any later update uses only coarse prospective marginals with backoff. |
| b. Unreliable stuck-state key | **Fixable.** Free text is evidence for inspection, not a stable join key. | Registry IDs and task-provided, reproducible predicates only; record `unknown`. No classifier built from the agent’s explanation. |
| c. Starvation | **Fixable.** Self-selected exposure cannot identify the value of untried actions. | No learning from pilot choices. In a later development trial randomize uniformly among eligible cards on designated exploration runs; record eligibility and actual probabilities before execution. |
| d. Version drift | **Fixable.** A stable name is not a stable treatment. | Pin card, prompt, model, chooser and tool hashes. Never silently pool statistics across releases. |
| e. Five selectors | **Fatal** to interpreting routing data. Document order is an uncontrolled policy. | Cut selection from INDEX, UTILIZATION, WORKFLOW and historical tables. One callable chooser and manifest. |
| f. Meta-patterns | **Fatal** as instructions. Pattern 4 contradicts its examples; longevity does not justify Pattern 6; “half the effort” in Pattern 7 is invented. Seven versus nine rows is a symptom. | Delete all seven runtime patterns and the stuck-state table. No shuffle test needed to retire them; matching shuffled prose would not establish utility anyway. |

### O1.3 — Replay and grouping

| Point | Verdict and reason | Build or cut |
|---|---|---|
| a. Nothing executable to replay | **Fixable**, but not by declaring the 12 essays to be programs. | Archive them. Implement only the four new typed programs and fixtures; validate bindings, operation implementations, stops and outputs in CI. |
| b. Famous endpoints in weights | **Fatal** to using famous replay as discovery evidence. “Every replay will pass” is too strong. | Landmark reconstructions are illustrations. Use private constructions for discrimination; claim transfer of known techniques, not absence of pretrained technique knowledge. |
| c. Sufficiency without discrimination | **Fixable.** A vague step can accommodate success after the fact. | Require full program, essential-operation ablation and same-topic wrong program on a matched fixture. If the latter two do as well, the fixture does not establish membership. |
| d. Adapter contains the analogy | **Fixable.** A slot mapping can supply the entire missing state. | Freeze an allowlist of task primitives before fixture creation. A reviewer blind to intended answer and program identity checks for task-specific features, lookup tables or target-derived constants. Reject unreviewable bindings. |
| e. Collision with ledger | **Fatal** to treating all historical fits as admitted instances. | Keep `possible_instance` with disputed binding and alternative interpretation. Exclude it from runtime and all admission counts. |

### O1.4 — Tests

| Point | Verdict and reason | Build or cut |
|---|---|---|
| Three unchosen protocols | **Fatal** to confirmatory reporting. | Commit one pilot manifest, score, pass rule, cost ceiling and decision before unblinding. No best-of-protocol reporting. |
| Opus six-arm/tier proposal | **Fatal** as the first test: frontier bounds are misaligned, curated “interesting results” privilege the author, and the stack is costly. | Cut T1/T2/T3 sweep. Grade operational handoffs, not membership in a hidden theorem list. |
| Astra three-arm proposal | **Fixable.** It tests a different library. | Explicitly retire the old runtime; any result names only the four hashed programs tested. Add the controls above. |
| Neon “25% over book” | **Fixable.** The static book is essential; a relative percentage on a small baseline is not a decision rule, and both treatments might lose to direct work. | Absolute points, paired scores and a direct compute-matched arm. |
| Missing loop-only | **Fixable.** Compulsory scaffolding can itself change performance. | B versus A measures the scaffold package; C/D/E share B’s loop. |
| Missing compounding comparison | **Fatal** to a learning claim from a static trial. | Separate later learning-versus-frozen experiment with fresh families and training costs. |
| Unspecified log freeze | **Fatal** to held-out interpretation. | Read-only runtime release, write-only evaluation store, disjoint development credentials; test that an eval worker cannot update selection. |

### O1.5 — Mutation

| Point | Verdict and reason | Build or cut |
|---|---|---|
| a. Promote after “something” twice | **Fatal.** Neither reuse nor another self-grade establishes marginal coverage. | Cut promotion. Evidence for any future proposal would require fresh-family gains over budget-matched parents **including a portfolio that can try both**, with independent replication and correction across nominations. |
| b. Three operator vocabularies | **Fatal** to prose mutation. Inversion need not exist; deletion can unbind consumers. | None wins. Cut all mutation operators and the mutation field from the runtime schema. |
| c. Trigger flood | **Fatal.** Two stalls and an unlisted pairing are not evidence of demand or novelty. | Delete innovate-on-stall, candidate creation and indefinite retention in the active tree. Runtime candidate budget: zero. |
| d. Candidates look established | **Fatal** to their implied status. | Archive any existing candidate traces as `unvalidated_proposal`; never compile them as cards or historical instances. |

### O1.6 — Historical ledger

| Point | Verdict and reason | Build or cut |
|---|---|---|
| a. Duplicate contributions | **Fixable.** The cited titles warrant an audit, not an assumption that every similar title is identical. | Add `contribution_id`, aliases, `related_to`, source locator and editor decision. Review probabilistic-method and zeta/PNT clusters first; publish raw and deduplicated counts. |
| b. Inclusion and discoverer ambiguity | **Fixable.** A computational milestone can be archived; it is not automatically the same unit as a mathematical construction. | Record contribution type and inclusion reason. Separate Newton and Leibniz episodes even when attached to one contribution. |
| c. Narrative order and era counts | **Fatal** to next-move inference. Reconstruction order need not be event order; era slices are tiny. | Cut `SEQUENCES` as an analytical/runtime product. Preserve sourced chronology or explicitly unordered annotations in the archive. |
| d. Multi-fit and no reliability estimate | **Fixable** as a descriptive audit. Multi-fit across several episodes is not itself nonspecificity within one episode. | Publish numerator, denominator, unknowns, episode-level alternatives and fraction with ≥3 labels. Above 30% triggers a specificity audit, not automatic falsification. Report blind primary-label agreement on an audited subset before claiming reproducible indexing. |
| e. Two transitions from the primes story | **Wrong.** \(A\to B\to C\) has two legitimate bigrams, not two independent discoveries. | Count one contribution and link episode edges if supported. Cut transition-based recommendations for lack of temporal and outcome evidence, not for bigram arithmetic. |

### O2 — Additional file defects

| Point | Verdict and reason | Build or cut |
|---|---|---|
| 1. Science plug-in enforces transfer | **Fatal.** A procedure that orders editors to remap contrary cases manufactures agreement. | Retire `ADDING-A-SCIENCE.md`, science starters and coverage pages as product features. Archive drafts; no transfer score. |
| 2. Field 10 calibrated to its own story | **Fixable.** In-sample fit is an authoring check. | Mandatory independent held-out fixture plus contrasts before executable admission. |
| 3. Schema lacks fields the fixes write | **Fixable; snapshot-dependent.** Optional prose sections and exact-order requirements cannot both be authoritative. | Replace positional Markdown with versioned validated schemas. Keep patterns/provenance in archive records; no runtime `known failures` write target. Generate docs from schema. |
| 4. Discovery forbids checking | **Fatal** to feedback and labels. | The product generates representations, not finished proofs. Allow internal checks; separate them from hidden acceptance and distinguish bounded agreement from proof. |
| 5. Coverage violates own rule | **Fatal** to “mathematics covered.” | Remove it. Report coverage only as numerator/denominator against a named, edition-specific inventory with gaps and deduplication. |
| 6. Queued entries load history | **Fatal** to a clean runtime comparison. | Compile a whitelist of four runnable hashes. On miss return `no_card`; never load archive text. |
| 7. Yang–Mills loop | **Fatal.** The pitch omits the rigorous interacting four-dimensional continuum construction, transfers scalar checks across regimes, and its closing prediction excludes no outcome. | Delete the worked loop, the missing-pieces sales argument and Yang–Mills as target. |
| 8. README overclaims | **Fatal** as release language. | Replace the headline with the claims below; CI requires a passing evidence row for any advertised performance result. |
| 9. Names and dates without sources | **Fixable.** They identify people, not evidence for a stuck state. | Require source, edition, passage locator, date and `contemporaneous / retrospective / editorial_inference` per attributed step. Otherwise mark unknown. |

### O3 — Interaction effects

| # | Verdict and resolution |
|---|---|
| 1. Failure log × no checking | **Fatal.** Keep checking; cut the ban and all self-graded success labels. |
| 2. Routing × optimistic candidate prior | **Wrong as an account of the quarantined design.** The arithmetic is correct only **if** a candidate enters ranking. Test the runtime whitelist; do not equate new approved cards with unpromoted candidates. |
| 3. Edits × old rates | **Fixable.** Immutable release hashes; edits create new treatments. |
| 4. Learning × holdout | **Fatal without isolation.** Separate stores, accounts, family registries and task pools; never promote on evaluation families. |
| 5. Rigorous replay × historical sequence table | **Fatal to the table.** Keep disputed archive records and rigorous admission; drop the table even if enough rows survive. |
| 6. Shared log × false pruning | **Fixable.** Scope witnesses to artifact and assumptions; an unverified note cannot veto another run. |
| 7. Failure cue × hand-written follow-up | **Fatal to estimating follow-up effects.** Remove stall routing entirely; no causal inference from selectively observed chains. |
| 8. Book × empty learning log | **Fixable by identifying the estimand.** Pilot measures frozen packet value over controls; it cannot show compounding. |
| 9. Detectors × self-labels | **Fatal.** Raw count thresholds on narrative diagnoses do not identify actionable traps. Delete detectors; agreement alone would not justify reinstatement. |
| 10. Logging × budget discipline | **Fixable.** Meter prompts, retrieval, serialization by the model, tool use and time. Machine-written events consume no model context; measure their storage and runner cost separately. |

That disposes of Opus’s component verdicts and smallest-version proposal with three material changes: **no historical rate priors, stronger controls than its three arms, and a pilot funding threshold rather than its task-level significance rule.**

## 4. Point-by-point disposition: Neon round 2

Neon’s eight opening agreements are sustained: **fatal** for self-grading (O1.1a), compelled science transfer (O2.1), prose meta-patterns (O1.2f), mutation promotion (O1.5), historical sequencing as guidance (O1.6c), Yang–Mills (O2.7), and the checking ban (O2.4); **fixable** for unversioned IDs (O1.2d). The cuts and replacement mechanisms in those rows apply to both reviews.

### Neon A — Where the reviewers disagree

| Point | Verdict, winner and action |
|---|---|
| **A1a. Sign-test arithmetic and seeds** | **Fixable; Neon wins on the test design.** A net difference does not determine the sign-test \(p\); it depends on discordant pairs. Opus could require *both* a material gain and significance, but did not specify seed aggregation. Even Neon’s exact cutoff is slightly off: 11 wins and 3 losses gives net +8 and two-sided exact \(p\approx0.057\); at 12 discordants, 10–2 gives \(p\approx0.039\). Use the explicit nested pilot score above, not an implied significance conversion. |
| **A1b. Family dependence** | **Fixable; Neon wins.** Replicas from one generator are not independent evidence of transfer. Pair within tasks, average within families, report family-level uncertainty. |
| **A1c. Book/runtime retrieval mismatch** | **Fixable; Neon wins.** Different packet counts or truncation change coverage. Reuse one chooser decision, one example policy and one faithful prose rendering. |
| **A1d. Missing sampling and mismatch controls** | **Fixable; Neon wins.** A tidy program may merely prompt organized tool use, or lose to more direct samples. Add A and D; do not claim routing ability from either comparison. |
| **A2a. Mechanical test changes the target** | **Fatal to the broad inference; Neon wins on scope, Opus on independence.** A consumer can test whether a newly proposed representation enables a blocked operation, not whether a question will be fertile in twenty years. Score the former; explicitly disclaim the latter. |
| **A2b. Domain uniqueness** | **Wrong that combinatorics is uniquely checkable; Neon wins.** Finite groups and graphs also admit independent consumers. Choose enumeration for its common interface, cheap reference checker and four concrete moves—not a uniqueness theorem. |
| **A3. Two blind models validate causes** | **Fatal to that validation claim; Neon wins.** Kappa measures agreement, including agreement in error. Cut failure-cause routing; use agreement only for descriptive archive indexing. |
| **A4. Fabricated interaction and exploration** | **Wrong** to charge a quarantined design with ranking 0-for-0 candidates; Neon wins there. **Wrong** that deliberate randomized exploration contradicts rejecting accidental optimistic exploitation. Keep an eligibility boundary and log real assignment probabilities. |
| **A5. Bigrams** | **Wrong on Opus’s double-count objection; Neon wins.** Two edges are legitimate, independent routing evidence is not. See O1.6e. |
| **A6a. Cartesian sparsity** | **Wrong** that every possible estimator needs 14,400 independently populated cells. Neon wins mathematically; Opus wins the build decision. Pooling imposes assumptions rather than producing data. Cut the transition router. |
| **A6b. Guaranteed multiple-comparison alarms** | **Wrong** as a probability claim; Neon wins. Raw counts without exposure, decay or demonstrated benefit are already sufficient reason to cut detectors. A correction for multiple testing would not repair that design. |
| **A6c. Every famous replay passes** | **Wrong** literally; Opus wins on evidentiary use. Masking does not establish non-recognition, and new instances can still use learned methods. Use sealed instances to test deployment, not historical rediscovery. |
| **A6d. Per-line token cost** | **Wrong** to assert a typical fraction without measurement; Neon wins. Opus wins on accounting. Auto-serialize, meter a smoke run and include all model overhead in the cap. |
| **A7. Stale snapshot** | **Fixable; use Neon’s more detailed rules for adjudication, not as proof of HEAD.** Missing material in Opus’s packet is not a missing implementation. Pin one commit, list actual files and entry points, and test them. The described newer learning rules fail below on their own terms. |

### Neon B1 — Actual self-learning mechanics

| Point | Verdict and reason | Build or cut |
|---|---|---|
| 1. Free-text aggregation | **Fatal** to reproducible grouping. Paraphrase can split one cell or manufacture apparent diversity. | Stable task, generator-family, domain, release and state IDs assigned by the harness. Never group on descriptions or model-generated clusters. |
| 2. Wrong-move blame laundering | **Fatal.** Post-outcome relabeling changes the denominator in favor of the skill. | Intention-to-treat scoring by prewritten assignment. Diagnostic notes never remove a failure; publish exclusions and outages separately. |
| 3. “Next try” becomes authoritative; saturation | **Fatal.** An unexecuted suggestion is not a remedy, and raw counts only grow. | Delete Rules 1 and 3, trap detectors and `Known Failures` write-back. Untried suggestions stay private notes, never executable advice. |
| 4. Partial resets, ambiguous blocked, one-shot clearing | **Fatal** to reliability flags. Neither a streak nor its reset estimates failure under exposure. | Delete Rule 4 and flags. Publish fixed-budget success counts plus separate termination codes and costs for the full assigned cohort. |
| 5. Rate/cost ranking and two-slot geometry | **Fatal** to Rule 2 as written. Steps are not comparable cost units, and two exposed slots cannot calibrate the rest. | Delete the slots. Compare success probability at common token/time caps; report actual costs separately. Use randomized eligible assignments only for later policy development. |
| 6. Unowned rewrites, lag and ID races | **Fixable** by eliminating the shared writer, not shortening the batch. | UUID per run, atomic event insertion with unique keys, one deterministic export. No agents edit canonical files. Immediate local exact-witness cache prevents an identical retry; reviewed releases support rollback. |
| 7. Contradictory logs and thresholds | **Fatal** to one operational protocol. Nine versus ten steps and three versus five observations are incompatible policies. | Generate WORKFLOW/UTILIZATION from one runner contract. Delete both threshold rules and the second handwritten log. Test that one pass yields one linked record. |

### Neon B2 — Core design

| Point | Verdict and reason | Build or cut |
|---|---|---|
| 8. Mandatory named invention | **Fatal.** Naming rewards notation; eliminating redundant state can be the discovery. | Remove the invention/name requirement. Credit a compact quotient or simplifying representation by its handoff. Store exact obstructions and counterexamples as legitimate outputs where the task interface calls for them. |
| 9. Administrative prompt interference | **Fixable.** The harm is plausible, not measured, but the paperwork has no independent use. | Cut compulsory maps, self-question transcripts and duplicated logs. Keep four verbs in the loop; B versus A measures its net value. |
| 10. Lossy ruled-out summaries | **Fatal** to guaranteed cross-session compounding. A sentence rarely preserves hypotheses or sign conventions. | Save full artifact, assumptions, witness, input and checker hash by reference. Replay before enforcing even a local exclusion; no cross-session pruning from prose. |
| 11. Human-ergonomic repertoire | **Fixable.** Historical selection misses computational moves; it does not prove human-derived moves are useless. | Do not constrain search to the catalog. Give all arms enumeration and symbolic tools; include machine-assisted collision search in boundary retention. A must be allowed to outperform all four cards. |
| 12. One-edit composition/deletion | **Fatal** to the prose operators. Combining often needs rebinding; deletion can leave a dangling input. | Cut mutation, including “one mutation at a time.” Enforce binding validation on the four manually authored programs. |

### Neon B3 — Astra’s earlier fixes

| Point | Verdict and reason | Build or cut |
|---|---|---|
| 13. Fork explosion and polluted prefix | **Fixable.** One sampled fork costs linearly in branches; recursive forking can explode. A shared failed prefix estimates recovery *conditional on that prefix*, not unconditional applicability. | No trajectory trees. Start primary arms on clean paired tasks. If recovery is later tested, compare two continuations at one saved prefix and analyze by source task/family. |
| 14. Universal 10% preflight | **Fatal** as an admission rule. Deep or unique constructions may have no cheap independent pre-construction instance. | Delete mandatory preflight. Permit optional probes; `inconclusive` does not kill a move. Enforce task budget and artifact contract, not early progress theater. |
| 15. Overbuilt, underpowered evaluation and eviction | **Fatal** as one launch plan. Many correlated samples do not power family-level five-point claims; swapping individual cards can break useful combinations. | Cut three tiers, 100-episode launch requirement, promotion cycles and displacement search. Run the 240-run pilot, with measured costs and no claim of power for small gains. |
| 16. Feature router imports classifier noise | **Fatal** to informal feature routing in v1. Renaming a judgment `finite_instances_evaluable` does not make it observed. | No feature router in pilot. Later, accept only task-API predicates or reproducible tool results with explicit unknown values. |

### Neon B4 — Neon’s earlier fixes

The earlier solutions text and the round-two descriptions disagree on some constants, domain choices and component names. Pinning a commit resolves what existed; it does not rescue the mechanisms. These decisions cover both variants.

| Point | Verdict and reason | Build or cut |
|---|---|---|
| 17. Hard 2,000-token/no-progress kill | **Fatal** as a universal controller. Early output speed is not eventual usefulness. The same problem applies to embedding-similarity or two-no-delta kills. | Delete heuristic hard kills. Retain global task budget, bounded tool loops and logically witnessed invalid bindings. |
| 18a. Auto-translation, random probes and context-free critic | **Fatal** to automatic refutation. A translation error, infeasible sample or missing hypothesis is not a counterexample. | Hand-review task semantics; use exact arithmetic and a bounded artifact language. Replay witnesses against the declared assumptions. A critic suggestion or failed translation is `unresolved`, not `refuted`. |
| 18b. Small cases in analytic number theory | **Fatal** to certification, not to exploratory use. Passing finitely many values says nothing general about eventual sign or asymptotics. | No analytic-number-theory showcase or universal fuzzer. Report `bounded_cases_passed` with explicit bounds; no general theorem claim even in combinatorics. |
| 19a. Compute estimate | **Fixable.** 3,750 × 24,000 is up to 90 million tokens before other costs; neither the quoted dollar figure nor a universal 10–50× underestimate follows without prices and utilization. | Price measured input/output/reasoning, tool time and concurrency on a disjoint smoke run; commit a ceiling before unsealing. Cut calibration sweeps. |
| 19b. Bucket versus contextual bandit | **Fatal** as one specified policy. Different state models and sparse data cannot be treated as one calibrated estimator. | Cut Beta buckets, contextual bandits and advantage learning. No fitted selector in pilot. |
| 19c. Jaccard pruning | **Fatal** as equivalence testing. Two different mechanisms can both solve the easy subset. | No solve-vector merges. Use operation contracts, distinct bindings, near misses and essential-operation ablation. |
| 20a. MO/Polymath failure mining | **Fatal** to mandatory causal failure entries. Polished proofs and partial threads do not guarantee exact breakdown steps. | Permit passage-linked documented attempts; label inference and `none_documented`. No quotas or fabricated negatives. |
| 20b. One-sided anonymization | **Fixable.** Erasing useful terminology handicaps a treatment without removing latent recognition. | Same standard mathematical terminology and examples in C and E. Obtain novelty from sealed task construction, not cosmetic renaming. |
| 20c. Cross-model gate | **Fatal** as a universal admission veto. A weaker model’s failure does not refute a measured stronger-model effect; agreement does not eliminate shared bias. | Pin one model. Replication on a second model earns a separate evidence row, not a retroactive pass or veto. |

Neon’s ranked five are therefore accounted for: **poisonous write-back dies; the proxy gets a narrow name; aggregation gets stable IDs and no runtime writer; the trial gets paired controls and family-level scoring; both oversized round-one control architectures die.**

## 5. Release claims

**May say now:** “Discovery Skills is an archive of proposed reconstructions of mathematical discovery moves. The current inventory reports 12 prose essays and 87 ledger rows before contribution-level audit. We are building a controlled experiment on four representation-building procedures in finite enumeration.” Describe files as implemented only after a pinned release passes its smoke tests. **No performance claim has passed.**

**Must stop saying now:**

- “Every foundational breakthrough,” “mathematics covered,” “the most powerful known moves,” or “how the people who built mathematics actually found theirs.”
- The archive reveals what historically came next, ranks moves, transmits intuition, or establishes shared mechanisms by multi-fit or cross-science recurrence.
- The failure library already supplies a valid denominator, the hub learns selection, search compounds, traps prevent repeated mistakes, or agents invent superior new moves.
- Physics, astrophysics, chemistry, biology or Yang–Mills are supported targets. They are not downstream promises of a combinatorics pilot.
- Passing a bounded consumer proves a theorem, measures open-ended mathematical fertility, validates the 12 prose essays, or demonstrates benefit on a different model or domain.

A passing evidence row must name the **release, model, domain, task families, budget, checker, baseline, measured difference and exclusions**. If the only positive result is that a static guide helped on finite counting tasks, publish exactly that. It is a useful result—and a good reason not to build the hub.
