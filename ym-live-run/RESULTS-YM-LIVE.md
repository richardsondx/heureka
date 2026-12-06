# Results: H3N applied live to the Yang-Mills mass gap problem

This run is UNGRADED. The real problem has no checker and no known answer. Nothing in this file claims progress toward a proof, a solved step, or evidence about the Clay problem. The deliverable is candidate insights, each graded only for novelty and checkability by a fresh judge who saw only the candidates and the recorded limits and gaps lists.

How the run worked, in H3N's shape: a committed default attack, written down first and changed by nothing in this run; four proposers, each running the two ladder steps (load-bearing claims, then the counter-case against the top claim) on an assigned angle; one judge ruling each candidate NEW, RESTATED, or UNCHECKABLE.

Outcome in one line: 12 candidate insights produced, 12 ruled NEW, 0 ruled restated, 0 ruled uncheckable. One overlap flagged by the judge: candidates I-1 and II-1 share the same core claim and were ruled the same, so the run produced 11 distinct new claims, not 12.

## The committed default

The default attack, exactly as the field and this repo's recorded path describe it. It was not changed by this run.

1. State the theory classically: gauge field as a connection, action, gauge invariance.
2. Define the theory at finite cutoff: lattice gauge theory, the only rigorous definition available today.
3. Build the Euclidean side: field configurations as a probability measure on distributions, reflection positivity.
4. Take the continuum limit: lattice spacing to 0 and volume to infinity together, controlled in renormalization group language, matching asymptotic freedom at short distance.
5. Prove estimates uniform in the cutoff, strong enough that a spectral gap present at finite cutoff survives the limit instead of closing.
6. Reconstruct via Osterwalder-Schrader: Euclidean data to a relativistic theory with a Hamiltonian.
7. Read off the mass gap: the continuum Hamiltonian has 0 as an isolated eigenvalue and a positive distance to the rest of the spectrum.

The recorded blocker is steps 4 and 5 together: the continuum limit with uniform bounds. Already in hand from Richardson's Physics in Lean work: the Clay statement, the OS and Wightman axioms, and a finite PPhi2 model as Lean libraries. Recorded as missing along the path: 45 pieces across the 7 steps.

## Load-bearing claims: where the four proposers agreed, where they split

Each proposer ranked the claims the default rests on, from its own angle. Full rankings are in the four proposer files.

Where they agreed:

- The top of every ranking is the limit object itself. Proposer (i) put the renormalized trajectory with tight measures and a non-trivial limit first. Proposer (iii) put the existence of a non-trivial continuum limit measure first. Proposer (ii) put the rescaled-gap uniformity first, with measure tightness fourth. Proposer (iv) put representation-stable readability first, which is the same region seen from the formulation side: a gap that stays readable in a fixed formulation as the cutoff leaves. Four angles, one wall: the limit, not the gap.
- The correct gap object is the rescaled one. Proposers (i) and (ii) both state that the quantity that must stay positive is the lattice gap divided by the lattice spacing, never the raw lattice gap. This agreement produced the run's one duplicated candidate (I-1 and II-1).
- Reflection positivity and the OS inputs surviving the limit are load-bearing in every ranking, and never ranked first. Proposers (i), (ii), and (iii) all carry it as a separate claim that can fail separately from convergence of correlation functions.

Where they split:

- Existence before size, or size before existence. Proposers (i) and (iii) rank the existence of the limit object above any estimate about it. Proposer (ii) ranks the quantitative uniformity first, on the ground that existence without the rescaled bound still leaves step 7 empty. The split is real: it is the difference between building the object and bounding the object, and the default attack's step order (4 before 5) hides it.
- Proposer (ii) alone names two claims nobody else raised: that the errors of iterated RG steps must be summable, and that uniformity must hold through the crossover regime where the coupling is of order 1, not only at the two ends.
- Proposer (iii) alone ranks the identification of the lattice gap with the continuum clustering rate second: the claim that the number tracked at finite cutoff is the same number the Hamiltonian spectrum is read from.
- Proposer (iv) alone raises claims about the evidence machinery rather than the theory: sector stability of the first excited state, mechanism match of the proved neighbours, and obstruction permanence. Its ranking is about what the repo's finite results license, not about the continuum construction.
- Universality across regularizations appears only in proposer (i)'s ranking, at rank 6: different lattice actions and blocking schemes converging to the same limit. No other proposer listed it as load-bearing.

## Candidate insights, with the judge's rulings

Each candidate below gives the claim in brief, the judge's ruling, and, for NEW candidates, the falsifier and the smallest next step verbatim from the proposer return. All 12 were ruled NEW. Full candidate texts, including each proposer's "not already recorded" argument, are in the proposer files.

### I-1, continuum limit. Ruling: NEW

Claim: a uniform gap bound cannot be stated for the raw lattice gap along an asymptotically free trajectory. If the physical gap is fixed and positive, the lattice gap equals the spacing times the physical gap, up to small corrections, and tends to 0 necessarily. The only coherent uniform object is the rescaled ratio, lattice gap divided by spacing.

- Falsifier: "Exhibit a model on the ladder, for example a lattice scalar model with a known continuum gap, in which $\Delta_{\mathrm{lat}}(a)$ stays bounded away from $0$ along its continuum trajectory while the physical gap stays finite and positive. One such graded example kills the claim."
- Smallest next step: "State in Lean, for a finite lattice model already in the registry, the definition $\mathrm{RescaledGap}(a) := a^{-1}\Delta_{\mathrm{lat}}(a)$ and the elementary implication: if $\Delta_{\mathrm{lat}}(a) \ge c > 0$ for all small $a$ and the physical mass is defined by that ratio, then the physical mass is unbounded as $a \to 0$."

### I-2, continuum limit. Ruling: NEW

Claim: the construction contains two distinct compactness problems that can succeed or fail independently: compactness for gauge-invariant observables such as Wilson loops, and compactness for field distributions strong enough to support OS reconstruction. A limit of the first kind need not lift to a limit of the second kind, because gauge-invariant observables quotient out the gauge orbit directions in which the field-distribution limit would have to be tight.

- Falsifier: "In a case where the truth is known, two-dimensional Yang-Mills or the Schwinger model at Rung D, prove that convergence of Wilson loop expectations along the continuum trajectory implies tightness of the interpolated field distributions in a topology making the Osterwalder-Schrader data continuous. A proof in either known case kills the claimed independence."
- Smallest next step: "Write the finite statement for a small lattice gauge model at Rung B: define the map from link configurations to Wilson loop expectations, exhibit two sequences of configurations with identical Wilson loop data and no convergent subsequence after any fixed interpolation, or prove no such pair exists on that finite model. Either outcome is graded by finite computation."

### I-3, continuum limit. Ruling: NEW

Claim: the quantity a uniform estimate must control under one RG blocking step is the volume-weighted tail: the sum, over all non-plaquette Wilson loops generated by blocking, of the absolute values of their coefficients times the number of translates of each loop. Individual generated couplings can each be small while this tail sum grows with volume, so no finite-dimensional truncation of the flow is uniformly accurate.

- Falsifier: "Compute one exact blocking step on a finite lattice small enough for exact enumeration, for example $Z_2$ gauge theory blocked from a $4 \times 4$ to a $2 \times 2$ lattice in two dimensions, and show the volume-weighted tail sum over non-plaquette loops decreases, or stays bounded by a volume-independent constant, across a coupling range that includes the crossover. That finite computation kills the claimed growth mechanism at that rung."
- Smallest next step: "Define the tail sum as a Lean statement for the finite $Z_2$ model already used by the engine checker, with the blocked coefficients left as variables, and state the implication to be tested: if the tail sum exceeds a stated bound, then the plaquette-only truncated action differs from the exact blocked action by more than that bound on at least one configuration."

### II-1, uniform bounds. Ruling: NEW (same core claim as I-1, ruled the same; its separable extra part also ruled NEW)

Claim: the needed uniform estimate is mistyped if stated for the lattice gap itself, and the rescaled form is equivalent to sharp control of the coefficient in the exponential given by dimensional transmutation. A bound with a worse exponential coefficient is a genuine uniform bound, true at every finite cutoff, and still too weak by an exponential factor.

- Falsifier: "exhibit a model in the ladder where the continuum limit is known to be massive and where a bound of the crude form, with an exponential coefficient worse than the true one, nevertheless yields a positive lower bound on the physical mass in the limit. That would show the sharp coefficient is not actually load-bearing. A computation on a known massive model showing the rescaled gap is controlled by power-law, rather than essential-singularity, data would also kill it."
- Smallest next step: "write one Lean statement pair, side by side, for a finite model: (i) $\forall a, \Delta_{\mathrm{lat}}(a) \ge c$ and (ii) $\forall a, a^{-1}\Delta_{\mathrm{lat}}(a) \ge m$, and record in the statement registry that (i) and (ii) are inequivalent target forms, with (i) marked as the form not to pursue. Finite, checkable, and it forces every later uniform-estimate item to declare which form it means."

### II-2, uniform bounds. Ruling: NEW

Claim: volume uniformity can fail by a rare-block union bound before cutoff uniformity does. If a per-block estimate fails with probability p(a) per block, the expected number of bad blocks in volume L is of order (L/a) to the fourth power times p(a), so joint uniformity on the diagonal limit needs that product to tend to 0: a rate condition linking L and a that separate uniformity in each variable does not imply.

- Falsifier: "a finite-lattice computation, at rung B or C, in which the frequency of blocks violating the chosen per-block bound grows slower than volume, or in which $p(a)$ decays fast enough in $a$, for example exponentially in $1/g(a)^2$ with a favourable coefficient, that $(L/a)^4 p(a) \to 0$ holds on every reasonable diagonal. Either observation removes the mechanism at those rungs."
- Smallest next step: "on the existing finite lattice models, define one concrete per-block bad event, for example a plaquette or block-averaged field exceeding a fixed threshold, and tabulate its empirical frequency against $L$ at several couplings. That is a finite exact or numerical check that either exhibits the volume accumulation or shows it absent, before any continuum language is used."

### II-3, uniform bounds. Ruling: NEW

Claim: uniform bounds are observable-class sensitive. Bounds uniform in the cutoff are plausible for observables smeared at fixed physical scale and false for lattice-scale observables such as the unsmeared field strength, whose variance diverges as a power of the inverse spacing. A uniform-estimate item that does not fix its observable class can be discharged by smeared estimates that never touch the spectrum, or attacked through unsmeared estimates that were never needed.

- Falsifier: "a computation in a model with a known continuum limit, for instance the finite scalar model already in the Physics in Lean work or 2D Yang-Mills at rung D, showing that the variance of the unsmeared field-strength analogue stays bounded as $a \to 0$ after the standard renormalisation, or conversely that fixed-physical-scale smeared observables fail to control the finite-model gap. Either would break the claimed separation between the two classes."
- Smallest next step: "state, as a Lean statement for a finite model, a single uniform bound twice, once quantified over observables smeared at a fixed physical scale and once over single-plaquette observables, and mark which of the two the mass-gap step actually consumes. One statement pair, finite, and it prevents a smeared-class result from being spent as a spectral result."

### III-1, measure and Euclidean side. Ruling: NEW

Claim: lattice reflection positivity is positivity for a single lattice reflection plane, while OS reconstruction needs positivity for continuum half-space functionals in every Euclidean time direction. A rotated reflection has no lattice representative, so positivity in rotated directions must come from recovered rotation invariance holding jointly with positivity for the same limit point. The default attack records these as separate items.

- Falsifier: "A finite or formal check showing that, for a lattice model in the repo's ladder, reflection positivity for lattice-plane observables plus a stated rotation-invariance estimate for Schwinger functions implies positivity for functionals supported in a half-space bounded by a non-lattice plane, with an error that vanishes in the stated limit. If that implication is a routine consequence of the recorded axioms, the claim is dead."
- Smallest next step: "A Lean statement, for a finite lattice model, separating the two properties: define reflection positivity with respect to one fixed lattice reflection, and state, as a distinct predicate, positivity for a second reflection not aligned to the lattice. The check is whether the existing finite-model library can even express the second predicate."

### III-2, measure and Euclidean side. Ruling: NEW

Claim: at finite volume there are two different gaps on the Euclidean side, the transfer-matrix spectral gap and the exponential clustering rate of the measure, and they coincide only after the infinite-volume limit. On a periodic lattice the clustering rate is contaminated by paths wrapping the torus, so a scaling tracker reading one number per (spacing, volume) point can track a quantity whose volume dependence is an artefact of the identification.

- Falsifier: "Exact diagonalisation on the rung B $Z_2$ models at several sizes, for example $2\times 2$, $2\times 3$, and $3\times 3$, computing both the transfer-matrix gap and the decay rate of a gauge-invariant two-point function at matched couplings. If the two agree to within stated numerical error at every size and coupling, with no systematic finite-volume split, the claim is dead at this rung."
- Smallest next step: "One computation against the existing checker infrastructure: for a single coupling on the $2\times 2$ periodic lattice, output both numbers, the transfer-matrix gap from the spectrum and the correlation decay rate from the two-point function, as separate fields rather than one gap field."

### III-3, measure and Euclidean side. Ruling: NEW

Claim: there is a regularity threshold, statable in advance, that decides whether the Euclidean construction can be non-trivial. If the tuned lattice measures are tight only in distribution topologies where the renormalized product of the field with itself is not continuous, then any limit measure is either Gaussian or non-existent, independently of the gap estimates. The threshold is a property of free-field covariance scaling in four dimensions and can be computed in the Gaussian case exactly.

- Falsifier: "A Gaussian computation showing the four-dimensional free gauge field, in a specified gauge, lies almost surely in a space where the product $A\wedge A$ extends continuously, or an interacting two- or three-dimensional analogue where tightness in the rough topology coexists with a demonstrably non-Gaussian limit whose interaction term is defined on the limit support. Either kills the claimed dichotomy."
- Smallest next step: "A finite Gaussian check: for the free $U(1)$ lattice field in four dimensions, compute the expected squared Sobolev norm at regularity $s$ as a function of lattice spacing $a$, by exact Gaussian summation on small lattices, and record the values of $s$ for which the norm stays bounded as $a$ decreases. That is a graded computation with a definite answer, and it fixes the threshold the claim depends on."

### IV-1, transfer. Ruling: NEW

Claim: obstructions, not only successes, are representation-relative and fail to transfer upward by default. The pilot's magnetic obstruction was a theorem about one truncation vocabulary, and it partially dissolved under a different vocabulary in a later test, so an obstruction record without a vocabulary tag will overblock routes at higher rungs exactly as an untagged success overcredits them. Obstructions need the same preregistered transfer test before they may block anything above their rung and vocabulary.

- Falsifier: "Re-run the exhaustive menu check over the one-card test's full subspace vocabulary (electric_weight, dual_weight, plaquette_sector, sector_and_weight, cap 170) on the full run's 7 magnetic-branch tasks. If no truncated method in that enlarged vocabulary solves any magnetic task either, the obstruction was not vocabulary-relative in the way claimed, and this candidate dies."
- Smallest next step: "A finite computation only: tabulate, for the 7 magnetic tasks, which vocabulary's truncations solve them, and add a "vocabulary" field to the obstruction record format next to the existing rung field. No continuum statement is needed or made."

### IV-2, transfer. Ruling: NEW

Claim: the graded quantity in a transfer test should be the identity of the sector carrying the first excited state, not only the gap value. The repo's magnetic data show the two come apart: at 224 of 256 states kept, the truncated gap is only about 20 percent off while the true first excited state sits in the sector the truncation cuts, so a value-only test can pass a prediction whose state attribution is wrong.

- Falsifier: "Compute, for all 24 pilot coupling pairs, the sector (plaquette defect count and basis) of the exact first excited state and of the best truncated approximation's first excited state. If sector identity matches whenever the gap value is within the 15 percent tolerance, value and identity never come apart in this family and the claim is empty for the only family where it can currently be checked."
- Smallest next step: "One exact-diagonalisation pass over the existing 256-state checker (`engine/ym_checker.py` outputs extended with a sector label for the first excited state), producing a 24-row table. Optionally, the finite statement "for coupling pair (J, K), the first excited state of the 2 by 2 Z2 Hamiltonian lies in the defect-2 sector" is shaped as a Lean statement about a finite matrix, matching the finite PPhi2 library's style."

### IV-3, transfer. Ruling: NEW

Claim: the proved PPhi2 model is a mechanism-mismatched positive control for the gauge problem. Its gap is a property of a scalar theory without a degenerate gauge ground-state manifold, while the only gap mechanism this repo has measured in a gauge model is collective splitting inside a degenerate manifold, so a scaling tracker or estimate technique validated on PPhi2 survival is validated for the wrong mechanism and can be expected to misprice the gauge case, in the direction of reporting a local excitation energy as the gap.

- Falsifier: "Run the scaling tracker's procedure, unchanged, on the magnetic-branch Z2 family where exact gaps are known. If it reports the true collective-splitting gap rather than a local estimate of the 4K minus 2J type across the branch, the tracker is not mechanism-blind in the way claimed and the candidate dies at rung B, where it is checkable."
- Smallest next step: "Add the magnetic-branch Z2 exact spectrum, already computed by the existing checker, as a third named control beside the PPhi2 positive control and the engineered closing control, with one stated requirement: a control suite for gauge transfer must contain at least one model whose gap is a splitting inside a degenerate ground-state manifold. Finite and checkable today, with no continuum claim attached."

## What this run cannot say

This run graded nothing about the Yang-Mills problem itself, because nothing about it can be graded: there is no checker for the Clay claim and no known answer to compare against. The judge's NEW rulings mean only that a candidate is not a restatement of what this repo already recorded and that it carries a way to kill it and a finite next step. NEW does not mean true. A candidate can be new, checkable, and wrong, and several of these probably are.

Nothing here is progress toward a proof. No step of the default attack was advanced, closed, or made easier. No candidate insight is evidence about the Clay problem, and none may be quoted as one, in summaries or anywhere else. The strongest thing this run produced is a set of sharper questions, three of which (III-2, IV-2, IV-3) can be settled by finite computations against checkers that already exist in this repo, and the rest of which are shaped so that a finite computation or a Lean statement could settle or kill them later. Until one of those checks is actually run, every candidate in this file is an ungraded hypothesis with a falsifier attached, and that is all it is.
