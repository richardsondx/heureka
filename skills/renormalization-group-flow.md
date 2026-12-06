# Renormalization Group Flow

- id: renormalization-group-flow
- name: Renormalization Group Flow
- power: Unlocks scale. When a system has too many details at too many scales and the details seem to decide everything, this move throws detail away in a controlled way, scale by scale, and follows what survives. What survives, the fixed points and the quantities that flow to them, explains why very different systems behave identically near a change.
- prerequisites: invent-a-representation (a coarse-grained description of the system), invariance-hunting (what stays fixed under the rescaling), small-cases-pattern-hunting (one solvable case to calibrate the flow), functional analysis and spectra from `COVERAGE-MATH.md` section 6.

## Source breakthroughs
- Gell-Mann and Low, 1954: quantum electrodynamics. Stuck on how the effective charge of the electron could depend on the distance at which it is measured. They showed the dependence itself obeys an equation, the renormalization group equation, so the coupling is not a constant but a flow. The flow, not the value, became the object to study.
- Kadanoff, 1966: phase transitions. Stuck on why the Ising model and a liquid near its critical point share the same critical exponents when their microscopic physics has nothing in common. He grouped spins into blocks, treated each block as one spin, and rescaled. Near the critical point the blocked system looks like the original system, so the behavior at every scale is tied to the behavior at one scale.
- Wilson, 1971: universality. Stuck on the same puzzle, with dozens of systems sharing exponents and no shared mechanism. Wilson turned Kadanoff's picture into a procedure: integrate out the short-distance degrees of freedom step by step, rescale, and track how every coupling in the theory moves. Systems whose couplings flow to the same fixed point share exponents. Universality stopped being a coincidence and became a property of a flow.

## Stuck-state it resolves
- A problem couples many scales at once, and cutting it at any one scale loses the phenomenon.
- Many different systems show the same behavior and nobody can say which details of each system are responsible, because nobody knows which details matter.
- A quantity that should be a constant of the theory keeps coming out different at different scales or different cutoffs.

## Trigger signs
- The same exponent, ratio, or scaling law appears in systems with different microscopic rules.
- Results depend on an arbitrary cutoff, grid spacing, or resolution, and the dependence has a pattern rather than looking like noise.
- A coupling, constant, or effective parameter runs: its measured value changes systematically with the scale of the measurement.
- Perturbation in the natural small parameter diverges, but the divergence organizes itself order by order in the same way.

## Generative moves
1. Choose the scale variable and say what one step of coarse-graining does: which degrees of freedom are removed, averaged, or frozen, and what the system looks like after one step.
2. Write the theory after one step in the same form as before the step, with new values of the couplings. If the form cannot be kept, enlarge the list of couplings until it can. The list of couplings is part of the invention.
3. Compute or estimate the flow: how each coupling changes per step. Do this on the simplest case that still shows the phenomenon, exactly if possible.
4. Find the fixed points of the flow, the coupling values that one more step leaves unchanged. Classify each coupling near a fixed point as growing, shrinking, or marginal under the flow.
5. Read the physics off the classification: shrinking couplings are details that do not matter at large scale, growing couplings are the ones that decide the outcome, and the fixed point explains any universality.
6. State the prediction the flow makes for a system you did not use to build it: an exponent, a scaling function, a running value at a new scale. A flow that only redescribes its inputs has not run.

## Questions the agent must ask itself
- What is the scale here, and what exactly do I throw away when I move one step?
- After one coarse-graining step, can I write the system in the same form as before, and if not, what coupling am I missing?
- Which couplings grow, which shrink, and which one is the phenomenon actually made of?
- What fixed point is this system flowing toward, and what other system flows to the same one?
- What does the flow predict for a case I have not looked at yet?

## Invention step
Create the flow itself as an object: the space of couplings, the one-step transformation on it, and its fixed points, drawn or tabulated. Before Wilson the couplings were numbers in a theory. After the move they are coordinates of a point moving in a space, and that space, with its fixed points and basins, is the invented thing the discovery is made of.

## Worked discovery story
By the late 1960s, critical phenomena were an embarrassment of coincidences. The liquid-gas critical point and the ferromagnetic transition share critical exponents to several decimal places. Landau's theory gave the wrong values, and exact solutions existed only for one special model, Onsager's two-dimensional Ising solution of 1944. Kadanoff's block spins of 1966 suggested the systems look the same at every scale near the critical point, but suggestion is not a method. Wilson, in 1971, made it a method: take the Hamiltonian, integrate out the spins that fluctuate on the shortest scale, rescale lengths so the system looks the same size, and record how every coupling changed. Repeat. The couplings trace a trajectory in a space of theories. Near a fixed point of this flow, almost every coupling shrinks away under repetition, which is why microscopic details do not matter: the flow deletes them. The few couplings that grow set the exponents, and two systems that flow to the same fixed point must share exponents, whatever they are made of. Universality became a theorem-shaped consequence of a flow, and the renormalization group became the standard instrument for any problem where scale itself is the difficulty, including the lattice definition of gauge theory, where the continuum limit is a fixed point problem.

## Output type
A flow: the space of couplings with its one-step transformation, its fixed points, and the classification of couplings as growing, shrinking, or marginal, plus the scaling predictions the flow makes. Output type: new representation, often a new object (the fixed point).

## Next skills
- invariance-hunting: a fixed point is an invariance under rescaling; hunting what else the flow leaves unchanged sharpens the classification.
- constructive-limit: when the flow has a fixed point, building the continuum theory means holding estimates uniform along the flow to it.
- small-cases-pattern-hunting: every new flow gets calibrated on the smallest case that still shows the phenomenon before it is trusted on the real one.

## Historical instances

Physics instances from `COVERAGE-PHYSICS.md`, where this skill is the primary move. The mathematics ledger in `DISCOVERIES.md` predates this skill and records its instances under the closest skills of the time.

- **Renormalization group equation in QED** (Gell-Mann and Low, 1954), primary: the effective charge runs with scale, and the running obeys its own equation.
- **Block spins** (Kadanoff, 1966), primary: grouping sites and rescaling made a many-scale system self-similar near its critical point.
- **Renormalization group explains universality** (Wilson, 1971), primary: coarse-grain, rescale, and follow the couplings to their fixed points; universality is sharing a fixed point.
- **Numerical renormalization group for the Kondo problem** (Wilson, 1975), supporting: the flow, run numerically shell by shell in energy, solved a problem perturbation theory could not touch.
- **Exact renormalization group** (Polchinski, 1984), supporting: the flow written as one exact functional equation, the form later used to attempt continuum limits of gauge theories.

## Pattern across instances
Every instance replaces a constant with a flow and a question about values with a question about fixed points. The invariant core: behavior at large scale is decided by very few couplings, and the rest are deleted by repetition, which is why the move explains sameness across different systems. Surface form changes: a differential equation for one coupling in QED, a picture of blocks in statistical mechanics, a trajectory in an infinite-dimensional space of theories in Wilson's version, an algorithm in the Kondo solution. In every instance the discovery was not a number but the discovery that the numbers move in a space with structure.

## Common ways the move goes flat
- Coarse-graining once and calling it a flow. One step shows a change, not a trajectory, and nothing about fixed points follows.
- Keeping only the couplings that were in the original theory, so the form is not preserved and the flow quietly leaves the space it claims to describe.
- Reporting a fixed point with no classification of which couplings grow near it, which is the part that makes predictions.
- Using the vocabulary of flow and universality for a system where no one-step transformation has actually been written down.
