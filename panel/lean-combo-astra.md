## 1. VERDICT

**Yes-but-only-in-specific-places.**

The gain is in selecting and using discoveries, not in generating them. Given a candidate lemma, an agent can write a reduction and Lean can check that the lemma, **if true**, would supply exactly what a downstream argument needs. That can save Heureka from pursuing a true but useless lemma. Conversely, Heureka can propose a missing object or estimate that the formal library does not supply. Neither benefit establishes that the combination wins per research hour. That is the test.

## 2. WHERE NEON IS RIGHT

- Keep the Move Deck generative. A move returns an object, hypothesis, representation, or question—not a proof certificate.
- Use precise targets to expose dropped quantifiers, changed norms, and hidden parameter dependence.
- Check whether a candidate would be useful before investing in proving it.
- Keep proof-search failures separate from mathematical counterexamples.
- Audit the formal statement against the intended physics. Optimizing for compiling lemmas can reward work that misses the bottleneck.

## 3. WHERE NEON IS WRONG OR OVERCLAIMED

- **The 45 pieces are a roadmap, not 45 callable Lean interfaces.** Seven path steps do not establish a formal dependency graph. Inspect declarations and their consumers before claiming an exact signature or a proved upstream fact.
- **“Inner loop bad, outer loop good” is the wrong rule.** An early type check against an existing definition may take less work than simulating the wrong object. Conversely, proving a late-stage analytic reduction may itself be a research project. Gate by the decision a check can change, not by its position in the loop.
- **A conditional reduction needs no `sorry`.** Bind the candidate as a local hypothesis and prove the implication. Elaborating the two statements is not proving the implication. Failure to find that proof does not show the candidate is useless; another bridge may exist.
- **Numerics are not exact checkers.** Floating-point loss of positivity is a warning, not a counterexample without error control. A result for another gauge group, dimension, or regulator refutes the candidate only if its claim covers that case. Passing finite tests does not establish uniformity in a limit.
- **Neon both understates and overstates Lean’s guarantee.** A kernel-checked proof establishes the encoded proposition relative to its assumptions and axioms—not merely “type-consistency.” But a compiling statement is not a proof of its hypotheses, and a checked counterexample does not automatically prevent the router from proposing a variant outside its scope.
- **The precision is invented.** “Near-zero” reading cost, 80–90% tooling failures, and 10–50× or 20–100× cost ratios have no measurements behind them. Nor are 25 tasks, a 1.3× win, or a 50% false-positive reduction justified decision thresholds. A small, trap-heavy benchmark can reward Lean by construction. Failure to improve continuum analysis would limit the claim there, not erase a demonstrated gain elsewhere.

## 4. WHAT NEON MISSED

- **Lookup before invention.** Search the pinned library for the proposed object, an equivalent lemma, or a stronger result. Reuse is useful, but must not be scored as discovery.
- **Hypothesis provenance.** A bridge can compile because its “upstream facts” already assume the hard estimate. Inspect dependencies, imported axioms, and whether the candidate just restates the target. Absence of `sorry` is not that audit.
- **Transfer and maintenance costs.** A lemma for finite \(P(\phi)_2\) does not transfer to Yang–Mills without an argument. Cards and reductions also need to track library revisions; otherwise the router can optimize against obsolete definitions.
- **The reverse comparison.** Beating Heureka alone shows the value of adding Lean. It does not show the value of adding Heureka to an agent already using Science in Lean.

## 5. SURVIVING INTERFACES

- **Target extraction:** pair a pinned declaration and its actual consumer with a reviewed mathematical restatement; mark undeclared targets as drafts.
- **Library retrieval:** give the router relevant definitions and proved facts, with their hypotheses, before it spends moves reinventing them.
- **Conditional wiring:** check a proof from explicit candidate hypotheses to the consumer’s need; return the reduction or a specific unresolved obligation.
- **Selective certification:** check proofs of reusable survivors or exact counterexamples when the extra assurance justifies the cost.
- **Scoped feedback:** index each result by model, assumptions, and library version so future attempts can reuse it without overgeneralizing it.

## 6. THE COMBINED WORKFLOW

1. **Researcher + library inspection → gap card.** Choose one obligation on the Yang–Mills continuum-limit path. For example, *if the selected consumer needs a uniform estimate*, record the observable, norm, parameter range, order of limits, and allowed dependence of the constant. Distinguish existing declarations, proved inputs, and proposed statements.
2. **Heureka router + agent → candidate bundle.** Retrieve relevant facts, then use moves to propose a representation, estimate, or intermediate question. State why it might supply the missing input and what observation would count against it.
3. **Heureka referee → scoped test record.** Run applicable exact finite or symbolic checks; separately label numerical probes. Record whether a result is a refutation in the claimed domain, a warning, or merely a passed instance. Do not require an empirical screen for a purely structural idea.
4. **Agent + Lean → checked reduction or open obligation.** As soon as usefulness is the expensive uncertainty, try to prove `candidate → needed_input` under listed upstream facts. E.g., if the candidate gives `∀ a, ∃ C, …` but the consumer needs `∃ C, ∀ a, …`, return the missing uniform estimate to the router. Do not report the candidate false.
5. **Heureka agents + researcher → refined candidates or proof arguments; Lean → selected checked lemmas.** Work on the exposed obligation. Discharge feasible sublemmas, keep the analytic core explicit, and reject circular or merely renamed “reductions.”
6. **Researcher + evaluator → audited archive entry.** Check physical meaning, assumption provenance, and downstream use. Record separately what was proposed, tested, conditionally connected, proved, refuted, or blocked by tooling. Change a gap’s status only to the extent the evidence warrants.

## 7. THE TEST

**Arms.** A: full Heureka with its existing checkers. B: identical Heureka plus the surviving interfaces. Give both the same reviewed mathematical targets, upstream facts, and downstream requirements; B additionally gets the executable Lean environment. Use the same model and paired tasks, with isolated runs. If claiming superiority to *either* system alone, add C: the same agent and Lean environment without Heureka’s move-and-feedback machinery.

**Tasks.** Freeze the library revision. Draw held-out tasks from the intended workload: finite structural problems, genuine consumer mismatches, and analytic obligations. Hide reference solutions and check for equivalent imported lemmas. Use planted traps as a separately reported diagnostic, not as the workload distribution. Score real open gaps separately unless their advancement criteria can be fixed before the run.

**Grading.** Independent reviewers, blind to arm where feasible, judge the same mathematical deliverable: does it discharge a specified downstream need, or reduce it to independently justified smaller obligations without hiding the original difficulty? Accept a sound informal argument from A. Do not give B points merely for producing Lean. Count retrieval, false promotions, and unresolved attempts separately.

**Budget.** Set equal ceilings for compute spend, elapsed time, and human assistance. Charge translation, debugging, audit, and maintenance; amortize reusable setup over a declared deployment horizon. Use a separate pilot to estimate variance and size the paired evaluation.

**Precommitted decision.** Before seeing held-out results, fix the workload mix, the value of a validated advance, the cost of a false promotion, and the minimum net gain needed to justify adoption, using the project’s actual downstream costs. Compare paired **net value**: validated progress minus false-promotion and integration costs. Adopt if the lower confidence bound on B’s gain over A exceeds that minimum. If the upper bound is below it, the integration is not worth its cost for that workload. If the interval straddles it, the test is inconclusive. Claim an analytic or continuum-path benefit only with evidence in that stratum.

## 8. CLAIMS DISCIPLINE

- **May claim:** an agent proposed a candidate; a named checker validated a stated property in a stated domain.
- **May claim:** Lean checked that specified assumptions imply a specified target. List what remains assumed.
- **May claim:** the combined workflow improved measured yield or reduced costly false promotions on the evaluated workload, if it did.
- **May not claim:** Lean discovered the candidate; a conditional bridge proved its premise; finite tests established a continuum bound; or more compiling files amount to progress on the Yang–Mills mass gap.
