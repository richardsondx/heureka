# Constructive Limit

- id: constructive-limit
- name: Constructive Limit
- power: Unlocks existence with control. When the object you want only makes sense as a limit, a continuum theory, an infinite-volume system, a solution with no cutoff, this move builds the object at finite cutoff first, where everything is well defined, and then removes the cutoff while holding the estimates that matter uniform in the cutoff. The limit exists because nothing it depends on was allowed to blow up on the way.
- prerequisites: small-cases-pattern-hunting (the finite cutoff versions are the small cases, and they must be built first), invent-a-new-object (the limiting object has to be defined before it can be built), Sobolev spaces and weak solutions from `foundations/sobolev-spaces.md`, renormalization-group-flow (the flow toward the fixed point is one way uniform control is organized).

## Source breakthroughs
- Glimm and Jaffe, 1968 to 1977: constructive quantum field theory. Stuck on a scandal: physicists' interacting field theories worked as formal series, but no interacting relativistic field theory had ever been shown to exist as mathematics in any dimension. The move: put the theory on a finite lattice of approximations with an ultraviolet cutoff and a finite volume, prove estimates on the correlation functions that do not depend on the cutoffs, control the phase structure with cluster expansions, and remove the cutoffs one at a time inside those estimates. The result was the first interacting theories satisfying the Wightman axioms, in two and three dimensions: the P(phi)2 models and phi4 in three dimensions.
- Feldman and Osterwalder, 1976, and Magnen and Seneor, 1976: the phi4 theory in three dimensions. Stuck on the harder case, where the divergences are worse and the estimates of the two-dimensional work fail. The move: a phase cell expansion that localizes the estimates scale by scale, holding uniformity while the cutoff leaves. The three-dimensional interacting theory joined the list of things that provably exist.

## Stuck-state it resolves
- The target object is defined only through a limit, and every attempt to write it directly is formal: symbols with no object behind them.
- Approximate versions exist and are well behaved, but their good properties might all depend on the approximation parameter, so the limit could be empty, trivial, or infinite.
- The estimates needed at each finite stage are available, and the open question is purely whether they can be made uniform.

## Trigger signs
- A parameter in the problem is a regulator: lattice spacing, momentum cutoff, finite volume, viscosity, smoothing length, and the real claim is about the parameter at zero or infinity.
- Finite-stage results keep being proved with constants that grow as the regulator leaves, and nobody has checked the growth.
- The field argues about whether the limit object exists at all, separately from what its properties would be.
- A solvable nearby case was settled exactly by holding some quantity uniform while a parameter moved.

## Generative moves
1. Name the cutoffs. List every approximation parameter between you and the target object, and state which order they will be removed in. One at a time, never all at once.
2. Build the finite-stage object completely, with the first cutoff in place, so that at this stage everything is a theorem or a finite computation.
3. Find the quantities the limit will be judged by: correlation functions, energies, norms, the gap. Prove bounds on them at finite stage and track exactly how the bounds depend on the cutoff.
4. Strengthen the proof until the dependence is gone: the bound must be uniform in the cutoff. This step is the move. Everything else is preparation for it.
5. Remove the cutoff inside the uniform bounds, using compactness: extract the limit object, then verify it has the properties the finite stages had, in the limit's own terms.
6. Check the limit is not trivial: not free, not zero, not the empty theory. A uniform bound that survives by collapsing the object to nothing is a failure the move must catch, by name.

## Questions the agent must ask itself
- What are my cutoffs, and in what order do they leave?
- Which quantities will judge the limit, and what are their finite-stage bounds?
- Where exactly does the cutoff enter my best bound, and what would it cost to remove that dependence?
- When the cutoff leaves, what compactness gives me a limit object, and in what topology?
- How do I know the limit is the theory I wanted and not a trivial shadow of it?

## Invention step
Create the uniform estimate as an object: a named inequality, with constants independent of the cutoff, on the quantities that define the theory. In the historical instances this invention has a physical form too, the cluster expansion and the phase cell expansion were invented machinery for manufacturing uniformity where the naive bounds diverged. The move's creation is never the limit itself; it is the control that survives the limit.

## Worked discovery story
By the mid 1960s, quantum field theory had two cultures. Physicists computed with interacting fields and got the most accurate predictions in science. Mathematicians noted that no interacting field theory in the physicists' sense had ever been shown to exist: the Wightman axioms listed what a theory must satisfy, and only free fields, which describe no interaction, were known to satisfy them. Glimm and Jaffe attacked the existence question as a limit problem. Take a scalar field with a polynomial interaction in two spacetime dimensions. Cut off the momenta, put the system in a finite volume, and the theory is a well-defined object, close to an anharmonic oscillator problem. The work was the estimates: bounds on the vacuum energy and the correlation functions that stayed finite as the cutoffs were removed, using cluster expansions to control how distant regions of the system influence each other. Remove the ultraviolet cutoff inside those bounds, then the volume cutoff, checking at each stage that the limit still satisfies the axioms and is not the free theory in disguise. By the early 1970s the two-dimensional models existed, rigorously, interaction and all. Feldman and Osterwalder and, independently, Magnen and Seneor extended the method to phi4 in three dimensions in 1976, with a finer expansion to hold uniformity against worse divergences. Four dimensions resisted the same program, and still does for Yang-Mills: the estimates that must be uniform are exactly where the remaining difficulty of the field lives. The move did not solve the general problem. It converted "does this exist" from a philosophical complaint into a checklist of estimates, most of which could actually be proved.

## Output type
A limit object with its controlling estimates: the construction at finite cutoff, the uniform bounds, and the verification that the limit has the wanted properties and is not trivial. Output type: new object, delivered with the uniform estimate that built it.

## Next skills
- renormalization-group-flow: the flow organizes the removal of the cutoff scale by scale and tells you which quantities must be held uniform.
- systematic-renormalization: at each finite stage the divergences still need a subtraction scheme; the constructive move inherits it and asks whether its constants behave in the limit.
- anomaly-hunting: when uniformity fails, the failure is an anomaly with a location: the exact estimate that blows up is the named obstruction the next attempt starts from.

## Historical instances

Physics instances from `COVERAGE-PHYSICS.md`, where this skill is the primary move.

- **Constructive field theory in two dimensions** (Glimm and Jaffe, 1968 to 1973), primary: cutoffs in, uniform estimates proved, cutoffs out; the first interacting theories satisfying the Wightman axioms.
- **Phi4 in three dimensions** (Feldman and Osterwalder, 1976; Magnen and Seneor, 1976), primary: the phase cell expansion held the estimates uniform against worse divergences.
- **Lattice gauge theory as a finite definition** (Wilson, 1974), supporting: the lattice is the cutoff version of Yang-Mills built so the continuum question can be asked as a limit question at all, the finite stage this move requires first.

## Pattern across instances
Every instance separates existence into two questions that are usually tangled: can the finite-stage object be built, and can its good properties be made independent of the stage. The invariant core: the limit is earned by an inequality, not by a definition. Whoever controls a uniform bound controls the limit. Surface form changes: cluster expansions in two dimensions, phase cell expansions in three, and in each case the invented expansion is a machine for locality, a way to prove that far away parts of the system cannot conspire to break the bound. The move also has a signature failure it always checks for: the trivial limit, where uniformity is achieved by the object dying on the way.

## Common ways the move goes flat
- Taking the limit in the notation only: writing the cutoff at zero in the formulas while every estimate still depends on it.
- Proving bounds that grow with the cutoff and reporting the finite-stage results as if they were about the limit.
- Removing two cutoffs at once, so a failure cannot be assigned to either.
- Achieving uniformity by weakening the claim until the limit object is trivial, then declaring existence. The move counts that as a failure with a name, not a success.
