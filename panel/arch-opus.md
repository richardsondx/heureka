# Steward Architecture Draft (Opus)

## 0. The judgment up front

The current repo is a library about discovery. Steward needs a small machine that does discovery and can be shown to work. Most of what accreted (ledgers, coverage maps, sequence mining, meta-pattern prose, a 10-type failure taxonomy, six self-learning rules) describes history or grades itself. None of it changes Steward's next action in a way we can measure.

Two facts from the earlier reviews drive this design:

1. **History gives P(move | success). Selection needs P(success | move).** The only cheap source of the second quantity is randomizing Steward's own move choice and logging it. So randomization goes inside the loop, not in a separate trial apparatus.
2. **Self-graded outcomes are noise.** Every outcome that feeds learning must come from an external referee: an exact checker, or blind graders. Anything without a referee is logged but never learned from.

What follows has six runtime components plus an archive. The repo either earns its keep against a compute-matched base model, or it stops.

---

## 1. Components (six, plus archive)

| # | Name | What it does, in one line | Inputs | Outputs |
|---|------|---------------------------|--------|---------|
| 1 | **Deck** (`cards/*.md`, `cards.json`) | Holds about 10 move cards, each a short executable procedure with a trigger test and a stop condition. | Authored text; promoted candidate recipes | Trigger lines (always loaded), full card (loaded on selection) |
| 2 | **Router** (`router.json`, `route.py`) | Given the stuck signals Steward tagged, returns a ranked list of eligible cards and samples one, with logged randomization. | Signals; current router weights | Chosen card id, propensity, explore flag |
| 3 | **Loop** (`STEWARD.md`) | The runtime instructions: the numbered loop below, the fixed signal vocabulary, the record formats. | Problem, budget | Step records, final artifact, attempt record |
| 4 | **Referee** (`engine/`) | Checks artifacts against hidden ground truth (engine worlds) or routes them to blind graders (external tasks), and meters compute. | Artifact, problem handle | pass / fail / uncheckable, compute used |
| 5 | **Log** (`attempts/log.jsonl`) | Append-only store of closed attempt records. | Attempt records | Data for the Evaluator |
| 6 | **Evaluator** (`eval/`) | Offline only. It (a) refits router weights from randomized first moves, (b) gates candidate workflows, and (c) runs the proof trials on frozen snapshots. It writes `RESULTS.md`, one line per claim with its test id. | Log, frozen snapshots, sealed task tranches | New `router.json` version citing attempt ids, promotion decisions, claim results |

**Archive** (`archive/`, never loaded at runtime): DISCOVERIES.md, COVERAGE-*.md, SEQUENCES.md, PARENT-HUB.md prose, sciences/ starters, panel/ history, long worked stories. This is authoring source material, used only when a human writes or revises a card.

### 1a. The card format (6 fields, replacing the 18-field SCHEMA)

```
id:        small-cases
trigger:   2 to 3 yes/no questions answerable from the state note
           ("Is there a parameter n where n=1..6 can be computed directly?")
steps:     3 to 6 operations, each producing a named artifact
           (1. compute cases n=1..k into a table; 2. propose 3 rival rules;
            3. predict case k+1 under each; 4. compute k+1; 5. keep survivors)
artifact:  the required output type (conjecture with its predicting table)
flat_if:   concrete stop condition ("3 rival rules all fail at k+1 and no
           new rule fits: stop, mark flat")
sources:   one line of archive pointers (Euler partitions, Gauss sums)
```

The hard limit is 800 tokens per card. Self-questions fold into steps. A step that cannot produce an artifact is not a step. The "next skills" field is cut, because chaining belongs to the Router and to measurement, not to the card author's narrative.

### 1b. Starting deck: 12 cards become 10

These merges are where the round 2 "skills not distinct" attack bites hardest:

- **unify-two-fields** goes into **analogy-transfer**. Unification is analogy with a full dictionary. The procedure is identical: build the map, transfer, test.
- **contradiction-as-exploration** goes into **vary-a-sacred-assumption**. Both mean "negate a load-bearing claim and develop the resulting world" (the non-Euclidean case is literally both).

The resulting 10 cards are: anomaly, analogy, vary-assumption, invent-representation, invent-object, thought-experiment, extremal, small-cases, diagonal, invariance.

This is a starting set, not a claim. Distinctness is decided behaviorally by the Evaluator (section 5). Any card that does not beat random selection gets cut or merged.

### 1c. Fixed stuck-signal vocabulary (8 signals, in `STEWARD.md`)

The Router needs observable inputs, not interpretation. Steward must tag one or two signals, each with a one-line quoted piece of evidence from its state note:

| Signal | Meaning |
|--------|---------|
| `S1 exception` | A data point or case violates the expected rule |
| `S2 unproven-pattern` | Cases fit a pattern with no reason why |
| `S3 load-bearing-assumption` | An assumption everyone uses is unexamined |
| `S4 resemblance` | The problem resembles a solved problem elsewhere |
| `S5 search-too-large` | Direct search will not finish in budget |
| `S6 no-fitting-object` | The needed object or quantity does not exist yet |
| `S7 contradiction` | Derived claims conflict |
| `S8 stable-quantity` | Something stays fixed under changes |

---

## 2. Data flow

Three records exist. Only one is persisted.

**State note** (ephemeral, in context, at most 200 words): the known facts, what has been tried in this attempt, and the target artifact type. It is rewritten each move.

**Step record** (one per move, held in context, embedded in the attempt record):
```json
{"step": 2, "signals": ["S2"], "evidence": "...", "eligible": ["small-cases","extremal","invariance"],
 "card": "extremal", "propensity": 0.53, "explored": false, "candidate_recipe": null,
 "artifact": "...", "referee": "fail", "flat": true, "tokens": 4100}
```

**Attempt record** (one per problem, appended to the Log):
```json
{"attempt_id": "a-00412", "problem_id": "...",
 "source": {"kind": "engine", "generator": "seqrule", "version": "1.3", "seed": 9911},
 "snapshot": {"deck": "d7", "router": "r12"},
 "budget": 60000, "steps": [ ... ],
 "final_artifact": "...", "final_referee": "pass",
 "outcome": "worked", "ruled_out": "free text, one line", "cost_tokens": 41200}
```

- **The outcome is derived, never self-reported:**
  - `worked`: the referee passes the target artifact.
  - `partial`: the referee passes an intermediate artifact but not the target.
  - `flat`: no artifact passes.
  - `blocked`: budget or tooling failure.
  - `unrated`: there is no referee yet. These records are excluded from all learning until graded.
- **Where records go:**
  - Problem plus budget go into the Loop.
  - Signals go to the Router, which returns the card and propensity.
  - The card goes into the Loop.
  - The artifact goes to the Referee, which returns a verdict and compute used.
  - The attempt record goes to the Log.
  - The Log goes to the Evaluator, which writes a new `router.json` or a promotion decision, both versioned and citing attempt ids.
  - Nothing else writes to Deck or Router. Card text changes only through a human edit that creates a new deck snapshot, which then has to pass the same tests.

---

## 3. Steward's runtime loop

**Resident context:** STEWARD.md (at most 1.5k tokens), router.json (at most 1k), and the 10 card trigger lines (about 400). The total is under 3k tokens before the problem. One full card is loaded at a time.

1. **Receive** the problem P, a budget B (tokens plus tool calls, metered by the Referee), and a referee handle if one exists.
2. **Map.** Write the state note: knowns, unknowns, target artifact type (object, representation, conjecture, or question).
3. **Tag.** Choose 1 or 2 signals from S1 to S8, each with quoted evidence from the state note. If none fit, tag `S2` or `S5`, whichever is closer, and note "weak tag".
4. **Select.**
   - The Router filters cards whose trigger questions Steward answers yes, ranks them by weight, and samples.
   - On the first move of every attempt, it explores with probability 0.25: it samples uniformly among eligible cards and records the propensity. This is the denominator.
   - On later moves it explores with probability 0.1.
5. **Invent (optional).** Steward may instead build a candidate recipe if either condition holds:
   - all eligible cards are already flat on this problem, or
   - a 0.1 invention roll fires.

   A recipe is a composition over existing card ids using one of four operators:
   - **chain** A then B, feeding A's artifact into B;
   - **swap** A's trigger onto B's steps;
   - **invert** A, for example extremal on the minimum instead of the maximum;
   - **drop** a step of A.

   The recipe is logged as `candidate_recipe`. No new prose is written. A recipe is not a new skill until it passes the gate in 5.2.
6. **Run.** Load the full card (or the recipe's parent cards) and execute the steps in order, producing each named artifact.
7. **Check.** Send every hypothesis-type artifact to the Referee before building on it:
   - an exact checker for engine worlds;
   - for external problems, the cheapest falsification test Steward can run itself (small cases, a limit case, a units or consistency check), labeled `self-check`. A self-check never sets the outcome.

   Discovery is generation, but generation without a referee is indistinguishable from confabulation, so this step stays.
8. **Flat test.** If the card's `flat_if` condition fires, or every artifact fails, mark the step flat. Record one line of what was ruled out.
9. **Continue or stop.**
   - If budget remains, fewer than 4 moves have been made, and no target artifact has passed, return to step 2 with an updated state note.
   - Otherwise stop. The cap of 4 resolves the "one skill per loop" contradiction: multi-move sequences are allowed and logged, but bounded.
10. **Hand off** the final artifact with its stated consequences (at least two testable predictions) and its referee status.
11. **Close** the attempt record. The outcome comes from the Referee verdict per the rules in section 2, not from Steward's opinion. Append it to the Log.

---

## 4. What is deliberately NOT in the architecture

| Cut or demoted | Why |
|---|---|
| **18-field SCHEMA** (power, source breakthrough lists, worked story, self-questions, next skills, known failures, fields 14 to 18) | Most fields are narrative. Only trigger, steps, artifact, and stop condition change behavior. Stories go to the archive. |
| **PARENT-HUB.md prose: 7 meta-patterns** | This is the horoscope risk named in round 1. Prose that fits every problem selects nothing. It is replaced by the Router table. |
| **"What historically came next" table and SEQUENCES.md** | The patterns sit at or below the chance floor on 87 discoveries. Chaining is measured from Steward's own logs instead. Archived. |
| **Trap detectors** (3 repeats, 2 problems, 2 domains) | The thresholds are arbitrary and the counts are tiny. The card-level `flat_if` does the useful part. Cut. |
| **Cross-science pattern labels** ("universal" vs "science-specific") | They were tested only on math, so the label is a claim with no test. Cut. |
| **index.json with 129 entries** (coverage items mixed with skills) | Routing to a historical episode is not a move. The Router indexes 10 cards only. |
| **COVERAGE-MATH, COVERAGE-PHYSICS, DISCOVERIES.md** | Authoring inputs, not runtime. Archived. Coverage counts measure the library, not Steward. |
| **10-type failure taxonomy and 16-field record** | Steward assigns the types itself, so the failure library grades itself. It is replaced by the referee-derived outcome plus one free-text "ruled out" line. |
| **SELF-LEARNING.md's 6 rules** (known-failures feed, 3-flat-in-a-row flag, trap rule, candidate rules, index fixes) | Six rules fed by self-graded, non-randomized data amplify noise. They are replaced by one rule: the Router refits only from randomized first moves with referee outcomes (5.3). No automatic edits to card text. |
| **"Promote after two productive uses"** (INNOVATE.md) | Two uses with no comparison cannot distinguish a new workflow from a renamed parent. It is replaced by the budget-matched gate (5.2). |
| **Separate forked randomized trials** | In-loop randomization of the first move gives the same denominator continuously at almost no extra cost. |
| **Fleiss kappa blind annotation and the 30% specificity rule** | These test whether historians would group discoveries the same way. That is interesting but does not show Steward gets better. Card distinctness is tested by behavior instead. Archived as an optional study. |
| **6-arm test** | Cut to 4 arms. "Shuffled skills" and "random skill" both isolate routing. Keep the one that is cleaner to run (random routing over real cards). |
| **Holm correction over a portfolio of candidates** | Replaced by one preregistered comparison per candidate at alpha 0.01 and a hard cap on candidates tested per quarter. Simpler, and conservative enough. |
| **Engine result "0.22 baseline vs 0.94 skill-guided"** | Retracted as evidence. That strategy was hard-coded by the same people who wrote the generators, so it shows the worlds reward the authors' strategies, not that cards help an agent. Kept only as an engine self-test. |
| **sciences/ starters and the full ADDING-A-SCIENCE.md procedure** | Archived until that science has a Referee. Without a checker or blind graders, a science's cards cannot be tested, so they are text. |

---

## 5. How effectiveness is proved

### 5.0 Fix the Referee first (precondition)

The round 2 attack stands: brute-forceable worlds turn "discovery" into search. Before any trial, the engine must meet two requirements.

**Budget-locked worlds.** For each generator family, tune difficulty so that a compute-matched brute-force or plain-sampling baseline solves under 15% within budget B. The Referee meters every token and tool call, so a search strategy cannot hide compute.

**Representation-locked families.** At least a third of the families must have hidden structure that appears only after a transform. Examples:
- a sequence that is simple only in a different base or generating function;
- a graph invariant visible only in the dual or line graph.

These worlds reward the moves the deck claims to teach and punish enumeration.

**Held-out families, not held-out seeds.** Card authors never see the test families. New seeds of a known generator are not a test.

**Sealed external tranche.** About 60 problems that must meet all of the following:
- written by outside experts, or drawn from sources after the model's training cutoff;
- each with a target artifact (a conjecture, construction, or invariant) that has a known answer;
- graded by two blind graders who do not know the arm.

This tranche is never used for router fitting or card editing, and it is opened once per deck snapshot.

### 5.1 Main test: four arms, frozen snapshot, same model, same metered budget

| Arm | What Steward gets |
|---|---|
| **A0 Base, compute-matched** | The same loop skeleton (map, hypothesize, check, stop) with no cards, plus best-of-n resampling until it uses the same budget as A3. This is the guard against "it is just more compute." |
| **A1 Placebo** | A0 plus length-matched generic text: good-sounding heuristics and history-of-math essays, same token count as the deck. This is the guard against "any long system prompt helps." |
| **A2 Cards, random routing** | The full deck, with the card chosen uniformly among trigger-eligible cards. This isolates card content from routing. |
| **A3 Full Steward** | Deck plus Router. |

**Metric** (primary, preregistered): the referee-verified target-artifact rate per attempt at fixed budget.

**Secondary metric:** the verified rate per 10k tokens.

**Sample sizes:**
- Engine held-out families: 250 attempts per arm.
- External tranche: 60 problems times 3 runs per arm.

**Comparisons:** A3 vs A0, A3 vs A1, A3 vs A2. Report bootstrap 95% intervals over problems.

### 5.2 Candidate workflow gate (invented workflows)

A logged recipe that recurs (it was chosen on at least 3 different problems) is eligible for testing. The test:
- runs the recipe against its best single parent card and against its parents run in plain sequence;
- uses the same budget for each, on 30 held-out engine problems matched to the recipe's trigger signals;
- is one-sided at alpha 0.01, preregistered before running.

The recipe is promoted into the Deck only if it beats both comparisons. Otherwise it is discarded, and its log lines stay.

### 5.3 Router refit (runtime learning, also how card distinctness is tested)

Every 100 newly closed, rated attempts, the Evaluator re-estimates each (signal, card) cell's worked rate:
- It uses only first moves, weighted by inverse propensity.
- It shrinks each estimate toward the historical prior with a pseudo-count of 10. History serves only as a prior, never as the answer.
- It reorders a cell only when the cell has at least 30 explored samples.
- It writes `router.json` as a new version listing the attempt ids used.

### 5.4 Stop rules (decided before running)

1. **Stop the project.** If A3 does not beat both A0 and A1 on the sealed external tranche, the repo is a placebo for this model. Archive it and stop building. "Beat" means a gain of at least 5 points absolute with the 95% interval excluding zero. Engine wins alone do not count.
2. **Stop trusting the engine.** If A3 beats A0 on engine families but not on the external tranche, the engine measures fit to our own generators. Freeze engine-driven development until the families are redesigned.
3. **Cut the Router.** If A3 is not better than A2 (interval includes zero), replace the Router with uniform choice among eligible cards and delete the refit machinery.
4. **Cut cards.**
   - Any card whose inverse-propensity-weighted first-move worked rate is not above the random-eligible average, after at least 60 explored first moves, gets cut.
   - Two cards whose router rows are indistinguishable across all signals get merged.
   - If fewer than 4 cards survive, the "grouped moves" thesis has failed, and the deck should be reported as such.
5. **Turn off invention.** If none of the first 10 gated candidates is promoted, disable step 5 and record that recombination did not produce new workflows at this scale.

### 5.5 Adding a science (physics next)

A new science enters only when both pieces exist:
- a Referee, meaning engine worlds with checkers (for example, hidden conservation laws in simulated particle systems) or a blind-grader tranche;
- a sealed task tranche for that science.

Then:
1. Run the main test with the math-only deck first.
2. Write new cards only for signals where every existing card fails its first-move baseline.
3. Gate each new card through the same A2/A3 comparison.

A pattern is labeled cross-science only after its card passes in two sciences' tranches.

---

## Final layout

```
STEWARD.md          loop, signal vocabulary, record formats (runtime)
cards/*.md          10 cards, 6 fields each (runtime)
cards.json          ids + trigger lines (runtime)
router.json         versioned weights (runtime)
route.py            selection with logged propensity
engine/             worlds, checkers, compute meter, held-out families
attempts/log.jsonl  append-only
eval/               refit, candidate gate, 4-arm trial, sealed tranche runner
RESULTS.md          one line per claim, with test id and result
archive/            everything else
```

There are six things Steward touches. The rest either earns a place through the stop rules or stays in the archive.
