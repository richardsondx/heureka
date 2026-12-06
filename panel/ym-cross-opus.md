# Heureka-YM: Combined Design

**A note on sources.** Only the Gemini 4 Neon (G) and GPT 6.2 Astra (A) designs are in front of me. My earlier design is not reproduced in this context, and I will not attribute positions to it from memory. Where I take a position neither G nor A holds, I mark it **(judgment call)**. I apply the same kill test to those calls as to the other two designs.

---

## 0. Where the designs agree

- **Architecture.** Keep the seven components. The Referee is the only grader. The Archive is never loaded at runtime.
- **Rung 4.** The Clay claim gets no score, no promotion, and no reward.
- **Ungradeable work.** It is logged as search and earns zero learning credit.
- **The 45-item inventory.** It is an agenda, not a decomposition known to imply the root. Child closures never count as progress on a parent.
- **Obstructions.** They are first-class outputs and need replayable witnesses.
- **Credit.** Per-attempt terminal scoring is wrong for long chains.
- **The pilot.** 14 vs 13 is not evidence of a strategy advantage.

---

## 1. Ladder and rung tagging

**Winner: A**, with G's Rung 4A and G's engine list.

### Conflict 1: what Rung 2 means

- **G's position.** Rung 2 is "parametric uniform bounds." It is accepted by a symbolic certificate plus "no counterexample in 10k adversarial probes."
- **A's position.** Rung 2 is a blind finite scaling challenge and is explicitly *empirical*. Proven uniform statements belong to Rung 3.
- **Decision: A.** A predicate that includes "survived 10k probes" mixes proof and evidence. The resulting label would claim uniformity that was never established. The symbolic-certificate part of G's predicate is a proof, so it moves to Rung 3. The probe part is evidence, so it stays at Rung 2.

### Conflict 2: what a label attaches to

- **G's position.** Each card carries a single `max_rung`. It is earned with 3 tasks, 2 groups, and an ablation, and lost on scaling failure.
- **A's position.** A label attaches to `(card version, artifact, predicate, scope, checker version)`. There is no global altitude. Failure on a larger case blocks the extension but keeps the smaller result.
- **Decision: A.** A card-global rung is the "ladder as altitude" error. A Rung 3 result for a scalar model would outrank a Rung 1 SU(2) result that matters more. G's demotion rule is also wrong: it destroys a true finite result because an extension failed.
- **What I keep from G.** The 3-task / 2-geometry / ablation requirement survives as the bar for **adding a card to the global deck**. It no longer controls labels.

### Conflict 3: Rung 4A

- **G's position.** Rung 4A covers frontier lemmas stated in Lean. If a proof compiles, it is a real pass.
- **A's position.** A has no equivalent rung.
- **Decision: keep 4A, with a fidelity condition (judgment call).** A kernel check proves the Lean statement, not that the statement is the obligation we needed. A 4A label therefore requires a `bridge_to_parent` field. It also requires two independently written formalizations that agree on a shared example and a shared non-example. Without both, the result is labelled "kernel-proved, fidelity unverified."

### Final ladder

| Rung | Pass means | Checker |
|---|---|---|
| 0 | An identity, spectrum, or witness is certified on a named small instance. | Engine N: exact diagonalization, interval arithmetic (Arb/FLINT) |
| 1 | A structured finite task passes: sector decomposition, multiplicities, spectrum match, positivity on a finite graph. Truncation is part of the statement. | Engine N plus exact symbolic checks |
| 2 | A frozen predictor or error envelope survives a blind, sealed scaling panel. **Empirical.** | Engine N on sealed cells |
| 3 | A stated implication is certified: a uniform bound on a restricted family, or a theorem application with checked hypotheses. | Engine S certificates (sum-of-squares, exact symbolic, with a sound validator), Engine F (Lean, no `sorry`, axioms listed), or a validated theorem interface |
| 4A | A formalized frontier lemma is kernel-proved, with fidelity checked as above. | Engine F |
| 4B / 4 | Informal frontier work and the root claim. | None. Logged as search. |

**Verdicts** (from A): `pass / refuted / inconclusive / invalid`. Each verdict carries the exact predicate tested and an evidence hash. A timeout is `inconclusive`, never `refuted`.

**Bugs and counterexamples** (from A):
- A checker bug quarantines every dependent label until replay.
- An admissible counterexample retracts a universal label and triggers a dependency audit.

---

## 2. Gap inventory

**Winner: merged.** G supplies the structure (AND/OR graph, competing program branches, composition skeleton). A supplies the record fields and the lifecycle rules.

### Conflict: automatic waiving of sibling branches

- **G's position.** When an OR-sibling closes, the other branch flips automatically to `WAIVED_BY_ALT`.
- **Decision: kill the automatic flip.** An OR edge entered by a curator is a prose claim that either branch suffices. If that claim is wrong, a live branch gets silently abandoned. A sibling is waived only after the **parent** closes under its own acceptance predicate. Until then, a closed sibling just means "one route has a certified child."

### Record fields

The record merges A's field list with G's typed links:

```
id, revision, parent, program_branch, root_obligation, plain_question,
typed_statement_or_null, quantifiers, model/group/sector/BC/dimension,
regulator/truncation, physical_units, coupling_trajectory, limit_order,
assumptions, required_inputs, proposed_output, consumer,
depends_on (AND), alternative_to (OR), child_relation
  (necessary | jointly_sufficient | lead),
bridge_to_parent_or_null, composition_certificate_or_null,
target_rung, checker_id/version_or_null, acceptance_predicate, budget,
relevant_obstructions, evidence_ids, status, supersedes
```

`status = draft | ungradeable | open | blocked_by_obstruction | split | closed | reopened | retired`

Three fields matter most for this problem: `limit_order`, `coupling_trajectory`, and `physical_units`. They force Limit 4 (simultaneous continuum and infinite-volume limits) to be stated in every record instead of hidden.

### Rules

- **Adding a node** (A). The node must have a distinct missing output and a named consumer. Equivalent statements are deduplicated.
- **Draft to ungradeable** (A). A draft gets one bounded specification attempt. If no test can be stated, it is parked as `ungradeable`.
- **Search budget** (G). Ungradeable work draws from a hard-capped 10% budget.
- **Splitting** (A + G). A split happens at an identifiable failed obligation, and the record states the `child_relation`. A split that claims `jointly_sufficient` needs a composition certificate checked by Engine F where a formal setting exists (G). Otherwise it is labelled `lead`.
- **Closing a parent.** Only under its own acceptance predicate. Scope changes create new revisions and never relax criteria for old attempts.
- **Reporting.** Closures are reported by scope, alongside the list of still-missing bridges. There is no percent-complete figure. Never subtract closures from 45.

---

## 3. Scaling probes

**Winner: A** for the rule that assigns the finite-stage label. **G** supplies the regime tags and the categorical transfer axes. **I add** a negative control and a feasibility rule.

### Conflict: what earns `FINITE_STAGE`

- **G's position.** A fitted error growth exponent α > 0.15 over 3 sizes, or a symbolic audit showing the bound goes to 0, earns `FINITE_STAGE`.
- **A's position.** Only a hard held-out witness earns the label: the bound exceeds the certified upper reference (b > d₊), a certificate hypothesis is violated, or the residual interval lies wholly outside the envelope. Slopes and compute exhaustion are inconclusive.
- **Decision: A.**
  - A three-point slope on L ∈ {2, 3, 4} is dominated by finite-size effects and boundary conditions. It produces both false positives and false negatives.
  - G's symbolic audit (Δ_lower → 0) is not a finite-stage test at all. It is a proof about the bound, so it belongs in Rung 3 and is logged there.
- **What I keep from G.** The fitted trend becomes a `DRIFT_SUSPECT` flag. The flag routes probe budget toward the drifting axis but changes no label **(judgment call)**.

### Conflict: what counts as a scaling axis

- **G's position.** Group (Z₂ → Z₃ → S₃ → D₄ → truncated SU(2)) and dimension (2 → 3 → 4) are probe axes alongside L and g.
- **A's position.** Group and dimension changes are not points on a fitted curve.
- **Decision: A on fitting, G on testing.** Group and dimension become **categorical transfer tests**, each with its own pass/refute verdict. That is where G's `ABELIAN_ONLY` tag lives: pass on Z₂/Z₃ with a witnessed refutation on S₃ or D₄. The tag requires a witness, not G's ε thresholds.

### Taken from G: one-sided regime tags

A method that works at strong coupling and fails at weak coupling is tagged `STRONG_COUPLING_ONLY`. The reverse is `WEAK_COUPLING_ONLY`. Neither is `FINITE_STAGE`.

This is the single best idea in G's probe section. It encodes the real structure of the problem: UV methods and IR methods must meet in the crossover. It also stops the system from discarding correct half-tools.

### Taken from A: physical units

- Freeze the sector, the normalization, and the gap definition (**gap above the full near-degenerate vacuum space**). Freeze a reference scale μ that is set independently of the gap prediction.
- Use axes aμ and L_phys·μ, not site counts.
- Seal at least one finer row and one larger column.
- Publish missing cells and never impute them.
- If scale matching is not defensible, label the study "regulator-only."

### Added: feasibility rule (kill of G's grid)

G's grid of L up to 6 across coupling for truncated SU(2) is not exactly diagonalizable in 3+1D. Probes are restricted to:

- tiny 2+1D lattices,
- transfer matrices on narrow strips and tubes,
- certified interval bounds where those apply.

Everything else is declared infeasible in the record, not approximated. A's 3×3 physical grid is the target protocol. Most early panels will be regulator-only, and the record says so.

### Added: mandatory negative control **(judgment call; A gestures at it)**

Every Rung 2 panel includes a family whose gap is known to close. Candidates:
- 2+1D Z₂ gauge theory tuned to its critical coupling,
- 4D compact U(1) in the Coulomb phase, which is gapless.

A method that reports a positive gap envelope on the control fails the panel. This is the most direct counter to Limit 3, where gap-like behaviour appears at every finite stage and does not survive the limit.

---

## 4. Obstruction library

**Winner: A** for scope and confirmation. **G** supplies the `falsified_assumption` field, automated minimization, and executable regression packaging.

### Conflict 1: what confirms an obstruction

- **G's position.** Confirmation requires reproduction, minimization, failure by at least 2 strategy families, and a regression script. If only one card fails, it is a `CARD_BUG`.
- **A's position.** Confirmation requires replay plus an independent certificate checking the witness and its hypotheses. A proof bottleneck is confirmed only narrowly: this certificate cannot discharge this obligation on this input.
- **Decision: A's gate, with G's breadth recorded as an annotation.**
  - Two failing families do not show that an obstruction is method-independent. They show two families failed.
  - G's bug-versus-phenomenon distinction is still useful. A `method_breadth` field records how many independent families fail on the witness. It informs routing but does not confer `CONFIRMED`.

### Conflict 2: how obstructions are consumed

- **G's position.** A hard Referee pre-flight runs every confirmed obstruction against the candidate. The Router masks convicted cards.
- **A's position.** Before release, query obstructions by mathematical signature. For each match, require one of three receipts:
  - `exclude by checked hypothesis`,
  - `run witness as regression`,
  - `target with predicted bypass`.
- **Decision: A.**
  - G's pre-flight only makes sense when the candidate is executable on the witness instance. A Lean proof skeleton cannot be "run against" a 2×2 lattice.
  - Masking bans cards outside their witnessed scope, which turns the library into folklore.
- **What I keep from G.** Where the candidate is executable at Rungs 0–2, the regression receipt *is* G's pre-flight, run automatically.

### Pilot record correction (from A, made specific)

G's OBS-001 asserts a mechanism, "collective tunneling splitting O(g^L)," and status `CONFIRMED`. Neither is established on one 2×2 lattice.

There is a more basic issue. If the 10 magnetic tasks graded the splitting *inside* the near-degenerate topological ground manifold as "the gap," the 0/10 may be partly a **specification error**. The physical gap is measured above the whole vacuum space.

So OBS-001 is set to `CANDIDATE` until the task specification is audited (attempts 1–10 below). The audit ends in one of two ways:
- If the specification was wrong, the obstruction is rewritten as "local estimates fail to resolve the low-energy manifold." That is still a real and useful record.
- If the specification was right, it is promoted as is.

### Final record

```
obs_id, attempted_implication, falsified_assumption, assumptions, scope,
witness_input, expected_predicate, observed_certificate, error_bounds,
minimal_known_trigger (auto-minimized), alternative_explanations,
replay_checker_hash, independent_check, method_breadth,
status (candidate | confirmed | retracted | spec_error),
affected_task_ids, bypass_tests
```

- The agent sees a compact header (G): id, falsified assumption, witness parameters. It never sees narrative.
- A new confirmed obstruction is a reportable result. Reproductions earn no novelty credit (A).

---

## 5. Machinery-invention track

**Winner: A** for the generator and the promotion test. **G** supplies the meta-move card types, the artifact package format, the `SPECIALIZED_TOOL` tier, and automatic triggering on blocked gaps.

### Generator (A)

Reverse the failed interface: *what object would have made this obligation checkable?*

For the magnetic case, the request is an effective operator on the full low-energy subspace with a validated remainder. A better local estimate is not what is needed.

G's four meta-moves become the card types that answer this question:
- `SYNTH_CHANGE_OF_VARS`
- `SYNTH_RG_MAP`
- `SYNTH_INVARIANT_BOUND`
- `EXTRACT_LEMMA_SCHEMA`

### Conflict 1: fixed 20% quota vs no quota

- **G's position.** Invention gets a fixed 20% budget.
- **A's position.** "An invention quota is fake" because it rewards renaming a basis.
- **Decision: reserve budget, never reward novelty (judgment call).** A's objection targets *reward*, not *budget*. Without reserved budget, the router will always prefer known cards. That is exactly Limit 2: the needed machinery may not be in the deck.
  - Allocation: 15% reserved, plus automatic activation when a gap enters `blocked_by_obstruction` (G).
  - Novelty itself earns zero credit.

### Conflict 2: what earns promotion

- **G's position.** Three gates: soundness, obstruction clearance (or tightening a bound by at least 25%), and held-out transfer to 2 instances.
- **A's position.** Semantic checks, the triggering witness handled, and a better frozen consumer outcome on an unseen case against a matched no-tool arm at the same total budget. Correctness and utility are separate labels.
- **Decision: A.** The 25% threshold is arbitrary, and a bound can be "tightened" by a tool that silently narrows scope. A matched comparison at equal budget, with construction cost charged to the tool arm, is the only utility test that is not gameable.
- **What I keep from G.** Rung 2+ tools are exempt from beating elementary solvers on Rung 0 toys. A agrees: don't discard definitions before they have consumers.

### Taken from A: independent validators

A new certificate language needs an independently trusted validator. A grader supplied by the inventor is not acceptable. Without this rule, the Referee boundary leaks through the machinery track.

### Tiers

| Tier | Requirement |
|---|---|
| Incubating (search log, no credit) | Bounded at one specification attempt per object. |
| Provisional tool | Passes semantic checks, handles its witness, and wins a matched consumer test. |
| `SPECIALIZED_TOOL` (G) | Correct and useful only in a narrow regime. Callable only there. |
| Deck card | Reused successfully on a second task family, plus G's 3-task / 2-geometry / ablation bar. |

**Package format** (G's artifact package plus A's fields): signature, domain/codomain, executable implementation, claimed invariants, validity conditions, inverse/intertwiner or error theorem, consumer, target obstruction or gap, cost, regression tests.

---

## 6. Chain scoring

**Winner: A** (artifact dependency DAG, censoring, randomized forks). **G** supplies the separate diagnostic axis and skeptical priors for reporting.

### Conflict 1: shaped reward vs provenance

- **G's position.** A potential function Φ with hand weights (+0.15 representation change, +0.20 decomposition, and so on), telescoping step credit, and rung weights {1, 2, 4, 8}.
- **A's position.** A DAG of consumed artifacts. A checked endpoint gives ancestors *provenance*, not points. Unfinished chains are censored.
- **Decision: A. Kill Φ entirely.**
  - "+0.15 for a valid representation change" rewards renaming bases, which is A's quota objection in another form.
  - "+0.20 for reduced variable count" rewards trivial gauge fixing.
  - Rung weights {1, 2, 4, 8} reintroduce ladder-as-altitude.
- **Objection:** without shaping there is no learning signal on sparse problems.
- **Answer:** the milestones in Φ that are genuinely Referee-checkable are better expressed as **inventory tasks**. "Obstruction cleared on witness" and "sub-lemma compiled" can each be a task. They then get credit as closures with their own predicates, not as hand-weighted fractions. And with about 100 correlated attempts there is no learned router to feed anyway (see Router below).

### Conflict 2: replay ablation vs forks

- **G's position.** Delete step t and replay the deterministic suffix.
- **A's position.** Fork from the pre-artifact state and regenerate descendants under a frozen policy, randomizing tool vs substitute.
- **Decision: A.**
  - Deleting an artifact that the suffix consumes breaks the suffix trivially, so every consumed step scores necessity 1.0. Ablation measures *dependency*, which the DAG already records for free.
  - Forks measure counterfactual utility.
- **What I keep from G.** Ablation survives in one place: as the cheap hitchhiker filter inside the deck-promotion bar. A card whose removal changes nothing is not promoted.

### Taken from G

- `diagnostic_value` is a separate axis for moves that expose confirmed obstructions. It never pollutes `solve_rate`.
- Beta(1, 4) skeptical posteriors are used for **reports** per (card, predicate, scope).

### Taken from A

- Budget exhaustion means "no endpoint by this horizon," not failure.
- Zero endpoint success on both arms is not evidence of anything.
- Inseparable move sequences are tested as a bundle.

---

## 7. Runtime components (merged)

### Move Deck

Typed cards (A): inputs, legal output, stopping test.

| Card class | Origin |
|---|---|
| Tactic cards | G |
| Machinery cards | G, promoted per Section 5 |
| Diagnostic cards | A: construct a counterexample, factor a failed certificate into sublemmas, resolve a degenerate sector |

### Router

- **Conflict.** G wants adaptive Thompson-sampling strata. A wants a frozen router with logged randomization probabilities.
- **Decision: A.** Adapting the router mid-experiment confounds every arm comparison. Over 100 correlated attempts, a learned router is fake precision. The router is frozen within an experiment and updated only between experiments.
- **Strata (judgment call merging G 50/30/20 and A 50/25/25):**

| Share | Stratum |
|---|---|
| 45% | Matched comparisons |
| 20% | Obstruction / machinery targeting |
| 15% | Randomized exploration among eligible tasks |
| 10% | Ungraded search (hard cap) |
| 10% | Unfinished promising chains |

- **Release rule.** A task is released only with its obstruction receipts.

### Agent loop

- **Conflict.** G rejects all prose steps at the harness. A allows ungraded search.
- **Decision: A, with G's boundary at the Referee.**
  - Prose and informal reasoning are allowed in the workspace and the search log. Limits 2 and 8 (missing machinery, slow formalization) need them.
  - Only machine-checkable artifacts can be **submitted**.
- **Submission discipline (A):**
  1. Commit a prediction or certificate schema first.
  2. Submit once.
  3. Debugging after a verdict is a new attempt.
  
  This prevents silently overfitting to the Referee.
- **On failure** (A): request the smallest failed obligation or a witness.
- **Depth caps** (G): D = 8 at Rungs 0–1, D = 20 at Rungs 2–3.

### Referee

- G's three engines (N, S, F) plus A's verdict types, versioning, and interface checks: gauge constraints, units, boundary conditions, theorem hypotheses.
- **G's Adversarial Falsifier stays as a refute-only engine.** It can return `refuted`. It can never contribute to `pass`.
- **"Published mathematics as checker" (from the existing Rung 3) is killed (A).** A citation will not detect that reflection positivity or volume-uniformity was assumed rather than proved. It is replaced by **validated theorem interfaces**. These are built offline by curators from the Archive. Each has explicitly typed hypotheses and must reject near-miss inputs.

### Attempt Log

A's fields: task and parent-artifact IDs, arm, randomization probability, seeds, checker versions, budget and cost, receipts, precommitment, artifact, verdict, witness. Added:
- fork IDs,
- the artifact-consumption DAG,
- G's `SEARCH_ONLY` isolation.

Corrections supersede entries; nothing is deleted.

### Evaluator

- Uses only Referee-graded outcomes.
- Outputs scoped reliability reports, fork comparisons, and probe tables.
- Does not output a universal move ranking.

### Archive

Offline only. Used to seed theorem interfaces, falsifier suites, inventory branches, and unverified candidate cards. Historical silence supplies no negative examples.

---

## 8. First 100 attempts

**Winner: A's skeleton.** It validates the pilot before building on it and never budgets a checker that does not exist. Taken from G: the decision gate per block, the IR/UV split in uniform-bound targets, the formalization stress test, and the funding gate.

### Arms

| Arm | Definition |
|---|---|
| Baseline | Local estimators / solver without the deck |
| Heureka | Full system |
| Control | **Active control:** same compute, same loop, shuffled or sector-blind routing |

The pilot's placebo scored 0/24, which makes it too weak to separate structure from compute. G's "randomized routing" control and A's "sector-blind" control are both active controls; use them.

### Plan

| Attempts | Rung / content | Decision gate |
|---|---|---|
| 1–10 | R0 pilot audit. Reproduce the magnetic failures. Independently recompute reference multiplicities. Check whether tasks graded the splitting *inside* the ground manifold or the gap *above* it. All three arms. | Quarantine OBS-001 on any disagreement. Set it to `spec_error` or `confirmed`. Nothing downstream runs until this resolves. |
| 11–28 | R0–1 magnetic bypass. Local estimator vs whole-manifold effective operator with certified remainder, including the duality-based variant G proposes. Held-out couplings and boundary conditions, plus Z₃. | The bypass beats the local estimator on held-out cases under a matched budget, with a certified remainder. Otherwise, debug the machinery track before any non-abelian work. |
| 29–44 | R1 non-abelian representation tasks: S₃, D₄, truncated SU(2) at j_max = 1/2 and 1. Direct gauge-invariant basis vs generated block transform. Check intertwining and multiplicities. | At least one semantics-preserving transform kept, **or** at least one witnessed `ABELIAN_ONLY` refutation logged. Both outcomes count. |
| 45–60 | R2 blind panels on 2+1D small lattices and transfer-matrix strips. Strong, crossover, and weak coupling. **Includes the gapless negative control.** Regulator-only unless scale matching is justified. | Does either strategy avoid a false positive on the control? Regime tags assigned with witnesses. |
| 61–72 | R3. (a) A certified strong-coupling transfer-matrix gap bound on a restricted finite-group family: the IR side. (b) Theorem-interface tasks on proved neighbouring models, with near-miss inputs that must be rejected. | The Referee checks hypotheses rather than recognizing theorem names. Zero passes on (a) halts Rung 3 inequality work in favour of card repair. |
| 73–90 | Forks: 3 matched starts × 2 arms × 3 submissions. Tool vs substitute, with construction cost charged to the tool arm. | **Plumbing test only.** Does DAG and fork logging work, and are artifacts actually consumed? No router update. |
| 91–96 | Formalization stress test (G, shrunk): 3 ungradeable crossover gaps × 2 attempts. Produce a typed statement, one example, one non-example, and a second independent formalization. | A gap counts as converted only when both formalizations agree on the shared example and non-example. |
| 97–100 | Ungraded root-directed search. State the missing uniform estimate with quantifiers. Expose a missing reconstruction or spectral-coverage hypothesis. | Add checkable children, or park the proposals. |

### Rules for the plan

- **Infeasible blocks.** If a block's checker cannot be built or validated, its slots go to checker diagnosis, labelled as such. They are never spent on substitute wins (A).
- **Lean dependency (judgment call).** G's Block 4 goal, a Lean area law for 2D SU(2), is not in the plan. Mathlib lacks the lattice gauge measure theory it needs. That is an infrastructure project, not a 15-attempt gate. It is scheduled after 100 only if attempts 61–72 show that the theorem-interface path works.
- **Funding gate (G).** Attempts 101–500 are funded if three things hold: the pilot audit resolves, at least one bypass or refutation is confirmed, and the negative control is not falsely passed.

---

## 9. Claims discipline

All three designs agree on the forbidden list. A's formulation is the sharpest; G's per-rung permitted-claim templates are kept.

### Permitted claim templates

Every claim names its scope, its checker version, and its missing bridge.

| Rung | Template |
|---|---|
| R0 / R1 | "Method X certified property P on instance or suite Y (sizes, group, truncation listed)." |
| R2 | "Frozen envelope E survived blind panel Z (regulator-only / physical units). This is empirical. It did / did not pass the gapless control." |
| R3 | "Implication I is proved for family F (proof hash). Missing bridge to parent: B." |
| Obstruction | "Certificate C cannot discharge obligation O on witness W (replay hash)." |

### Forbidden

- Calling a finite-stage gap a continuum gap.
- Treating absence of a detected obstruction as a proof.
- Treating a neighbouring theorem as a transfer.
- Reporting any percentage of the 45-item inventory as complete.
- Calling any collection of passes progress toward, or a solution of, the Clay problem.

Root hypotheses may be published as ungraded mathematics for external scrutiny.

---

## 10. Kill list

| Killed | Source | Reason | Defence against the obvious objection |
|---|---|---|---|
| Card-global `max_rung` | G, and the existing design | It is altitude, not relevance. | *"Labels need to be simple."* Scoped labels are just as simple to display, and they stop false promotion. |
| `FINITE_STAGE` from a fitted slope | G | Three tiny sizes are dominated by finite-size artifacts. | *"It's a cheap early signal."* It is kept as `DRIFT_SUSPECT` for routing. It just cannot change a label. |
| Falsifier probes inside a pass predicate | G | Surviving probes is not proof. | *"10k probes is strong evidence."* Yes, and it is recorded as Rung 2 evidence, not Rung 3 proof. |
| Router hard masking | G | It bans cards outside their witnessed scope. | *"Then known traps get repeated."* No: receipts force every matching task to exclude the trap by checked hypothesis, regress against it, or explicitly target it. |
| 2-family failure as the confirmation gate | G | It does not establish method-independence. | Kept as the `method_breadth` annotation. |
| Φ milestone shaping and {1, 2, 4, 8} weights | G | Gameable by renaming bases and trivial gauge fixing; reintroduces altitude. | Checkable milestones become inventory tasks with their own predicates. |
| Replay ablation as credit | G | Dependency is already in the DAG; deletion trivially breaks consumers. | Kept only as the hitchhiker filter for deck promotion. |
| 25% bound-tightening gate | G | Arbitrary, and gameable by narrowing scope. | Replaced by a matched no-tool comparison at equal budget. |
| Adaptive router in the first 100 | G | Confounds arms and fits noise. | It updates between experiments. |
| Prose rejected at the harness | G | Starves Limits 2 and 8. | Prose is allowed in the workspace and search log; it still cannot be submitted. |
| Automatic `WAIVED_BY_ALT` | G | OR edges are unverified prose. | Waiving happens only after the parent closes. |
| L up to 6 exact runs for truncated SU(2) in 3+1D | G | Computationally infeasible. | Replaced by a feasibility rule and labelled regulator-only studies. |
| Lean area law as a 15-attempt gate | G | Library infrastructure does not exist. | Rescheduled behind the theorem-interface test. |
| "Published mathematics as checker" | Existing design | Cannot detect assumed hypotheses. | Replaced by validated theorem interfaces. |
| Inventory shrinkage as progress | Existing design | Splitting produces free closures. | Closures are reported by scope, alongside missing bridges. |
| 3×3 physical grid as a default | A (self-flagged) | Scale matching is usually unavailable early. | Kept as the target protocol; most early runs are regulator-only. |
| Decisions drawn from 2–3 fork pairs | A (self-flagged) | No statistical power. | Forks in the first 100 test plumbing only. |
| A strict "no invention quota" | A | Without reserved budget the router never explores new machinery (Limit 2). | Budget is reserved, but novelty earns no reward. |

---

## 11. Three changes to the existing architecture

1. **Referee: scoped labels, four verdict types, and validated theorem interfaces.** Labels attach to (artifact, predicate, scope, checker version), with verdicts `pass / refuted / inconclusive / invalid`. "Published mathematics as checker" is replaced by curated theorem interfaces with typed hypotheses. The Adversarial Falsifier is refute-only. Every Rung 2 panel must include a gapless negative control.

2. **Attempt Log, Evaluator, and Router: provenance instead of reward.** The log records an artifact-consumption DAG, fork IDs, and randomization probabilities. The Evaluator reports scoped reliability and fork comparisons; it replaces per-attempt and shaped scoring. The Router is frozen within each experiment, releases tasks only with obstruction receipts, and is updated only between experiments.

3. **Move Deck: typed cards with a reverse-interface machinery pipeline.** Failed obligations generate requests for "the object that would have made this checkable." Candidates move through four tiers (incubating, provisional tool, specialized tool, deck card), promoted only by matched consumer tests and validated by independently trusted checkers. Obstruction records with replayable witnesses are formal inputs to task release.

---

## 12. The most important unresolved disagreement

**Can a promotion test based on measurable utility ever admit the machinery this problem needs?**

Both designs, and this merge, promote invented machinery only when it improves a frozen consumer outcome within a fixed horizon. The horizon here is 3–5 submissions. But Limits 2 and 6 say the decisive tools pay off only after very long chains, possibly beyond any horizon we can afford. A Balaban-style renormalization group map, a new norm, or a new representation would plausibly fail every short consumer test. Two responses are available:

- **Lengthen horizons.** This is unaffordable and still unmeasurable at this sample size.
- **Admit tools on correctness alone** (sound, consumer named, no utility shown). This reopens the renaming-for-credit problem that A's kill was designed to prevent.

This design takes a middle path: incubation with no credit, and promotion only on utility. That probably filters out exactly the deep machinery the system exists to find. I could not find a rule that admits long-horizon machinery without also admitting long-horizon noise.
