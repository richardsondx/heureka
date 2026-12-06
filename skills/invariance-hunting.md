# Invariance Hunting

- id: invariance-hunting
- name: Invariance Hunting
- power: Unlocks the hidden constant. While everything in a problem changes, something stays the same, and that something is usually the key: it classifies the objects, blocks the impossible moves, and in physics becomes a conservation law.

## Source breakthroughs
- Klein, 1872, Erlangen Program: stop asking what a geometry is made of, ask what stays invariant under its transformations. Euclidean geometry is the invariants of rigid motions. Projective geometry is the invariants of projections. One idea organized all geometries.
- Noether, 1918: every continuous symmetry of a theory's action gives a conserved quantity. Time symmetry gives energy. Space symmetry gives momentum. The most productive theorem in modern physics is an invariance hunt done once, in general.
- Euler, 1758: for convex polyhedra, vertices minus edges plus faces equals 2, no matter the polyhedron. A quantity that refuses to change under deformation became the seed of topology.

## Stuck-state it resolves
- A process, game, or transformation has many possible outcomes and you need to know which outcomes are reachable.
- Objects come in endless variety and you need a way to tell when two are really the same, or really different.
- A physical theory has a symmetry whose consequences nobody has collected.

## Trigger signs
- Something is transformed repeatedly: moves in a game, deformations of a shape, changes of coordinates, time evolution.
- Small examples keep agreeing on one number or property while everything else varies.
- A problem asks "can we reach configuration B from configuration A," which is an invariance question in disguise.

## Generative moves
1. List the allowed transformations exactly. Vague transformation sets give vague invariants.
2. Generate varied examples: apply random or systematic transformations to a starting object and record candidate quantities each time: counts, parities, sums, products, colorings, residues.
3. Hunt for the quantity that never changes. Test each candidate against every example. Discard a candidate the first time it moves.
4. If nothing survives, enrich the candidate pool: color the board, weight the pieces, count with signs, work modulo a number. Most invariants in practice are parity, coloring, or modulo arguments wearing the problem's clothes.
5. Use the survivor both ways: different invariant values mean unreachable, which settles impossibility. Equal values mean maybe reachable, which redirects the work to construction.
6. Ask the Noether question: is the invariance continuous and does it come from a symmetry of the underlying law? If yes, a conserved quantity is waiting to be named.

## Questions the agent must ask itself
- What changes in this problem, and what have I never seen change?
- If I color, weight, or sign the pieces, what becomes constant?
- Which two configurations look different but might be the same underneath, and what measurement would decide?
- What symmetry does the law have that the solutions do not, or the other way round?

## Invention step
Create the invariant as a defined quantity: give it a formula or a counting rule and a name. The coloring of a chessboard is an invention, not an observation. Someone had to decide to paint the board before the mutilated chessboard problem could be solved in three lines.

## Worked discovery story
The mutilated chessboard: remove two opposite corners of a chessboard. Can the remaining 62 squares be tiled by dominoes, each covering two adjacent squares? Trying arrangements fails endlessly without settling anything. Color the board in the usual alternating pattern. Every domino, wherever placed, covers one black and one white square. The removed corners have the same color, so the mutilated board has 32 squares of one color and 30 of the other. A tiling would need equal numbers. Therefore no tiling exists, and the search ends. The invariant, the color count difference, was always there. Painting the board is what made it visible, and visibility is the discovery move this whole skill is about.

## Output type
A defined invariant quantity, plus classifications or impossibility results it delivers. Output type: new object (the invariant), often a new definition.

## Next skills
- extremal-play: when no invariant separates two configurations, the extremal example often shows why.
- invent-a-new-object: a strong invariant usually deserves promotion to a defined object, like the Euler characteristic became.
- contradiction-as-exploration: pair the invariant with an assumed reachable target and let the values collide.

## Historical instances

Every discovery in `DISCOVERIES.md` where this skill appears, primary or supporting. 33 instances. The full entry for each, with its whole sequence, is in `DISCOVERIES.md`.

- **Axiomatic deduction from stated postulates** (Euclid, about 300 BCE), supporting: separated what proof steps preserve from what they change.
- **Infinitude of primes** (Euclid, about 300 BCE), supporting: the new number's prime factors escape every member of the list.
- **Euclidean algorithm** (Euclid, about 300 BCE), primary: saw the gcd is unchanged when a pair is replaced by pair and remainder.
- **Infinite descent** (Fermat, 17th century), supporting: the descent preserves the equation's form while shrinking its size.
- **Expectation from the problem of points** (Pascal and Fermat, 1654), supporting: the expectation is the quantity fairness must preserve across all continuations.
- **Law of large numbers** (Bernoulli, 1713), supporting: the average is the invariant the extremes converge to.
- **Handshaking lemma** (Euler, 1736), primary: counted the same total from the edge side and found the two counts must agree, an invariant of double counting.
- **Euler characteristic** (Euler, 1758), primary: found the count V minus E plus F never changes under deformation.
- **Quadratic reciprocity** (Gauss, 1796), primary: found the pairing law linking p divides form for q with q divides form for p.
- **Impossibility of solving the general quintic by radicals** (Abel and Ruffini, 1799 and 1824), primary: hunted what radicals preserve, the structure of nested root expressions.
- **Projective duality** (Poncelet, 1822), supporting: spotted the invariant pattern, every theorem survives swapping point and line.
- **Theorema Egregium, intrinsic curvature** (Gauss, 1827), primary: found curvature is intrinsic, unchanged by bending without stretching.
- **Group concept from equation symmetry** (Galois, 1830 to 1832), supporting: solvability became a property, a chain of subgroups, that the object either has or lacks.
- **Pigeonhole principle as an existence engine** (Dirichlet, 1834), supporting: the forced collision is an invariant of the counting, not of the arrangement.
- **Unique factorization fails, ideals invented** (Kummer and Dedekind, 1840s and 1871), supporting: unique factorization returns at the level of ideals.
- **Erlangen Program** (Klein, 1872), primary: classified each geometry by what its transformations leave unchanged.
- **Transcendence of e and pi** (Hermite and Lindemann, 1873 and 1882), supporting: the size invariant cannot be both an integer and that small, so the world collapses.
- **Sylvester-Gallai theorem** (Sylvester, Gallai and Kelly, 1893 and 1940s), supporting: that minimal pair cannot have a third point on its line without shrinking the distance.
- **Algebraic topology: homology unites geometry with algebra** (Poincare, Eilenberg and Steenrod, 1895 and 1945), supporting: the invariants are what the merger preserves across all spaces.
- **Representation theory** (Frobenius, 1896), supporting: orthogonality relations, the invariant pattern in character tables, did the classifying.
- **Lebesgue integration** (Lebesgue, 1902), supporting: limit theorems, what the new integral preserves, became its strength.
- **Fixed point theorems** (Brouwer and Banach, 1911 and 1922), primary: found what a map must leave still, a fixed point, under contraction or continuity.
- **Brouwer's fixed point and degree theory** (Brouwer, 1911), primary: hunted the invariant, degree, that a fixed point free map would have to violate.
- **Abstract algebra: structures as objects** (Noether, 1920s), supporting: ascending chain conditions on the new objects unified hundreds of arguments.
- **Functional analysis: functions as points** (Banach and Hilbert, 1922 and earlier), supporting: completeness, the invariant that makes the geometry work, names the key class.
- **Ramsey theory** (Ramsey, 1930), supporting: found the invariant, beyond a threshold size some pattern must appear.
- **Martingales as a general tool** (Doob, 1940s to 1953), primary: found the quantity whose expected value never changes, the martingale invariant.
- **Turan's theorem, extremal graph theory** (Turan, 1941), supporting: the balanced complete multipartite shape is the invariant form of the answer.
- **Homology and cohomology theories** (Eilenberg and Steenrod, 1945), primary: the axioms isolate the invariant core every theory shares.
- **Reverse mathematics: calibrating axiom strength** (Friedman and Simpson, 1970s), supporting: found the exact axiom level each theorem is equivalent to.
- **Complexity classes and NP-completeness** (Cook and Karp, 1971 and 1972), supporting: NP completeness is the invariant the reductions preserve.
- **Geometric group theory: groups studied as spaces** (Gromov, 1980s), supporting: large scale invariants, hyperbolicity, classify the groups.
- **Poincare conjecture proved by Ricci flow** (Perelman, 2002 to 2003), supporting: tracked what the flow preserves, the invariants that survive surgery.

## Physics instances

Instances from `COVERAGE-PHYSICS.md`, where this skill is the move the breakthrough used. These are not in the mathematics ledger in `DISCOVERIES.md`; they are the physics record of the same move. 8 instances.

- **Noether's theorem** (Noether, 1918), primary: every continuous symmetry of the action gives a conserved quantity; this is the physics form of the whole skill, and the most productive invariance hunt ever run.
- **Displacement current** (Maxwell, 1861 to 1865), primary: added the term that charge conservation, the invariant, required, and electromagnetic waves fell out of the repaired equations.
- **Gauge invariance as the organizing symmetry** (Weyl, 1918 and 1929), primary: demand that the theory stay unchanged under a local change of phase, and let the demand force a new field into existence.
- **Symmetry and group representations in quantum mechanics** (Wigner, 1931), primary: classified quantum states by the invariances they carry, and let the representation theory do the classifying.
- **Particles as representations of the Poincare group** (Wigner, 1939), primary: a particle defined as an irreducible representation of the spacetime symmetry group, so the classification of particles is an invariance table.
- **Yang-Mills theory** (Yang and Mills, 1954), primary: demand local invariance under a non-commuting group, and the gauge field and its self-interaction are forced.
- **Quark model** (Gell-Mann and Zweig, 1964), supporting: the hadron zoo organized by classifying it under the representations of a symmetry group.
- **Integer quantum Hall effect** (von Klitzing, 1980; Thouless and collaborators, 1982), primary: the Hall conductance is secretly counting a topological invariant, which is why it is quantized exactly.

## Pattern across instances
Every instance watches a process where almost everything changes and finds the one quantity that does not. The invariant core: the conserved quantity is rarely among the obvious measurements. It appears after a change of viewpoint, a coloring, a weighting, a count modulo something. Surface form changes by domain: transformation groups for Klein, conserved charges for Noether, a vertex count for Euler. In every instance the invariant then does double duty: it classifies objects and it forbids transitions, which is why one discovery settles so many questions at once.

## Common ways the move goes flat
- Testing a candidate invariant on examples generated by only one kind of transformation, then claiming it for all.
- Finding an invariant that is constant because it is trivial, separating nothing.
- Giving up after the obvious quantities fail, before trying colorings, weights, and modular versions, where most real invariants live.
