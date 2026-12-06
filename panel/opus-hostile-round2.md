# Hostile Review, Round 2: The Discovery Skills Repo Including Its Fixes

## Bottom line

The fixes are mostly the right nouns attached to the wrong mechanisms. The team took round 1's diagnosis and wrote it down as architecture, but did not build the one thing every fix depends on: **a source of outcome labels that the agent does not produce for itself.**

- The failure library supplies a denominator of self-graded attempts on unverifiable problems.
- The routing hub ranks moves on those self-grades.
- The replay test runs on a model that has memorized the endpoints.
- The mutation gate promotes on the same self-grades.
- The three proposed tests are mutually incompatible, and none is adopted.
- None of the tests measures the thing the fixes add: compounding from the log.

Meanwhile the old design files are unchanged. They still contain the success-only hub, the n=1 routing rule, the Yang-Mills pitch, and a cross-science procedure that forbids its own falsification.

A worse problem than any single fix: **the current files contradict the fixes.** Several fixes exist only as descriptions in this brief, not as mechanics in any file. Where the files do implement something, they implement the weaker version.

---

## 1. Attacks on each proposed fix

### 1.1 Failure library (FAILURES.md)

**Genuinely good, in one line each:**
- Separating `blocked` from `flat` correctly stops missing-tool runs from counting as negative evidence against a move.
- The append-only log, corrections as new records, and the cost field are the right bookkeeping.

Everything else is broken.

**(a) The outcome label is self-assigned and self-fulfilling. Fatal as designed.**
- `worked` means the output was "produced and used by later work in the same loop." The agent that produced the object decides whether later steps use it.
- An agent that runs step 7 ("explore its consequences") on its own object has, by definition, used it. So every non-empty invention step can be upgraded to `worked` by the same agent in the same context.
- This is not a measurement of usefulness. It measures whether the agent kept talking about its own output.
- Astra's round 1 definition had the missing ingredient: an **independent downstream consumer** performing a **previously blocked operation within a fixed budget**. FAILURES.md dropped the "independent" and the "previously blocked." Without both, the denominator is noise with a JSON schema.

**(b) The denominator is drawn from the wrong population.**
- The README's target use is open problems, Yang-Mills by name.
- On open problems, almost every attempt will be `flat` or `partial`, and no label can be checked.
- A log whose true positive rate is near zero, with noisy labels, cannot rank 12 moves.
  - With p ≈ 0.05 and 20 attempts per move-by-state cell, the 95% interval runs from about 0 to 0.25 for every move.
  - The router is then sorting by noise.
- The denominator is only informative on problems where outcomes are mechanically checkable. Those are exactly the problems the README treats as secondary.

**(c) "Ruled out" items become permanent pruning on judgment calls.**
- Rule 4 makes ruled-out items "commitments": later attempts must justify any retry.
- The ruled-out list is produced by the same agent, with the same non-verified judgment.
- One flat run that wrongly kills an assumption-variation, a representation, or an analogy now taxes every future agent on every problem sharing that map.
- Neon's "falsified ideas as global constraints" was safe only because Neon's falsification was mechanical (a counterexample search). Here it is opinion with an attempt id.
- Append-only makes this worse. The false constraint is never removed, only contradicted by a later record. Nothing says which record wins (see (f)).

**(d) The ten-type taxonomy repeats the Barnum problem.**
- `wrong-move`, `misread-stuck-state`, `right-move-wrong-surface`, and `surface-analogy` overlap heavily. Any failed analogy-transfer can be narrated as all four.
- The tiebreak, "pick the one that happened first in the run," presumes a temporal order the agent reconstructs after the fact. That is round 1's reconstruction problem moved into our own logs.
- There is no inter-rater check, and the labeler is the agent that failed.
- Prediction: failure types will track how the agent likes to explain failure, not how moves fail.
- **Fixable** only by having a second, blind model instance label failures and computing kappa before any failure type feeds routing. Otherwise cut the taxonomy as a routing input and keep it as free text.

**(e) Credit assignment across chains is undefined.**
- An attempt is "one run of one skill," but the loop chains skills through `next skills`.
- If analogy-transfer emits a dictionary and invent-a-representation turns it into something used, which attempt "worked"?
  - Under the current rule, the second one gets `worked`.
  - The first gets `worked` only if "later work in the same loop" counts across skill boundaries.
- Either way, upstream moves are systematically under-credited or double-counted, and the router inherits the bias.
- **Fixable**: one artifact gets one credit, assigned to the attempt that emitted it, and consumer use is logged as a separate event.

**(f) The machinery the brief describes does not exist in the files.**
- "Trap detectors after repeated failures," "Known Failures sections," and "hub routing updates from attempt outcomes" appear nowhere in the pasted design.
- FAILURES.md defers to `SELF-LEARNING.md` and `attempts/README.md`, which were not provided.
- The only learning rule in the actual files is PARENT-HUB's: "When a selection pattern repeats three times in the log … add it to the table." That is three anecdotes, with:
  - no denominator,
  - no family balancing,
  - no threshold on the failure rate,
  - no versioning.
- WORKFLOW step 9 adds "a move that produced something once gets tried earlier next time," which is an n=1 rich-get-richer rule.
- **So the self-learning loop, as actually written, is two rules that ignore the denominator the failure library was built to provide.** Fatal until written. Treat the fix as vapor.

**(g) Three incompatible log formats.**
- WORKFLOW step 9: date, problem, tension, skill, new thing, hypothesis, survivors. No outcome, failure type, cost, or steps run.
- UTILIZATION step 4: a "working log" with yet another field list.
- FAILURES.md: `attempts/log.jsonl` with 12 fields.
- An agent following WORKFLOW or UTILIZATION, the two operating documents, will never write the record the router needs. **Fixable**, but it shows nobody has executed the loop end to end.

**(h) Uncounted costs.**
- A 12-field record with a specific ruled-out list and a what-next field is several hundred tokens per attempt, often comparable to a short attempt itself.
- Known Failures sections grow every skill file, which UTILIZATION promises are "short by design." Each Known Failures entry loaded at runtime is context taken from the move.
- Trap detectors scan the log. Nothing says when, at what cost, or with what multiple-comparisons control.
- Firing a trap after "repeated failures" across 12 skills × 10 types guarantees false alarms by chance.

### 1.2 Routing-table hub (Astra's proposal)

**Not built.**
- PARENT-HUB.md is still the prose hub, the seven meta-patterns, and a hand-written stuck-state table.
- The one quantitative table, "What historically came next," is mined from the success-only ledger.
- That table is **round 1's P(move | famous success) dressed as statistics**, with "times in the ledger" columns that look like evidence and are actually annotator co-occurrence counts.

**(a) Sparsity kills the conditional rows. Fatal at any realistic log size.**
- The "failure of one move cues the next" design needs cells indexed by stuck-state feature × move × failure type × next move.
- Even with a coarse 10-feature vocabulary, that is 10 × 12 × 10 × 12 = 14,400 cells.
- Astra's back-off rule needs at least 3 independent families per cell.
- Populating even the marginal move-by-feature rows with verified outcomes takes thousands of mechanically graded attempts. The conditional rows will be empty or n=1 for the life of the project.
- Astra did say "use conditional rows when supported." In practice that means never, so the "if that stalls" column will stay the hand-written prose it is now.

**(b) The router's key is unreliable, by the design's own admission.**
- Routing is keyed on the agent's free-text stuck-state sentence.
- FAILURES type 9, `misread-stuck-state`, exists because that key is often wrong.
- Every misread attempt files its outcome under the wrong cell, and the error is only caught if a later pass reclassifies it.
- There is still no feature vocabulary and no reliability check on stuck-state classification, which round 1 required.

**(c) Exploitation without exploration produces starvation.**
- Astra's 1-in-10 random selection, with recorded selection probabilities, does not appear in any current file.
- Without it, the moves that the initial prose table routes to get all the traffic and all the data. Untried moves never accumulate the evidence needed to displace them.
- The log then "confirms" the hand-written table, because the table decided which cells got sampled.
- The confound is not removable afterwards, because selection probabilities were not logged.

**(d) No versioning, so the statistics are non-stationary.**
- SCHEMA says the id "never changes" and has no version field.
- Known Failures edits change the skill body.
- Statistics from v1 text are then applied to v2 text, and nobody can tell them apart.
- Astra had `skill_id@version`. The current schema dropped it. **Fixable**, and mandatory before any statistic is computed.

**(e) Five selectors with no precedence order:**
- WORKFLOW step 3 (scan INDEX.md),
- UTILIZATION (match index.json),
- PARENT-HUB stuck-state table,
- PARENT-HUB "what came next" table,
- the proposed routing table.

The agent picks by whichever it read first, so the log measures document order, not routing.

**(f) The meta-patterns that remain contradict each other and their own instances. Cut.**
- **Pattern 4** claims "the assumption that falls is never the one the field was debating."
  - Its own flagship case, the parallel postulate, is the assumption geometry debated for two millennia.
  - **Pattern 7** of the same file says exactly that: "2,000 years on the parallel postulate."
  - The continuum hypothesis, cited as an instance, was the most openly debated assumption in set theory.
  - The pattern is falsified by the instances it cites.
- **Pattern 6** ("durable outputs are objects, so prefer object-producing moves") infers problem-solving value from historical longevity. That is survivorship again.
- **Pattern 7** ("spend at least half the effort building the negated world") is a numeric prescription with no data behind it.
- The stuck-state table says it compresses "seven situations" and lists nine rows. Small, but it shows nothing in the hub is mechanically checked.
- Round 1's horoscope shuffle test was never run on any of this.

### 1.3 Replay grouping test (Astra)

The `possible_instance` quarantine is correct in principle. Everything around it fails.

**(a) There is nothing to replay.**
- The test assumes a typed program with ops, bindings, and stop rules.
- The current skills are SCHEMA prose: numbered sentences such as "write down every assumption … rank them."
- Prose cannot be replayed with the answer masked, because the prose step and the historical narrative were written together.
- **The test cannot run on the current repo without rewriting all 12 skills as programs.** Nobody has costed that rewrite.

**(b) Masking the endpoint from the prompt does not mask it from the weights. Fatal for famous cases.**
- Replay asks a model to regenerate the characteristic artifact of Cantor's diagonal, Kummer's ideals, or Euclid's primes from the initial state.
- The model has memorized all of these. "Without smuggling in the answer" is unenforceable when the answer is in the weights.
- Every famous replay will pass, and the passes carry no information.
- Replay only discriminates on reconstructions the model does not know: synthetic or obscure instances, which is what Astra's v1 actually used.
- For the 87-entry ledger of landmark breakthroughs, the test is decorative.

**(c) It tests sufficiency, not discrimination.**
- As summarized in the fix, replay asks whether the program can generate the artifact.
- A vague program ("find the property that fails; construct an object that restores it") replays everything. That is the Barnum label passing the Barnum test.
- Astra's round 1 included a **contrast replay**: removing the key ops must break the replay, and a similar-sounding program must fail. That contrast step is absent from the fix as adopted.
- Without it the test certifies vagueness. **Fixable** by mandating contrast replay. Without that, cut the test.

**(d) "After renaming domain objects" hides the adapter.**
- Which objects get renamed, and to what, is the content of the analogy.
- Astra's own escape clause is to reject adapters that "effectively contain the answer."
- That requires a judge, and nothing says who the judge is or what they are blind to.

**(e) It collides with the ledger (see Section 3).**

### 1.4 Tests

**Nothing is adopted. Three proposals coexist, and that is itself the weakness.**
- Without a chosen, pre-registered test, the team can report whichever arm comparison came out best.
- Three tests means a garden of forking paths before the first run.

Each proposal has its own problems:

- **My 6-arm test:**
  - T3 (open frontier bounds) and the 12 broad skills do not fit together. Nothing in `skills/` is a cap-set construction move.
  - T2's "hidden set of nontrivial true results" is biased toward what the task designers found interesting.
  - Expensive, and a poor fit for this repo as built.
- **Astra's 3-arm test:**
  - Well designed, with the right decision gate, but it tests Astra's four narrow combinatorics programs, not this repo.
  - Passing it validates a different library. The team must not cite an Astra-style pass as evidence for the 12 SCHEMA skills.
- **Neon's "beat a static book by 25%":**
  - The static-book control is the right control. It is the only arm that isolates format from content.
  - "25%" of what? On a base solve rate of 4/24, 25% relative is one task, which is noise.
  - It has no no-library arm, so it cannot detect that both arms are below the base model.

**What all three miss:**

1. **The loop is not controlled.** WORKFLOW.md is a 9-step scaffold that forces mapping, tension statement, construction, and small-case play. That scaffold alone may produce the entire effect. Without a loop-only arm, any gain gets credited to the skills.
2. **None tests compounding.** The fixes add a log, routing updates, Known Failures, and mutation. The claimed value is that "the search compounds." No proposed test compares a learning runtime against a frozen one on fresh families over time. The central new claim is untested by every proposal.
3. **None defines whether the log is frozen during evaluation.**
   - If frozen, the self-learning claim is untested.
   - If not frozen, eval attempts write into the shared log, routing updates on held-out families, and the holdout is contaminated (see Section 3).

### 1.5 Mutation operators (Neon, Astra)

**Astra's gate, two fresh families plus a budget-matched comparison against the unedited parents, is the right gate. It is not in INNOVATE.md.**

**(a) INNOVATE.md implements the weakest gate of the three.**
- Promotion needs one use where the output was "used" (self-graded, see 1.1(a)) and a second use that "also produced something."
- "Something" includes "a new question," which almost any run can emit.
- There is:
  - no comparison against parents,
  - no budget match,
  - no fresh family,
  - no multiple-comparisons control.
- With a flood of candidates (see (c)), two lucky partials are guaranteed.
- **Fatal as written. Replace it with Astra's gate or cut the layer.**

**(b) Three operator vocabularies, none executable on the current repo.**
- SCHEMA field 16: combine, reorder, transfer, invert, remove.
- Neon: serial composition, assumption deletion, step inversion, domain transposition, cross-fusion.
- Astra: splice, reorder, rebind, delete, invert.
- Astra's operators are well defined only on a typed IR. "Invert step 3 of a prose skill" has no defined meaning; Astra concedes inversion is not automatically well defined even on programs.
- `remove` applied to the invention step produces a workflow that SCHEMA field 9 declares to be imitation.
- Nobody has said which vocabulary wins.

**(c) The trigger guarantees a flood.**
- WORKFLOW: innovate when "the loop stalls twice on the same kind of problem."
- UTILIZATION step 6: innovate when no skill matches.
- On open problems, both conditions hold constantly.
- The novelty test is that a pairing is "unlisted in next-skills." With 66 unordered pairs and far more ordered chains, almost every pairing qualifies.
- Demotion never deletes. A candidate that failed three times "stays a candidate."
- The result is unbounded growth of `candidates/`, with no size budget and no pruning. Round 1 asked for both.

**(d) Candidates have no evidence behind them.**
- A candidate's field 10 story is its own first use on an open problem, with an unverified self-grade.
- The file format makes it look exactly like a historical skill.

### 1.6 Historical ledger and SEQUENCES

**(a) Duplicates inflate the counts.** The example columns in PARENT-HUB alone show near-certain duplicates:
- "Probabilistic method" and "Probabilistic combinatorics: randomness as a proof and object source."
- "Zeta function links primes to analysis" and "Analytic number theory: zeta function and prime distribution," next to a separate "Prime number theorem."

If the hub's sample is this redundant, the 87 is not 87 independent discoveries, and every "times in the ledger" count is inflated. Astra's round 1 rule, deduplicate by contribution, was not applied.

**(b) The inclusion criterion is incoherent.**
- "Machine checked proof at research scale," "Quantum factoring," and "Univalent foundations" sit beside Euclid and Galois as "foundational breakthroughs" with stuck-states.
- "Calculus, independently twice" is one entry with two discoverers whose processes differed. Whose skill sequence was recorded?

**(c) SEQUENCES mines narrative order as if it were temporal order.**
- "Supporting skills in order" is the annotator's ordering of a reconstructed story.
- Counting A→B transitions over those orderings measures how the annotator tells stories. It does not measure what discoverers did next.
- This is reconstruction squared: the discoverer's post-hoc account, compressed by historians, then sequenced by us.
- "Era patterns" from 87 points across 2,500 years leaves single digits per era cell.

**(d) The ledger contains its own Barnum evidence and treats it as a feature.**
- Multi-fit marking (3 or more skills) is presented as richness.
- Round 1's specificity criterion says that if a large fraction of discoveries is defensibly multi-fit, the labels exclude too little.
- **The team must publish the multi-fit fraction.** If it is above about 30%, the grouping layer has failed by the team's own data. Nobody has computed kappa on any ledger label.

**(e) Internal double-assignment.** "Infinitude of primes" appears in both the contradiction → invent-a-new-object row and the invent-a-new-object → invariance-hunting row. One three-step story is being counted toward two transition statistics.

**Verdict:** keep the ledger as an archive. **Cut SEQUENCES and the "what came next" table from runtime.**

---

## 2. Problems in the design files that round 1 did not reach

1. **ADDING-A-SCIENCE forbids its own falsification. Fatal for the cross-science claim; cut it.**
   - Step 4 says that if a new science needs mostly new skills, the mapping "was done by surface form … Redo the mapping before creating skills."
   - Step 6 calls a duplicate-looking skill "a mapping error."
   - The thesis "moves are shared across sciences" is therefore enforced by procedure, not tested.
   - README rule 3 then counts cross-science instances as "stronger evidence that the move is a real discovery pattern."
   - **The procedure manufactures the evidence it then cites.** Every science added under this rule increases confidence regardless of what the science contains.

2. **SCHEMA field 10's calibration rule is circular.**
   - "If the moves in field 7 would not have produced the story in field 10, one of them is wrong."
   - The moves are written from the story, so they are guaranteed to fit it.
   - The out-of-sample check, a second breakthrough "if one exists," is optional.
   - In-sample fit is enforced. Out-of-sample fit is not. **Fixable**: make the held-out case mandatory and written by someone other than the author of the moves.

3. **The fixes write to fields the schema does not have.**
   - ADDING-A-SCIENCE step 5 writes instances into a "Pattern across instances section."
   - The fix adds "Known Failures sections."
   - Neither field exists in SCHEMA, which says files follow it "exactly, in this order" and that "a file missing a field is not finished."
   - Either every skill is unfinished, or the schema is not authoritative. **Fixable**, and indicative.

4. **The "discovery only, no verification" rule now contradicts the fixes. Fatal until resolved.**
   - Round 1 called the separation false. It is now structurally inconsistent:
     - FAILURES `small-case-mirage` requires checking larger cases.
     - WORKFLOW step 7 tests candidates "on the scalar models where the answer is known."
     - Every outcome label needs some check.
   - Yet SCHEMA rule 5 bans verification steps from skills, and WORKFLOW step 8 says verification is "outside this loop."
   - **No verification means no trustworthy labels, which means no denominator, which means no router.** The team must pick one.

5. **The coverage claim violates the coverage rule.**
   - README: "Mathematics: the first covered science … 87 breakthroughs mapped."
   - ADDING-A-SCIENCE requires a foundational-area survey reconciled from two independent sources, with every area mapped.
   - 87 entries for all of mathematics, with duplicates and modern engineering entries, does not meet the repo's own definition of "covered."
   - README is making exactly the "partial coverage presented as full" claim that the file says the procedure "exists to prevent."

6. **Queued coverage items in index.json are runnable fallbacks that load narrative.**
   - UTILIZATION says that when nothing matches, a queued entry tells you "which historical case to study for the pattern."
   - That is the history-card arm, the condition round 1 suspected is a placebo, wired in as default behavior.

7. **The Yang-Mills worked loop is still present, still a tautology, and misstates the problem.**
   - "The gap estimate itself, if it comes, will come from a move in this repo, a mutation of one, or a new move" covers every possible source of any idea. It is unfalsifiable by construction.
   - It frames the obstruction as "every attempt to carry a gap through the continuum limit loses it." The actual obstruction is that no 4D interacting continuum theory has been constructed to carry a gap at all.
   - Step 7 validates on lower-dimensional scalar models, which is the illegal regime jump Neon flagged.
   - The "45 missing pieces" list is cited as part of the map with no indication that any skill touches any of them. **Cut.**

8. **The README still makes every claim round 1 said to stop making.** It still says the moves are taken "from how the people who built mathematics actually found theirs," calls them "the most powerful known discovery moves," names the Yang-Mills target, and pitches all sciences. The fixes changed infrastructure, not claims.

9. **The honesty rule requires names and dates, not sources.**
   - A historical skill needs "names, dates, and the actual stuck problem."
   - It does not need a citation to a document showing the stuck state.
   - The rule polices form, not provenance. Astra's source-supported versus inferred step marking is absent.

---

## 3. Interaction effects: fixes that break each other

| # | Fix A | Fix B | Mechanism of breakage | Verdict |
|---|---|---|---|---|
| 1 | Failure library | "Discovery only" rule | Labels require checks the rule forbids, so the denominator is unlabeled noise. | Fatal until one yields |
| 2 | Routing on log stats | Mutation layer | Astra's Laplace-smoothed rate gives a 0-for-0 candidate (0+1)/(0+2) = 0.5. On hard problems, established moves will sit around 0.05–0.15. **The router will systematically prefer untested candidates over every validated move.** Their one-run "median cost" is also unreliable, so cost normalization amplifies the error. | Fatal unless candidates are excluded from routing until promoted |
| 3 | Known Failures edits | Routing stats | Skill text changes and the id does not, so the statistics describe a file that no longer exists. | Fixable (versioning) |
| 4 | Log feeds routing | Held-out tests | Eval attempts are "every attempt," so they get logged and update the router, leaking held-out families into selection. Mutation promotion on "two fresh families" draws from the same task pool. | Fatal for any test result unless eval logs are firewalled |
| 5 | Replay test | Ledger and SEQUENCES | Passing replay without contrast certifies the existing labels. With contrast replay and `possible_instance` exclusion, most landmark multi-fit entries drop out, and the hub's "what came next" rows fall below the 2-count threshold and vanish. **The team gets either a rigorous grouping test or the current hub tables, not both.** | Cut the tables |
| 6 | Ruled-out commitments | Shared cross-agent log | One agent's unverified "ruled out" taxes every later agent, with no resolution rule for contradicting reclassifications. | Fixable: ruled-out is advisory unless mechanically falsified |
| 7 | Failure-as-cue routing | Hand-written stall column | Follow-up moves are sampled only where the prose table sends them, so the log can only confirm the prose table. | Fatal without logged exploration |
| 8 | Static-book test | Learning runtime | At t=0 the log is empty, so the full runtime is the book plus the loop scaffold plus the program format. A pass then tests format and scaffold, not the library, and says nothing about compounding. | Must be stated as such |
| 9 | Trap detectors | Self-labeled taxonomy | Detectors fire on failure-type frequencies the failing agent assigned, so traps encode the agent's explanatory habits. Repeated testing across 120 skill-by-type cells guarantees spurious traps. | Cut until the taxonomy has kappa |
| 10 | All logging fixes | UTILIZATION's budget discipline | Per-attempt records, growing Known Failures sections, trap scans, and candidate files all consume the context budget the operating docs say must be spent on moves. No cost of the self-learning machinery is accounted for in any test arm. | Fixable: count it inside the token match |

---

## 4. Verdict table

| Component | Status |
|---|---|
| Failure library, self-graded outcomes | **Fatal as designed.** Fixable only with an independent mechanical consumer. |
| Failure taxonomy as routing input | **Cut** until a second-labeler kappa passes. Keep as free text. |
| Blocked vs flat distinction; append-only log; cost field | **Works.** Keep. |
| Self-learning loop (SELF-LEARNING.md, trap detectors, Known Failures) | **Unspecified.** The actual files contain only n=1 and n=3 rules. Cut the claim until it is written and tested. |
| Routing-table hub | **Fatal at realistic data volume** for conditional rows. Marginal rows are fixable with exploration, versioning, and mechanical labels. |
| Prose meta-patterns | **Cut.** Pattern 4 is falsified by its own instances. |
| "What historically came next" table / SEQUENCES at runtime | **Cut.** Annotator co-occurrence over narrative order, with duplicates. |
| Replay grouping test | **Fixable** only with typed programs plus mandatory contrast replay plus non-memorized instances. Decorative on the landmark ledger. |
| Ledger (DISCOVERIES.md) | **Keep as an archive only.** Dedupe, publish the multi-fit fraction, remove it from runtime. |
| Mutation operators / INNOVATE.md | **Cut for v1.** The current gate is fatal. Astra's gate is correct but has nothing to operate on yet. |
| Tests (all three) | **Fixable**: choose one, add a loop-only arm, firewall the log. |
| ADDING-A-SCIENCE and sciences/ | **Cut.** The procedure forbids its own disconfirmation. |
| Yang-Mills worked loop | **Cut.** |
| SCHEMA field 10 calibration | **Fixable**: mandatory held-out case written by a separate author. |

---

## 5. The smallest surviving version after round 2

**Domain:** one, with mechanical scoring. Enumerative and transfer-matrix combinatorics, Astra's v1 domain, is the only candidate in the record with an independent consumer that can be checked by direct enumeration.

**Contains:**
- **4–6 skills as typed programs.** Each has ops, stop rules or kill criteria, a version field, at least 3 instance reconstructions (preferably non-landmark, to limit memorization), and at least 2 contrast cases that fail replay.
- **One attempt log.**
  - Outcome is assigned mechanically: the artifact passed or failed the task's independent consumer within budget.
  - Failure type is optional free text and is not used for anything.
  - Eval-run logs are written to a separate, sealed store.
- **Selection.** Either the model picks from 4–6 cards, or uniform random choice is used for a logged exploration fraction. No hub, no tables, no meta-patterns.
- **WORKFLOW.md**, stripped to the steps the programs need, kept identical across all test arms.

**Drops:**
- PARENT-HUB in its entirety.
- SEQUENCES at runtime.
- INNOVATE.md, `candidates/`, and all mutation operators.
- The failure taxonomy as a routing input.
- Trap detectors and Known Failures write-back.
- ADDING-A-SCIENCE, `sciences/`, COVERAGE-PHYSICS.
- The Yang-Mills worked loop.
- The 12 prose skills as runtime objects. They may remain as archive notes.
- The 87-entry ledger as anything but an archive.

**The single deciding test:**
- **Tasks.** About 48 sealed tasks across at least 6 held-out families, written after the programs are frozen, by an author who never saw the skill files. Each task has a predeclared artifact interface and a mechanical consumer.
- **Arms.** Three, with identical model, tools, token budget (counting all retrieved and logging tokens), attempts, and time. Paired seeds, at least 3 per task.
  - (A) WORKFLOW loop scaffold only.
  - (B) Static book: the same instances and skill descriptions as plain prose, token-matched.
  - (C) Frozen runtime with the typed programs.
- **Pre-registered pass:**
  - C beats B by at least 8 net paired task wins (sign test, p < 0.05), with gains in at least 3 families.
  - C also beats A.
- **Outcomes:**
  - If C does not beat B, the program format adds nothing over a book. The project is a history resource and the agent-capability effort stops.
  - If B matches C but both beat A, keep the book and stop authoring programs.
  - Only a C-over-B pass licenses the next experiment, which is learning versus frozen on fresh families. That is the first test that could support any self-learning claim.

**Claims the team must stop making now:**
1. "Taken from how the people who built mathematics actually found theirs." Say "reconstructions."
2. "The most powerful known discovery moves."
3. "Mathematics: the first covered science" and "87 breakthroughs mapped," given duplicates and an unmet coverage rule.
4. Any selection or "what to try next" claim derived from the ledger or SEQUENCES.
5. "The search compounds" and "the repo learns from failures." No test of compounding exists, and the learning rules as written ignore the denominator.
6. "Failure library supplies the denominator." It supplies self-grades.
7. "The agent invents new moves." No candidate has passed a parent comparison.
8. "A move seen in more sciences is stronger evidence." The plug-in procedure manufactures that evidence.
9. Physics, astrophysics, chemistry, biology, "all sciences."
10. Yang-Mills as a target use, and the claim that its gap "will come from a move in this repo, a mutation, or a new move."
11. Any citation of an Astra-style or Neon-style pass as evidence for the current 12 prose skills.
