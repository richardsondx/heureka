# Astra Trim Audit (GPT 6.2 Astra)

> Re-run note: this audit was produced on 2026-12-04 after OpenRouter credits were restored, replacing the earlier credit-limit failure note. Verbatim model output follows.

# Heureka trim audit — v1

**Decision: build an experiment, not a discovery controller.** Use Astra’s one-card runtime and V2’s two-arm test. The question is: *on representation requests from this task family, does replacing a competent generic instruction with this card increase the chance of producing a useful representation at the same budget?* The caller chooses the task; the experimenter assigns the instruction; the agent constructs the representation; a hidden consumer measures its use. Those are four different jobs. None requires a router.

**First spending decision: test the measuring instrument, not the model.** If the consumer rewards aliases and lookup tables, or recognizes only the generator author’s preferred transformation, stop. More agent runs would estimate the wrong thing more precisely.

## A. Trim list

Actions below are for v1. **Archive** means preserve as authoring or later-study material, not maintain as an active subsystem. Reason codes: **(a)** does not change the next action; **(b)** cannot be built reliably as specified; **(c)** duplicates another mechanism; **(d)** untestable for the proposed purpose; **(e)** costs more than it returns.

### Instructions, history and governance

| Item | Decision and reason |
|---|---|
| The 8–12 card deck, initial merges, deck ablation and minimum surviving deck size | **Archive (e).** Keep only `invent-representation` / `redescribe/1`. Whether unification belongs under analogy or contradiction under assumption variation makes no difference to this test. |
| `cards.json`, trigger index, 129-entry `index.json`, dynamic loaders, context residency budgets | **Cut (a).** The assigned instruction goes in one fixed prompt slot; there is no retrieval decision. |
| 18-, 6- and 5-field schemas; triggers, `flat_if`, probe templates, next skills, numeric step/token quotas, named intermediate deliverables and runtime source pointers | **Merge (c).** Use one frozen instruction with concrete construction steps; put the output contract and budget in the common interface. Keep the hash and provenance outside the prompt. |
| `PARENT-HUB.md`, choosing tables, seven meta-patterns, `SEQUENCES.md`, “what came next,” `DISCOVERIES.md`, coverage maps, worked stories and historical skill files | **Archive (a).** They explain why someone wrote this instruction, not whether to execute it on an assigned trial. Do not update coverage as a release obligation. |
| Trap counts, historical specificity threshold, multi-fit adjudication, Fleiss kappa or clustering gate | **Archive (d).** Agreement about how to label successful episodes cannot establish that following a label’s procedure helps an agent. |
| `sciences/`, `ADDING-A-SCIENCE.md`, domain adapters, per-science weights and “universal” labels | **Archive (e).** Even a positive first experiment only establishes an effect for one representation task distribution. There is no current need for a plug-in interface. |
| Decision manifest as requirements ledger, supersession graph and runtime allowlist; competing active direction documents; mandatory panel reruns | **Merge (c).** Keep one frozen experiment specification and load explicit inputs from it. Archive the design history, including review gaps; reviewer agreement is not a release gate. |

### Selection, execution and feedback

| Item | Decision and reason |
|---|---|
| `route.py`, `router.py`, `router.json`, `weights.json`, ranking, trigger filtering, top-three choice, uniform card selector, exploration rolls, bonuses and propensities | **Cut (a).** With one eligible card these mechanisms select nothing. Keep experimental arm assignment in the harness, not exploration inside Steward. |
| Six versus eight tags, quoted evidence, nearest weak tag, tension statement, V2 pre-move feature extraction | **Cut (a).** No v1 decision consumes a diagnosis of stuckness, even if it is mechanically correct. |
| `STEWARD.md` as a controller, `WORKFLOW.md`, `state.json`, typed workspace slots, rewritten state note, generic map–tag–select loop, step records and four-/eight-step chains | **Merge (c).** A bounded runner needs the visible packet, instruction and at most the current draft and its execution result. The actual candidate is better working memory than a summary of it. |
| Stall flags, `chain/swap/invert/drop`, invention rolls, `ad_hoc_recipe`, `INNOVATE.md` | **Cut (e).** Mutation changes the treatment during measurement. A revised instruction can be a separately frozen candidate later. |
| Runtime Referee, `probe.py`, model-authored probe code, probe templates, sandbox/retry protocol, live oracle and mandatory self-check or proof hierarchy | **Cut (e).** Execute the candidate on visible inputs if that helps construction; do not expose a usefulness verdict. A script chosen by the submitter tests what the submitter thought to ask, not the hidden endpoint. |
| Repeated flats, retry blocks, exact-scope dead-end witnesses, best-survivor selection, mandatory two predictions, fallback “sharp question” and ungraded real-problem handoff | **Cut (a).** The only exit is one locked representation or a failed submission. No later move reads a dead-end record, and no question substitutes for a map. |
| Astra’s prescribed draft narration and universal 2,000/800-token limits | **Merge (e).** Keep a draft map, visible inputs and bounded execution; do not require a prose theory of the collision. Price the limits in the pilot and give both arms the same opportunity to inspect and revise. |

### Records and learning

| Item | Decision and reason |
|---|---|
| Separate Log component, `traces.jsonl`, step plus session summaries, nested attempt history, general event store and `OfflineUpdate` / `LibraryDiff` | **Merge (c).** One harness-owned attempt identity joins assignment, raw output, locked submission, cost, terminal status and offline score. Keep crash-safe writes; a second logging subsystem adds no evidence. |
| `FAILURES.md`, 16-field failure reports, ten failure types, `worked/partial/flat` recoding, V2 failure library, free-text “ruled out” and future typed learning events | **Cut (e).** Preserve the raw score, invalid submission, timeout and infrastructure status; do not turn them into a theory of why the agent failed. |
| `SELF-LEARNING.md`, automatic edits, online reranking, offline IPW/refit, historical priors, shrinkage, 30-sample cells and 100-attempt updates | **Cut (a).** A frozen one-card policy has no parameter to update. Historical successes are not trials from either arm. |
| Evaluator service, recurrence mining, parent/sequence challenges, promotion gates, Holm versus per-candidate alpha, pruning and mutation stop cycles | **Merge (e).** Keep a batch scorer and the registered paired analysis. There is no candidate portfolio to correct for or promote; repeated rewrites must not be tested against the same opened set. |
| Bit-exact LLM replay and general-purpose content-addressed replay infrastructure | **Cut (b).** A hosted model need not regenerate the same output. Store actual inputs or reconstructible references, outputs and versions so scoring can be replayed without rerunning the model. |
| Separate claims table, release-policy document, `RESULTS.md` and proof dashboard | **Merge (c).** Append the decision and its scope to the report identified by the experiment specification. Do not maintain multiple accounts of what passed. |

### Assay and evaluation program

| Item | Decision and reason |
|---|---|
| General engine platform, family quotas, prescribed brute-force solve rate, mandatory transform-locked worlds and simulator adapters | **Merge (e).** Use one named generator, hidden consequences and one independent fixed consumer. Test for shortcuts directly; designing worlds to reward a prescribed transform risks baking in the treatment. |
| Prototype 0.22 versus 0.94 headline as evidence, prior, control or power estimate | **Archive (d).** It compares author-written procedures, not model instructions. Keep the solver only as a checker regression fixture. |
| Four-/six-arm proof, best-of-*n* base, history placebo, shuffled/random routing, full Steward, Astra’s third length-placebo arm | **Cut (e).** Card versus a strong generic instruction is the deployment choice. Give generic the same interface, calls, tools and spending ceiling; a third arm could explain a win later but cannot replace that comparison. |
| Continuous in-loop randomized trials **and** a separate general forked-trial platform | **Merge (c).** Run the two arms independently on the same visible packets through the same runner, in randomized order with fresh contexts. This is a paired trial, not two trial systems. |
| Competing primaries: raw accuracy, mean delta, GDR, verified artifacts per 10k tokens and arbitrary +5/+10 release bars | **Merge (c).** Use the consumer’s augmented-minus-raw benefit, with application and decoding cost charged, to define *qualifies* before confirmation; use the paired difference in qualification rates as the sole decision endpoint. Retain signed deltas and actual costs for diagnosis, including harmful maps. |
| Fixed 30/60/100/250 trial counts, three repeats by default, mandatory 90% power for a preset five points, 5% mean-cost tolerance | **Cut (e).** Price the smallest useful effect and needed precision from development data. Count independent tasks, not hidden rows or repeated model calls, as independent evidence. |
| Mandatory sealed external tranche, blind expert panels, real-data bridge, immediate independent-family release gate | **Archive (e).** Fresh instances suffice for a claim explicitly restricted to one frozen generator; they do **not** establish transfer. Pay for independent mechanisms, real tasks and blinded downstream users when making those claims, not before finding a local effect. |
| Astra’s feature grammar, eight-feature/64-node bounds and depth-two tree as a permanent discovery interface | **Demote to assay configuration (e).** A bounded language and a weak, fixed recipient are sensible first implementations. A win is evidence about that recipient and interface, not a reason to impose them on future mathematics. |

## B. Must not cut

1. **One executable move and one competent independently frozen generic instruction.** Both ask for the same representation; only one prescribes the construction procedure. Without the first there is no intervention. Without the second a win can mean merely that the agent was finally told what to submit.
2. **A calibrated downstream-use assay.** Run the same pinned consumer on original observations alone and with the submitted representation. On development cases, try genuinely useful alternative maps, aliases, constants, lookup tables, invalid expressions and expensive decoders. If qualification tracks syntax, leaked labels or unpaid compute rather than hidden benefit, there is no instrument. Passing parser tests is not enough.
3. **A common, isolated runner with one binding submission.** For this card I would use Astra’s two calls: construct, inspect actual execution on visible examples, then commit. Generic gets exactly the same facilities. Without the lock and hidden-data boundary the test becomes search against a grader; without metering both input and output, it may just compare spending.
4. **The full denominator.** Allocate the attempt ID before the model call. Record every assigned attempt, even if the process dies before writing an artifact. Retain the packet, arm, frozen versions, output, actual cost and raw verdict; register infrastructure-failure handling in advance. A log containing only closed successes and ordinary failures is not the denominator.
5. **A frozen, affordable paired decision.** Commit the generator and fresh test split, arm texts, model settings, qualification threshold, worthwhile lift, sample size, spend cap and interval rule before confirmation. Report the paired estimate and interval: a lower bound above zero supports positive lift, not necessarily lift above the worthwhile margin. If that stronger claim is required, test the bound against the margin. An adequately precise miss retires this card for this setting; an imprecise run authorizes nothing.
6. **A scoped result and an unopened next test.** Record the decision against the exact snapshot. A local pass can fund another experiment; it does not validate historical groupings, a library, transfer or “smarter at discovery.” A rewritten card needs fresh confirmation.

## C. Verdict on the deepest disagreement

**Astra is right for v1.** The merged system asks whether selecting, chaining, checking and sometimes mutating ten cards helps. Even a clean win would not say whether one reusable instruction was worth shipping. Conversely, the comparison that could kill the first card is cheap and direct. Do it first. This does not establish that one move is the right eventual product.

I would reverse that decision **one mechanism at a time**:

- **Second card:** a local pass justifies testing another specific procedure with its own competent control. An independently authored family is required for a transfer claim, not for permission to write the second experiment.
- **Router:** show that useful cards trade places on a shared task distribution as a function of features available *before* selection. Then freeze a selector and beat both the best fixed card and uniform selection on fresh tasks at matched cost. Two cards winning on two explicitly requested output types justify caller dispatch, not learned routing.
- **Runtime referee:** show that cheap, independently valid feedback changes a subsequent construction and beats an equally budgeted visible-execution-and-revision control on a separate hidden endpoint. Detecting errors is not enough; the agent must recover enough useful artifacts to pay for checking. That result could justify feedback even with one card.
- **Chaining:** show that a specified two-move sequence beats its best single move with the same total resources. Do not infer synergy from logs in which a hard problem caused both a second move and a failure.

## D. Where consensus is wrong

**Shared keep I would cut: the archive as a maintained system layer.** All three preserve historical material at least for authors. Preserve attribution and a frozen source snapshot, but cut the dedicated component, migration project and ongoing curation requirement. A human should be able to trace the card’s origin; Steward should not need an archive build to run one prompt.

**Shared cut I would qualify: the worked example.** All three remove long historical worked stories from runtime; that is correct. It would be a mistake to turn that into a ban on a worked *interface* example. Give both arms the same tiny, task-neutral example of a valid map, its execution and the serialized submission if development tests reveal format errors. It must not illustrate the hidden transformation. Losing trials to an ambiguous protocol measures interface literacy, not discovery.

I see no shared cut that warrants restoring a whole subsystem. The one thing worth restoring from the earlier forked-trial proposal is its **paired counterfactual**—the same problem, separately attempted under both instructions. Astra already restores that experimentally. Keep the comparison; delete the platform.
