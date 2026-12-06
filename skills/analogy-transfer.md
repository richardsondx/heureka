# Analogy and Transfer

- id: analogy-transfer
- name: Analogy and Transfer
- power: Unlocks solved problems in disguise. A stuck problem often has the same structure as a solved problem in another field, and importing that field's machinery is faster than inventing new machinery.

## Source breakthroughs
- William Rowan Hamilton, 1843: searching for a 3-dimensional number system like the complex numbers, he realized the working system is 4-dimensional, the quaternions, carved on Brougham Bridge, Dublin, on 16 October 1843. The transfer was from 2 dimensions, and the invention was noticing which property to give up: commutativity.
- Maxwell, 1861 to 1865: built mechanical analogies of vortices and idle wheels for the electromagnetic field, then kept the equations and dropped the machinery. The analogy produced the displacement current term.
- Hardy and Weinberg, 1908, independently: allele frequencies in population genetics follow the same equilibrium algebra as a binomial expansion, (p plus q) squared. A school algebra identity became the null model of a new field.

## Stuck-state it resolves
- The problem's structure looks familiar but you cannot name from where.
- Your field has no tool for a subproblem that another field solves routinely.
- Direct attacks keep failing in the same place, which suggests the missing piece is a viewpoint, not effort.

## Trigger signs
- The problem involves the same shape as a known one: flows, equilibria, pairings, growth, decay, symmetry breaking, waves.
- The same equation or recurrence appears in the literature of two fields under different names.
- A quantity in your problem plays the role that a different quantity plays elsewhere: energy, entropy, potential, distance.

## Generative moves
1. Strip the problem to its structure: objects, relations between them, what changes, what is conserved. Write the structure without the field's vocabulary.
2. Search memory and literature for that structure in other fields. Name at least two candidate source fields.
3. For each candidate, write the dictionary: this object maps to that object, this relation maps to that relation. Keep the dictionary explicit and short.
4. Check the dictionary on a small case where both sides can be computed. A dictionary that fails the first small case is a metaphor, not a transfer.
5. Import one theorem or method through the dictionary and translate its statement back into your field's terms.
6. Mark exactly where the analogy breaks. Every analogy breaks somewhere, and the break point is often the most valuable output, because it shows what is genuinely new about your problem.

## Questions the agent must ask itself
- What is this problem, if I forget what field it belongs to?
- Where else does this exact structure appear, and what is it called there?
- What does the source field know how to do that mine does not?
- Where does the mapping fail, and is the failure a detail or the whole point?

## Invention step
Create the dictionary as a written object: a two-column table, your field on the left, the source field on the right, with the break points marked in a third column. The dictionary is the invention. Without it, the transfer lives in one person's head and cannot be checked or reused.

## Worked discovery story
Hamilton spent years trying to extend complex numbers to triples, for rotations in space. On a walk on 16 October 1843 the missing piece arrived: use four components, not three, and give up commutativity of multiplication, so i times j equals k but j times i equals minus k. He carved the rules into Brougham Bridge with a penknife. The transfer was the complex number idea itself: numbers as geometric operations. The invention was seeing which familiar property was the actual blocker, and dropping it. Quaternions then became the working language for rotations, later replaced in most uses by vectors, which Gibbs and Heaviside extracted from the same system.

## Output type
A new representation of the problem in another field's language, plus at least one imported method or result. Output type: new representation.

## Next skills
- invent-a-representation: to build native notation for the imported structure.
- unify-two-fields: when the dictionary turns out to be exact and large, not partial.
- small-cases-pattern-hunting: to test the dictionary on cases before trusting it.

## Historical instances

Every discovery in `DISCOVERIES.md` where this skill appears, primary or supporting. 39 instances. The full entry for each, with its whole sequence, is in `DISCOVERIES.md`.

- **Analytic geometry** (Descartes, 1637), supporting: algebraic methods now solve geometric problems wholesale.
- **Basel problem, sum of inverse squares** (Euler, 1734), supporting: treated the sine function as an infinite polynomial and transferred its roots into the sum.
- **Central limit theorem** (de Moivre and Laplace, 1738 and 1810), supporting: the shape transfers to errors, games and measurements alike.
- **Partition identities by generating functions** (Euler, 1748), supporting: algebraic manipulation of the product now proves counting theorems.
- **Euler characteristic** (Euler, 1758), supporting: the invariant transfers across every polyhedron, so one law covers all.
- **Quadratic reciprocity** (Gauss, 1796), supporting: the symmetry transfers the hard prime case to the easier one.
- **Projective duality** (Poncelet, 1822), primary: built the duality dictionary and transferred every theorem across it.
- **Theorema Egregium, intrinsic curvature** (Gauss, 1827), supporting: the inside view transfers to Riemann's general spaces later.
- **Group concept from equation symmetry** (Galois, 1830 to 1832), supporting: imported permutation thinking into equations.
- **Quaternions** (Hamilton, 1843), primary: transferred complex arithmetic up a dimension.
- **Linear algebra as a standalone subject** (Grassmann and Peano, 1844 and 1888), supporting: geometry's intuition transfers into the new algebraic setting.
- **Zeta function links primes to analysis** (Riemann, 1859), supporting: imported complex analysis into the study of primes.
- **Analytic number theory: zeta function and prime distribution** (Riemann and Hadamard, 1859 and 1896), supporting: analytic estimates transfer into prime counts.
- **Analysis Situs, algebraic topology founded** (Poincare, 1895), supporting: translated shapes into algebra, groups attached to spaces.
- **Algebraic topology: homology unites geometry with algebra** (Poincare, Eilenberg and Steenrod, 1895 and 1945), supporting: translated shapes into algebraic invariants.
- **Prime number theorem** (Hadamard and de la Vallee Poussin, 1896), primary: transferred analytic control, zeta has no zeros on the line real part 1, into counting primes.
- **Representation theory** (Frobenius, 1896), primary: translated groups into matrices, a field where computation is routine.
- **Fixed point theorems** (Brouwer and Banach, 1911 and 1922), supporting: transferred the question into topology and metric geometry.
- **Brouwer's fixed point and degree theory** (Brouwer, 1911), supporting: algebraic degree theory transfers into topology.
- **Functional analysis: functions as points** (Banach and Hilbert, 1922 and earlier), primary: transferred geometry, distance and angle, into spaces of functions.
- **Probability axiomatized as measure** (Kolmogorov, 1933), supporting: imported measure theory wholesale into probability.
- **Independence of the continuum hypothesis** (Godel and Cohen, 1940 and 1963), supporting: model building methods travel from logic into set theory practice.
- **Martingales as a general tool** (Doob, 1940s to 1953), supporting: transferred the fair game idea into a general stochastic process.
- **Probabilistic combinatorics: randomness as a proof and object source** (Erdos, 1947 onward), supporting: the method transfers from Ramsey numbers to graphs, codes and geometry.
- **Information theory** (Shannon, 1948), supporting: imported entropy from statistical mechanics.
- **Algebraic geometry: schemes unite number theory and geometry** (Grothendieck, 1960s), supporting: geometric intuition now proves arithmetic theorems.
- **Forcing as a general independence method** (Cohen, 1963), supporting: the method transfers to dozens of other independence questions.
- **Langlands program: a dictionary between number theory and harmonic analysis** (Langlands, 1967), primary: built translation rules between automorphic forms and Galois representations.
- **Complexity classes and NP-completeness** (Cook and Karp, 1971 and 1972), primary: transferred hardness between problems by reduction.
- **Public key cryptography** (Diffie, Hellman and RSA, 1976 and 1977), supporting: number theory's hard problems, factoring, became the lock material.
- **Geometric group theory: groups studied as spaces** (Gromov, 1980s), primary: transferred geometry wholesale, groups become spaces with distance.
- **Tropical geometry: algebra over a semifield shadows classical geometry** (Viro and Mikhalkin, 1980s and 2000s), supporting: classical results transfer into the shadow world and back.
- **Zero knowledge proofs** (Goldwasser, Micali and Rackoff, 1985), supporting: the idea transfers across cryptography's protocols.
- **Generatingfunctionology systematized** (Wilf, 1990), supporting: transferred the method across every counting family in the field.
- **Mirror symmetry: string physics predicts enumerative geometry** (Candelas and collaborators, 1991), primary: transferred the count across the mirror duality to an easier geometry.
- **Fermat's Last Theorem via modularity** (Wiles, 1994 to 1995), supporting: methods from the modular world supplied the proof the curve world lacked.
- **Quantum factoring** (Shor, 1994), supporting: transferred factoring into period finding.
- **Poincare conjecture proved by Ricci flow** (Perelman, 2002 to 2003), supporting: imported Ricci flow, a heat like process from geometry and physics.
- **Univalent foundations** (Voevodsky, 2006 onward), primary: imported homotopy intuition into the foundations of logic.

## Physics instances

Instances from `COVERAGE-PHYSICS.md`, where this skill is the move the breakthrough used. These are not in the mathematics ledger in `DISCOVERIES.md`; they are the physics record of the same move. 4 instances.

- **Klein-Gordon equation** (Klein and Gordon, 1926), primary: the wave equation transferred onto relativistic energy, giving the first relativistic field equation.
- **Exact solution of the two-dimensional Ising model** (Onsager, 1944), primary: the simplest case that still shows the transition, solved by transferring it to an algebra problem.
- **Osterwalder-Schrader reconstruction** (Osterwalder and Schrader, 1973 to 1975), primary: the relativistic theory transferred to Euclidean space, where the methods of probability work, with a proved road back.
- **Monte Carlo computation of lattice gauge theory** (Creutz, 1980), primary: the sampling methods of statistical mechanics transferred onto gauge fields, making the lattice definition computable.

## Pattern across instances
Every instance strips a problem to objects and relations, finds the same skeleton elsewhere, and imports the other field's tools through an explicit dictionary. The invariant core: structure is preserved, vocabulary is not. Surface form changes by domain: Hamilton kept the algebra and changed the dimension, Maxwell kept the equations and dropped the mechanical model, Hardy and Weinberg kept a school algebra identity and changed what its variables meant. The dictionary, and the marked break point, are present in every real instance and absent in every mere metaphor.

## Common ways the move goes flat
- Surface analogy: two problems share a word, like "field" or "energy," and no structure. The dictionary step exposes this, if it is actually done.
- Importing conclusions without importing the conditions they need in the source field.
- Never marking the break point, so the analogy gets trusted past where it works.
