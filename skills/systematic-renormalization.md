# Systematic Renormalization

- id: systematic-renormalization
- name: Systematic Renormalization
- power: Unlocks finite answers from divergent theories. When every term of a computation comes out infinite but the infinities have a rigid structure, this move stops apologizing for them: it isolates each divergence, subtracts it by a stated rule, and lets measured values fix the finite constants that remain. A theory that looked meaningless becomes the most accurate theory in physics.
- prerequisites: invent-a-representation (a regulator or a parametrization where the divergence can be isolated), small-cases-pattern-hunting (the lowest orders computed first, where the subtraction pattern shows itself), Feynman diagrams and perturbation theory from `COVERAGE-PHYSICS.md` section 6.

## Source breakthroughs
- Feynman, Schwinger, and Tomonaga, 1947 to 1949, synthesized by Dyson, 1949: quantum electrodynamics. Stuck on self-energy and vacuum polarization integrals that diverged, so the theory predicted infinite corrections to the electron's mass and charge. The move: treat the mass and charge in the equations as unmeasured placeholders, compute the divergent corrections, absorb each divergence into those placeholders, and express every prediction in terms of the measured mass and charge. The finite remainders matched experiment, eventually to better than ten decimal places in the electron's magnetic moment.
- Bogoliubov and Parasiuk, 1957, completed by Hepp, 1966, and Zimmermann, 1969: the BPHZ procedure. Stuck on a worse problem: in higher orders the divergences nest inside each other, subdivergences inside divergences, and naive subtraction double-counts. The move: a recursive recipe, Zimmermann's forest formula, that lists every nested set of divergent subdiagrams and subtracts them in the right order, proving the result finite to all orders. Renormalization went from a successful trick to a theorem.

## Stuck-state it resolves
- A theory's computations diverge term by term, but the divergences are structured, not chaotic: they repeat, nest, and factor in recognizable ways.
- A small number of quantities in the theory are not actually predicted by it, and every divergence can be absorbed into exactly those quantities.
- Low orders can be made finite by hand, but nobody knows whether the procedure survives to all orders.

## Trigger signs
- Infinities appear only in a few shapes: the same divergent integrals recur with different finite parts attached.
- Divergences nest: a divergent subdiagram sits inside a larger diagram, and the nesting has a pattern.
- The theory has exactly as many unmeasured constants as it has kinds of divergence.
- Subtracting at low order gives answers that agree with measurement far better than the theory's shaky appearance suggests.

## Generative moves
1. List the divergences. Compute the lowest orders and name every infinite quantity that appears, with the diagram or term it came from.
2. Identify the absorbing constants: the parameters of the theory that are fixed by measurement anyway. Check the count: the move needs at least one absorbing constant per kind of divergence.
3. State the subtraction rule as a rule, not as a per-case fix: what is subtracted, in terms of what, at what scale or by what prescription.
4. Handle the nesting: list the subdivergences inside each divergent object and subtract inner ones before outer ones, recursively, so nothing is subtracted twice.
5. Prove or test the procedure at the next order beyond the one that motivated it. A rule that only repairs the cases it was built from is a patch, not a method.
6. Express every prediction in terms of measured quantities only, and check one prediction the subtraction was not designed to fit.

## Questions the agent must ask itself
- What are the divergences, exactly, and do they come in finitely many shapes?
- Which constants of this theory are measured rather than predicted, and can they absorb the divergences?
- What is my subtraction rule, stated so someone else could apply it without me?
- Where do divergences nest, and does my rule subtract the inner ones first?
- Does the procedure still work one order higher than the case that forced me to invent it?

## Invention step
Create the subtraction scheme as an object: the named rule, with its counterterms and its recursion, that turns the divergent series into a finite one by construction. Dyson's synthesis and Zimmermann's forest formula are the historical shapes of this invention: not a single subtraction but a machine for subtracting, which later workers could run without understanding the original crisis.

## Worked discovery story
Quantum electrodynamics in the 1940s computed beautifully at first order and infinitely at second. The electron's interaction with its own field gave an infinite self-energy; the vacuum's polarization gave an infinite correction to the charge. Kramers had suggested the way out in principle: the mass in the equations is not the measured mass, and the difference includes the self-energy. In 1947, Bethe used the idea to compute the Lamb shift, the splitting between two hydrogen levels that the Dirac theory said were identical, and got a finite answer close to Lamb and Retherford's new measurement. Feynman, Schwinger, and Tomonaga each built a full method on it: write the theory with bare mass and bare charge, let every divergence land in those two placeholders, and predict only relations between measured quantities. Dyson showed in 1949 that the three methods were one method and that the subtraction works order by order. The finite remainders were spectacularly right: the electron's anomalous magnetic moment, computed this way, agrees with measurement to a precision no other theory of the time approached. What remained was the nesting problem, and BPHZ closed it over the following two decades: a forest formula that enumerates the nested subdivergences and subtracts them in a provably complete order. The lesson the move carries: a divergence with structure is information about the theory's parametrization, not a refutation of the theory.

## Output type
A subtraction scheme: the list of divergences, the absorbing constants, the recursive subtraction rule, and predictions stated in measured quantities only. Output type: new procedure, delivered as a new representation of the theory's parameters.

## Next skills
- renormalization-group-flow: once the subtraction is stated at a chosen scale, asking how the constants change with that scale is the renormalization group, and the flow takes over.
- constructive-limit: a subtraction scheme that works order by order is still formal; building the theory non-perturbatively is the constructive move, and it inherits the scheme's parametrization.
- invariance-hunting: a good subtraction rule must not break the theory's symmetries; hunting what the rule preserves is the check that the scheme is the right one, the point 't Hooft's dimensional regularization settled for gauge theories.

## Historical instances

Physics instances from `COVERAGE-PHYSICS.md`, where this skill is the primary move.

- **Renormalization makes QED predictions finite and accurate** (Feynman, Schwinger, Tomonaga, Dyson, 1947 to 1949), primary: absorb each divergence into the bare mass and charge, predict only in measured quantities.
- **The Lamb shift calculation** (Bethe, 1947), primary: the first finite subtraction, mass renormalization applied to a measured splitting, which showed the method worked before the full theory existed.
- **BPHZ and the forest formula** (Bogoliubov and Parasiuk, 1957; Hepp, 1966; Zimmermann, 1969), primary: nested subdivergences subtracted by a recursive enumeration, finiteness proved to all orders.
- **Renormalization group of Stueckelberg and Petermann** (Stueckelberg and Petermann, 1953), supporting: noticed the subtraction point is arbitrary and the changes form a group, the seed of the flow picture.

## Pattern across instances
Every instance turns a scandal into a bookkeeping system. The invariant core: the divergences are never arbitrary; they land only on the constants the theory does not predict, and they nest in a way a recursion can enumerate. Surface form changes: physical reasoning about measured versus bare quantities in QED, a combinatorial formula over diagrams in BPHZ, a change of parametrization in later schemes. In every instance the discovery was that the infinity was structured, and the structure, once written down, was the theory's real content about its own parameters.

## Common ways the move goes flat
- Subtracting the infinity in the one case at hand, with no rule stated, so the next order needs a new act of ingenuity and nothing has been systematized.
- Absorbing divergences into constants the theory does predict, which hides the infinity by destroying a prediction.
- Ignoring subdivergences, so the subtraction double-counts and the finite answer is wrong while looking clean.
- Declaring the theory meaningless because its terms diverge, without checking whether the divergences have the rigid structure this move feeds on.
