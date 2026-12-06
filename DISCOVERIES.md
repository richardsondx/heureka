# Discoveries Ledger: Which Skills Made Which Discovery

This file is the historical relevance layer of the repo. Each entry names a specific discovery, who made it and when, the problem they faced, and the exact sequence of discovery skills that produced it, in the order they ran. The primary skill is the decisive move. Supporting skills are the moves that fed it or finished it, each with one line on what it contributed.

A sequence matters more than a label. Most discoveries in this ledger ran two or three moves in a row, and the order repeats across fields and centuries. Those repeats are mined in `SEQUENCES.md` and used by `PARENT-HUB.md`.

## How to read an entry

- Sequence steps are numbered in the order they ran. Step text says what that skill contributed to this discovery, not what the skill means in general.

- Multi-fit: where a discovery genuinely fits three or more skills about equally, the entry is marked multi-fit instead of forcing one clean primary. The primary named is still the best single label, but the mark is honest: the grouping is soft there. This follows the grouping warning in `panel/opus-challenger.md`: if many discoveries fit most labels, the labels carry little information, so the multi-fit count is a measure of how sharp the grouping really is.

## Counts

- Discoveries ledgered: 87
- With a full sequence (2 or more distinct skills): 87
- Single skill only: 0
- Marked multi-fit: 24 of 87


## Logic and foundations

### Axiomatic deduction from stated postulates
- Discoverer: Euclid
- Year: about 300 BCE
- Field: Logic and foundations
- Problem faced: Geometry rested on unstated intuition, no shared starting points
- Primary skill: vary-a-sacred-assumption
- Sequence:
  1. **vary-a-sacred-assumption**: stated the postulates so every later step could be checked against them
  2. **invariance-hunting**: separated what proof steps preserve from what they change
- Outcome: Axioms become the shared object of geometry for 2000 years

### Infinitude of primes
- Discoverer: Euclid
- Year: about 300 BCE
- Field: Logic and foundations
- Problem faced: Could primes run out, leaving a largest prime?
- Primary skill: contradiction-as-exploration
- Sequence:
  1. **contradiction-as-exploration**: assumed a finite list of all primes and lived in that world
  2. **invent-a-new-object**: built the product of the list plus one, an object the list cannot contain
  3. **invariance-hunting**: the new number's prime factors escape every member of the list
- Outcome: Primes are infinite, the first great proof by building in the negated world

### Formal symbolic logic
- Discoverer: Frege
- Year: 1879
- Field: Logic and foundations
- Problem faced: Reasoning in words hid quantifier structure, so valid and invalid arguments looked alike
- Primary skill: invent-a-representation
- Sequence:
  1. **invent-a-representation**: invented a two dimensional notation where quantifiers and functions are visible
  2. **invent-a-new-object**: treated concepts as functions, a new object for logic to compute with
- Outcome: Begriffsschrift founds modern symbolic logic

### Russell's paradox breaks naive set theory
- Discoverer: Russell
- Year: 1901
- Field: Logic and foundations
- Problem faced: Naive set theory allowed any property to define a set, with no warning of failure
- Primary skill: diagonal-invention
- Sequence:
  1. **anomaly-hunting**: took the self referential case seriously instead of treating it as a joke
  2. **diagonal-invention**: built the set of all sets not containing themselves, the object the system cannot classify
  3. **contradiction-as-exploration**: the object is in the set exactly when it is not, collapsing the naive system
- Outcome: Naive comprehension falls, axiomatic set theory becomes necessary

### Incompleteness theorems
- Discoverer: Godel
- Year: 1931
- Field: Logic and foundations
- Problem faced: Hilbert's program wanted one system that proves all arithmetic truth and its own consistency
- Primary skill: diagonal-invention
- Sequence:
  1. **invent-a-representation**: numbered statements and proofs so the system could talk about itself
  2. **diagonal-invention**: built a statement that says of itself that it is unprovable
  3. **contradiction-as-exploration**: if the system proves it the system is inconsistent, so truth outruns proof
- Outcome: Incompleteness theorems, limits of formal systems become a theorem
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Independence of the continuum hypothesis
- Discoverer: Godel and Cohen
- Year: 1940 and 1963
- Field: Logic and foundations
- Problem faced: Is the continuum hypothesis forced by the standard axioms of set theory?
- Primary skill: vary-a-sacred-assumption
- Sequence:
  1. **vary-a-sacred-assumption**: treated the axioms as variable and built models where the statement differs
  2. **invent-a-new-object**: Godel's constructible universe and Cohen's forcing models are the two new objects
  3. **analogy-transfer**: model building methods travel from logic into set theory practice
- Outcome: Continuum hypothesis is independent of ZFC
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Forcing as a general independence method
- Discoverer: Cohen
- Year: 1963
- Field: Logic and foundations
- Problem faced: Independence results were one off tricks, no general method existed
- Primary skill: vary-a-sacred-assumption
- Sequence:
  1. **invent-a-new-object**: invented forcing conditions, partial information that decides new truths
  2. **vary-a-sacred-assumption**: varied the model by adding a generic object the old model cannot see
  3. **analogy-transfer**: the method transfers to dozens of other independence questions
- Outcome: Forcing becomes the standard independence engine

### Reverse mathematics: calibrating axiom strength
- Discoverer: Friedman and Simpson
- Year: 1970s
- Field: Logic and foundations
- Problem faced: Theorems were proved from strong axioms with no record of how much strength each one needs
- Primary skill: vary-a-sacred-assumption
- Sequence:
  1. **vary-a-sacred-assumption**: varied axiom strength downward system by system
  2. **small-cases-pattern-hunting**: tested each theorem against a ladder of weak base systems
  3. **invariance-hunting**: found the exact axiom level each theorem is equivalent to
- Outcome: Reverse mathematics, a calibration map for ordinary theorems

### Machine checked proof at research scale
- Discoverer: Gonthier and the Liquid Tensor team
- Year: 2005 and 2022
- Field: Logic and foundations
- Problem faced: Research proofs were too long for any human to check every step
- Primary skill: invent-a-representation
- Sequence:
  1. **invent-a-representation**: restated whole fields in a proof assistant representation
  2. **invent-a-new-object**: definitions became machine objects that a kernel can inspect
  3. **small-cases-pattern-hunting**: small lemmas checked one by one at machine scale
- Outcome: Four colour theorem and Liquid Tensor Experiment verified by machine

### Univalent foundations
- Discoverer: Voevodsky
- Year: 2006 onward
- Field: Logic and foundations
- Problem faced: Type theory and homotopy theory used similar structures under different names
- Primary skill: analogy-transfer
- Sequence:
  1. **analogy-transfer**: imported homotopy intuition into the foundations of logic
  2. **invent-a-representation**: identity became a path, a representation where equality has structure
  3. **unify-two-fields**: type theory and homotopy theory merge into univalent foundations
- Outcome: Homotopy type theory, equality itself gains levels
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only


## Set theory

### Comparing infinite sets by bijection
- Discoverer: Cantor
- Year: 1874
- Field: Set theory
- Problem faced: Infinity was one vague size, infinite sets could not be compared
- Primary skill: invent-a-new-object
- Sequence:
  1. **invent-a-representation**: defined sameness of size by bijection, a pairing representation
  2. **invent-a-new-object**: cardinality itself becomes the new object of study
  3. **small-cases-pattern-hunting**: first small comparisons, rationals against naturals, show the definition works
- Outcome: Infinite sets become comparable, set theory begins
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Diagonal argument, reals uncountable
- Discoverer: Cantor
- Year: 1891
- Field: Set theory
- Problem faced: Could the reals be listed like the naturals, one by one?
- Primary skill: diagonal-invention
- Sequence:
  1. **contradiction-as-exploration**: assumed a complete list of reals exists
  2. **diagonal-invention**: built a real whose digits differ from every listed real in turn
  3. **invent-a-new-object**: the escaping real is a new object no list can contain
- Outcome: Reals are uncountable, infinities come in sizes

### Cardinal and ordinal numbers
- Discoverer: Cantor
- Year: 1883 to 1897
- Field: Set theory
- Problem faced: Sizes and order types of infinite sets had no names and no arithmetic
- Primary skill: invent-a-new-object
- Sequence:
  1. **invent-a-new-object**: invented cardinal and ordinal numbers as objects
  2. **invent-a-representation**: transfinite notation made infinite order computable
  3. **small-cases-pattern-hunting**: worked the first examples, well ordered sets, to calibrate the objects
- Outcome: Transfinite arithmetic becomes a field

### Well-ordering and the axiom of choice debate
- Discoverer: Zermelo
- Year: 1904
- Field: Set theory
- Problem faced: Every set can be well ordered was used in proofs but never stated as an assumption
- Primary skill: vary-a-sacred-assumption
- Sequence:
  1. **anomaly-hunting**: noticed proofs quietly used a choice no axiom supplied
  2. **vary-a-sacred-assumption**: stated the axiom of choice openly and varied its presence
  3. **contradiction-as-exploration**: explored what follows with it and what fails without it
- Outcome: Axiom of choice becomes explicit, well ordering theorem proved

### Banach-Tarski paradox
- Discoverer: Banach and Tarski
- Year: 1924
- Field: Set theory
- Problem faced: Does the axiom of choice have consequences nobody would accept?
- Primary skill: contradiction-as-exploration
- Sequence:
  1. **vary-a-sacred-assumption**: accepted choice fully instead of hedging it
  2. **contradiction-as-exploration**: lived in that world and built its strangest object, one ball reassembled into two
  3. **invent-a-new-object**: the pieces are non measurable sets, new objects measure theory must handle
- Outcome: Banach-Tarski paradox maps the true cost of choice

### Large cardinals and inner models
- Discoverer: Godel and many after
- Year: 1938 onward
- Field: Set theory
- Problem faced: How strong can set theory get before it breaks?
- Primary skill: invent-a-new-object
- Sequence:
  1. **invent-a-new-object**: invented large cardinals, stronger infinities as new objects
  2. **vary-a-sacred-assumption**: varied consistency strength upward level by level
  3. **invent-a-representation**: inner models gave the hierarchy a representation that can be compared
- Outcome: Consistency strength becomes a calibrated scale for theories


## Arithmetic and number theory

### Euclidean algorithm
- Discoverer: Euclid
- Year: about 300 BCE
- Field: Arithmetic and number theory
- Problem faced: Finding the greatest common divisor by repeated subtraction was slow and unproved
- Primary skill: invariance-hunting
- Sequence:
  1. **small-cases-pattern-hunting**: ran the process on small pairs and watched the remainder shrink
  2. **invariance-hunting**: saw the gcd is unchanged when a pair is replaced by pair and remainder
  3. **extremal-play**: each step strictly reduces the pair, so the process must stop
- Outcome: Euclidean algorithm, still in use, with a proof built in

### Infinite descent
- Discoverer: Fermat
- Year: 17th century
- Field: Arithmetic and number theory
- Problem faced: Equations like x to the 4th plus y to the 4th equals z to the 4th resisted direct attack
- Primary skill: extremal-play
- Sequence:
  1. **contradiction-as-exploration**: assumed a smallest solution exists
  2. **extremal-play**: played the smallest case until it produced a smaller one
  3. **invariance-hunting**: the descent preserves the equation's form while shrinking its size
- Outcome: Infinite descent becomes a standard number theory weapon

### Modular arithmetic as a system
- Discoverer: Gauss
- Year: 1801
- Field: Arithmetic and number theory
- Problem faced: Remainder arithmetic was a bag of tricks with no system
- Primary skill: invent-a-representation
- Sequence:
  1. **invent-a-representation**: invented congruence notation, equality up to a remainder
  2. **invent-a-new-object**: residue classes become objects with their own arithmetic
  3. **small-cases-pattern-hunting**: computed the first tables that showed the system working
- Outcome: Modular arithmetic becomes a system in Disquisitiones Arithmeticae

### Quadratic reciprocity
- Discoverer: Gauss
- Year: 1796
- Field: Arithmetic and number theory
- Problem faced: Which primes divide numbers of the form x squared minus p had no general rule
- Primary skill: invariance-hunting
- Sequence:
  1. **small-cases-pattern-hunting**: computed tables for small primes and spotted the symmetry
  2. **invariance-hunting**: found the pairing law linking p divides form for q with q divides form for p
  3. **analogy-transfer**: the symmetry transfers the hard prime case to the easier one
- Outcome: Quadratic reciprocity, the first deep reciprocity law

### Unique factorization fails, ideals invented
- Discoverer: Kummer and Dedekind
- Year: 1840s and 1871
- Field: Arithmetic and number theory
- Problem faced: Factorization is not unique in some number rings, blocking proofs including Fermat
- Primary skill: invent-a-new-object
- Sequence:
  1. **anomaly-hunting**: treated the failure of unique factorization as data, not as a dead end
  2. **invent-a-new-object**: invented ideals, the missing factors as objects
  3. **invariance-hunting**: unique factorization returns at the level of ideals
- Outcome: Algebraic number theory is born around the invented object

### Zeta function links primes to analysis
- Discoverer: Riemann
- Year: 1859
- Field: Arithmetic and number theory
- Problem faced: The distribution of primes had no handle from inside arithmetic
- Primary skill: unify-two-fields
- Sequence:
  1. **analogy-transfer**: imported complex analysis into the study of primes
  2. **unify-two-fields**: one function, zeta, becomes the shared object of analysis and arithmetic
  3. **invent-a-representation**: zeros of zeta in the complex plane become the representation of prime distribution
- Outcome: Analytic number theory, and the Riemann hypothesis as its open core
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Prime number theorem
- Discoverer: Hadamard and de la Vallee Poussin
- Year: 1896
- Field: Arithmetic and number theory
- Problem faced: The prime number theorem was stated but analysis had not yet delivered it
- Primary skill: analogy-transfer
- Sequence:
  1. **unify-two-fields**: used Riemann's zeta as the bridge object
  2. **analogy-transfer**: transferred analytic control, zeta has no zeros on the line real part 1, into counting primes
  3. **extremal-play**: pushed the zero free region to its extreme to extract the count
- Outcome: Prime number theorem proved

### Local-global principle
- Discoverer: Hasse
- Year: 1920s
- Field: Arithmetic and number theory
- Problem faced: An equation may have solutions in every completion yet none in the rationals
- Primary skill: small-cases-pattern-hunting
- Sequence:
  1. **small-cases-pattern-hunting**: checked the small local cases, solutions modulo primes and in p adic numbers
  2. **anomaly-hunting**: the failures, cases with local solutions everywhere and no global one, were filed as the real phenomenon
  3. **unify-two-fields**: local and global became two views of one problem
- Outcome: Local-global principle, and its counterexamples define a research field

### Transcendence of e and pi
- Discoverer: Hermite and Lindemann
- Year: 1873 and 1882
- Field: Arithmetic and number theory
- Problem faced: Are e and pi roots of any rational polynomial, or not?
- Primary skill: contradiction-as-exploration
- Sequence:
  1. **contradiction-as-exploration**: assumed e is algebraic and built the world that follows
  2. **invent-a-new-object**: constructed an integer forced to sit strictly between 0 and 1 in size
  3. **invariance-hunting**: the size invariant cannot be both an integer and that small, so the world collapses
- Outcome: e and pi are transcendental, squaring the circle is impossible

### Fermat's Last Theorem via modularity
- Discoverer: Wiles
- Year: 1994 to 1995
- Field: Arithmetic and number theory
- Problem faced: Fermat's Last Theorem stood for 350 years with no route from inside number theory
- Primary skill: unify-two-fields
- Sequence:
  1. **anomaly-hunting**: took Frey's curve seriously, an elliptic curve that should not exist if Fermat fails
  2. **unify-two-fields**: merged elliptic curves with modular forms through the modularity theorem
  3. **analogy-transfer**: methods from the modular world supplied the proof the curve world lacked
- Outcome: A special case of modularity, and Fermat's Last Theorem with it
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only


## Algebra

### Impossibility of solving the general quintic by radicals
- Discoverer: Abel and Ruffini
- Year: 1799 and 1824
- Field: Algebra
- Problem faced: Two centuries of trying to solve the general quintic by radicals had produced nothing
- Primary skill: invariance-hunting
- Sequence:
  1. **invariance-hunting**: hunted what radicals preserve, the structure of nested root expressions
  2. **extremal-play**: pushed to the general equation, where no special form can rescue the search
  3. **contradiction-as-exploration**: the preserved structure cannot reach a general quintic's roots, so the search itself is impossible
- Outcome: Quintic is unsolvable by radicals, impossibility becomes provable

### Group concept from equation symmetry
- Discoverer: Galois
- Year: 1830 to 1832
- Field: Algebra
- Problem faced: Which equations can be solved by radicals had no criterion, only recipes
- Primary skill: invent-a-new-object
- Sequence:
  1. **analogy-transfer**: imported permutation thinking into equations
  2. **invent-a-new-object**: invented the group of an equation, symmetry as an object
  3. **invariance-hunting**: solvability became a property, a chain of subgroups, that the object either has or lacks
- Outcome: Galois theory, symmetry becomes algebra's central object
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Quaternions
- Discoverer: Hamilton
- Year: 1843
- Field: Algebra
- Problem faced: Complex numbers worked in 2 dimensions, a 3 dimensional version was demanded for years
- Primary skill: analogy-transfer
- Sequence:
  1. **analogy-transfer**: transferred complex arithmetic up a dimension
  2. **vary-a-sacred-assumption**: dropped commutativity, the sacred law blocking the construction
  3. **invent-a-new-object**: quaternions, a 4 dimensional object, are carved on the bridge as the answer
- Outcome: Quaternions found, noncommutative algebra begins
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Abstract algebra: structures as objects
- Discoverer: Noether
- Year: 1920s
- Field: Algebra
- Problem faced: Algebra was a zoo of number systems, each with its own ad hoc arguments
- Primary skill: invent-a-new-object
- Sequence:
  1. **vary-a-sacred-assumption**: dropped the habit of defining objects by their elements
  2. **invent-a-new-object**: defined structures by their laws, rings and ideals as abstract objects
  3. **invariance-hunting**: ascending chain conditions on the new objects unified hundreds of arguments
- Outcome: Abstract algebra, the modern language of the subject

### Linear algebra as a standalone subject
- Discoverer: Grassmann and Peano
- Year: 1844 and 1888
- Field: Algebra
- Problem faced: Magnitude with direction was handled case by case in coordinates
- Primary skill: invent-a-representation
- Sequence:
  1. **invent-a-representation**: invented a representation for directed magnitude independent of coordinates
  2. **invent-a-new-object**: vectors and vector spaces become objects with axioms
  3. **analogy-transfer**: geometry's intuition transfers into the new algebraic setting
- Outcome: Linear algebra becomes a standalone subject

### Representation theory
- Discoverer: Frobenius
- Year: 1896
- Field: Algebra
- Problem faced: Groups were abstract, hard to compute with directly
- Primary skill: analogy-transfer
- Sequence:
  1. **analogy-transfer**: translated groups into matrices, a field where computation is routine
  2. **invent-a-representation**: characters became the readable representation of a group
  3. **invariance-hunting**: orthogonality relations, the invariant pattern in character tables, did the classifying
- Outcome: Representation theory begins

### Category theory
- Discoverer: Eilenberg and Mac Lane
- Year: 1945
- Field: Algebra
- Problem faced: The same constructions kept reappearing in algebra and topology with different names
- Primary skill: unify-two-fields
- Sequence:
  1. **anomaly-hunting**: noticed the repeated constructions as the anomaly to explain
  2. **invent-a-new-object**: invented categories and functors as the objects that name the repetition
  3. **unify-two-fields**: whole theories now transfer between fields along functors
- Outcome: Category theory, a language for all of mathematics
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Schemes and modern algebraic geometry foundations
- Discoverer: Grothendieck
- Year: 1960s
- Field: Algebra
- Problem faced: Algebraic geometry's objects could not support the arguments the Weil conjectures needed
- Primary skill: invent-a-new-object
- Sequence:
  1. **vary-a-sacred-assumption**: dropped the assumption that a space is a set of points with functions on it
  2. **invent-a-new-object**: invented schemes, spaces built from rings, as the replacement object
  3. **unify-two-fields**: number theory and geometry now share one foundation
- Outcome: Schemes rebuild algebraic geometry, Weil conjectures become provable
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only


## Geometry

### Analytic geometry
- Discoverer: Descartes
- Year: 1637
- Field: Geometry
- Problem faced: Geometry and algebra were separate crafts, geometry stuck on constructions
- Primary skill: invent-a-representation
- Sequence:
  1. **unify-two-fields**: saw curves and equations as two views of one thing
  2. **invent-a-representation**: invented coordinates, the representation that makes the merger usable
  3. **analogy-transfer**: algebraic methods now solve geometric problems wholesale
- Outcome: Analytic geometry, the first great unification by representation
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Non-Euclidean geometry
- Discoverer: Lobachevsky and Bolyai
- Year: 1829 and 1832
- Field: Geometry
- Problem faced: The parallel postulate had resisted proof for 2000 years
- Primary skill: vary-a-sacred-assumption
- Sequence:
  1. **vary-a-sacred-assumption**: replaced the postulate with its opposite and built the world that follows
  2. **invent-a-new-object**: hyperbolic geometry's objects, its triangles and parallels, are the new world's contents
  3. **contradiction-as-exploration**: no contradiction arrived, so the postulate was a choice all along
- Outcome: Non-Euclidean geometry, geometry becomes plural

### Projective duality
- Discoverer: Poncelet
- Year: 1822
- Field: Geometry
- Problem faced: Projective theorems came in pairs that were proved twice, once for points and once for lines
- Primary skill: analogy-transfer
- Sequence:
  1. **invariance-hunting**: spotted the invariant pattern, every theorem survives swapping point and line
  2. **analogy-transfer**: built the duality dictionary and transferred every theorem across it
  3. **small-cases-pattern-hunting**: checked the dictionary on the first configuration theorems
- Outcome: Projective duality halves the work and doubles the theorems

### Erlangen Program
- Discoverer: Klein
- Year: 1872
- Field: Geometry
- Problem faced: Geometries were multiplying with no way to say how they relate
- Primary skill: invariance-hunting
- Sequence:
  1. **invent-a-new-object**: took transformation groups as the defining object of a geometry
  2. **invariance-hunting**: classified each geometry by what its transformations leave unchanged
  3. **unify-two-fields**: geometry and group theory merge into one classification scheme
- Outcome: Erlangen Program, geometries become a family tree

### Theorema Egregium, intrinsic curvature
- Discoverer: Gauss
- Year: 1827
- Field: Geometry
- Problem faced: Curvature seemed to need the surface sitting in space to be defined
- Primary skill: invariance-hunting
- Sequence:
  1. **small-cases-pattern-hunting**: computed curvature for surfaces he could measure from inside
  2. **invariance-hunting**: found curvature is intrinsic, unchanged by bending without stretching
  3. **analogy-transfer**: the inside view transfers to Riemann's general spaces later
- Outcome: Theorema Egregium, curvature lives inside the surface

### Riemannian geometry
- Discoverer: Riemann
- Year: 1854
- Field: Geometry
- Problem faced: Geometry assumed one metric and flat space as the default
- Primary skill: vary-a-sacred-assumption
- Sequence:
  1. **vary-a-sacred-assumption**: varied the metric itself, letting distance be defined locally and generally
  2. **invent-a-new-object**: invented the Riemannian manifold, the general space as an object
  3. **invent-a-representation**: the metric tensor became the representation that makes the space computable
- Outcome: Riemannian geometry, later the language of general relativity
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Sylvester-Gallai theorem
- Discoverer: Sylvester, Gallai and Kelly
- Year: 1893 and 1940s
- Field: Geometry
- Problem faced: Finitely many points not all on one line, must some line hold exactly two?
- Primary skill: extremal-play
- Sequence:
  1. **extremal-play**: played the extreme configuration, the point and line at smallest positive distance
  2. **invariance-hunting**: that minimal pair cannot have a third point on its line without shrinking the distance
  3. **contradiction-as-exploration**: assuming every line has a third point collapses against the minimal pair
- Outcome: Sylvester-Gallai theorem proved by the minimal counterexample instinct

### Fractal geometry and Hausdorff dimension
- Discoverer: Hausdorff and Mandelbrot
- Year: 1918 and 1975
- Field: Geometry
- Problem faced: Rough shapes, coasts and clouds, had dimension 1 or 2 and nothing between
- Primary skill: invent-a-new-object
- Sequence:
  1. **anomaly-hunting**: took rough shapes seriously instead of smoothing them away
  2. **invent-a-new-object**: invented fractional dimension as the object that measures roughness
  3. **small-cases-pattern-hunting**: computed dimensions of the first rough examples, Cantor set and coastlines
- Outcome: Fractal geometry becomes a subject


## Analysis

### Calculus, independently twice
- Discoverer: Newton and Leibniz
- Year: 1665 to 1675
- Field: Analysis
- Problem faced: Rates of change and areas were separate geometric problems
- Primary skill: invent-a-representation
- Sequence:
  1. **unify-two-fields**: saw tangents and areas as inverse views of one process
  2. **invent-a-representation**: Leibniz invented notation, dy over dx and the integral sign, that made the process computable
  3. **small-cases-pattern-hunting**: the notation let users compute small cases mechanically and find patterns
- Outcome: Calculus, and notation as the discovery engine
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Basel problem, sum of inverse squares
- Discoverer: Euler
- Year: 1734
- Field: Analysis
- Problem faced: The sum of inverse squares resisted every summation method for 90 years
- Primary skill: small-cases-pattern-hunting
- Sequence:
  1. **small-cases-pattern-hunting**: computed the sum numerically to many digits
  2. **anomaly-hunting**: recognized the value as pi squared over 6, a constant from a different world
  3. **analogy-transfer**: treated the sine function as an infinite polynomial and transferred its roots into the sum
- Outcome: Basel problem solved, pi squared over 6
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Rigorous limits, epsilon and delta
- Discoverer: Cauchy and Weierstrass
- Year: 1821 and 1860s
- Field: Analysis
- Problem faced: Calculus worked but limit had no definition anyone could check
- Primary skill: invent-a-new-object
- Sequence:
  1. **anomaly-hunting**: took the paradoxes of loose limit talk as the problem itself
  2. **invent-a-new-object**: invented epsilon and delta, the definition the intuition was using
  3. **invent-a-representation**: the definition became a representation every later proof could be written in
- Outcome: Rigorous analysis, limits become checkable

### Fourier series
- Discoverer: Fourier
- Year: 1822
- Field: Analysis
- Problem faced: Heat flow needed functions no formula could express
- Primary skill: invent-a-representation
- Sequence:
  1. **vary-a-sacred-assumption**: dropped the assumption that a function needs one formula
  2. **invent-a-representation**: represented functions as sums of waves, sines and cosines
  3. **small-cases-pattern-hunting**: computed coefficients on the first heat problems to show the representation works
- Outcome: Fourier series, functions gain a wave representation
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Continuous nowhere differentiable function
- Discoverer: Weierstrass
- Year: 1872
- Field: Analysis
- Problem faced: Everyone believed a continuous function must be smooth somewhere
- Primary skill: anomaly-hunting
- Sequence:
  1. **anomaly-hunting**: filed the belief itself as the anomaly, a claim with no proof
  2. **invent-a-new-object**: built the object intuition forbade, a function continuous everywhere and differentiable nowhere
  3. **contradiction-as-exploration**: the built object refutes the belief by existing
- Outcome: Continuous nowhere differentiable functions enter mathematics

### Lebesgue integration
- Discoverer: Lebesgue
- Year: 1902
- Field: Analysis
- Problem faced: Riemann integration failed on too many functions and limit exchanges
- Primary skill: invent-a-new-object
- Sequence:
  1. **anomaly-hunting**: collected the failures of Riemann integration as the design brief
  2. **invent-a-new-object**: invented measure based integration, slicing by value instead of by domain
  3. **invariance-hunting**: limit theorems, what the new integral preserves, became its strength
- Outcome: Lebesgue integration replaces Riemann's in advanced work

### Functional analysis: functions as points
- Discoverer: Banach and Hilbert
- Year: 1922 and earlier
- Field: Analysis
- Problem faced: Functions were things you compute, not points in a space you can move around
- Primary skill: analogy-transfer
- Sequence:
  1. **analogy-transfer**: transferred geometry, distance and angle, into spaces of functions
  2. **invent-a-new-object**: function spaces themselves become the objects, Banach spaces
  3. **invariance-hunting**: completeness, the invariant that makes the geometry work, names the key class
- Outcome: Functional analysis is founded
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Distributions
- Discoverer: Schwartz
- Year: 1945
- Field: Analysis
- Problem faced: Physicists used the Dirac delta, a function that is not a function, and got right answers
- Primary skill: invent-a-new-object
- Sequence:
  1. **anomaly-hunting**: took the physicists' successful fiction seriously
  2. **invent-a-new-object**: invented distributions, defined as functionals on test functions
  3. **invent-a-representation**: the delta gained a representation in which calculations are legal
- Outcome: Distribution theory, modern PDE gains its language

### Fixed point theorems
- Discoverer: Brouwer and Banach
- Year: 1911 and 1922
- Field: Analysis
- Problem faced: When must an equation of the form f of x equals x have a solution?
- Primary skill: invariance-hunting
- Sequence:
  1. **analogy-transfer**: transferred the question into topology and metric geometry
  2. **invariance-hunting**: found what a map must leave still, a fixed point, under contraction or continuity
  3. **extremal-play**: extremal and limiting arguments locate the still point
- Outcome: Fixed point theorems become universal tools


## Topology

### Euler characteristic
- Discoverer: Euler
- Year: 1758
- Field: Topology
- Problem faced: Polyhedra came in endless shapes with no common law
- Primary skill: invariance-hunting
- Sequence:
  1. **small-cases-pattern-hunting**: counted vertices, edges and faces for the small familiar solids
  2. **invariance-hunting**: found the count V minus E plus F never changes under deformation
  3. **analogy-transfer**: the invariant transfers across every polyhedron, so one law covers all
- Outcome: Euler characteristic, topology's first invariant

### Konigsberg bridges, graph theory begins
- Discoverer: Euler
- Year: 1736
- Field: Topology
- Problem faced: A walk crossing every bridge exactly once was a parlour puzzle with no method
- Primary skill: invent-a-representation
- Sequence:
  1. **anomaly-hunting**: stripped the puzzle of geography, keeping only connections
  2. **invent-a-representation**: redrew the city as vertices and edges, the graph representation
  3. **extremal-play**: counted odd degree vertices, the extreme feature that decides the walk
- Outcome: Graph theory begins

### Analysis Situs, algebraic topology founded
- Discoverer: Poincare
- Year: 1895
- Field: Topology
- Problem faced: Shapes could not be told apart by any computable test
- Primary skill: unify-two-fields
- Sequence:
  1. **analogy-transfer**: translated shapes into algebra, groups attached to spaces
  2. **unify-two-fields**: topology and algebra merge, each space gains algebraic invariants
  3. **invent-a-new-object**: the fundamental group becomes the new object that does the telling apart
- Outcome: Algebraic topology is founded

### Brouwer's fixed point and degree theory
- Discoverer: Brouwer
- Year: 1911
- Field: Topology
- Problem faced: Continuous maps of a disk seemed to have to fix a point, with no elementary proof
- Primary skill: invariance-hunting
- Sequence:
  1. **invariance-hunting**: hunted the invariant, degree, that a fixed point free map would have to violate
  2. **extremal-play**: pushed maps to the boundary, the extreme case where the invariant is visible
  3. **analogy-transfer**: algebraic degree theory transfers into topology
- Outcome: Fixed point and degree theory established

### Homology and cohomology theories
- Discoverer: Eilenberg and Steenrod
- Year: 1945
- Field: Topology
- Problem faced: Many homology theories existed, each built by hand, none clearly the same subject
- Primary skill: invariance-hunting
- Sequence:
  1. **vary-a-sacred-assumption**: stated the laws any homology theory must obey and varied the constructions against them
  2. **invariance-hunting**: the axioms isolate the invariant core every theory shares
  3. **invent-a-new-object**: homology becomes one object of study, not a family of recipes
- Outcome: Homology and cohomology axiomatized

### Poincare conjecture proved by Ricci flow
- Discoverer: Perelman
- Year: 2002 to 2003
- Field: Topology
- Problem faced: The Poincare conjecture resisted a century of direct attack
- Primary skill: extremal-play
- Sequence:
  1. **analogy-transfer**: imported Ricci flow, a heat like process from geometry and physics
  2. **extremal-play**: let the shape flow toward its extreme, canonical form, cutting singularities as they form
  3. **invariance-hunting**: tracked what the flow preserves, the invariants that survive surgery
- Outcome: Poincare conjecture proved
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only


## Combinatorics

### Handshaking lemma
- Discoverer: Euler
- Year: 1736
- Field: Combinatorics
- Problem faced: Counting handshakes or edge ends in a network had no general law
- Primary skill: invariance-hunting
- Sequence:
  1. **small-cases-pattern-hunting**: counted edge ends from the vertex side on small graphs
  2. **invariance-hunting**: counted the same total from the edge side and found the two counts must agree, an invariant of double counting
  3. **invent-a-representation**: the graph representation made the count stateable
- Outcome: Handshaking lemma, double counting enters as a method
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Partition identities by generating functions
- Discoverer: Euler
- Year: 1748
- Field: Combinatorics
- Problem faced: Partition identities were proved one at a time by hard counting
- Primary skill: invent-a-representation
- Sequence:
  1. **invent-a-representation**: encoded all partitions in one product, the generating function
  2. **small-cases-pattern-hunting**: expanded small cases to read identities off the encoding
  3. **analogy-transfer**: algebraic manipulation of the product now proves counting theorems
- Outcome: Generating functions become combinatorics' central representation

### Pigeonhole principle as an existence engine
- Discoverer: Dirichlet
- Year: 1834
- Field: Combinatorics
- Problem faced: Existence claims had no construction to point to
- Primary skill: extremal-play
- Sequence:
  1. **extremal-play**: played the worst case, more items than boxes, until a collision is forced
  2. **invariance-hunting**: the forced collision is an invariant of the counting, not of the arrangement
  3. **invent-a-new-object**: the pigeonhole principle becomes a named object, a reusable existence engine
- Outcome: Pigeonhole principle becomes a standard proof engine

### Ramsey theory
- Discoverer: Ramsey
- Year: 1930
- Field: Combinatorics
- Problem faced: Complete disorder at large scale seemed possible
- Primary skill: extremal-play
- Sequence:
  1. **extremal-play**: pushed size to the extreme and asked what structure is unavoidable
  2. **small-cases-pattern-hunting**: computed the first small Ramsey numbers by hand
  3. **invariance-hunting**: found the invariant, beyond a threshold size some pattern must appear
- Outcome: Ramsey theory, order inside unavoidable size

### Probabilistic method
- Discoverer: Erdos
- Year: 1947
- Field: Combinatorics
- Problem faced: Lower bounds for Ramsey numbers had no constructions to exhibit
- Primary skill: small-cases-pattern-hunting
- Sequence:
  1. **anomaly-hunting**: noticed explicit constructions kept failing while counting suggested existence
  2. **small-cases-pattern-hunting**: computed what a random coloring typically does, small case statistics at scale
  3. **extremal-play**: at the extreme, a random object beats every built one, so existence follows
- Outcome: Probabilistic method is born

### Turan's theorem, extremal graph theory
- Discoverer: Turan
- Year: 1941
- Field: Combinatorics
- Problem faced: How many edges can a graph have with no triangle hidden in it?
- Primary skill: extremal-play
- Sequence:
  1. **extremal-play**: played the extreme graph itself, the largest triangle free structure
  2. **small-cases-pattern-hunting**: built the candidate extremal graphs for small cases
  3. **invariance-hunting**: the balanced complete multipartite shape is the invariant form of the answer
- Outcome: Turan's theorem founds extremal graph theory

### Szemeredi's theorem on arithmetic progressions
- Discoverer: Szemeredi
- Year: 1975
- Field: Combinatorics
- Problem faced: Dense sets of integers were suspected to hide long arithmetic progressions
- Primary skill: anomaly-hunting
- Sequence:
  1. **anomaly-hunting**: split the set into structure and randomness and filed the interaction as the problem
  2. **small-cases-pattern-hunting**: attacked small progression lengths first, van der Waerden style cases
  3. **extremal-play**: pushed density arguments to the extreme where structure must win
- Outcome: Szemeredi's theorem, regularity becomes a method

### Generatingfunctionology systematized
- Discoverer: Wilf
- Year: 1990
- Field: Combinatorics
- Problem faced: Generating functions were scattered tricks across combinatorics
- Primary skill: invent-a-representation
- Sequence:
  1. **invent-a-representation**: made one representation the default tool and wrote its grammar
  2. **analogy-transfer**: transferred the method across every counting family in the field
  3. **small-cases-pattern-hunting**: worked the canonical small examples until the method became teachable
- Outcome: Generatingfunctionology, a representation becomes a field's operating system


## Probability

### Expectation from the problem of points
- Discoverer: Pascal and Fermat
- Year: 1654
- Field: Probability
- Problem faced: How to split the stakes of an interrupted game fairly had no rule
- Primary skill: invent-a-new-object
- Sequence:
  1. **small-cases-pattern-hunting**: enumerated the small cases, the remaining rounds of the game
  2. **invent-a-new-object**: invented expected value, the fair division object
  3. **invariance-hunting**: the expectation is the quantity fairness must preserve across all continuations
- Outcome: Expected value founds probability theory

### Law of large numbers
- Discoverer: Bernoulli
- Year: 1713
- Field: Probability
- Problem faced: Averages of random trials seemed to settle down, with no proof
- Primary skill: small-cases-pattern-hunting
- Sequence:
  1. **small-cases-pattern-hunting**: studied the small case behavior, frequencies in finite runs
  2. **extremal-play**: pushed the number of trials to the extreme of aggregation
  3. **invariance-hunting**: the average is the invariant the extremes converge to
- Outcome: Law of large numbers proved

### Central limit theorem
- Discoverer: de Moivre and Laplace
- Year: 1738 and 1810
- Field: Probability
- Problem faced: Sums of many small random effects had no predicted shape
- Primary skill: extremal-play
- Sequence:
  1. **small-cases-pattern-hunting**: computed distributions for small numbers of trials
  2. **extremal-play**: pushed aggregation to its extreme and watched one shape, the bell curve, appear
  3. **analogy-transfer**: the shape transfers to errors, games and measurements alike
- Outcome: Central limit theorem, universality of the normal shape

### Probability axiomatized as measure
- Discoverer: Kolmogorov
- Year: 1933
- Field: Probability
- Problem faced: Probability had successful recipes and no foundations
- Primary skill: unify-two-fields
- Sequence:
  1. **analogy-transfer**: imported measure theory wholesale into probability
  2. **unify-two-fields**: probability and measure merge, random variables become measurable functions
  3. **invent-a-representation**: the axioms became the representation every later result uses
- Outcome: Probability gains foundations
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Random graphs and thresholds
- Discoverer: Erdos and Renyi
- Year: 1959 to 1960
- Field: Probability
- Problem faced: Networks in nature had no mathematical model
- Primary skill: small-cases-pattern-hunting
- Sequence:
  1. **invent-a-new-object**: took the random graph itself as the object of study
  2. **small-cases-pattern-hunting**: varied edge probability and computed small case behavior across the range
  3. **vary-a-sacred-assumption**: varied the parameter until behavior flipped, locating thresholds
- Outcome: Random graph theory and threshold phenomena
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Martingales as a general tool
- Discoverer: Doob
- Year: 1940s to 1953
- Field: Probability
- Problem faced: Fair games and conditional expectation lacked a unifying object
- Primary skill: invariance-hunting
- Sequence:
  1. **analogy-transfer**: transferred the fair game idea into a general stochastic process
  2. **invariance-hunting**: found the quantity whose expected value never changes, the martingale invariant
  3. **invent-a-new-object**: martingales become named objects with their own theory
- Outcome: Martingale theory becomes a general tool

### Percolation and critical thresholds
- Discoverer: Broadbent and Hammersley
- Year: 1957
- Field: Probability
- Problem faced: Fluid spreading through a random medium had no model
- Primary skill: vary-a-sacred-assumption
- Sequence:
  1. **invent-a-new-object**: invented the percolation lattice as the model object
  2. **vary-a-sacred-assumption**: varied the open probability until spreading behavior flipped
  3. **extremal-play**: studied the flip point itself, the extreme where the system changes character
- Outcome: Percolation theory and critical thresholds


## Computation

### Computability and the halting problem
- Discoverer: Turing and Church
- Year: 1936
- Field: Computation
- Problem faced: Decidability was debated with no definition of computation itself
- Primary skill: diagonal-invention
- Sequence:
  1. **invent-a-new-object**: invented the machine, a precise object for computation
  2. **diagonal-invention**: built the machine that defeats any decider for halting
  3. **contradiction-as-exploration**: the decider's own code becomes the input that breaks it
- Outcome: Computability theory, halting is undecidable
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Godel numbering, programs as numbers
- Discoverer: Godel
- Year: 1931
- Field: Computation
- Problem faced: Logic could not talk about its own statements until they were coded
- Primary skill: invent-a-representation
- Sequence:
  1. **invent-a-representation**: invented Godel numbering, statements encoded as numbers
  2. **diagonal-invention**: the encoding lets a statement refer to itself, the diagonal step
  3. **invent-a-new-object**: arithmetization becomes the object that powers incompleteness
- Outcome: Godel numbering, self reference becomes a technique

### Information theory
- Discoverer: Shannon
- Year: 1948
- Field: Computation
- Problem faced: Communication had engineering rules and no theory of information itself
- Primary skill: unify-two-fields
- Sequence:
  1. **analogy-transfer**: imported entropy from statistical mechanics
  2. **unify-two-fields**: communication and probability merge into information theory
  3. **invent-a-new-object**: entropy and channel capacity become the new objects
- Outcome: Information theory is founded
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Complexity classes and NP-completeness
- Discoverer: Cook and Karp
- Year: 1971 and 1972
- Field: Computation
- Problem faced: Thousands of hard problems seemed hard in unrelated ways
- Primary skill: analogy-transfer
- Sequence:
  1. **analogy-transfer**: transferred hardness between problems by reduction
  2. **small-cases-pattern-hunting**: built the first small catalogue, satisfiability first, then Karp's 21 problems
  3. **invariance-hunting**: NP completeness is the invariant the reductions preserve
- Outcome: Complexity theory gains its map of hardness

### Public key cryptography
- Discoverer: Diffie, Hellman and RSA
- Year: 1976 and 1977
- Field: Computation
- Problem faced: Secrecy seemed to require a shared secret first
- Primary skill: invent-a-new-object
- Sequence:
  1. **thought-experiment**: ran the thought experiment, what if a lock anyone can close but only one key opens
  2. **invent-a-new-object**: invented trapdoor functions, easy one way and hard back
  3. **analogy-transfer**: number theory's hard problems, factoring, became the lock material
- Outcome: Public key cryptography is born
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Zero knowledge proofs
- Discoverer: Goldwasser, Micali and Rackoff
- Year: 1985
- Field: Computation
- Problem faced: Proving you know a secret seemed to require revealing it
- Primary skill: thought-experiment
- Sequence:
  1. **thought-experiment**: asked what a verifier learns in an imagined perfect proof
  2. **invent-a-new-object**: invented interactive proofs, knowledge without transfer, as the object
  3. **analogy-transfer**: the idea transfers across cryptography's protocols
- Outcome: Zero knowledge proofs are defined

### Quantum factoring
- Discoverer: Shor
- Year: 1994
- Field: Computation
- Problem faced: Factoring was hard for every known classical method
- Primary skill: invent-a-representation
- Sequence:
  1. **analogy-transfer**: transferred factoring into period finding
  2. **invent-a-representation**: invented the quantum Fourier representation in which periods are visible
  3. **extremal-play**: the quantum process amplifies the period, the extreme signal, over noise
- Outcome: Quantum factoring algorithm, factoring falls to quantum machines


## Bridges between domains

### Analytic number theory: zeta function and prime distribution
- Discoverer: Riemann and Hadamard
- Year: 1859 and 1896
- Field: Bridges between domains
- Problem faced: Prime distribution and complex analysis lived apart
- Primary skill: unify-two-fields
- Sequence:
  1. **unify-two-fields**: zeta is the shared object both fields study
  2. **analogy-transfer**: analytic estimates transfer into prime counts
  3. **extremal-play**: zero free regions at the extreme give the distribution law
- Outcome: Analytic number theory as a bridge field

### Algebraic geometry: schemes unite number theory and geometry
- Discoverer: Grothendieck
- Year: 1960s
- Field: Bridges between domains
- Problem faced: Number theory and geometry needed one language and had two
- Primary skill: unify-two-fields
- Sequence:
  1. **invent-a-new-object**: invented schemes, the shared object both fields lacked
  2. **unify-two-fields**: the dictionary becomes a foundation, not a metaphor
  3. **analogy-transfer**: geometric intuition now proves arithmetic theorems
- Outcome: Algebraic geometry as the bridge between arithmetic and geometry

### Algebraic topology: homology unites geometry with algebra
- Discoverer: Poincare, Eilenberg and Steenrod
- Year: 1895 and 1945
- Field: Bridges between domains
- Problem faced: Shape and algebra were separate studies
- Primary skill: unify-two-fields
- Sequence:
  1. **analogy-transfer**: translated shapes into algebraic invariants
  2. **unify-two-fields**: homology becomes the merged subject
  3. **invariance-hunting**: the invariants are what the merger preserves across all spaces
- Outcome: Algebraic topology as a bridge field

### Geometric group theory: groups studied as spaces
- Discoverer: Gromov
- Year: 1980s
- Field: Bridges between domains
- Problem faced: Groups were studied by their presentations, with no geometry
- Primary skill: analogy-transfer
- Sequence:
  1. **analogy-transfer**: transferred geometry wholesale, groups become spaces with distance
  2. **invent-a-representation**: word metrics gave groups a geometric representation
  3. **invariance-hunting**: large scale invariants, hyperbolicity, classify the groups
- Outcome: Geometric group theory is founded

### Langlands program: a dictionary between number theory and harmonic analysis
- Discoverer: Langlands
- Year: 1967
- Field: Bridges between domains
- Problem faced: Number theory and harmonic analysis showed parallel structures with no dictionary
- Primary skill: analogy-transfer
- Sequence:
  1. **invent-a-new-object**: invented the dictionary itself, L functions and representations as paired objects
  2. **analogy-transfer**: built translation rules between automorphic forms and Galois representations
  3. **unify-two-fields**: the two fields become one program with a shared agenda
- Outcome: Langlands program, mathematics' largest open dictionary
- Multi-fit: yes, this discovery fits three or more skills about equally, primary is the best single label only

### Mirror symmetry: string physics predicts enumerative geometry
- Discoverer: Candelas and collaborators
- Year: 1991
- Field: Bridges between domains
- Problem faced: Enumerative geometry counts were hard and string theory should not have been able to predict them
- Primary skill: analogy-transfer
- Sequence:
  1. **anomaly-hunting**: took the physics prediction seriously as an anomaly for pure geometry
  2. **analogy-transfer**: transferred the count across the mirror duality to an easier geometry
  3. **small-cases-pattern-hunting**: checked the transferred count against small cases geometers could compute
- Outcome: Mirror symmetry enters mathematics

### Tropical geometry: algebra over a semifield shadows classical geometry
- Discoverer: Viro and Mikhalkin
- Year: 1980s and 2000s
- Field: Bridges between domains
- Problem faced: Algebraic curves over exotic fields were hard to see
- Primary skill: vary-a-sacred-assumption
- Sequence:
  1. **vary-a-sacred-assumption**: varied the arithmetic itself, replacing plus and times with max and plus
  2. **invent-a-representation**: the tropical representation shadows classical curves as piecewise linear pictures
  3. **analogy-transfer**: classical results transfer into the shadow world and back
- Outcome: Tropical geometry is founded

### Probabilistic combinatorics: randomness as a proof and object source
- Discoverer: Erdos
- Year: 1947 onward
- Field: Bridges between domains
- Problem faced: Randomness was a topic in probability, not a tool for combinatorics
- Primary skill: small-cases-pattern-hunting
- Sequence:
  1. **small-cases-pattern-hunting**: used the random object as the canonical example in counting problems
  2. **extremal-play**: extremal bounds fell out of what the random object typically does
  3. **analogy-transfer**: the method transfers from Ramsey numbers to graphs, codes and geometry
- Outcome: Probabilistic combinatorics as a bridge method
