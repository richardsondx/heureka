# Invent a New Object

- id: invent-a-new-object
- name: Invent a New Object
- power: Unlocks a subject. When the existing objects cannot express what the problems are showing, the move is to define a new kind of object that can: ideals, groups, distributions, schemes. Whole fields are the biographies of invented objects.

## Source breakthroughs
- Kummer, 1840s, and Dedekind, 1871: factoring in some number rings is not unique, which blocked work on Fermat's Last Theorem. Kummer invented ideal numbers to restore unique factoring. Dedekind rebuilt the idea as ideals, sets of numbers, which are now standard objects.
- Galois, 1830 to 1832, and the algebraists after him: the group, a set with an operation capturing symmetry, turned scattered facts about equations into a theory that also settled which equations can be solved by radicals at all.
- Schwartz, 1945: distributions, generalized functions like the Dirac delta, which physics used and mathematics could not define. Defining them as continuous linear functionals made the physicists' calculations rigorous and opened modern PDE theory.

## Stuck-state it resolves
- A property everyone needs keeps failing for the existing objects: factoring is not unique, a function is not differentiable, a space has no points where they are needed.
- Arguments repeat the same workaround in every proof, a sign the workaround wants to be an object.
- Phenomena are computed successfully by practitioners and cannot be stated in the official language.

## Trigger signs
- The phrase "as if" appears in serious work: numbers that behave as if they were factors, functions as if they had derivatives everywhere.
- A useful fiction is shared by a whole field and defended as "just a manner of speaking."
- The same construction is rebuilt inside every proof that needs it, never named, never reused.

## Generative moves
1. Name the failure exactly: which law or property breaks, for which objects, in the smallest example that shows it.
2. Write the wish list: what would the new object have to do to repair the failure? List the laws it must obey, no more.
3. Search for a construction from old objects that satisfies the wish list: sets of old objects, functions on old objects, equivalence classes, formal symbols with rules. Dedekind's ideals are sets of numbers. Schwartz's distributions are functionals on test functions.
4. Build the smallest case completely: the new object for the smallest failing example, with its operations computed by hand.
5. Re-run the blocked argument using the new object. The object earns its existence if the argument now goes through in its natural form.
6. Now explore the object's own world: what are its basic examples, its trivial cases, its pathologies? An object with no pathologies has probably been defined too narrowly to help.

## Questions the agent must ask itself
- What do practitioners already treat as a thing, that the definitions refuse to admit?
- Which law am I willing to trade away, and which law must the new object keep at all costs?
- Can the new object be built from old ones, or must it be introduced by rules alone?
- What is the new object's simplest example, and can I compute with it today?

## Invention step
Create the definition itself: the new object, its name, what counts as one, what its operations are, and its smallest worked example. The definition is the invention, and it is judged by a hard standard: does previously blocked work now run?

## Worked discovery story
In the ring of numbers a plus b times the square root of minus 5, factoring breaks: 6 equals 2 times 3, and also (1 plus root minus 5) times (1 minus root minus 5), with none of these factors splitting further. Unique factorization, the engine of elementary number theory, simply fails there, and Kummer hit the same failure in the cyclotomic integers he needed for Fermat's Last Theorem. His repair was to invent ideal numbers: unseen factors that restore unique factoring at the level of ideals, even when elements misbehave. Dedekind later defined ideals concretely as special sets of elements, turning Kummer's fiction into ordinary set-based mathematics. The payoff was not one theorem. Algebraic number theory as a field is what grew around the invented object.

## Output type
A new defined object with operations and a smallest worked example, plus at least one previously blocked argument that now runs. Output type: new object.

## Next skills
- invent-a-representation: a new object usually needs notation and pictures before others can use it.
- unify-two-fields: new objects are often the shared language two fields were missing.
- small-cases-pattern-hunting: the new object's first examples are a table waiting to be computed.

## Historical instances

Every discovery in `DISCOVERIES.md` where this skill appears, primary or supporting. 42 instances. The full entry for each, with its whole sequence, is in `DISCOVERIES.md`.

- **Infinitude of primes** (Euclid, about 300 BCE), supporting: built the product of the list plus one, an object the list cannot contain.
- **Expectation from the problem of points** (Pascal and Fermat, 1654), primary: invented expected value, the fair division object.
- **Modular arithmetic as a system** (Gauss, 1801), supporting: residue classes become objects with their own arithmetic.
- **Rigorous limits, epsilon and delta** (Cauchy and Weierstrass, 1821 and 1860s), primary: invented epsilon and delta, the definition the intuition was using.
- **Non-Euclidean geometry** (Lobachevsky and Bolyai, 1829 and 1832), supporting: hyperbolic geometry's objects, its triangles and parallels, are the new world's contents.
- **Group concept from equation symmetry** (Galois, 1830 to 1832), primary: invented the group of an equation, symmetry as an object.
- **Pigeonhole principle as an existence engine** (Dirichlet, 1834), supporting: the pigeonhole principle becomes a named object, a reusable existence engine.
- **Unique factorization fails, ideals invented** (Kummer and Dedekind, 1840s and 1871), primary: invented ideals, the missing factors as objects.
- **Quaternions** (Hamilton, 1843), supporting: quaternions, a 4 dimensional object, are carved on the bridge as the answer.
- **Linear algebra as a standalone subject** (Grassmann and Peano, 1844 and 1888), supporting: vectors and vector spaces become objects with axioms.
- **Riemannian geometry** (Riemann, 1854), supporting: invented the Riemannian manifold, the general space as an object.
- **Erlangen Program** (Klein, 1872), supporting: took transformation groups as the defining object of a geometry.
- **Continuous nowhere differentiable function** (Weierstrass, 1872), supporting: built the object intuition forbade, a function continuous everywhere and differentiable nowhere.
- **Transcendence of e and pi** (Hermite and Lindemann, 1873 and 1882), supporting: constructed an integer forced to sit strictly between 0 and 1 in size.
- **Comparing infinite sets by bijection** (Cantor, 1874), primary: cardinality itself becomes the new object of study.
- **Formal symbolic logic** (Frege, 1879), supporting: treated concepts as functions, a new object for logic to compute with.
- **Cardinal and ordinal numbers** (Cantor, 1883 to 1897), primary: invented cardinal and ordinal numbers as objects.
- **Diagonal argument, reals uncountable** (Cantor, 1891), supporting: the escaping real is a new object no list can contain.
- **Analysis Situs, algebraic topology founded** (Poincare, 1895), supporting: the fundamental group becomes the new object that does the telling apart.
- **Lebesgue integration** (Lebesgue, 1902), primary: invented measure based integration, slicing by value instead of by domain.
- **Fractal geometry and Hausdorff dimension** (Hausdorff and Mandelbrot, 1918 and 1975), primary: invented fractional dimension as the object that measures roughness.
- **Abstract algebra: structures as objects** (Noether, 1920s), primary: defined structures by their laws, rings and ideals as abstract objects.
- **Functional analysis: functions as points** (Banach and Hilbert, 1922 and earlier), supporting: function spaces themselves become the objects, Banach spaces.
- **Banach-Tarski paradox** (Banach and Tarski, 1924), supporting: the pieces are non measurable sets, new objects measure theory must handle.
- **Godel numbering, programs as numbers** (Godel, 1931), supporting: arithmetization becomes the object that powers incompleteness.
- **Computability and the halting problem** (Turing and Church, 1936), supporting: invented the machine, a precise object for computation.
- **Large cardinals and inner models** (Godel and many after, 1938 onward), primary: invented large cardinals, stronger infinities as new objects.
- **Independence of the continuum hypothesis** (Godel and Cohen, 1940 and 1963), supporting: Godel's constructible universe and Cohen's forcing models are the two new objects.
- **Martingales as a general tool** (Doob, 1940s to 1953), supporting: martingales become named objects with their own theory.
- **Category theory** (Eilenberg and Mac Lane, 1945), supporting: invented categories and functors as the objects that name the repetition.
- **Distributions** (Schwartz, 1945), primary: invented distributions, defined as functionals on test functions.
- **Homology and cohomology theories** (Eilenberg and Steenrod, 1945), supporting: homology becomes one object of study, not a family of recipes.
- **Information theory** (Shannon, 1948), supporting: entropy and channel capacity become the new objects.
- **Percolation and critical thresholds** (Broadbent and Hammersley, 1957), supporting: invented the percolation lattice as the model object.
- **Random graphs and thresholds** (Erdos and Renyi, 1959 to 1960), supporting: took the random graph itself as the object of study.
- **Schemes and modern algebraic geometry foundations** (Grothendieck, 1960s), primary: invented schemes, spaces built from rings, as the replacement object.
- **Algebraic geometry: schemes unite number theory and geometry** (Grothendieck, 1960s), supporting: invented schemes, the shared object both fields lacked.
- **Forcing as a general independence method** (Cohen, 1963), supporting: invented forcing conditions, partial information that decides new truths.
- **Langlands program: a dictionary between number theory and harmonic analysis** (Langlands, 1967), supporting: invented the dictionary itself, L functions and representations as paired objects.
- **Public key cryptography** (Diffie, Hellman and RSA, 1976 and 1977), primary: invented trapdoor functions, easy one way and hard back.
- **Zero knowledge proofs** (Goldwasser, Micali and Rackoff, 1985), supporting: invented interactive proofs, knowledge without transfer, as the object.
- **Machine checked proof at research scale** (Gonthier and the Liquid Tensor team, 2005 and 2022), supporting: definitions became machine objects that a kernel can inspect.

## Physics instances

Instances from `COVERAGE-PHYSICS.md`, where this skill is the move the breakthrough used. These are not in the mathematics ledger in `DISCOVERIES.md`; they are the physics record of the same move. 11 instances.

- **Entropy** (Clausius, 1850 to 1865), primary: the quantity that can only move one way, found and named, and thermodynamics reorganized around it.
- **Statistical explanation of entropy** (Boltzmann, 1872 to 1877), primary: the count of microstates behind a macrostate made into the definition of the quantity.
- **Quantization of the radiation field** (Dirac, 1927), primary: the field itself promoted to an operator, a new kind of object, and quantum field theory starts.
- **Sobolev spaces** (Sobolev, 1935 to 1938), primary: weak solutions made first-class objects, so variational problems have something to converge to; see `foundations/sobolev-spaces.md`.
- **Distributions** (Schwartz, 1945), primary: the object physics was already using, invented rigorously; the mathematics entry is in `COVERAGE-MATH.md` section 6.
- **Faddeev-Popov ghosts** (Faddeev and Popov, 1967), primary: ghost fields invented so the path integral over gauge fields becomes countable.
- **Dirac monopole** (Dirac, 1931), primary: an object invented whose consistency condition, an unobservable string, forces charge to be quantized.
- **Non-abelian monopoles** ('t Hooft and Polyakov, 1974), primary: the finite-energy object the topology of the vacuum forces to exist, built explicitly.
- **Instantons** (Belavin, Polyakov, Schwarz, Tyupkin, 1975), primary: the finite-action object that minimizes the action inside one topological sector of the gauge field.
- **Cooper pairs and BCS theory** (Bardeen, Cooper, Schrieffer, 1957), primary: electrons bound into a new object, the pair, which carries the supercurrent.
- **Inflation** (Guth, 1981), primary: a new early-universe phase, a field and its dynamics, added to set the initial conditions the old picture could not explain.

## Pattern across instances
Every instance starts with a law failing: factoring, differentiating, pointing inside a space. Practitioners are already using a fiction that repairs the law informally. The invariant core: the discoverer gives the fiction a definition built from old objects, a wish list of laws it must obey, and a smallest computable example. Surface form changes by domain: ideals as sets of numbers, distributions as functionals, groups as symmetry sets. The test never changes: previously blocked work must run in its natural form using the new object.

## Common ways the move goes flat
- Defining an object that restates the problem: "call a good number one for which the theorem holds." The wish list must be checkable without the theorem.
- An object defined so broadly that nothing can be computed with it.
- Skipping the blocked argument test: the object is elegant, and the work it was invented to repair still does not run.
