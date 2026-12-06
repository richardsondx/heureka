Build the repo around **executable transformations of a problem state**, not around biographies, theorems, or subject headings. Use subject headings to audit coverage; use transformations to retrieve skills. Those are different indexes. An agent stuck on a counting problem may need a move catalogued under dynamics, and an agent working in dynamics should not have to load the history of counting to find it.

## 1. Architecture: separate the archive, the skill library, and the runtime image

I would use four identifiers:

- `discovery_id`: a particular contribution, such as a new representation of a particular class of objects. Not “all of Fourier analysis.”
- `episode_id`: a proposed generative step in a discovery. A discovery can have several episodes, and there can be competing reconstructions of an episode.
- `skill_id@version`: a reusable program implemented by one or more episodes.
- `attempt_id`: one execution against one problem state, including executions that emit nothing.

Do not promote a modern reconstruction to a claim about what a discoverer actually did. A reconstruction can be an excellent executable skill even if its historical provenance is unknown.

```text
coverage/
  subjects.yaml                    # versioned MSC codes initially; many-to-many
  inventories/<source>.jsonl       # handbook/survey/syllabus entries with locators
  ledger.parquet                   # inventory entry -> discovery or coverage gap
archive/
  discoveries/<id>/record.yaml
  discoveries/<id>/episodes/<id>.yaml
  discoveries/<id>/sources.jsonl
library/
  types/*.yaml                     # object, obstruction, action and artifact types
  skills/<id>/<version>/
    card.yaml                      # cheap retrieval record
    program.yaml                   # typed generative steps
    examples.jsonl                 # episode + concrete variable bindings
    contrasts.jsonl                # near misses and failure cases
    fixtures/                      # input, admissible step traces, output shape
  compositions/<id>.yaml           # reusable multi-skill DAGs
  candidates/<id>/                 # same skill files + parent/edit metadata
hub/
  route.yaml                       # selection and budget policy
  build_patterns.py
dist/<release>/
  catalog.sqlite                   # cards, graph edges, bitmaps/postings, FTS
  patterns.parquet                 # learned route statistics
  manifest.json                    # schema, source commits, model/data versions
runs/<split>/<attempt_id>.json
eval/                              # isolated from runtime image
```

**Coverage is a ledger, not a completeness claim.** For each area ingest a named, edition-specific inventory; have an area editor decompose broad entries into contributions. Ledger fields: `source_entry`, `locator`, `subject_ids[]`, `discovery_ids[]`, `inclusion_reason`, `status` (`untriaged`, `out_of_scope`, `missing_source`, `record_only`, `has_episode`, `has_runnable_skill`), `editor`, `review_date`. Report, for example, “73 of 126 in-scope entries in these three inventories have a runnable episode,” plus uncovered subject codes and disputed inclusions. Deduplicate by contribution, not by translated theorem name. This makes adding an entire neglected subject an identifiable job.

**Runtime image.** Build SQLite from validated source files. At startup load the state schema, the routing policy, and the small obstruction vocabulary. For each problem, query indexed input/output types, obstruction tags, and full-text descriptions of the obstruction. Union the top 20 lexical hits with the best 20 typed matches; never require a subject match. Discard *known-false* hard prerequisites, not unknown ones. Rank card metadata in code. Put at most three cards of 150 tokens each into agent context. Load only the selected program, one bound example from another problem family, and one contrast, with a combined cap of 2,000 tokens. Keep provenance locators available for inspection, not in the default prompt. If retrieval misses, broaden one type up its hierarchy before requesting more context. Log which stage eliminated each considered skill; otherwise poor retrieval will look like poor generation.

## 2. Grouping: use a typed causal skeleton

The grouping question is: **after renaming the domain objects, could the same program generate the characteristic new artifact in both episodes?** “Introducing an auxiliary object” is not such a program. It does not specify how to choose the object.

For example, a skill for *retaining a boundary summary to close an update* might contain:

```yaml
id: retain-boundary
version: 1
inputs: {family: incremental_constructions, update: extension_rule}
cues: [scalar_update_not_closed, same_record_different_extensions]
requires: [can_describe_one_extension]
steps:
  - {op: generate_collision, bind: [history_a, history_b],
     where: "same current record; different next contributions"}
  - {op: extract_distinguishing_observation, from: [history_a, history_b],
     bind: boundary_feature}
  - {op: propose_summary, using: boundary_feature, bind: q}
  - {op: rewrite_one_extension, in_terms_of: [q, extension_symbol],
     bind: transition}
  - {op: emit, fields: [q, initial_state, transition, readout, unresolved_cases]}
output: candidate_state_model
stop: {max_feature_proposals: 4, max_trace_extensions: 16}
near_miss: "Appending an identifier for the entire history separates every pair
            but gives no reusable update economy."
```

Each `op` needs an implementation contract. For example, `generate_collision` enumerates or samples pairs of short histories bucketed by the current record and compares their permitted or weighted extensions. If extension behavior is available only symbolically, an agent operator must return a pair **and the distinguishing extension**, not a paragraph claiming a collision. `extract_distinguishing_observation` proposes a feature expression in a domain-provided vocabulary. The executor can therefore run out of pairs, features, or budget at identifiable steps. This specific skill is narrower than the whole idea of state augmentation.

**Admission procedure:**

1. Encode each episode independently as `starting representation → obstruction → intermediate bindings → generated artifact`. Mark source-supported steps versus inferred steps.
2. Bind the proposed skill's variables to episode objects. Require the same hard prerequisites, essential operations, dependency edges, and output contract. Independent operations may commute. Domain-specific primitives may differ if their declared semantics agree.
3. Run a masked replay: give an editor or agent the initial state, primitive vocabulary and program, but not the historical endpoint. Require a trace generating an artifact of the intended kind. Do **not** require rediscovery of the exact notation or strongest theorem.
4. Try a contrast with similar language. For example, diagonalizing a known transition matrix and inventing the boundary states from which to build that matrix both “use a matrix.” Only the second needs histories indistinguishable under the present record. Removing the collision/feature operations should break that replay, not the diagonalization replay.
5. If replay requires a domain adapter that effectively contains the answer, reject the binding. Store borderline records as `possible_instance` with `missing_binding`, `alternative_skill`, and reviewer disagreement; exclude them from positive training counts.

If a discovery first invents boundary states, then encodes transitions linearly, then changes basis, store three episode nodes with typed artifact edges. Do not count all three as independent successful solutions of the original problem. If the chain recurs, publish a composition pointing to the primitives; do not merge the primitives.

## 3. Pattern emergence and the hub

Extract **two different patterns**. The first is structural: align bound traces within a skill, replace differing typed constants by variables, retain shared dependency edges, and list optional branches with instance IDs. Have an editor test the generalized skeleton on a held-out instance and a near miss before publishing it. If generalization leaves an operation like `find_useful_structure`, split the group or implement that operation. Agreement on prose is not evidence that a step is executable.

The second pattern is a **routing rule**. Its observation unit is an attempt, not a celebrated historical success. Example materialized row (illustrative numbers):

```yaml
when: {obstruction: scalar_update_not_closed, extension_access: explicit}
action: retain-boundary@1
attempts: 18
useful_artifacts: 10
distinct_problem_families: 6
median_cost_units: 2.1
failure_histogram: {no_collision: 3, no_compact_feature: 4, budget: 1}
after_failure:                         # conditional, not global popularity
  no_compact_feature:
    - {next: encode-series@1, attempts: 5, useful_artifacts: 2}
evidence: runset-041
```

Here `useful_artifact` means a downstream consumer used the representation to perform a previously blocked operation within a fixed budget, not that the resulting conjecture was proved. Keep separate labels for `emitted`, `distinct_from_input`, `used`, and `later_validated`; missing feedback is not failure.

**Decision rule for v1:** filter by type and prerequisites; match the most specific cue cell with attempts in at least three independent families, otherwise back off by dropping the least-supported cue. Rank by `(useful + 1)/(labeled_attempts + 2)` divided by median execution cost, in fixed units (e.g., thousands of model tokens with tool time separately capped). Use family-balanced counts so 100 variants of one exercise cannot dominate. With no run data, use cue overlap divided by declared budget and mark the ranking `cold_start`; do not invent success rates from history. Reserve one in ten development runs for random selection among eligible skills, recording selection probability. Freeze statistics during evaluation.

First, second and third are **contingent choices**. After `no_compact_feature`, requery with that failure as a cue and use conditional rows when supported. After success, requery on the emitted artifact type. Never rerun the identical skill on the identical state and bindings. This is what the parent hub does; it need not be an enormous language-model summary.

## 4. One runtime trace

Suppose the agent wants a compact length recurrence for weighted words avoiding `aba`. Its scalar total loses information.

1. **Normalize the stuck state.** Record `goal=length_enumerator`, `objects=words`, `extension=append(a|b)`, `representation=one_weight_per_length`, `obstruction=next_increment_depends_on_hidden_suffix`, `available_ops=[suffix,compare,append,weight]`, `tried=[constant_branch_factor]`, `budget=3 attempts`. Preserve the original task text. Separate observed facts from guessed cues.
2. **Retrieve and rank.** `retain-boundary` has both an extension rule and evidence of lost information. `encode-series` has a sequence to encode but no known relation among its coefficients. `change-basis` lacks a linear operator and is ineligible. If no supported routing statistics exist, these are cold-start reasons, not calibrated odds.
3. **Bind and execute.** Histories `aa` and `ab` have equal length, but appending `a` is legal only for the former. A last-letter feature separates them but fails on `bb` versus `ab`. A second proposal retains the longest suffix that is a proper prefix of `aba`: empty, `a`, or `ab`.
4. **Emit an artifact, not advice.** With symbol weights \(x,y\), emit initial vector \((1,0,0)\), the state meanings, readout “sum coordinates,” and update
   \[
   (E,A,B)\longmapsto (y(E+B),\,x(E+A),\,yA).
   \]
   Attach `novel_relative_to_state=three_suffix_classes`, `assumptions=[multiplicative_symbol_weights]`, `unresolved=[minimality, closed_scalar_form]`. The next agent can use the vector update without a proof of minimality.
5. **Handle a miss explicitly.** If no compact feature is found, emit `status=no_compact_feature`, the pairs distinguished so far, rejected features and remaining budget. Keep these negative bindings; a different move may use them. If a collision could not be generated because extension access was missing, request that input instead of treating it as negative evidence about the skill.
6. **Persist the attempt.** Log `task_family`, `state_hash`, `release`, `retrieved_ids`, `rank_features`, `chosen_id`, `selection_probability`, `bindings`, `step_trace`, `artifact_ref`, `failure_code`, `tokens`, `tool_ms`, `downstream_use`, `feedback_source`. Update routing statistics in a later build, not inside the current conversation.

**Workflow invention:** accept edits to the same program IR: splice compatible output/input ports, reorder independent nodes, replace a domain binding, delete a step if its consumers can be rebound, or invert a transformation by replacing it with a typed preimage-generator. Inversion is not automatically well-defined. Reject unbound variables, cycles without budgets, and unimplemented operations. Store `status=candidate`, `parents=[id@version,…]`, `edit_script`, `originating_attempt`, `expected_advantage`, and `known_failure` alongside the normal program. Give candidates a separate exploration budget. Promote only after useful outputs on two fresh families and a budget-matched comparison against the unedited parents; retain unsuccessful mutations as negative data.

## 5. Expansion to science

Keep the core contract: **state, obstruction, typed transformation, generated artifact, attempt outcome**. Extend the type system and adapters rather than creating a second hub.

For example, a physics plugin could add `observable`, `dimensioned_quantity`, `idealized_system`, `instrument_model`, `candidate_scaling_variable`, and `measurement_design`. A scaling move consumes quantities with units, proposes dimensionless combinations, and emits candidate axes on which apparently different response curves might coincide. The dimensional calculation can be deterministic; choosing which physical quantities matter is a generative step with alternatives. Preserve both in the trace.

An experimental artifact needs additional fields: `intervention`, `observable`, `control_condition`, `instrument_range`, `resolution`, `confounders`, `predicted_discriminating_outcomes`, `resource_estimate`, `authorization_required`. “Imagine varying the container size while holding density fixed” becomes a structured counterfactual with specified held-fixed quantities and a predicted observable, not a tag called `physical_intuition`. Emitting a design does not authorize running it. Store execution, measurement uncertainty and downstream interpretation separately; an unrun design is not a negative observation.

Cross-domain transfer is an explicit mapping: `source_role → target_object`, `preserved_relation`, `broken_assumption`, `adapter`, `target_output`. Track the earliest *documented* instance separately from the first instance catalogued. A transfer gets the same skill ID only if the grouping test passes; otherwise record `inspired_by`. A formal analogy can generate a worthwhile candidate without warranting a shared mechanism.

## 6. V1: small enough to falsify

Start with **four skills, three curated instance reconstructions each**. These are proposed executable reconstructions, not assertions about historical psychology:

| Skill | Three source constructions |
|---|---|
| Retain a boundary summary | suffix states for forbidden words; occupancy masks for strip domino tilings; carry states in digit-addition counting |
| Encode a recurrence as a series equation | Fibonacci ordinary generating function; Catalan convolution equation; exponential generating function for set partitions from the distinguished-block recurrence |
| Quotient by relabeling that preserves updates | Hamming-weight classes in hypercube walk; occupancy counts in independent identical two-state chains; cycle-type classes in random-transposition walk |
| Mark a local event by an auxiliary variable before aggregation | ascent marking in Eulerian polynomials; peak marking in Dyck paths; fixed-point marking in permutation enumerators |

Supply one typed program, three replay fixtures, and at least two close contrasts per skill. Include combined tasks where retaining a boundary and marking an event are both needed. Twelve instances test the plumbing, not breadth of mathematics.

**Example sealed task.** A stream starts with two blank memory slots. On each tick it chooses one of \(m\ge3\) colors. A choice matching the *older* slot is forbidden; a match with the newer slot earns a point, as does introduction of a color absent from both slots immediately after a scoring tick. At most one point is awarded per tick. Shift in the chosen color. Ask for a representation generating the score distribution at arbitrary length \(n\), using a number of states independent of \(m,n\). Do not supply a recurrence or name a skill. This is not just “compute the first ten values”: a useful artifact must discard color identities, retain sufficient coincidence/blank information and score history, and account for multiplicities. A scorer can run a submitted transition generator with weights \(1,z\) against direct enumeration on small hidden inputs. It need not prescribe the intended state labels.

**Trial design.** Freeze programs before an independent author writes 24 tasks across six held-out families, including tasks where the most lexically similar card is wrong. Run the same model in three arms: no library; retrieval of the same historical examples and descriptive cards without executable steps; full runtime. Match total tokens, tool access, number of attempts and time cap, counting retrieved tokens. Randomize presentation, use paired seeds, and blind artifact scoring. For each task predeclare the artifact interface, forbidden shortcuts, downstream operation, and resource bound. For the stream task, reject enumeration of named color pairs even if numerically correct: inspect the state schema and require transitions parameterized by \(m\), not a table rebuilt with \(m^2\) entries.

**Decision gate:** count a task solved only when the agent emits a non-given representation meeting the interface and the independent consumer can use it within budget. Proceed to a larger trial only if the full runtime solves at least five more of the 24 tasks than **each** baseline, with gains in at least three families. Report paired wins and losses, costs, retrieval misses, execution failures and sensitivity to seed; this small gate is a pilot, not a population-level claim. If examples alone match the runtime, keep the archive but do not scale workflow authoring yet. If oracle skill selection helps but the hub does not, fix retrieval before adding instances. The experiment should distinguish a useful archive, a useful transformation library and a useful selector: success of one is not evidence for all three.
