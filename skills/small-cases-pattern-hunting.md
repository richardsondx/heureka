# Small Cases and Pattern Hunting

- id: small-cases-pattern-hunting
- name: Small Cases and Pattern Hunting
- power: Unlocks conjectures. Computing the first few cases by hand or by brute force is the oldest discovery engine in mathematics: the pattern in the table suggests the theorem, the formula, and often the proof idea.

## Source breakthroughs
- Euler, 18th century: computed values tirelessly. The sum of reciprocals of squares was evaluated numerically to high precision before he identified it as pi squared divided by 6 in 1734, recognizing the number from its digits.
- Ramanujan, early 1900s: notebooks full of computed patterns and identities, found by relentless numerical exploration, many proved only decades later.
- The Birch and Swinnerton-Dyer work, early 1960s: computer counts of points on elliptic curves suggested a pattern linking the counts to the rank of the curve. The pattern became one of the Clay Millennium Problems.

## Stuck-state it resolves
- A general claim is wanted and nobody has a guess to test yet.
- A formula exists for some cases and its general shape is unknown.
- Theory is stuck and fresh data about the problem itself is the cheapest next thing.

## Trigger signs
- The problem has a size parameter: n points, n moves, degree n, dimension n.
- Small cases can be computed exactly, by hand for n up to 3 or 4, by code far beyond.
- Nobody in the literature shows a table of values. That absence is an opportunity, not a sign the table is useless.

## Generative moves
1. Define the quantity to tabulate, exactly, so two people computing it get the same table.
2. Compute n equal to 0, 1, 2, 3, 4, 5 and as far beyond as brute force allows. Record failures and degenerate cases in the table too, marked as such.
3. Interrogate the table: differences, ratios, parity, prime factors, growth rate. Compare against known sequences, in memory or in the OEIS for integer sequences.
4. Form the simplest conjecture that fits every computed value. Prefer the conjecture with the fewest ingredients.
5. Predict the next value from the conjecture, then compute it. A prediction confirmed before computing is worth ten fits after the fact.
6. Hunt for the breaking case: push n until the pattern fails or the computation becomes infeasible, and record where.

## Questions the agent must ask itself
- What does the table say that nobody told it to say?
- Which entry surprised me, and is the surprise arithmetic or a bug?
- What is the simplest rule that gives every entry so far?
- Where would this pattern break if it were going to break?

## Invention step
Create the table itself, and with it the conjecture stated as a formula or a rule. The table is a new object in the world: before it, the problem had no data. After it, every later idea can be tested against data in seconds.

## Worked discovery story
The Basel problem asked for the exact sum of 1 over n squared, from n equal to 1 to infinity. It resisted Jakob Bernoulli and others for decades. Euler, in 1734, first computed the sum numerically to about 20 decimal places, getting 1.6449340668 and so on. He recognized the digits: pi squared divided by 6 is 1.6449340668 to the same precision. Recognition came first, proof after: Euler then built an argument treating a sine series like an infinite polynomial with known roots, daring for its time and later made rigorous. The sequence matters: compute, recognize, conjecture, then justify. Without the numerical table there was nothing to recognize.

## Output type
A conjecture with data behind it, plus the table as a reusable testing asset. Output type: new hypothesis.

## Next skills
- invent-a-representation: a pattern in raw values often becomes obvious, and provable, in the right encoding.
- extremal-play: push the table to its edges to find where the conjecture dies.
- analogy-transfer: a recognized sequence or constant imports a whole other field's results.

## Historical instances

Every discovery in `DISCOVERIES.md` where this skill appears, primary or supporting. 29 instances. The full entry for each, with its whole sequence, is in `DISCOVERIES.md`.

- **Euclidean algorithm** (Euclid, about 300 BCE), supporting: ran the process on small pairs and watched the remainder shrink.
- **Expectation from the problem of points** (Pascal and Fermat, 1654), supporting: enumerated the small cases, the remaining rounds of the game.
- **Calculus, independently twice** (Newton and Leibniz, 1665 to 1675), supporting: the notation let users compute small cases mechanically and find patterns.
- **Law of large numbers** (Bernoulli, 1713), primary: studied the small case behavior, frequencies in finite runs.
- **Basel problem, sum of inverse squares** (Euler, 1734), primary: computed the sum numerically to many digits.
- **Handshaking lemma** (Euler, 1736), supporting: counted edge ends from the vertex side on small graphs.
- **Central limit theorem** (de Moivre and Laplace, 1738 and 1810), supporting: computed distributions for small numbers of trials.
- **Partition identities by generating functions** (Euler, 1748), supporting: expanded small cases to read identities off the encoding.
- **Euler characteristic** (Euler, 1758), supporting: counted vertices, edges and faces for the small familiar solids.
- **Quadratic reciprocity** (Gauss, 1796), supporting: computed tables for small primes and spotted the symmetry.
- **Modular arithmetic as a system** (Gauss, 1801), supporting: computed the first tables that showed the system working.
- **Projective duality** (Poncelet, 1822), supporting: checked the dictionary on the first configuration theorems.
- **Fourier series** (Fourier, 1822), supporting: computed coefficients on the first heat problems to show the representation works.
- **Theorema Egregium, intrinsic curvature** (Gauss, 1827), supporting: computed curvature for surfaces he could measure from inside.
- **Comparing infinite sets by bijection** (Cantor, 1874), supporting: first small comparisons, rationals against naturals, show the definition works.
- **Cardinal and ordinal numbers** (Cantor, 1883 to 1897), supporting: worked the first examples, well ordered sets, to calibrate the objects.
- **Fractal geometry and Hausdorff dimension** (Hausdorff and Mandelbrot, 1918 and 1975), supporting: computed dimensions of the first rough examples, Cantor set and coastlines.
- **Local-global principle** (Hasse, 1920s), primary: checked the small local cases, solutions modulo primes and in p adic numbers.
- **Ramsey theory** (Ramsey, 1930), supporting: computed the first small Ramsey numbers by hand.
- **Turan's theorem, extremal graph theory** (Turan, 1941), supporting: built the candidate extremal graphs for small cases.
- **Probabilistic method** (Erdos, 1947), primary: computed what a random coloring typically does, small case statistics at scale.
- **Probabilistic combinatorics: randomness as a proof and object source** (Erdos, 1947 onward), primary: used the random object as the canonical example in counting problems.
- **Random graphs and thresholds** (Erdos and Renyi, 1959 to 1960), primary: varied edge probability and computed small case behavior across the range.
- **Reverse mathematics: calibrating axiom strength** (Friedman and Simpson, 1970s), supporting: tested each theorem against a ladder of weak base systems.
- **Complexity classes and NP-completeness** (Cook and Karp, 1971 and 1972), supporting: built the first small catalogue, satisfiability first, then Karp's 21 problems.
- **Szemeredi's theorem on arithmetic progressions** (Szemeredi, 1975), supporting: attacked small progression lengths first, van der Waerden style cases.
- **Generatingfunctionology systematized** (Wilf, 1990), supporting: worked the canonical small examples until the method became teachable.
- **Mirror symmetry: string physics predicts enumerative geometry** (Candelas and collaborators, 1991), supporting: checked the transferred count against small cases geometers could compute.
- **Machine checked proof at research scale** (Gonthier and the Liquid Tensor team, 2005 and 2022), supporting: small lemmas checked one by one at machine scale.

## Pattern across instances
Every instance computes before it theorizes: exact values for the smallest sizes, arranged in a table, interrogated until a rule suggests itself. The invariant core: recognition precedes justification. Euler recognized pi squared over 6 in decimal digits before he had a proof, and the elliptic curve counts suggested their law before anyone could prove it. Surface form changes by domain: hand arithmetic, Ramanujan's notebooks, computer counts in the 1960s. The table is the constant, and so is the discipline of predicting the next value before computing it.

## Common ways the move goes flat
- Fitting a complicated rule to five values. With enough ingredients, any five numbers fit anything.
- Computing values without ever stating a prediction, so the table can never be wrong and therefore never teaches anything.
- Stopping at the first pattern that fits, without hunting for the breaking case.
