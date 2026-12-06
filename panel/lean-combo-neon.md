### (a) VERDICT

**Yes-but-only-in-specific-places.**

Combining Heureka and Science in Lean inside the inner discovery loop is a net loss: Lean is too slow, too brittle, and too biased toward existing Mathlib APIs for generative exploration. Combining them at the **outer boundary**—problem specification, gap targeting, composability checking, and top-rung verification of already-screened survivors—genuinely increases power. The gain does not come from Lean discovering anything; it comes from eliminating Heureka’s biggest failure mode: generating plausible local objects and lemmas that pass numerical spot-checks but quietly drop a quantifier, break gauge invariance, or fail to plug into the target theorem.

---

### (b) INTERFACES

1. **Lean statements as the precise target and statement registry — KEEP.**
   *Mechanism:* The compiling statements of Yang-Mills, Osterwalder-Schrader (OS0–OS4), and Wightman axioms act as a read-only ground truth for what "progress" must eventually type-check against.
   *Why it works:* Agents left with prose targets routinely drift—proving bounds for a weakened norm, a fixed volume, or a non-gauge-invariant cutoff while claiming progress on the mass gap. Reading the exact Lean target costs near-zero tokens and prevents goalpost drift.

2. **Lean-checked small lemmas as the highest rung of the checker ladder — KEEP (strictly gated).**
   *Mechanism:* Heureka’s referee runs fast, cheap checks first (dimensional scaling, finite-lattice numerics, symbolic algebra). Only survivors that are load-bearing and finite/structural enough to formalize graduate to Lean.
   *Why it works:* Numerical checkers cannot catch subtle quantifier inversions (e.g., constants secretly depending on lattice spacing $a$ or volume $V$) or missing measurability/integrability side-conditions. Putting Lean at the *top* of the ladder preserves search speed while catching silent errors before they enter the archive.

3. **Formalization forcing a move to state its invented object exactly — CUT (inside the move loop).**
   *Mechanism:* Requiring a generative move to output valid Lean definitions at birth.
   *Why cut:* Discovery moves often begin as rough heuristics—an approximate block-spin map, an unnormalized polymer weight, an informal saddle-point expansion. Forcing immediate Lean typing kills viable ideas during birth because the agent spends its context window fighting coercions and universe levels instead of testing whether the math is numerically true. Only objects that survive empirical screening should face formal typing.

4. **The 45 missing pieces as a formal gap inventory — KEEP.**
   *Mechanism:* Feed the 45 gaps and their 7-step dependency graph to Heureka’s router as structured targets with exact input/output signatures.
   *Why it works:* Generative discovery fails most often when pointed at a giant open problem ("construct the continuum limit"). The 45-piece inventory turns one intractable prompt into scoped sub-problems where the router knows exactly what hypotheses are already proved upstream and what type signature is needed downstream.

5. **Proof attempts in Lean as obstruction mining — CUT (as an automated feed).**
   *Mechanism:* Feeding failed Lean tactic traces into Heureka’s failure library to identify mathematical obstructions.
   *Why cut:* In hard analysis and constructive QFT, roughly 80–90% of Lean proof failures are *formalization friction* (missing Mathlib lemmas for Haar measure, Bochner integrals, or Fréchet spaces; tactic timeouts; coercion mismatches), not genuine mathematical obstructions. Piping raw Lean failures into Heureka’s failure library will poison the router into abandoning valid mathematical directions. Obstructions should only enter the failure library after a numerical counterexample or human triage confirms the failure is mathematical.

**Two interfaces you missed:**

6. **Conditional wiring checks (`sorry`-tagged reduction checking) — KEEP (high leverage).**
   *Mechanism:* Before trying to prove a candidate lemma, formalize *only its statement* (leaving its proof body as a quarantined `sorry`) and verify in Lean that `Upstream_Facts + Candidate -> Target_Gap` compiles.
   *Why it works:* This is cheap (statements are 10x–50x faster to formalize than proofs) and kills the most expensive waste in discovery: proving true lemmas that do not actually connect to the next step (e.g., proving an $L^2$ bound when the continuum limit step needs uniform $L^p$ control or reflection positivity).

7. **Formalized no-go / counterexample locks — KEEP (selective).**
   *Mechanism:* When Heureka finds a genuine counterexample showing a conjectured bridge is false (e.g., a regulator that breaks reflection positivity even on a 2-site lattice), formalize that small counterexample in Lean with no `sorry` and attach it to the failure library.
   *Why it works:* Small finite counterexamples are cheap to verify in Lean and permanently prevent future router runs from rediscovering the same dead end.

---

### (c) WHERE IT HURTS

1. **Compute and throughput tax (discovery starvation):**
   Formalizing a single non-trivial analytic lemma in Lean can consume 20x–100x the tokens and wall-clock time of running 50 numerical lattice checks or symbolic calculations. Under any fixed budget, every dollar spent fighting Lean tactics is a discovery move not run.

2. **Premature formalization kills exploratory moves:**
   Physics and constructive QFT moves often rely on informal intermediate representations (formal path integrals, asymptotic series, heuristic effective actions) that do not yet have a rigorous measure-theoretic home. If Lean gates entry, those moves die before anyone discovers the rigorous object hiding inside them.

3. **False confidence ("green checkmark mirage"):**
   A compiling file with zero `sorry`s proves internal type-consistency, not physical or mathematical fidelity. An agent can satisfy a Lean goal by smuggling in a vacuous hypothesis, a degenerate measure, an unintended topology, or a definition of a Yang-Mills field that only admits trivial connections. Without human semantic audits, "0 sorry" creates dangerous false confidence.

4. **Mathlib gravity (library-induced search bias):**
   Agents scored by Lean success will subconsciously steer away from hard analytic moves (multiscale cluster expansions, Balaban-style renormalization group steps, Sobolev/Besov estimates) where Mathlib is thin, and toward algebraic/combinatorial bookkeeping moves where Mathlib is strong. The system optimizes for what is easy to formalize rather than what unlocks the continuum limit.

5. **Failure-library contamination:**
   If failed formalization attempts are logged alongside mathematical dead ends, Heureka’s router learns to avoid valid mathematical territory simply because Mathlib lacked an API for it.

---

### (d) STRONGEST COMBINED WORKFLOW

Target: attacking one concrete sub-gap in the Yang-Mills continuum-limit path (for example, proposing a gauge-invariant block-spin / UV regulator step that preserves reflection positivity and yields a uniform-in-lattice-spacing bound).

1. **Gap Selection & Spec Extraction** (`human` + `Lean`)
   *Action:* Human selects one gap from the 45 missing pieces in `physics-in-lean` (e.g., a uniform-in-$a$ Schwinger-function estimate needed for the continuum limit step). Extract its exact Lean statement, available upstream definitions, and downstream OS-axiom consumer.
   *Artifact passed:* **Typed Gap Card** (exact Lean signature + plain-math restatement + explicit list of constants that must be independent of lattice spacing $a$ and volume $V$).

2. **Unconstrained Discovery Generation** (`Heureka move` + `router`)
   *Action:* With Lean completely disabled, Heureka’s router runs moves from the Move Deck (e.g., change of variables, polymer/cluster rewrite, axial/Landau gauge slice, auxiliary-field decoupling, multiscale splitting) to propose candidate intermediate objects, bounds, or sub-lemmas aimed at the Gap Card.
   *Artifact passed:* **Candidate Bundle** (informal math definitions, conjectured inequalities/identities, heuristic rationale—no Lean code).

3. **Fast Empirical & Symbolic Screening** (`checker` — non-Lean referee)
   *Action:* Test each candidate on small finite-lattice $SU(2)$ / $U(1)$ models in 2D/3D/4D, strong/weak coupling expansions, dimensional analysis, and reflection-positivity numerical tests. Discard anything that fails scaling, gauge invariance, or positivity numerically. Record confirmed numerical counterexamples in Heureka’s failure library.
   *Artifact passed:* **Screened Survivor Set** (top 1–3 candidates that pass numerical/symbolic stress tests, with measured scaling telemetry).

4. **Conditional Wiring Check** (`Heureka/translator agent` + `Lean`)
   *Action:* Formalize *only the definitions and lemma statements* of the surviving candidates in a Lean sandbox branch, marking the candidate proofs with explicit quarantined `sorry`s. Attempt to prove only the bridge `Upstream + Candidate -> Gap_Card` (or `Gap_Card` reduced to strictly smaller sub-gaps). If the types do not match (wrong norm, missing uniformity in $a$, breaks OS reflection positivity), reject or diagnose immediately without trying to prove the candidate.
   *Artifact passed:* **Verified Wiring Diff** (compiling conditional reduction in Lean) OR a **Typed Mismatch Report** (exact hypothesis gap sent back to Heureka’s router at Step 2).

5. **Targeted Decomposition & Top-Rung Verification** (`Heureka move` + `checker` + `Lean`)
   *Action:* Only for candidates that pass both Step 3 (empirical truth) and Step 4 (exact composability): decompose the candidate into elementary lemmas. Send algebraic, structural, gauge-invariance, and finite-lattice lemmas to Lean for full proof (0 `sorry`). Keep hard analytic inequalities in the Heureka + numerical/analytic refinement loop until decomposed into steps small enough for Lean.
   *Artifact passed:* **Discharged Lean Lemmas** (0 `sorry` in staging branch) + **Refined Sub-Gap Cards** (smaller, newly typed gaps for the remaining analytic core).

6. **Semantic Audit & Archive Commit** (`human` + `Lean`)
   *Action:* Human inspects all newly introduced Lean definitions for vacuity, hidden assumptions, or trivialized physics (e.g., ensuring the continuum topology and Haar measure match the intended Yang-Mills model). Merge clean lemmas into `physics-in-lean`. Update Heureka’s archive and attempt log, strictly tagging Lean-API failures as *tooling blocked* rather than *mathematically false*.
   *Artifact passed:* **Updated Gap Inventory** (45 pieces reduced or refined into tighter typed sub-gaps) and **Updated Heureka Archive**.

---

### (e) THE TEST

Do not test on solving the full 4D Yang-Mills mass gap; both arms will score zero and tell you nothing. Test on a controlled benchmark drawn directly from `physics-in-lean`’s roadmap and finite $P(\phi)_2$ / lattice gauge theory sub-problems.

**Arms:**
* **Arm A (Heureka Alone + Clean Specs):** Heureka with its full Move Deck, router, failure library, attempt log, and fast exact checkers (Python/CAS/numerical lattice checkers). Crucially, Arm A receives clean plain-text mathematical specs translated from the Lean Gap Cards—so Arm B cannot win merely by having clearer prompts.
* **Arm B (Heureka + Boundary Lean):** Identical Heureka system, plus the kept interfaces from (b): Lean target signatures, Step-4 conditional wiring checks (`Candidate -> Gap`), and Step-5 top-rung Lean verification for promoted survivors.

**Tasks (25 tasks total):**
* **10 Solvable Bridging Lemmas:** Medium-hard constructive QFT / lattice gauge theory lemmas (e.g., preservation of reflection positivity under a specific cutoff, finite-volume Schwinger-Dyson / Ward identities, $P(\phi)_2$ correlation bounds) where subtle quantifier/uniformity conditions are easy to get wrong.
* **10 Composable-Trap Tasks:** Realistic sub-problems where an intuitively attractive local lemma is *true* on its own (and passes numerical checks) but fails to compose with the downstream OS/continuum theorem due to norm, uniformity, or domain mismatch.
* **5 Open Micro-Gaps:** Unsolved small pieces selected from the 45-gap inventory, graded on producing a valid, strictly simpler reduction.

**Budget Parity:**
Strict parity on **total LLM tokens/API dollars, total wall-clock compute, and total human review minutes** across arms. Every token and minute Arm B spends writing Lean statements, debugging tactics, or fighting Mathlib is deducted from its discovery-move budget. Zero uncounted human Lean-fixing subsidies.

**Grading (blind evaluation by two referees: one mathematical physicist, one Lean formalizer):**
1. **Valid Composable Progress Rate (VCPR):** Fraction of tasks yielding a mathematically true, non-vacuous lemma or reduction that *actually connects* to the downstream target statement.
2. **False-Positive / Mirage Rate (FPMR):** Fraction of outputs accepted by the arm’s own referee as "solved/valid" that are later found to have a hidden hypothesis flaw, vacuous definition, or composability mismatch.
3. **Cost per Validated Advancement (CPVA):** Total arm spend (tokens + human-hour equivalent) divided by the count of verified composable advancements.

**Pre-stated Pass Bar (Combination Wins):**
Under equal total budget, Arm B beats Arm A if and only if **all three** hold:
1. Arm B achieves either **$\ge$ 1.3x higher VCPR** than Arm A, OR equal VCPR ($\ge$ 0.95x) paired with **$\ge$ 50% lower FPMR** on the bridging and trap tasks.
2. Arm B’s **CPVA is $\le$ 1.25x** Arm A’s CPVA (or strictly lower once wasted downstream work from Arm A’s false positives is counted).
3. **Zero** vacuous-definition exploits survive Arm B’s Step-6 audit.

**Result That Proves the Combination Is NOT Worth Its Cost:**
Cut the integration and keep Heureka standalone if **any one** of these happens under budget parity:
1. **Throughput starvation:** Arm B spends >50% of its total token/time budget on Lean syntax and Mathlib friction, causing its VCPR to drop below Arm A’s despite lower false positives.
2. **Redundant checking:** Arm A’s fast numerical/symbolic checkers plus clean prose specs already catch $\ge$90% of the traps and hidden-hypothesis errors that Arm B’s Lean checks catch (meaning Lean adds heavy cost for <10% error reduction).
3. **Analytic stall:** Arm B only outperforms Arm A on algebraic/combinatorial bookkeeping tasks while scoring equal or worse on the analytic, scaling, and continuum-limit tasks—proving the combination only helps where Yang-Mills is not actually bottlenecked.
