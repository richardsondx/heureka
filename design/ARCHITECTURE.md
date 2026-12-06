# Heureka Architecture: the merged design after the trim panel

Sources: the Opus architecture draft (`panel/arch-opus.md`) and the Neon architecture draft (`panel/arch-neon.md`), which converged on almost every point without seeing each other, plus the earlier panel files (`panel/astra.md`, `panel/astra-solutions.md`, `panel/neon-solutions.md`, `panel/opus-challenger.md`, and the round 2 hostile reviews). This file was written before DIRECTION.md and DIRECTION-V2.md existed, and before the panel was complete. The panel is now complete: the Astra architecture draft (`panel/arch-astra.md`) and all three trim audits (`panel/trim-opus.md`, `panel/trim-neon.md`, `panel/trim-astra.md`) ran on 2026-12-04 after OpenRouter credits were restored. What they change is recorded in the final section, "After the completed panel." Where that section and the body of this file disagree, the final section wins.

## (a) The idea in 5 lines

1. Steward is one agent with a finite context and a metered budget, running a short loop on one problem at a time.
2. It carries a small deck of move cards, each a short procedure with a trigger test and a stop condition, and a numeric router that picks cards from measured results, not from historical fame.
3. Every artifact Steward produces goes to an external referee (an exact checker, a probe script, or blind graders) before it counts, so Steward never grades its own work.
4. Every attempt is logged, and an offline evaluator, never Steward mid-run, refits the router and gates new cards from that log.
5. Everything else in the old repo (ledgers, coverage maps, hub prose, sequence mining) is archive: authoring material for humans, never loaded at runtime.

## (b) The components

Seven components. Each one answers the test question: what does Steward do differently because this exists?

### 1. Move Deck (`cards/`, plus a trigger index)
One job: hold the moves Steward can run, in a form short enough to load one at a time.
Inputs: human-authored cards, and candidate recipes promoted by the Evaluator.
Outputs: trigger lines (always resident, about 400 tokens) and one full card, loaded only when selected.
Card format, 6 fields, hard limit 800 tokens per card: id, trigger (2 to 3 yes or no questions answerable from the state note), steps (3 to 6 operations, each producing a named artifact), artifact (the required output type), flat_if (a concrete stop condition), sources (one line of archive pointers).
Starting deck, 10 cards: anomaly, analogy, vary-assumption, invent-representation, invent-object, thought-experiment, extremal, small-cases, diagonal, invariance. Two merges from the old 12 are already applied (see the trim table). The deck is a starting set, not a claim: the Evaluator cuts or merges any card that does not beat random selection.
What Steward does differently: it runs a named procedure with a stop condition instead of improvising from a prose essay about a breakthrough.

### 2. Router (`router.json` or `weights.json`, plus selection code)
One job: given Steward's state tags, return which card to run next, with the choice and its probability logged.
Inputs: 1 to 2 state tags from the fixed vocabulary (section c), tried moves, current weights.
Outputs: the chosen card id, its propensity (the probability it was chosen with), and an explore flag.
Rules both drafts share: weights come only from attempts with referee outcomes; on the first move of an attempt the Router explores with set probability (Opus draft: 0.25 uniform among eligible cards), which is what creates the denominator history never kept; cells need a minimum count of explored samples (Opus: 30, Neon: 30 grounded trials) before weights move far from the prior.
What Steward does differently: its move choice is measured, randomized often enough to learn from, and corrected by its own results instead of by which breakthrough is famous.

### 3. Steward Loop (`STEWARD.md`, plus the workspace state note)
One job: the runtime instructions Steward follows, and the small working state it carries.
Inputs: a problem, a budget (tokens and tool calls), a referee handle if one exists.
Outputs: step records, a final artifact with referee status, and one closed attempt record.
Resident context is capped (Opus draft: under 3k tokens before the problem): the loop instructions, the router weights, the card trigger lines. The workspace state note (at most 200 words, or a flat JSON state packet in the Neon draft) holds knowns, surviving artifacts, ruled-out dead ends, tried moves, and remaining budget. It is rewritten each move, and raw transcripts and raw history are never loaded.
Fixed state vocabulary, 8 signals (Opus draft wording; the Neon draft uses 6 tags for the same job, see unresolved items): S1 exception, S2 unproven-pattern, S3 load-bearing-assumption, S4 resemblance, S5 search-too-large, S6 no-fitting-object, S7 contradiction, S8 stable-quantity. Each tag needs a one-line quoted piece of evidence from the state note.
What Steward does differently: it works from a small, current, checkable state instead of rereading a library, and it can chain up to 4 moves per attempt, which fixes the old one-skill-per-loop contradiction with the ledger's multi-skill sequences.

### 4. Referee (`engine/` checkers and probe runner, plus blind graders for external tasks)
One job: decide whether an artifact counts, and meter the compute spent.
Inputs: an artifact and a problem handle.
Outputs: a verdict (pass, fail, or uncheckable, in the Neon draft: survived, refuted, trivial, error, or untestable), the evidence (a counterexample, a metric, capped in size), and compute used.
Forms: exact checkers over engine worlds, a sandboxed probe runner executing a fast falsification script Steward writes from the card's probe template (5 second default timeout, one retry on error), and blind graders for sealed external tasks. A self-check Steward runs itself never sets the outcome; it only steers the next step.
What Steward does differently: it stops building on artifacts a checker already killed, and its outcomes are facts it cannot talk its way out of.

### 5. Attempt Log (`attempts/log.jsonl`)
One job: the append-only record of every closed attempt, the only persisted runtime data.
Inputs: one attempt record per problem, written at loop close.
Outputs: the dataset the Evaluator learns from. Nothing else reads it at runtime.
The outcome in each record is derived from the Referee verdict, never self-reported: worked (target artifact passed), partial (an intermediate artifact passed), flat (nothing passed), blocked (budget or tooling failure), unrated (no referee exists yet, excluded from all learning until graded).
What Steward does differently: because the log exists and is trusted, the Router and the deck can improve between sessions instead of restarting from the same priors every time.

### 6. Evaluator (`eval/`, offline only)
One job: everything that learns or judges, run between batches, never inside Steward's context.
Inputs: the Attempt Log, frozen deck and router snapshots, sealed task tranches.
Outputs: a new versioned router file citing the attempt ids behind it, candidate promotion or rejection decisions, and RESULTS.md, one line per claim with its test id and result.
Its three tasks: refit router weights from randomized first moves with referee outcomes (inverse propensity weighting, shrunk toward the historical prior); gate candidate recipes (a recipe that recurs on at least 3 problems is tested against its best parent and its parents in sequence, at matched budget, one preregistered comparison); run the proof trials in PROOF.md on frozen snapshots.
What Steward does differently: nothing mid-run, and that is the point. Learning is batched, cited, and reversible, instead of six online rules rewriting files from self-graded data.

### 7. Archive (`archive/`)
One job: hold everything that informs humans authoring cards, and nothing Steward loads.
Contents: DISCOVERIES.md, COVERAGE-MATH.md, COVERAGE-PHYSICS.md, SEQUENCES.md, PARENT-HUB.md, sciences/ starters, ADDING-A-SCIENCE.md, panel/ history, long worked stories, the old 18-field skill files.
What Steward does differently: nothing directly. The archive earns its keep only when a human writes or revises a card from it, and a card revised from the archive is a new deck snapshot that must pass the same tests.

## (c) Steward's runtime loop

1. Receive the problem, the budget, and a referee handle if one exists.
2. Map: write the state note (knowns, unknowns, target artifact type: object, representation, conjecture, or question).
3. Tag: choose 1 to 2 signals from the fixed vocabulary, each with quoted evidence from the state note. If none fit, tag the closest one and mark it a weak tag.
4. Select: the Router filters cards whose trigger questions answer yes, ranks by weight, and samples. First move of an attempt explores with probability 0.25; later moves with probability 0.1.
5. Invent (optional, gated): if every eligible card is already flat on this problem, or a 0.1 invention roll fires, Steward may compose a candidate recipe from existing card ids with one operator: chain, swap, invert, or drop a step. The recipe is logged, and no new prose is written. It is not a skill until the Evaluator gate promotes it.
6. Run: load the one full card (or the recipe's parent cards) and execute its steps in order, producing each named artifact.
7. Check: send every hypothesis-type artifact to the Referee before building on it.
8. Flat test: if the card's flat_if condition fires, or every artifact fails, mark the step flat and record one line of what was ruled out.
9. Continue or stop: if budget remains, fewer than 4 moves have run, and no target artifact has passed, update the state note and return to step 3. Otherwise stop.
10. Hand off: deliver the final artifact with at least two testable consequences and its referee status (or the strongest ungrounded question, marked ungrounded, if nothing survived).
11. Close: write the attempt record with the referee-derived outcome and append it to the Log.

## (d) The data stores and their exact records

Only three record types exist at runtime, plus two versioned files. All are flat JSON.

State note (ephemeral, in context, rewritten each move):
```json
{"problem_id": "...", "knowns": ["..."], "target_artifact_type": "conjecture",
 "artifacts": [{"id": "a1", "type": "hypothesis", "summary": "...", "referee_status": "survived"}],
 "dead_ends": ["one line each"], "tried_moves": ["small-cases"], "budget_left": {"tokens": 16500, "steps": 5}}
```

Step record (one per move, held in context, embedded in the attempt record):
```json
{"step": 2, "signals": ["S2"], "evidence": "quoted line from the state note",
 "eligible": ["small-cases", "extremal", "invariance"], "card": "extremal",
 "propensity": 0.53, "explored": false, "candidate_recipe": null,
 "artifact": "...", "referee": "fail", "flat": true, "tokens": 4100}
```

Attempt record (one per problem, appended to the Log):
```json
{"attempt_id": "a-00412", "problem_id": "...",
 "source": {"kind": "engine", "generator": "seqrule", "version": "1.3", "seed": 9911},
 "snapshot": {"deck": "d7", "router": "r12"}, "budget": 60000,
 "steps": ["step records as above"], "final_artifact": "...", "final_referee": "pass",
 "outcome": "worked", "ruled_out": "one free-text line", "cost_tokens": 41200}
```

Versioned files: the card files (deck snapshots, id plus hash) and the router weights file (one row per signal and card cell: attempts, explored count, worked rate, version, and the attempt ids the current weights were fit from).

Offline only: sealed tranche task files (never opened by Steward or used for fitting), RESULTS.md (one line per claim: claim, test id, snapshot ids, result), and the archive listed in component 7.

## (e) The trim table

What was cut or demoted, who proposed it, and the reason. Reason codes from the panel mandate: (a) does not change what Steward does next, (b) cannot be built reliably, (c) duplicates another mechanism, (d) untestable, (e) costs more than it returns. Stage 2 audit calls failed (credit limit), so this table is built from the cut sections of the two architecture drafts and the round 1 and round 2 panel files.

| Item | Action | Proposed by | Reason |
|---|---|---|---|
| 18-field SCHEMA (power, source lists, worked story, self-questions, next skills, known failures, candidate fields) | Cut to a 6-field card | Opus draft, Neon draft | (a) and (e): only trigger, steps, artifact, and stop condition change behavior; stories anchor and burn context |
| PARENT-HUB.md prose: 7 meta-patterns and the prose choosing table | Cut, replaced by the numeric Router | Opus draft, Neon draft, Opus round 1 | (a) and (d): prose that fits every problem selects nothing; the horoscope risk |
| "What historically came next" table and SEQUENCES.md | Demote to archive | Opus draft, Neon draft | (d): patterns sit at or below the chance floor on 87 discoveries; chaining is measured from Steward's own log instead |
| DISCOVERIES.md ledger, COVERAGE-MATH.md, COVERAGE-PHYSICS.md | Demote to archive | Opus draft, Neon draft | (a): authoring inputs; coverage counts measure the library, not Steward |
| index.json with 129 mixed entries (skills plus coverage items) | Cut as a router index | Opus draft, Neon draft | (a) and (e): routing to a historical episode is not a move; 129 entries guarantee sparse routing data |
| Trap detectors (3 repeats, 2 problems, 2 domains rule) | Cut | Opus draft | (b): thresholds arbitrary, counts tiny; the card-level flat_if does the useful part |
| Cross-science pattern labels (universal vs science-specific) | Cut | Opus draft | (d): tested only on math, so the label is a claim with no test behind it |
| 10-type failure taxonomy and 16-field attempt record | Cut, replaced by referee-derived outcome plus one ruled-out line | Opus draft, Neon draft | (b): Steward assigned the types itself, so the failure library graded itself |
| SELF-LEARNING.md, all 6 online rules (known-failures feed, 5-attempt re-ranking, 3-flat flag, index fixes, candidate rules) | Cut, replaced by one offline refit rule | Opus draft, Neon draft | (b) and (e): six rules fed by self-graded, non-randomized data amplify noise |
| INNOVATE.md promotion after two productive uses | Cut, replaced by the budget-matched Evaluator gate | Opus draft, Neon draft | (d): two uses with no comparison cannot separate a new workflow from a renamed parent |
| Separate forked randomized trials apparatus (Astra round 1 solution) | Merged into in-loop first-move randomization | Opus draft | (c) and (e): the same denominator, produced continuously, at almost no extra cost |
| Fleiss kappa blind annotation and the 30 percent specificity rule | Demoted to an optional offline study | Opus draft (Neon draft keeps a clustering gate offline) | (e): it tests whether historians group alike, not whether Steward improves; card distinctness is tested by behavior |
| 6-arm proof test | Cut to 4 arms (base, placebo, random routing, full) | Opus draft, Neon draft | (c): shuffled-skills and random-skill arms isolate the same thing; random routing over real cards is cleaner |
| Holm correction across a candidate portfolio | Replaced by one preregistered comparison per candidate at alpha 0.01, plus a cap on candidates tested per cycle (Neon draft keeps Holm across candidates in a cycle; see unresolved) | Opus draft | (e): simpler and conservative enough at this scale |
| Engine headline result (0.22 baseline vs 0.94 skill-guided) | Retracted as evidence, kept as an engine self-test | Opus draft, Neon draft | (d): the guided strategy was hard-coded by the generator authors, so it shows the worlds reward the authors, not that cards help an agent |
| Engine as a runtime component | Demoted to the offline Evaluator | Neon draft, Opus draft | (a): Steward never touches it mid-run; its job is generating tests and verdicts |
| sciences/ starters and the full ADDING-A-SCIENCE.md procedure as a runtime path | Demote to archive until that science has a Referee and a sealed tranche | Opus draft, Neon draft | (d): without a checker or blind graders, a new science's cards cannot be tested, so they are text |
| unify-two-fields as its own card | Merged into analogy | Opus draft | (c): unification is analogy with a full dictionary; the procedure is identical |
| contradiction-as-exploration as its own card | Merged into vary-assumption | Opus draft | (c): both mean negate a load-bearing claim and develop the resulting world |
| Bit-exact replay of LLM runs | Cut; replay applies to checker and probe scripts only, plus seeded statistical replication | Neon draft | (b): hosted models do not support bit-exact replay across snapshots |
| Claims table as a separate release-policy document (Astra round 1) | Merged into RESULTS.md, one line per claim with its test id | Opus draft (Evaluator output) | (c): same enforcement job, one file instead of two |

## (f) What remains unresolved between the models

Shown honestly, not smoothed over:

1. State vocabulary size: Opus uses 8 signals, Neon uses 6 tags. Both agree it must be small, fixed, and evidence-backed; the count is unsettled.
2. Who picks from the shortlist: Opus has the Router sample the card (propensity logged, which the refit math needs). Neon has the Router return a top 3 and Steward pick, which reintroduces unlogged choice. The merged loop above follows Opus, because Neon's version breaks the denominator both drafts want.
3. Pass bar size: Opus sets the external tranche bar at plus 5 points with the interval excluding zero; Neon sets plus 10 points on both tranches. PROOF.md uses the stricter reading per stage and flags the disagreement.
4. Candidate statistics: Opus replaces Holm correction with one preregistered test per candidate; Neon keeps Holm-Bonferroni across all candidates in a cycle. Unsettled; the Evaluator must pick one before the first gate runs, and record the pick in RESULTS.md.
5. Forked trials: Astra's round 1 solution wanted a separate forked-trial apparatus; the Opus draft folds randomization into the loop and cuts the apparatus. Astra's own architecture draft is the missing input here (credit limit failure), so this disagreement is recorded as decided provisionally, not settled.
6. Verification inside the loop: round 2 hostile reviews argued that removing verification removes the signal that separates discovery from confabulation. Both drafts answer with the Referee and probe step inside the loop (generation stays the core, checking steers), but neither draft restores formal proof as a loop step. Whether a cheap self-check is enough on real problems, where no exact checker exists, is untested.
7. Whether the deck should start at 10 cards (Opus, with named merges) or 8 to 10 cards pruned by ablation from the 12 (Neon). The merged design starts at 10 and lets the Evaluator prune, which satisfies both only if ablation actually runs.

## (g) After the completed panel

Added 2026-12-04, when the missing panel calls ran: Astra's architecture draft and the trim audits from all three models. The audits each received all three drafts plus this file and DIRECTION-V2.md.

### Where the completed panel agrees with this architecture

- The archive stays out of the runtime. All three audits confirm the demotion of the ledger, coverage maps, sequence mining, and hub prose, and go further: freeze the archive, do not keep curating it.
- Outcomes must never be self-graded, the log must be written by the harness, and claims stay tied to named tests. All three audits list these as must-not-cut in some form.
- The retracted engine result (0.22 vs 0.94) stays retracted. No audit lets it back in as a baseline, a prior, or a power estimate.
- History is authoring material and a source of candidate instructions. It is not routing data and not evidence.

### Where the completed panel disagrees with this architecture

The disagreement is not at the edges. Astra's draft is far smaller than this design, and all three audits, including the audits written by the two models whose drafts this file merged, say Astra is right for v1:

- Astra ships one card, `redescribe/1` (invent a representation), in a two-call runner: construct a draft, inspect its actual execution on visible examples, commit one submission. No router, no state tags, no runtime referee, no evaluator service. Grading happens offline in one assay: a frozen consumer measures what the submitted representation adds over the raw observations on hidden data.
- The Opus audit adds the arithmetic against the Router: at 10 cards, 8 signals, and 0.25 exploration, one (signal, card) cell gets about 1 percent of attempts as explored samples, so the 30-sample floor takes about 2,900 attempts per cell, and 30 samples cannot separate cards differing by less than about 25 points. The Neon audit puts the full warm-up at roughly 7,000 to 9,600 grounded attempts. The Router cannot learn at any plausible v1 scale.
- The audits also reject the runtime Referee as designed here: a mid-run checker with access to hidden truth is an oracle the agent can search against. What survives at runtime is deterministic execution of the artifact on visible data (Astra's inspect step). All grading moves offline.
- Multi-move chaining corrupts the refit this file proposes: inverse propensity weighting credits the first move for outcomes later moves produced. The audits cut chaining for v1 on those grounds, not only on cost.

### Component changes the completed panel forces

For v1, the seven components in section (b) change as follows. The body of this file remains the record of the larger design, which the Opus audit relabels a v2+ roadmap, conditional on v1 passing.

1. Move Deck: 10 cards become 1. `redescribe/1` is the v1 deck. The other 9 cards go to the roadmap, each to be tested on its own if the first card passes. Card format shrinks to an id, a version hash, and one paragraph of instruction.
2. Router: cut for v1. There is nothing to select among. Randomization belongs to experiment arm assignment, not to Steward's next action.
3. Steward Loop: the 4-move loop and the rewritten state note are replaced by the two-call runner. The draft record (the candidate map, the visible pair, the predicted consequence, the observed collision) is the only working memory.
4. Referee: split. Runtime keeps only the inspect step, execution on visible data. The grading half becomes the offline assay.
5. Attempt Log: survives, simplified to Astra's event, submit, and score records, written by the harness, with every assigned attempt counted, including ones that die before producing an artifact.
6. Evaluator: merged into one frozen batch analysis script. With no weights to refit and no candidates to gate, it is a join between submissions and scores plus the preregistered test.
7. Archive: demoted from a component to a frozen snapshot. Provenance is kept; ongoing curation is not a v1 activity.

Three DIRECTION-V2 safeguards the audits graft back onto Astra's draft, which omitted them: validate the assay with hand-built artifacts before any agent runs (known-good maps score high, aliases, lookup tables, and tautologies score near zero); a priced pilot with a hard spend cap and a floor and ceiling check on the control arm; and the claims discipline in RESULTS.md.

### What the audits did not settle among themselves

- The placebo arm. Astra's draft includes one; the Opus audit would drop it and length-match the generic control instead, deciding in the pilot; the Neon audit cuts it for a card this short; the Astra audit cuts multi-arm designs down to the paired card-versus-generic comparison. Open, with the weight of the audits against a separate placebo arm in v1.
- The transfer gate. Astra's draft requires a sealed tranche graded by blind human experts. The Neon audit calls that gate unrunnable at the stated effect size and substitutes an automated, non-generated tranche. The Opus audit defers building the tranche until the generated gate passes, with only the task specifications hash-committed up front. The Astra audit archives the tranche for v1 and pays for it only when a transfer claim is made. Open.
- Inspect scope. Astra and the Opus audit keep inspection on a chosen pair of visible objects. The Neon audit would also return a compact summary over all visible rows, at no real cost. Open, and cheap to test either way.
- Small restorations. The Neon audit wants a compact worked example and explicit anti-patterns inside the card, and a small mechanical failure classifier in the offline analysis, arguing that a bare instruction risks a false negative. The Astra audit wants one tiny task-neutral interface example shared by both arms. The Opus audit keeps worked stories out of the runtime. Open.
- Items 1 to 5 of section (f) mostly dissolve under the one-card v1: the tag count is moot with no router, the top-3 shortlist is rejected by both other audits, the pass bar settles toward a power-based 5 points, the candidate statistics debate is moot with no candidates, and the forked-trials question closes with Astra against both a separate apparatus and in-loop exploration. Item 6 (cheap checks on real problems with no exact checker) stays open and untested.
