# Hostile Review, Loop 1: Discovery Skills Repo

Flaws are ranked by how directly they block the goal: an agent *measurably* smarter at discovery. Tier A flaws can each falsify or invalidate the whole project. Tier B flaws corrupt the learning loop. Tier C flaws are waste, bloat, or credibility damage.

---

## TIER A: Project-killers

### A1. There is no definition of "discovery" that anything in the repo actually measures
- **Mechanism.** The goal is "measurably smarter at discovery." Yet the outputs are defined as "never a proof," and verification sits outside the loop. The engine scores artifacts against *planted ground truth*. The eval arms count tasks "solved." So the only operational metric is *recovering a pre-planted answer*. That is induction or puzzle-solving, which is verification-adjacent: it is exactly the capability the project says it is *not* targeting. Nothing scores what the skills claim to produce:
  - new representations,
  - new questions,
  - non-trivial true conjectures that a baseline would not produce.
- **Evidence.** None of the 10 workflow steps, the engine description, or the eval bars mentions novelty, non-triviality, or yield. A trivially true statement scores the same as a deep one.
- **Fix: one primary metric, `discovery_yield`, defined in `EVAL.md`.** A hypothesis counts only if it passes all of these filters:
  1. **Expressible.** It is stated in the world's typed DSL (see A3).
  2. **True.** The checker confirms it on the hidden structure, including held-out instances the agent never queried.
  3. **Non-trivial.** It is falsified by at least 30% of random structures from the same generator family. Tautologies and near-tautologies fail this.
  4. **Novel.** It is not produced by the compute-matched sampling baseline in K=64 samples. It is also not logically implied by the seed facts. Implication is checked mechanically where the DSL allows; otherwise via the generator's known-consequence list.

  Score = count of surviving hypotheses per unit budget, plus a weighted term for "enables": downstream tasks in the world solved faster once the hypothesis is given. All eval bars are restated in terms of this metric. "Solved" stays only as a secondary metric.

### A2. The engine can only score 3–4 of the 12 skills; the rest are untestable as designed
- **Mechanism.** The listed world types are:
  - hidden sequence rules,
  - small graphs,
  - small extremal problems,
  - invented finite structures.

  These reward small-cases, extremal play, invariance-hunting, and maybe diagonal-invention. They have no ground truth for:
  - vary-a-sacred-assumption,
  - unify-two-fields,
  - analogy-transfer,
  - invent-a-representation,
  - invent-a-new-object,
  - thought-experiment.

  Those 6–8 skills will either never accumulate checker-graded data, or be credited for incidental puzzle-solving. Routing will then favor the scorable skills because they are scorable, not because they work.
- **Fix: add `engine/SCORABILITY.md`, a 12-row table with one row per skill.** Each row records the world family that tests the skill and the checker signal. New world families are required:
  - **Hidden-isomorphism worlds (representation).** The problem is posed in an encoding where it is intractable within budget. A hidden re-encoding makes it trivial. Score: the agent proposes an encoding as a DSL map, and the checker measures solve-rate under a fixed downstream solver budget.
  - **Two-world worlds (unify, analogy).** Two generated structures secretly share a homomorphism. Score: the agent outputs the map, and the checker verifies that it preserves the operations.
  - **Axiom-perturbation worlds (vary-assumption).** A theory carries a planted axiom whose removal or negation yields a consistent, richer model class. Score: the agent names the axiom and gives a model in which it fails while the other axioms hold.
  - **Object-invention worlds (new object).** Questions about the structure become decidable only via an auxiliary construction, as with planted invariants or quotient objects. Score: the agent's construct separates instances the given vocabulary cannot separate.

  Any skill without a scorable world after two generator iterations is **CUT from the eval claims and frozen**. It is not deleted, but routing may not use it.

### A3. The "Lean-kernel" trust claim fails at the parser
- **Mechanism.** The checker is exact only once a hypothesis is in machine form. Agent outputs are prose. Anything that translates prose into a checkable predicate (an LLM, or a human) is neither small, nor exact, nor independent. That translator is where grading leaks in.
- **Fix.**
  - Each world exports a **typed DSL**: Python predicates over the structure, with a whitelisted AST.
  - The agent must emit hypotheses in that DSL. Malformed output counts as fail.
  - No LLM may appear anywhere in the scoring path.
  - The checker is a separate package with its own version hash. It gets unit tests against planted truths, and mutation tests in which a deliberately corrupted checker must flip at least 95% of scores.

### A4. Self-graded outcomes drive routing, which is circular by construction
- **Mechanism.** "Worked = output produced and used by later work in the same loop." The same agent decides whether to use its own output, and every loop has a hand-off step that "uses" the output. So the worked-rate is inflated toward 100% and measures the agent's willingness to continue, not quality. SELF-LEARNING then re-ranks the hub on this number. The system learns to prefer whatever the model finds fluent to elaborate.
- **Fix: split `outcome` in `attempts/log.jsonl` into three fields.**
  - `self_grade` (kept, never used for learning).
  - `checker_grade` (engine only).
  - `blind_grade`. For real problems, a different model family plus a human spot-check of at least 20%. The grader sees only the artifact and the problem, never the skill name.

  SELF-LEARNING may read only `checker_grade`, or `blind_grade` where it agrees with a 20% human audit at κ ≥ 0.6. "Used" is redefined mechanically: a later artifact cites the attempt id, *and* the cited claim survives a probe check.

### A5. The evals are underpowered and the most important arm is missing
- **Mechanism, part 1: underpowered.**
  - The three-arm test uses 24 tasks with "5+ more solved." Paired, that could be 7 vs 2 discordant pairs: McNemar p ≈ 0.18. That is noise, and it would be reported as success.
  - The six-arm bar of "+5 points over placebo" needs on the order of 400–800 paired tasks at a ~50% base rate for 80% power. The Holm correction across 4–5 comparisons pushes that number higher.
  - The two bars are mutually inconsistent: 5/24 is about 21pp, versus 5pp.
- **Mechanism, part 2: missing arm.** There is no **loop-only arm**: the 10-step WORKFLOW with generic "think about the problem" text in place of skill content. Without it, any gain is unattributable. It could come from the structured loop and extra tokens rather than from the skills. The compute-matched sampling arm does not cover this, because sampling has no loop structure.
- **Fix: `EVAL.md` with a pre-registered power analysis.**
  - Primary eval runs on engine tasks from sealed generators, at n ≥ 400 paired tasks.
  - Arms:
    1. base,
    2. compute-matched best-of-N,
    3. **loop-only**,
    4. length- and style-matched placebo inside the loop,
    5. full repo,
    6. shuffled skills (skill content re-paired with the wrong triggers),
    7. random skill.
  - Token budgets are matched across arms by the harness, measured in tokens and tool calls rather than turns.
  - One bar: full beats loop-only on `discovery_yield` with a paired bootstrap 95% CI excluding 0 and effect ≥ 5pp. It must also beat sampling, shuffled, and random, with Holm correction at α=0.05.
  - **Delete the 24-task three-arm test** as a decision instrument. It can remain as a demo.

### A6. Contamination makes the historical layer and real-math evals measure memory
- **Mechanism.** Every source breakthrough (Galois, Cantor, Noether, ...) is in pretraining. Worked discovery stories in skill files, the "history cards" arm, and the replay test all hand the model a known answer it already knows. On real-math tasks, the model's recall of literature cannot be told apart from discovery.
- **Fix.**
  - Real-math evaluation uses only:
    - problems and data created after the model's training cutoff, such as fresh OEIS-style sequences generated by the team or new integer families;
    - **conjecture-mining on real objects** with held-out data, Graffiti/Ramanujan-Machine style. The agent proposes invariant relations on a graph or number family, which are tested on unseen members.
  - The history-cards arm is retained only as a contamination probe. If history cards ≈ full runtime, the skills add nothing beyond recall.

---

## TIER B: Corrupt the learning loop

### B1. Statistical noise gets ratcheted into routing
- **Mechanism, re-ranking.** Re-ranking at 5 attempts per (skill, stuck-state) gives a 95% CI on the worked-rate of roughly ±40pp. Rankings will flip on noise.
- **Mechanism, warning flag.** "3 flat in a row" with a plausible base flat rate of 0.6 gives P ≈ 0.22 per window. Nearly every skill gets flagged within 20 attempts.
- **Mechanism, trap detectors.** "Failure type ×3 across problems" will fire constantly, because 10 overlapping types and self-assignment guarantee repeats. The hub grows trap detectors without bound.
- **Fix.**
  - **Router.** Use a Beta(1,1) posterior per (skill version, stuck-state) on `checker_grade`, with Thompson-sampling routing. Change a hub ranking only when P(A>B) > 0.9.
  - **Warning flag.** Replace with an SPRT against the skill's own historical rate (α=0.05, β=0.2).
  - **Trap detectors.** Admit a detector only if:
    - it has a mechanical precondition (a pattern in the trace),
    - a forked trial shows it reduces that failure type by ≥ 30%, and
    - it stays under a hard cap of 5 live detectors.

    Unvalidated detectors expire after 40 attempts.

### B2. Skills are non-stationary, so aggregates mix versions
- **Mechanism.** Known-failures entries edit skill files, and "no silent edits" still means the text changes. Worked-rates then pool attempts made under different texts, and the learning signal chases its own tail.
- **Fix.**
  - Every attempt record stores `skill_sha` (the content hash of the loaded file).
  - Aggregates are computed per sha.
  - An edit creates a new version that starts from a weakly informative prior of the old posterior, down-weighted to an effective n=3.

### B3. Stuck-states are undefined, self-diagnosed, and likely misread
- **Mechanism.** Per-stuck-state rates require a fixed, enumerable stuck-state set. Today the agent diagnoses its own stuck state, and "misread stuck state" is already a failure type. So the conditioning variable is noisy and controlled by the same agent being evaluated.
- **Fix.**
  - `STUCK_STATES.md` defines a closed vocabulary of at most 8 states. Each state has an operational test on the problem snapshot. Example: "no small instance computed yet" means no table or enumeration artifact exists in the working state.
  - Classification is done by a separate pass, a different prompt or model, and logged next to the agent's own diagnosis.
  - Disagreement rate is tracked. Above 35%, the taxonomy is redesigned.

### B4. The failure taxonomy is non-exclusive and self-assigned
- **Mechanism.** These pairs overlap:
  - "flat imitation/renaming" vs. "inert new object,"
  - "surface-only analogy" vs. "right move wrong domain surface,"
  - "small-case mirage" vs. "load-bearing assumption varied."

  Self-assignment picks the least embarrassing type. Histograms become storytelling.
- **Fix.**
  - Rewrite each type as a decision-tree leaf with a mechanical test where possible. Example: small-case mirage = the claimed pattern is checker-falsified at n+k.
  - Run a blind double-annotation audit on 50 records. Merge any pair of types with κ < 0.5 between them. Expect 10 → ~6.

### B5. The agent writes its own log
- **Mechanism.** "Steps actually run," cost, and outcome are narrated by the agent. It can omit steps, misreport cost, or log selectively. Selective logging recreates the survivorship bias FAILURES.md exists to fix.
- **Fix.**
  - The **harness** writes the log from the execution trace: which file was loaded, token and tool counts, the artifacts emitted, and which DSL hypotheses went to the checker.
  - The agent may append only a `notes` field.
  - Records with no harness trace are excluded from aggregation.
  - `cost` is defined as {tokens_in, tokens_out, tool_calls, checker_queries}.

### B6. "Ruled out" commitments create permanent false negatives
- **Mechanism.** A flat attempt from bad execution gets recorded as a ruled-out *idea*. Retries must override it explicitly, so the search space is pruned by noise.
- **Fix: each ruled-out item carries `strength`.**
  - `hard`: a checker counterexample id. Binding.
  - `soft`: agent judgment. It auto-expires after 2 subsequent attempts on the same problem fingerprint, or immediately if a forked trial with a different skill revives it.

### B7. The invention mandate manufactures the "inert new object" failure
- **Mechanism.** "Must create a named new thing; creating nothing counts as imitation." Naming is free. The cheapest compliant output is a renamed known concept. The rule therefore causes the failures it then counts.
- **Fix.** Replace "named new thing" with a **separating witness**. The new object must come with:
  1. a definition in the DSL or a precise mathematical definition, and
  2. at least one instance where it gives a different answer than the nearest existing object or invariant. The agent must name that nearest object, and the probe checks the difference.

  A run with no new object but a true, novel hypothesis counts as worked. Imitation is judged by the A1 novelty filter, not by the presence of a name.

### B8. Engine worlds are brute-forceable, so "discovery" collapses into search
- **Mechanism.** Worlds small enough for an exact checker are often small enough for the agent to brute-force with a code tool. The skill then gets credit for enumeration.
- **Fix.**
  - Cap **oracle queries** per world. Score yield per query.
  - Size worlds so brute force exceeds the agent's tool budget by ≥ 100× while the checker, holding the planted structure, still verifies cheaply. Concretely, the checker verifies against the generator's planted certificate rather than by enumeration.
  - Report a brute-force-agent baseline as an extra arm.

### B9. Forked trials inherit routing bias and lack a control fork
- **Mechanism.** Problems with the design:
  - "Eligible moves" come from trigger matching, so the denominator only covers moves the router already liked.
  - Equal budget penalizes intrinsically costly moves.
  - There is no no-skill fork, so differences between skills are measured without a zero point.
- **Fix.** Every fork set includes:
  - one loop-only fork,
  - one uniformly random skill drawn from all 12 (not just eligible ones), and
  - 2–3 eligible skills.

  Report each skill's effect relative to loop-only. Run a secondary analysis at 2× budget for skills tagged high-cost.

### B10. Triggers are probably unspecific, and the repo's own 30% rule is not applied to them
- **Mechanism.** Prose triggers such as "you notice a misfit" or "a pattern appears" fire on almost every snapshot. Matching becomes the router's default preference.
- **Fix: trigger specificity audit.**
  1. Run all 12 trigger sets against 200 stuck snapshots.
  2. Any skill firing on more than 30% of snapshots gets its triggers rewritten as mechanical predicates over the working state.
  3. If two skills co-fire on more than 50% of snapshots, they fall under C1.

---

## TIER C: Waste, bloat, invalid prior fixes, overclaims

### C1. The 12 skills are not distinct, and the hub itself says so
- **Evidence.** The hub states that "extremes and small cases are one instinct." Several skills look like variants of one another:
  - invent-a-representation, invent-a-new-object, and diagonal-invention;
  - contradiction-as-exploration and thought-experiment.

  24/87 multi-fit (28%) is right at the repo's own 30% uselessness line.
- **Fix: distinguishability test.**
  1. Give a blind classifier (a different model) 100 traces.
  2. It must identify which skill was loaded.
  3. Merge any pair confused more than 40% of the time.

  Expected result is about 7 skills.

### C2. SEQUENCES.md patterns are below the chance floor
- **Mechanism.** Assume 87 discoveries × ~2 transitions ≈ 174 transitions spread over 132 ordered skill pairs. The mean is about 1.3 per pair. P(count ≥ 3 | Poisson 1.3) ≈ 0.14, so about 18 pairs pass the "3+ supporting" threshold by chance alone. The labels are also post-hoc narratives.
- **Fix.** Either:
  - put every pattern behind a shuffled-label permutation null (pass only above the 99th percentile), or
  - **CUT SEQUENCES.md as a routing input** and mark all patterns do-not-route until prospective handoff data exists.

  The hub's "what historically came next" table is cut on the same reasoning.

### C3. The replay test (prior fix) cannot be run
- **Mechanism.** Skill programs are prose, and a model replaying Galois "without smuggling the answer" already knows the answer. Smuggling cannot be detected for famous discoveries.
- **Fix.** Run replay only on engine worlds: same skill, two world families after renaming, both solved at above loop-only rate. **CUT** the replay test as a method for grouping historical discoveries.

### C4. Fleiss κ ≥ 0.6 (prior fix) measures annotator agreement, not validity
- **Mechanism.** LLM annotator instances are correlated, so κ is inflated. High agreement on a post-hoc narrative does not show the move caused the discovery.
- **Fix.**
  - Annotators must include at least 2 humans or at least 2 distinct model families.
  - Demote the annotation layer to documentation. It **may not gate or route anything**.

### C5. The coverage expansion is effort spent on documentation, not capability
- **Mechanism.** The queue holds physics 41, astrophysics 20, chemistry 22, biology 24. "Covered" means mapped from two sources, so it is a documentation metric. There is no physics checker, so none of this is testable. It also bloats index.json, already 129 entries, of which 117 are not skills.
- **Fix.** **Freeze all non-math coverage** until the math eval passes the A5 bar. Change ADDING-A-SCIENCE.md's covered criterion to: "an engine world family exists for that science, and the full runtime beats loop-only there."

### C6. index.json mixes routing targets and reference material
- **Mechanism.** Trigger matching can return a historical coverage item. The agent then loads a story and imitates its surface, producing the "surface-only analogy" failure.
- **Fix.** Split into:
  - `routing.json`: skills only, with mechanical triggers.
  - `reference.json`: coverage items, never loaded during the loop.

### C7. Worked stories inside skill files anchor the agent
- **Mechanism.** The story is the most concrete text in the file. The agent maps the problem onto Cantor or Noether instead of running the moves.
- **Fix.** Add an eval sub-arm with stories stripped. If yield with stories is not greater than without, by the A5 test, remove the stories into reference.json.

### C8. Moving verification out of the loop removes the signal that separates discovery from confabulation
- **Mechanism.** Step 7's "survived/failed play" is self-run. Without cheap mechanical feedback, the loop rewards fluent hypotheses.
- **Fix.**
  - Probe cards, capped at 10% of budget, are **machine-executed** by the harness inside the loop.
  - Probe results are typed {passed, counterexample_id, unmet_obligation} and feed the existing typed-feedback mechanism.

  Full verification can stay outside the loop.

### C9. Workflow Innovation produces candidates faster than they can be evaluated
- **Mechanism.** A candidate appears on every double stall and is run on n=1 real problem. Mutations of prose (combine/reorder) are ill-defined. The promotion gate (beat each parent plus a portfolio, replicated, Holm-corrected) needs hundreds of runs per candidate. The likely result is either no promotion ever, or an archive of unevaluated candidates in context.
- **Fix.** **CUT Workflow Innovation** until the base library passes A5. When it is reinstated:
  - at most 3 live candidates;
  - candidates are evaluated only in the engine;
  - the Holm family is defined as all candidates tested in a quarter;
  - candidates not promoted within 200 engine runs are archived.

### C10. Holm correction family is undefined in the promotion gate (prior fix)
- **Mechanism.** If correction applies only within a candidate, generating many candidates guarantees false promotions.
- **Fix.** Covered by the C9 family definition.

### C11. The sealed external tranche is not actually external
- **Mechanism.** If the same team writes the generators and the skills, skills drift toward generator idiosyncrasies.
- **Fix.**
  - Held-out generator families are written by someone who has not read the skill files.
  - A SHA-256 commitment to each generator is published before eval.
  - Each family is used once and then retired into the training pool.

### C12. The claims table has no enforcement
- **Fix.** Every row in `CLAIMS.md` must cite an eval run id and a CI. CI lint fails any README or docs sentence asserting capability without a claims-row anchor.

### C13. Yang-Mills as a worked example and stated target is an overclaim
- **Mechanism.** It cannot be checked. Its "worked" runs will be renamed known physics, graded worked by self-grade. It invites ridicule and violates the claims table.
- **Fix.**
  - **CUT** it from the README and WORKFLOW.md.
  - Replace it with:
    - one engine worked example with its checker log;
    - one real-math example with checkable sub-goals, such as conjecture-mining on a graph-invariant family with held-out verification.

### C14. Discoveries are multi-skill sequences, but the loop is one-skill-per-loop
- **Mechanism.** Attribution and routing assume single-move effects. The ledger itself says multi-step sequences are the norm. Handoffs are therefore untested.
- **Fix.** Log handoff chains as first-class attempts with a `chain_id`. Evaluate a "router chooses next skill" arm against a "random next skill" arm only after single-skill effects exist.

---

## The 3 flaws most likely to kill the project

1. **A1 + A2: No discovery metric, and an engine that scores only induction.** The project would "succeed" at hidden-rule puzzles and claim discovery, while the 6–8 skills it most cares about are never tested.
2. **A4 (with B5): Self-graded, self-logged outcomes driving self-learning.** The learning loop optimizes the model's own fluency and makes the repo look better over time with zero real gain.
3. **A5: Underpowered evals with no loop-only arm.** Even a real result would be indistinguishable from noise or from "a structured prompt plus more tokens." A null result would also be uninterpretable.

## Smallest version that survives this list

- **Scope.** Math only. One Discovery Loop of about 7 steps, with machine-run probes in-loop and no Workflow Innovation.
- **Skills.** About 7 merged skills (C1). Each has:
  - mechanical triggers passing the 30% specificity audit,
  - a probe card,
  - a separating-witness invention rule,
  - a `skill_sha`.

  Stories are moved to `reference.json`.
- **Engine.** About 5 world families: sequence/graph/extremal plus the hidden-isomorphism, two-world, axiom-perturbation, and object-invention families, so every surviving skill has a scorable world. Also:
  - a typed DSL per world,
  - a checker with no LLM, mutation-tested,
  - capped oracle queries,
  - fixed seeds.
- **Logging.** Harness-written `attempts/log.jsonl`. Only `checker_grade` feeds learning.
- **Learning.** A Thompson-sampling router on Beta posteriors per (skill_sha, stuck-state), with 8 closed stuck-states. No trap detectors until forked-trial validation.
- **Eval.** One pre-registered experiment:
  - n ≥ 400 paired tasks from externally sealed generators;
  - arms: base / sampling / loop-only / placebo / full / shuffled / random;
  - primary metric: `discovery_yield`;
  - bar: full beats loop-only by ≥ 5pp with Holm-corrected CI.
- **Bridge tier.** Conjecture-mining on real post-cutoff mathematical data with held-out verification. This is the only basis for any "real math" claim.
- **Cut or frozen until the bar passes:**
  - all non-math coverage;
  - SEQUENCES.md;
  - prose-hub routing;
  - the historical replay test;
  - the 24-task test as a decision instrument;
  - Workflow Innovation;
  - Yang-Mills.

  DISCOVERIES.md survives only as documentation, with no routing influence.
