# Coverage Map: Mathematics, the Contract

This map is a contract, not a reading list. Every foundational domain of mathematics appears here, and every landmark breakthrough in each domain appears as an entry. Each entry names the discovery move that breakthrough used. Where that move is one of the 12 full skills, status is `full`. Where it is not, status is `queued` and the entry names the closest existing full skill, so an agent always has something runnable today.

Grouping rule: discoveries that use the same underlying move are grouped under one skill, with each discovery as an instance of that move. The number of skills is therefore smaller than the number of discoveries, on purpose. The pattern across instances is stated in each skill file's Pattern section.

Coverage is counted at the end of this file and in the v1 report: domains covered, breakthroughs mapped, full skills, queued entries.

Columns: breakthrough | who and when | move it used | status | closest full skill

## 1. Logic and foundations

| breakthrough | who and when | move | status | closest skill |
|---|---|---|---|---|
| Axiomatic deduction from stated postulates | Euclid, about 300 BCE | state assumptions, vary one to test it | full | vary-a-sacred-assumption |
| Infinitude of primes | Euclid, about 300 BCE | assume the opposite world and build its flagship object | full | contradiction-as-exploration |
| Formal symbolic logic | Frege, 1879 | invent a notation where reasoning itself is visible | full | invent-a-representation |
| Russell's paradox breaks naive set theory | Russell, 1901 | find the object the system cannot handle | full | diagonal-invention |
| Incompleteness theorems | Godel, 1931 | build a statement that escapes the system | full | diagonal-invention |
| Independence of the continuum hypothesis | Godel, 1940; Cohen, 1963 | build models where the statement differs | full | vary-a-sacred-assumption |
| Forcing as a general independence method | Cohen, 1963 | construct a model with prescribed truths | queued | vary-a-sacred-assumption |
| Reverse mathematics: calibrating axiom strength | Friedman, Simpson, 1970s | vary axioms and record what each theorem needs | queued | vary-a-sacred-assumption |
| Machine checked proof at research scale | Gonthier, 2005; Lean Liquid Tensor team, 2022 | restate a field in a checkable representation | full | invent-a-representation |
| Univalent foundations | Voevodsky, 2006 onward | transfer homotopy intuition into logic | full | analogy-transfer |

## 2. Set theory

| breakthrough | who and when | move | status | closest skill |
|---|---|---|---|---|
| Comparing infinite sets by bijection | Cantor, 1874 | define sameness by a pairing structure | full | invent-a-new-object |
| Diagonal argument, reals uncountable | Cantor, 1891 | build the escaping object | full | diagonal-invention |
| Cardinal and ordinal numbers | Cantor, 1883 to 1897 | invent objects for sizes and order types | full | invent-a-new-object |
| Well-ordering and the axiom of choice debate | Zermelo, 1904 | make a hidden assumption explicit and vary it | full | vary-a-sacred-assumption |
| Banach-Tarski paradox | Banach and Tarski, 1924 | explore the assumed world until it shows its strangest object | full | contradiction-as-exploration |
| Large cardinals and inner models | Godel, 1938; many after | invent a hierarchy of stronger objects | queued | invent-a-new-object |

## 3. Arithmetic and number theory

| breakthrough | who and when | move | status | closest skill |
|---|---|---|---|---|
| Euclidean algorithm | Euclid, about 300 BCE | replace a pair by a smaller pair with the same invariant | full | invariance-hunting |
| Infinite descent | Fermat, 17th century | smallest counterexample, pushed down forever | full | extremal-play |
| Modular arithmetic as a system | Gauss, 1801 | invent a representation where equality means same remainder | full | invent-a-representation |
| Quadratic reciprocity | Gauss, 1796 | find the pairing symmetry between two primes | full | invariance-hunting |
| Unique factorization fails, ideals invented | Kummer, 1840s; Dedekind, 1871 | invent the missing object | full | invent-a-new-object |
| Zeta function links primes to analysis | Riemann, 1859 | unify two fields through one function | full | unify-two-fields |
| Prime number theorem | Hadamard and de la Vallee Poussin, 1896 | transfer analytic control into counting | full | analogy-transfer |
| Local-global principle | Hasse, 1920s | check every local world, then ask what glues them | queued | small-cases-pattern-hunting |
| Transcendence of e and pi | Hermite, 1873; Lindemann, 1882 | build an integer that must be both zero and nonzero sized | full | contradiction-as-exploration |
| Fermat's Last Theorem via modularity | Wiles, 1994 to 1995 | unify elliptic curves with modular forms | full | unify-two-fields |

## 4. Algebra

| breakthrough | who and when | move | status | closest skill |
|---|---|---|---|---|
| Impossibility of solving the general quintic by radicals | Abel, 1824; Ruffini, 1799 | hunt the invariant that radicals preserve | full | invariance-hunting |
| Group concept from equation symmetry | Galois, 1830 to 1832 | invent the object that captures symmetry | full | invent-a-new-object |
| Quaternions | Hamilton, 1843 | transfer complex numbers up a dimension, drop commutativity | full | analogy-transfer |
| Abstract algebra: structures as objects | Noether, 1920s | define the object by its laws, not its elements | full | invent-a-new-object |
| Linear algebra as a standalone subject | Grassmann, 1844; Peano, 1888 | invent a representation for magnitude with direction | full | invent-a-representation |
| Representation theory | Frobenius, 1896 | translate a group into matrices where it can be computed | full | analogy-transfer |
| Category theory | Eilenberg and Mac Lane, 1945 | define sameness by maps and transfer whole theories by functors | full | unify-two-fields |
| Schemes and modern algebraic geometry foundations | Grothendieck, 1960s | rebuild the objects so the blocked arguments run | full | invent-a-new-object |

## 5. Geometry

| breakthrough | who and when | move | status | closest skill |
|---|---|---|---|---|
| Analytic geometry | Descartes, 1637 | invent coordinates, geometry becomes algebra | full | invent-a-representation |
| Non-Euclidean geometry | Lobachevsky, 1829; Bolyai, 1832 | vary the sacred postulate | full | vary-a-sacred-assumption |
| Projective duality | Poncelet, 1822 | swap points and lines, transfer every theorem | full | analogy-transfer |
| Erlangen Program | Klein, 1872 | classify by what transformations leave unchanged | full | invariance-hunting |
| Theorema Egregium, intrinsic curvature | Gauss, 1827 | find the quantity measurable from inside the surface | full | invariance-hunting |
| Riemannian geometry | Riemann, 1854 | vary the metric assumption, invent the general space | full | vary-a-sacred-assumption |
| Sylvester-Gallai theorem | Sylvester, 1893 problem; Gallai, Kelly proofs, 1940s | play the smallest distance pair | full | extremal-play |
| Fractal geometry and Hausdorff dimension | Hausdorff, 1918; Mandelbrot, 1975 | invent an object for dimensions between integers | full | invent-a-new-object |
| Connections on fiber bundles: how to compare fibers at different points | Ehresmann, 1950; Kobayashi and Nomizu, 1963 systematization | invent the rule, parallel transport along a path, that says how a fiber is carried from point to point; the curvature of the rule is the field. Foundation entry: the geometry every gauge field lives in, see `foundations/connections-on-fiber-bundles.md` | full | invent-a-representation |

## 6. Analysis

| breakthrough | who and when | move | status | closest skill |
|---|---|---|---|---|
| Calculus, independently twice | Newton, 1665 to 1666; Leibniz, 1675 | invent notation for change, Leibniz's version made it computable | full | invent-a-representation |
| Basel problem, sum of inverse squares | Euler, 1734 | compute numerically, recognize pi squared over 6 | full | small-cases-pattern-hunting |
| Rigorous limits, epsilon and delta | Cauchy, 1821; Weierstrass, 1860s | define the object the intuition was using | full | invent-a-new-object |
| Fourier series | Fourier, 1822 | represent any function as a sum of waves | full | invent-a-representation |
| Continuous nowhere differentiable function | Weierstrass, 1872 | build the object intuition said could not exist | full | anomaly-hunting |
| Lebesgue integration | Lebesgue, 1902 | invent the object that repairs Riemann integration's failures | full | invent-a-new-object |
| Functional analysis: functions as points | Banach, 1922; Hilbert, earlier | transfer geometry into function spaces | full | analogy-transfer |
| Distributions | Schwartz, 1945 | invent the object physics was already using | full | invent-a-new-object |
| Sobolev spaces: weak solutions become first-class objects | Sobolev, 1935 to 1938 | widen what counts as a solution until the variational problem has one, then read the regularity back off the weak solution | full | invent-a-new-object |
| Fixed point theorems | Brouwer, 1911; Banach, 1922 | find what a transformation must leave still | full | invariance-hunting |

## 7. Topology

| breakthrough | who and when | move | status | closest skill |
|---|---|---|---|---|
| Euler characteristic | Euler, 1758 | hunt the count that deformation cannot change | full | invariance-hunting |
| Konigsberg bridges, graph theory begins | Euler, 1736 | strip a problem to its structure and redraw it | full | invent-a-representation |
| Analysis Situs, algebraic topology founded | Poincare, 1895 | translate shapes into algebra that can be computed | full | unify-two-fields |
| Brouwer's fixed point and degree theory | Brouwer, 1911 | extremal and invariance arguments on continuous maps | full | invariance-hunting |
| Homology and cohomology theories | Eilenberg and Steenrod, 1945 axiomatization | state the laws the invariant must obey, then build to the laws | queued | invariance-hunting |
| Poincare conjecture proved by Ricci flow | Perelman, 2002 to 2003 | let the object flow to its extreme, canonical form | full | extremal-play |

## 8. Combinatorics

| breakthrough | who and when | move | status | closest skill |
|---|---|---|---|---|
| Handshaking lemma | Euler, 1736 | count the same pairs from both ends | queued | double counting is queued as its own skill, closest full is invariance-hunting |
| Partition identities by generating functions | Euler, 1748 | encode the whole count in one product | full | invent-a-representation |
| Pigeonhole principle as an existence engine | Dirichlet, 1834 | worst case forces a collision | full | extremal-play |
| Ramsey theory | Ramsey, 1930 | in the extreme of size, order is unavoidable | full | extremal-play |
| Probabilistic method | Erdos, 1947 | show a random object works, so one exists | queued | small-cases-pattern-hunting |
| Turan's theorem, extremal graph theory | Turan, 1941 | find the largest structure avoiding a pattern | full | extremal-play |
| Szemeredi's theorem on arithmetic progressions | Szemeredi, 1975 | split structure from randomness and hunt each | queued | anomaly-hunting |
| Generatingfunctionology systematized | Wilf, 1990 | make one representation the default tool of a field | full | invent-a-representation |

## 9. Probability

| breakthrough | who and when | move | status | closest skill |
|---|---|---|---|---|
| Expectation from the problem of points | Pascal and Fermat, 1654 | invent the fair-division object: expected value | full | invent-a-new-object |
| Law of large numbers | Bernoulli, 1713 | averages stabilize, proved from small case behavior at scale | full | small-cases-pattern-hunting |
| Central limit theorem | de Moivre, 1738; Laplace, 1810 | one shape appears at the extreme of aggregation | full | extremal-play |
| Probability axiomatized as measure | Kolmogorov, 1933 | unify probability with measure theory | full | unify-two-fields |
| Random graphs and thresholds | Erdos and Renyi, 1959 to 1960 | play with the random object itself as the example | full | small-cases-pattern-hunting |
| Martingales as a general tool | Doob, 1940s to 1953 | find the quantity whose expected value never changes | full | invariance-hunting |
| Percolation and critical thresholds | Broadbent and Hammersley, 1957 | vary the parameter until behavior flips, then study the flip point | full | vary-a-sacred-assumption |

## 10. Computation

| breakthrough | who and when | move | status | closest skill |
|---|---|---|---|---|
| Computability and the halting problem | Turing, 1936; Church, 1936 | build the machine that defeats the decider | full | diagonal-invention |
| Godel numbering, programs as numbers | Godel, 1931 | encode a system inside itself | full | invent-a-representation |
| Information theory | Shannon, 1948 | unify communication with probability through entropy | full | unify-two-fields |
| Complexity classes and NP-completeness | Cook, 1971; Karp, 1972 | transfer hardness between problems by reduction | full | analogy-transfer |
| Public key cryptography | Diffie and Hellman, 1976; RSA, 1977 | invent an object easy one way, hard back | full | invent-a-new-object |
| Zero knowledge proofs | Goldwasser, Micali, Rackoff, 1985 | thought experiment about what a verifier learns | full | thought-experiment |
| Quantum factoring | Shor, 1994 | transfer factoring into period finding in a new representation | full | invent-a-representation |

## 11. Bridges between domains

Bridges are where several of the largest breakthroughs live, so they are coverage entries in their own right, not leftovers.

| bridge and breakthrough | who and when | move | status | closest skill |
|---|---|---|---|---|
| Analytic number theory: zeta function and prime distribution | Riemann, 1859; Hadamard, 1896 | unify analysis with arithmetic | full | unify-two-fields |
| Algebraic geometry: schemes unite number theory and geometry | Grothendieck, 1960s | invent the shared object both fields needed | full | unify-two-fields |
| Algebraic topology: homology unites geometry with algebra | Poincare, 1895; Eilenberg and Steenrod, 1945 | translate shape into algebra | full | unify-two-fields |
| Geometric group theory: groups studied as spaces | Gromov, 1980s | transfer geometry wholesale into algebra | full | analogy-transfer |
| Langlands program: a dictionary between number theory and harmonic analysis | Langlands, 1967 letter | build the dictionary and conjecture the translations | full | analogy-transfer |
| Mirror symmetry: string physics predicts enumerative geometry | Candelas et al., 1991 | transfer a computation across an unexpected duality | full | analogy-transfer |
| Tropical geometry: algebra over a semifield shadows classical geometry | Viro, 1980s; Mikhalkin, 2000s | vary the arithmetic itself, keep the structure | full | vary-a-sacred-assumption |
| Probabilistic combinatorics: randomness as a proof and object source | Erdos, 1947 onward | treat the random object as the canonical example | queued | small-cases-pattern-hunting |
| Index theorem: an analytic count equals a topological count | Atiyah and Singer, 1963 | unify analysis with topology: the analytic index of an elliptic operator, solutions counted with signs, equals its topological index, computable from the geometry of the bundle | full | unify-two-fields |

## Coverage count for this map

- Domains covered: 10 domains plus bridges, counted as 11 sections.
- Breakthroughs mapped: 90, counted from the tables above (81 map to a full skill, 9 are queued). The three entries added after v1 are Sobolev spaces (section 6), connections on fiber bundles (section 5), and the Atiyah-Singer index theorem (section 11), added because the Yang-Mills chain in `COVERAGE-PHYSICS.md` exposed them as mathematics gaps.
- Full skills: 12.
- Queued entries: 9 rows marked queued above, including double counting and the probabilistic method as standalone skills named inside combinatorics rows. Each queued row still names its move and its closest full skill, per the contract.
