# Astra Architecture Draft (GPT 6.2 Astra)

> Re-run note: this draft was produced on 2026-12-04 after OpenRouter credits were restored, replacing the earlier credit-limit failure note. Verbatim model output follows.

# Heureka: Steward v1

**Ship one move: invent a representation.** Steward gets two tries at producing a useful representation of a problem. It sees the problem and the consequences of its first construction on visible examples; it never sees an assay score. At the deadline it submits one artifact, not a story about what it discovered.

This tests a narrow but necessary claim: giving a competent agent an executable discovery move helps it produce something that another process can use, at the same cost as unaided discovery. It does not test whether Steward can recognize a historical move, write a proof, or route among ten moves.

## Components

| Component | One job | Inputs | Output | What changes because it exists |
|---|---|---|---|---|
| **Card** | Specify a construction the agent would not otherwise be required to try. | At authoring time: a proposed move and historical cases. At runtime: just a pinned card ID. | A short, immutable instruction. | Steward must construct a new description and inspect a consequence of using it, rather than merely brainstorm descriptions. |
| **Runner** | Run one bounded attempt. | Problem packet, pinned instruction, model, resource limits, seed. | One submission and an append-only trace. | Steward gets a second call with its candidate and visible examples, not its whole transcript or a fresh start with no memory. |
| **Assay** *(offline)* | Measure the usefulness of the submitted artifact to a fixed recipient. | Submission, original problem data, hidden evaluation data, pinned consumer. | A score record. | Nothing changes during an attempt. Across releases this determines whether the card ships. Without that decision it would not belong in the design. |

Only the first two are in Steward's runtime. There is one model, not a proposer and a critic. The control uses the same runner with a different instruction.

## Starting deck

**One card, `redescribe/1`:**

> Pick a distinction the current description makes awkward to express. Define a map from the given objects to new coordinates or relations in which that distinction should be easier to express. Apply the same map to two visible objects for which the difference matters. Say what becomes distinguishable, or what the map accidentally collapses. Keep, repair, or replace the map; return the map itself.

The card specifies an operation, not a strategy for any particular problem family. A change of notation alone is admissible; it earns nothing unless the recipient benefits. There are no trigger questions: the v1 caller explicitly requests a representation. Other requests are outside scope. One card is enough because it can fail a meaningful test on its own. A second card would introduce a second question—when to use which—before we know that either helps.

## Data flow and persisted records

`manifest + visible packet → runner(card or control) → submission → offline assay → score`

Use content-addressed files and JSONL records. The manifest pins the experiment; it does not contain Steward's evolving beliefs.

```text
manifest = {version, packet_set_hash, arm_instruction_hashes, model_snapshot,
            decoding, runner_hash, limits, consumer_hash, split_commitment,
            analysis_plan_hash}
packet   = {id, goal, input_schema, visible_examples, submission_schema}
event    = {attempt_id, packet_id, manifest_hash, arm, seed, turn,
            input_hash, output_ref, billed_tokens, status}
draft    = {map, visible_pair, predicted_consequence, observed_collision_or_limit}
submit   = {attempt_id, map}
score    = {attempt_id, assay_hash, family_id, baseline, augmented, delta, status}
```

`output_ref` points to the actual model output for replay. The runner has no access to hidden examples, scores, family IDs, or the split key. It writes events directly; there is no logging agent. The only mutable working memory is the draft. Its claims are hints to the next call, never outcome labels.

For the first assay, use classification problems over short integer vectors. A map is a JSON list of at most eight scalar feature expressions, at most 64 syntax nodes total. Publish the grammar to every arm: input coordinates, small integer constants, arithmetic, absolute value, min, max, equality and order tests. Use a total interpreter with bounded integer semantics; no arbitrary code, target labels as inputs, or calls outside the expression. This limits what v1 can discover, but makes a submitted object portable and cheap to use.

## Runtime loop

1. **Open the packet.** Reject an incompatible schema before assigning an arm. After assignment, failures count. Load the visible packet, common grammar and assigned instruction. No library search.
2. **Construct.** Give Steward one call to produce a draft. Cap the visible packet at 2,000 tokens, the draft at 800 output tokens. Both arms have the same fields; the generic arm is equally entitled to compare examples and revise.
3. **Inspect.** Parse the map and evaluate it on the selected visible pair. Put the two actual feature vectors, or a syntax error, in the next input. This is ordinary execution, not grading. It tells Steward, for example, that two objects it meant to separate still coincide. No hidden labels or consumer feedback are needed.
4. **Commit.** Give Steward the packet, instruction, draft and inspection result, with 800 output tokens to emit one final map. Stop even on an invalid map. No best-of sampling, retry on failure, or selection by self-rated novelty.
5. **Close.** Persist the submission and resource use. Score later. On an ungraded real problem, return the artifact and its visible example with status **unassessed**.

## Deliberate cuts and disagreements

- **Cut the router, tags, learned weights and exploration probability.** Uniform selection over one card is not a component. Randomize *experiments*, not Steward's next action. Historical successes supply possible instructions, not probabilities of success. The 28% multi-fit rate is a reason not to train on putative “correct move” labels.
- **Cut sequences, coverage maps, source pointers in prompts and historical stories.** Keep provenance with the authoring files. None tells Steward whether its current map collapses two relevant cases. Do not load the archive, even when context is available.
- **Cut the four-move loop and rewritten general state note.** A second call must inspect or change an actual candidate. Repeatedly summarizing a problem can consume the entire budget without making anything.
- **Disagree with a runtime referee requirement.** Execution of a map is often possible when evaluation of its usefulness is not. Keep those separate. Do not substitute LLM confidence when no checker exists.
- **Agree with one card and one primary assay; disagree that a generated-world win alone should unlock routing work.** First establish independent transfer. Also cut the separate evaluator service: a frozen batch script can join submissions to outcomes and run the registered analysis. There are no weights to refit.
- **Do not use the retracted prototype as a baseline, prior, or power estimate.** A strategy written by the world authors tests whether they understood their own worlds.

## Release experiment

**Freeze before opening the test.** Develop the runner and consumer on public development families. A separate team supplies sealed families after the grammar and instructions are frozen. Split by generating mechanism, not by instance seed; renaming variables does not make a new family. Before unsealing, register sample sizes using development-family variance for 90% power to detect a five-point paired gain. If the available independent families cannot support the test, report a pilot, not a release result.

Run three paired arms on every packet:

1. **Generic:** “Design the most useful additional features you can for the stated task. Use the examples, inspect your draft, and submit your best map.” This is the primary alternative a user could actually deploy.
2. **Placebo:** generic instruction plus length-matched neutral material restating the interface, with no construction procedure. This tests whether extra instructional attention suffices.
3. **Card:** the common task plus `redescribe/1`.

Use identical packets, inspection, two-call limits, model and decoding. Pair seed schedules, randomize execution order, and use the same token-price ceiling including input. Report actual cost per arm; require mean card cost within 5% of generic cost for a matched-cost claim. Random routing and full routing are identical here and are not arms.

**Primary metric.** Fit a frozen depth-two decision tree on visible training rows using raw coordinates; fit the identical learner on raw coordinates **plus** the submitted features. Fix the fitting algorithm, tie breaks and hyperparameters before testing. `delta` is augmented minus baseline balanced accuracy on hidden rows. Invalid or absent maps leave the consumer unchanged and receive zero delta; harmful valid maps retain negative scores. Average within family, then equally across families. The primary contrast is card delta minus generic delta, not card accuracy versus chance.

**Generated-family gate.** Require at least **+0.05** mean paired gain over generic and a positive gain over placebo, with both lower simultaneous 95% confidence bounds above zero, resampling whole families. Report invalid rates, per-family differences and cost, including all assigned attempts. No interim success looks. Fail any gate: stop; do not add a router to explain away failure.

**Transfer gate.** Before seeing generated results, seal a second tranche of independently sourced, non-generated mathematical representation tasks. For this tranche all arms return a definition and two worked applications in plain text rather than feature JSON; the card stays unchanged. Each task owner specifies in advance a downstream question the representation should help answer. Two independent subject experts, blind to arm and randomized presentation order, try to use each artifact on a withheld case. Score success only if the expert obtains the specified result within the fixed time limit using the submitted representation; record the intermediate application so mere approval of elegant prose cannot count. Use different experts for competing outputs on the same case, counterbalance assignments, and average expert scores. Require **+0.05** card over generic in success rate with a paired, problem-family-clustered 95% interval excluding zero. Size this tranche separately; an underpowered or unavailable tranche means transfer is unestablished.

A generated pass and transfer failure licenses only the feature-construction result. Both passes license shipping **this move** for representation requests—not a claim about discovery in general. Any changed card gets a new version and fresh sealed tests. The next addition should be another independently testable move, not a mechanism for choosing among untested ones.
