# Adversarial Review: The Discovery-Skill Repo

**Bottom line up front:** As written, the plan is an unfalsifiable taxonomy project with a moonshot attached. Every layer depends on an assumption that hasn't been tested and that has known reasons to fail:

- that historical success stories contain selection information,
- that moves survive being written down,
- that move-groupings are real,
- that loaded text changes agent behavior beyond a placebo,
- that a prose hub can route,
- that self-generated variants are improvements.

The good news is that every one of these can be tested cheaply, in one narrow domain, before anyone writes skill #2. The bad news is that the plan currently contains no such tests, and the hardest one (#4) is the only one that matters.

---

## 1. Hindsight Bias: The Repo Learns P(move | success), but Selection Needs P(success | move)

**The mechanism of failure.** Every entry in the repo is conditioned on the outcome. You will record that Kummer's move was to repair the failure of unique factorization by inventing ideal numbers. You will not record:

- the base rate at which "invent a new object to restore a failed property" leads anywhere,
- how many times Kummer, Lamé, Cauchy and others tried moves that went nowhere,
- the cases where restoring the property was the wrong instinct and abandoning it was right.

What the repo encodes is roughly **P(move | famous success)**. Choosing a move when stuck requires **P(success | move, current problem state)**. Those are different quantities. The second cannot be recovered from the first without the denominator, and the historical record systematically deletes the denominator.

**It's worse than survivorship. The successes are also reconstructed.** Discoverers rationalize. Gauss deliberately erased his scaffolding ("pauca sed matura"). Published proofs are written in the reverse order of discovery. Hadamard's *Psychology of Invention* rests on self-reports collected decades after the fact. Lakatos's *Proofs and Refutations* exists precisely because the textbook story of Euler's formula bears little resemblance to how the concept actually evolved.

So the "move" you extract is often a post-hoc narrative written by the discoverer, then compressed again by historians. You are building a selection function from:

- a sample with no negatives,
- where the positives are themselves partly fictional.

**What this does to value.** A success-only repo can at most act as a **menu**: a reminder that certain moves exist. It cannot rank the menu. And ranking is the skill. Any agent that has read the internet already has the menu. Polya's *How to Solve It* has been the menu since 1945. Schoenfeld's empirical work in the 1980s found that Polya-style heuristics, as stated, were too general to help students. What helped was more specific heuristics plus "control": managerial decisions about when to pursue or abandon an approach. That control layer is exactly what success-only data cannot supply.

**Strongest guard / redesign:**

1. **Harvest documented failure where it exists.** Some sources record dead ends in real time:
   - Polymath project logs (Polymath1 on density Hales–Jewett, Polymath8 on bounded prime gaps),
   - Wiles's documented abandonment of the Flach/Kolyvagin approach and its later rescue with Taylor,
   - the history of failed FLT attempts (Lamé),
   - the Italian school's errors in algebraic geometry,
   - retracted or gapped proofs,
   - Tao's and others' blog posts on approaches that don't work,
   - MathOverflow threads titled "why doesn't X approach work for Y."

   These are rare, but they are the only historical sources that contain a denominator.
2. **Generate your own denominator.** This is the real fix. Run the agent on many problems. Log every move it attempts, the problem-state features at that moment, and the outcome: progress, dead end, or abandonment. The repo then becomes a record of attempts with outcomes, not a gallery of wins. Historical cases become priors that the logs update or overturn.
3. **Every skill carries a "known failure modes" field with real cases.** For example: "change representation" applied to the wrong representation. If you can't find a documented failure for a move, mark the skill as having no selection information. Don't let it masquerade as having some.

**Cut if unfixable:** Any claim that the repo teaches *selection* or *when* to use a move, unless that claim is backed by attempt/outcome data. A success-only repo may only claim to be a mnemonic catalog. That is a much smaller claim than the plan makes.

---

## 2. Tacit Knowledge: What's Left in the File After the Essential Part Evaporates?

**The mechanism of failure.** Write down "find an analogy between structure A and structure B and transfer theorems." That is executable. It is also what an agent will do with or without the file. The hard part is knowing in advance which analogy is deep, and the procedure doesn't contain that.

Weil's number-field / function-field "Rosetta stone" was deep because theorems actually transferred and the mismatches were themselves informative. Thousands of analogies that look equally good on paper transfer nothing. The written workflow can't distinguish them, because the distinguishing knowledge is the tacit part Polanyi was talking about.

What survives in the file is the **syntax of the move**: its steps, its vocabulary, its famous instance. The **semantics of applicability** evaporates.

**One complication cuts in your favor, and you should take it seriously.** An LLM is not a human apprentice. Whatever proto-taste exists in the model came from reading the literature, and it is already in the weights. A skill file therefore isn't transmitting tacit knowledge. At best it is a **retrieval cue** that elicits latent competence the model fails to deploy unprompted.

That reframing matters. It turns an untestable philosophical question ("can taste be written down?") into a testable engineering one: "does this cue cause the model to deploy competence it otherwise wouldn't?" It also exposes the threat. If the file is only a cue, then a cheap prompt like "consider how Grothendieck would reformulate this" might elicit the same competence, and the repo's elaborate structure adds nothing. (See the placebo arm in #4.)

**Strongest guard / redesign:**

1. **Replace taste with cheap discriminating experiments.** Where humans use feel, an agent with tools can use computation. For "is this analogy deep?", the skill should prescribe concrete checks:
   - Does the correspondence preserve the invariants the target theorem needs?
   - Can you state three theorems that should transfer, and do the small cases check out numerically?
   - Does the analogy predict something you didn't put in?

   Taste partly substitutes for experiments that were too expensive for humans to run. For an agent with code execution, many of them aren't expensive.
2. **Make every skill operational:**
   - typed inputs (what problem state triggers it),
   - concrete actions,
   - outputs,
   - a **kill criterion** ("abandon if after N small cases no invariant appears").

   If a step can't be stated so that two runs would do recognizably the same thing, it isn't a step.
3. **Include near-miss contrast cases** alongside each success: an analogy that looked equally good and failed, with the reason. Contrast pairs are the closest written proxy for taste.

**Cut if unfixable:** Any claim that skills encode taste, intuition, or "how great mathematicians think." Cut every skill step that is an exhortation ("look for the deep structure") rather than an action. If a skill becomes empty after you remove its exhortations, delete the skill.

---

## 3. Grouping Risk: Are the Groups Real or Narrative Conveniences?

**The mechanism of failure.** Move labels at the level of "change the representation," "generalize," "find the invariant," or "pass to a limit" are **Barnum statements for theorems**. Nearly any breakthrough can be narrated as any of them:

- Galois theory is "change representation" (equations to groups).
- It is also "find the invariant" (the group).
- It is also "generalize" (from specific equations to all).

If a single discovery fits most labels, the labels carry no information. The cross-group "patterns" the hub finds will then be artifacts of the annotator's storytelling habits, not of mathematics.

**There is a second, quieter confound: topic leakage.** Groupings may silently track subfield. All the "use symmetry" instances may come from algebra. A "pattern" would then just be "algebraists do algebra."

**What falsifies a grouping.** Pre-register these tests before coding any discoveries:

1. **Inter-rater reliability.** Fix a taxonomy with written definitions. Have at least three independent annotators label 100 discoveries blind to each other. These can be humans, plus separate model instances with no shared context. Compute Fleiss' kappa.
   - Kappa below about 0.6 means the labels are not reliably applicable. Merge or split categories until they pass, or abandon them.
2. **Specificity.** For each label, measure the fraction of all discoveries an annotator could defend assigning to it. A label defensible for more than about 30% of the corpus excludes too little to be informative.
3. **Discriminant validity in use.** This is the decisive test. Give the agent problem P with the skill matching P's ground-truth move, versus the skill from a different group. If performance doesn't differ, the grouping carries no actionable information, however elegant it looks.
4. **Topic-confound check.** Measure how well subfield predicts group membership. If subfield predicts it nearly perfectly, you've rebuilt the MSC classification with extra steps.
5. **Out-of-sample prediction.** Before reading the history of a held-out discovery, have annotators predict its move from the problem statement alone. Then check against the record. Real groups should be somewhat predictable from problem features. Narrative groups are only "predictable" after you know the answer.

**Strongest guard / redesign:** Define moves by **triggering problem-state features plus an operation**, not by the shape of the story. For example: "you have a family of objects indexed by a parameter, the property holds at isolated values, so deform and track the invariant." Describe it as a transformation applied to a state, not as a theme.

**Cut if unfixable:** Any group that fails kappa or discriminant validity. If most groups fail, cut the grouping layer entirely and keep a flat list of operational moves. If grouping is cut, the hub (#5) loses its foundation and goes with it.

---

## 4. Runtime Risk: Better Choices, or Better-Cited Wandering?

**The mechanism of failure.** Loading skill text changes the output distribution. Transcripts will contain more historical references and more confident narration ("following Kummer's move, we introduce..."). They will look smarter to a human reader. None of that implies higher solve rates. In fact the effect could be negative:

- context dilution,
- anchoring on a famous move that doesn't fit,
- premature commitment, because the skill's narrative frames the move as having worked.

This is the risk that determines whether the project has any value at all, and the plan has no test for it.

**Test design:**

**Tasks.** Use three tiers, all checked for contamination. Each problem must have been published or created after the model's training cutoff, and the base model must fail to reproduce known solutions in zero-shot probing.

- **T1: Technique selection. About 200 problems.** Olympiad, Putnam, and graduate qualifying-level problems from competitions held after the cutoff. Answers are verifiable. This tests whether the repo helps choose known techniques on unseen problems. It is the weakest claim, so it should be tested first.
- **T2: Constructed domains. About 50 tasks.** Invent mathematical structures with novel axioms: new algebraic structures, new combinatorial games, new graph invariants. These exist nowhere in the training data. Ask for nontrivial conjectures and theorems. Score with:
  - mechanical verification (Lean, or exhaustive computation on bounded cases) for correctness,
  - a hidden set of nontrivial true results, pre-computed by the task designers, for depth (did the agent find the interesting theorem or only trivia?).

  This is the only tier that truly tests discovery without contamination.
- **T3: Open quantitative frontier. About 20 problems.** Extremal-combinatorics and construction problems where the best-known bound is numeric and improvement is mechanically checkable. Examples are cap-set-style constructions, Ramsey-type lower bounds, and packing problems, the FunSearch/AlphaEvolve and Wagner-style genre. The answer is unknown to everyone, so contamination is impossible by construction.

**Arms.** Hold model, tools, token budget, wall-clock time, and number of samples identical across arms.

| Arm | Condition | What it controls for |
|---|---|---|
| A | Base agent | Baseline |
| B | Base + **placebo**: equal-length generic heuristic text (Polya-style summary, "think like a great mathematician" prompt) | Any extra context or heuristic framing |
| C | Base + full repo with hub routing | The treatment |
| D | Base + repo with **shuffled** skill contents (labels kept, bodies swapped) | Whether skill *content* matters |
| E | Base + one **randomly chosen** skill per problem | Whether *routing* matters |
| F | Base with extra samples/temperature equal to C's extra token cost | Whether C's gain is just more diverse sampling |

**Metrics:**

- **Primary:**
  - T1: solve rate at fixed compute (pass@k, same k for all arms).
  - T2: verified nontrivial theorems found from the hidden set.
  - T3: best bound achieved, plus the fraction of runs that improve on the baseline arm's best.
- **Secondary, aimed at the "confident wandering" failure:**
  - **Calibration:** before executing each move, the agent states a probability that it leads to progress. Compute the Brier score against outcomes. A repo that helps selection should improve calibration, not just confidence.
  - **Citation-inflation check:** count historical references per transcript and correlate with success. A zero or negative correlation, combined with C showing more citations than A, is direct evidence of dressed-up wandering.
  - **Dead-end time:** tokens spent on approaches eventually abandoned. Better selection should reduce this.

**Pass bar.** Pre-register this before any runs.

- C beats B by at least 5 percentage points absolute on T1, and significantly on T2 (p < 0.05, at least 3 seeds, problem-level paired test).
- C significantly beats D. Otherwise the content is irrelevant.
- C significantly beats E. Otherwise the hub is irrelevant.
- C beats F. Otherwise you've built an expensive sampling-diversity knob.
- On T3, C produces at least one bound improvement that no other arm produces, at matched compute. That is a stretch goal, not a requirement.
- Grading is blind to arm on any human-judged component.

**Strongest guard:** Run this test with a **10-skill prototype before building anything else.** If C fails to beat B, the repo is a placebo, and scaling it up multiplies the placebo.

**Cut if it fails:** The entire project as an agent-capability effort. What remains is a history-of-mathematics resource, which may be worth doing, but it is a different project with different claims.

---

## 5. The Parent Hub: The Slop Will Pool Here

**The mechanism of failure.** The hub sits on top of every unvalidated layer and is the most abstract. Abstraction is where language models are most fluent and least constrained. A prose hub will converge on statements like:

- "When stuck, consider whether the problem has hidden symmetry."
- "Deep breakthroughs often reframe the question."

These are true of everything and actionable for nothing. They are the researcher's horoscope: they feel specific on reading because the reader supplies the specificity.

**The horoscope test.** Have the hub generate advice for 30 problems. Shuffle the pairing of advice to problems. Ask blind judges, or a model, to re-match them. If matching accuracy is near chance, the hub's output is problem-independent, which is the definition of a horoscope. Run this before trusting anything the hub says.

**What the hub must contain to be more than that.** The hub should not be prose. It should be a **router**: a function from problem-state features to a ranked list of moves, with estimated success rates and confidence intervals. Concretely:

1. **A feature vocabulary for problem states.** For example:
   - "have many examples, no conjectured invariant,"
   - "local obstruction known, global statement fails,"
   - "extremal configuration unknown,"
   - "two structures with matching counts but no map,"
   - "statement true for small n, induction breaks at a specific step."

   These must be features an agent can reliably detect, so they need their own kappa check.
2. **A table: feature × move → attempts, successes, rate.** It is populated from the agent's own logged attempts (#1), with historical cases as weak priors only.
3. **An explicit exploration policy.** When rates are uncertain, allocate attempts bandit-style rather than by narrative salience.
4. **Abandonment rules.** "If move M has consumed X% of budget without producing a checkable intermediate, switch." This is Schoenfeld's control layer, and it is plausibly worth more than all the moves combined.

A prose "meta-patterns" document may exist only as a human-readable summary of what the table shows, and every claim in it must cite the rows that support it.

**Cut if unfixable:** The prose hub. If the router doesn't beat random skill choice (arm E in #4), cut routing entirely and let the model choose for itself.

---

## 6. Innovation Layer: New Moves or Renamed Recombinations?

**The mechanism of failure.** An agent asked to "invent new discovery workflows" will produce fluent recombinations with fresh names, such as "Dual-Lens Invariant Lifting." It will judge them novel, because self-evaluation of novelty by the generating model is unreliable. Then it will write them into the repo.

Without a hard admission gate, three things follow:

- **Bloat:** hundreds of near-duplicate skills.
- **Routing dilution:** the hub now chooses among 400 skills instead of 40.
- **Goodhart:** if admission depends on performance on a fixed eval set, the candidate pool overfits to that set. Test enough candidates and some will pass by chance (multiple comparisons).

**Does the distinction matter?** Mostly no, and you should concede this point openly. Most human discovery moves are also recombinations. "New versus recombined" is the wrong question. The right question is **marginal coverage**: does the new workflow solve problems that none of its parents solve, at equal compute?

A renamed recombination with identical behavior is worthless. A "mere" recombination that cracks a class of problems the parents can't is valuable, whatever it's called.

**How to tell the difference:**

1. **Behavioral equivalence, not textual.** Run the candidate and its parent skills on the same problem set. If the candidate's solved set is about a subset of the union of its parents' solved sets, it's a rename. Reject it. Embedding similarity of the skill text is irrelevant.
2. **Fresh held-out sets per generation.** Each round of candidates is evaluated on problems never used to evaluate any previous round. T2-style constructed domains are good here because you can generate new ones indefinitely.
3. **Multiple-comparison correction.** If you test 50 candidates, apply Bonferroni or Holm correction, or require replication on a second fresh set.
4. **Pruning.** Skills that stop contributing marginal coverage get removed. The repo should have a size budget.

**Cut if unfixable:** Self-assessed novelty as an admission criterion, and any automatic write-back. Candidates live in a quarantine directory until they pass the external gate. If no candidates ever pass, cut the innovation layer. It would be generating noise that looks like progress.

---

## 7. Guards and Cuts: Summary, Plus Weaknesses You Didn't Ask About

| # | Weakness | Strongest guard | Cut if unfixable |
|---|---|---|---|
| 1 | Survivorship / hindsight | Failure-bearing sources (Polymath, documented abandonments) plus the agent's own attempt/outcome logs | Any claim the repo teaches *selection* |
| 2 | Tacit knowledge | Operational skills with kill criteria; computational checks substitute for taste; near-miss contrast pairs | Claims of encoding taste; all exhortation-only steps |
| 3 | Grouping illusion | Pre-registered taxonomy; kappa; specificity; discriminant validity; topic-confound check | Failing groups, or the whole grouping layer |
| 4 | Runtime placebo | Six-arm test with placebo, shuffled, random-skill and compute-matched controls; contamination-free tiers | The capability claim altogether |
| 5 | Horoscope hub | Feature × move router with empirical rates, abandonment rules, shuffle test | Prose hub; routing if it doesn't beat random |
| 6 | Fake novelty | Marginal-coverage gate; fresh held-out sets; multiple-comparison correction; quarantine; pruning | Self-assessed novelty; automatic write-back |

**Additional weaknesses the plan doesn't acknowledge:**

- **"Discovery only, not verification" is a false separation in mathematics.** Verification-in-the-loop is the main generative engine:
  - computing small cases,
  - attempting a proof and watching where it breaks,
  - checking a conjecture against examples.

  Lakatos's central point was that proof attempts generate the concepts. Failed verification is the signal that tells you which move to try next. Strip verification out and the agent has no feedback, so it can only wander. Keep verification as a tool inside discovery skills, even if you don't evaluate proof-writing as a product.
- **Scope.** "Every foundational discovery in all of mathematics" is tens of thousands of results with thin, contested process records. Coverage will be shallow and selection of what counts as "foundational" will be subjective. A shallow repo of 5,000 entries is worth less than a deep, validated one of 30.
- **Physics and "all sciences" have different epistemics.** Physical discovery is constrained by experiment, and its moves include things like "trust the anomaly in the data," which have no mathematical analog. Nothing validated in mathematics transfers automatically.
- **Yang–Mills.** The mass gap requires rigorously constructing a 4D interacting quantum field theory and proving a spectral property. The bottleneck is widely understood to be missing technical machinery: constructive QFT methods that work in four dimensions. That is not obviously a matter of failing to pick the right heuristic move. Invoking it as an end goal is unfalsifiable on any realistic timescale, and it invites the exact kind of hype that will make serious mathematicians stop reading.

---

## 8. Final Verdict

**The smallest version that could work and produce evidence:**

- **One domain** with cheap, mechanical verification and an open frontier, for example:
  - extremal combinatorics and constructions, or
  - olympiad-level number theory and inequalities, plus constructed axiomatic domains.
- **Eight to twelve moves**, each operational (triggers, actions, kill criterion), each with at least 10 historical instances, documented failures where they exist, and near-miss contrast cases.
- **Grouping validation** (kappa, specificity) on those moves before any agent testing.
- **The six-arm test from #4** on T1 + T2, with T3 as a stretch goal. Pre-registered pass bar. Contamination checks.
- **Attempt logging from day one**, so that even a failed experiment produces the conditional data (move × problem state → outcome) that the historical record can't provide.
- **Timeline:** about 8–12 weeks.
- **The decision rule:** if C beats B, D, E and F, expand to a second domain and add the router. If C does not beat B, stop. The repo is a placebo, and no amount of scale fixes a placebo.

**Claims Richardson should stop making until that evidence exists:**

1. "The entire field of mathematics." Claim one domain.
2. "Encodes the moves that produced discoveries." Claim "catalogs reconstructed narratives of moves."
3. "Teaches the agent which move to use / gives intuition." No selection claim without attempt/outcome data and a router that beats random.
4. "Meta-patterns of discovery." No hub claims until the shuffle test and arm E pass.
5. "The agent invents new discovery moves." Not until a candidate shows marginal coverage on fresh held-out problems.
6. "Measurably smarter at discovery." Not until C beats the placebo arm on contamination-free tasks.
7. Physics, all sciences, Yang–Mills. Remove these from the pitch entirely. They add no credibility and cost a great deal of it.

**The core issue:** the plan treats mathematical history as training data for judgment. It is mostly training data for storytelling. The only way to get judgment-relevant data is to generate it: run the agent, log every attempt and its outcome, and let the historical cases serve as priors that the logs confirm or kill. Build the experiment first and the library second, and the library will be one that has earned its claims.
