# Extremal and Worst-Case Play

- id: extremal-play
- name: Extremal and Worst-Case Play
- power: Unlocks the boundary. The largest, smallest, fastest, most degenerate case is where a claim either shows its real shape or breaks. Playing at the extremes is the fastest way to learn what a statement is actually about.

## Source breakthroughs
- Sylvester, 1893, posed the problem: a finite set of points, not all on one line, must determine a line through exactly two of them. The proof that works, by Gallai and presented cleanly by Kelly in 1948, plays with the extreme: the point and line at smallest positive distance.
- Archimedes, about 250 BCE: bounds for pi by polygons with more and more sides, pushing the approximation to its practical extreme to trap the value between 3.1408 and 3.1429.
- Shannon, 1948: channel capacity comes from playing the worst case and the best coding against each other until they meet at one number.

## Stuck-state it resolves
- A claim is believed but its range of validity is unknown.
- A construction works on normal cases and nobody knows where it breaks.
- A bound is needed and averages give nothing.

## Trigger signs
- The problem asks for a maximum, minimum, best guarantee, or worst case, in words or in disguise.
- Examples cluster in the middle of the range and the edges are unexplored.
- A parameter can be pushed: n to 1, n to infinity, angle to 0, noise to maximum.

## Generative moves
1. Name the quantity to push and the direction: smallest distance, largest ratio, worst input, most degenerate configuration.
2. Build the extreme case concretely, not in words: the actual points, the actual input, the actual configuration.
3. Watch what the extreme case forces: which parts of the structure collapse, which survive, which become the whole story.
4. Try to break the claim at the extreme. A break is a discovery: it redraws the claim's true boundary.
5. If the claim survives, look at why the extreme case could not do worse. That reason is usually the engine of the eventual proof or design.
6. Record the boundary found: the exact parameter values where behavior changes.

## Questions the agent must ask itself
- What is the most hostile case this claim will ever face?
- If I wanted this to fail, what input would I feed it?
- What happens at zero, at one, at infinity, and are those answers consistent with each other?
- Which feature of the normal case disappears at the extreme, and was the claim secretly depending on it?

## Invention step
Create the extremal example itself, concretely enough to compute with: the specific configuration that realizes the worst case. Naming and building the extremal example, like the minimal distance pair, is the creative act. The rest of the argument often assembles itself around it.

## Worked discovery story
Sylvester's 1893 question sounds harmless: given finitely many points, not all on a line, is there always a line passing through exactly two of them? Attempts came and went for decades. The winning idea was to stop looking at all lines and play with one extreme pair: among all pairs of a point and a line through two other points, take the pair with the smallest positive distance. At that minimum, the geometry tightens: the foot of the perpendicular splits the line so that unless the line holds exactly two points, a smaller distance pair can be built, contradicting minimality. The extreme case did not just test the claim. It supplied the object the whole proof stands on.

## Output type
A boundary, a worst-case example, or the key object for a proof or design. Output type: new object (the extremal example), often with a new hypothesis about where the claim holds.

## Next skills
- small-cases-pattern-hunting: extremes are the ends of the small case table, and the table shows how behavior approaches them.
- contradiction-as-exploration: assume a worse case than the extreme exists and explore the collision.
- anomaly-hunting: behavior at the extreme that differs from the middle is an anomaly worth filing.

## Historical instances

Every discovery in `DISCOVERIES.md` where this skill appears, primary or supporting. 20 instances. The full entry for each, with its whole sequence, is in `DISCOVERIES.md`.

- **Euclidean algorithm** (Euclid, about 300 BCE), supporting: each step strictly reduces the pair, so the process must stop.
- **Infinite descent** (Fermat, 17th century), primary: played the smallest case until it produced a smaller one.
- **Law of large numbers** (Bernoulli, 1713), supporting: pushed the number of trials to the extreme of aggregation.
- **Konigsberg bridges, graph theory begins** (Euler, 1736), supporting: counted odd degree vertices, the extreme feature that decides the walk.
- **Central limit theorem** (de Moivre and Laplace, 1738 and 1810), primary: pushed aggregation to its extreme and watched one shape, the bell curve, appear.
- **Impossibility of solving the general quintic by radicals** (Abel and Ruffini, 1799 and 1824), supporting: pushed to the general equation, where no special form can rescue the search.
- **Pigeonhole principle as an existence engine** (Dirichlet, 1834), primary: played the worst case, more items than boxes, until a collision is forced.
- **Analytic number theory: zeta function and prime distribution** (Riemann and Hadamard, 1859 and 1896), supporting: zero free regions at the extreme give the distribution law.
- **Sylvester-Gallai theorem** (Sylvester, Gallai and Kelly, 1893 and 1940s), primary: played the extreme configuration, the point and line at smallest positive distance.
- **Prime number theorem** (Hadamard and de la Vallee Poussin, 1896), supporting: pushed the zero free region to its extreme to extract the count.
- **Fixed point theorems** (Brouwer and Banach, 1911 and 1922), supporting: extremal and limiting arguments locate the still point.
- **Brouwer's fixed point and degree theory** (Brouwer, 1911), supporting: pushed maps to the boundary, the extreme case where the invariant is visible.
- **Ramsey theory** (Ramsey, 1930), primary: pushed size to the extreme and asked what structure is unavoidable.
- **Turan's theorem, extremal graph theory** (Turan, 1941), primary: played the extreme graph itself, the largest triangle free structure.
- **Probabilistic method** (Erdos, 1947), supporting: at the extreme, a random object beats every built one, so existence follows.
- **Probabilistic combinatorics: randomness as a proof and object source** (Erdos, 1947 onward), supporting: extremal bounds fell out of what the random object typically does.
- **Percolation and critical thresholds** (Broadbent and Hammersley, 1957), supporting: studied the flip point itself, the extreme where the system changes character.
- **Szemeredi's theorem on arithmetic progressions** (Szemeredi, 1975), supporting: pushed density arguments to the extreme where structure must win.
- **Quantum factoring** (Shor, 1994), supporting: the quantum process amplifies the period, the extreme signal, over noise.
- **Poincare conjecture proved by Ricci flow** (Perelman, 2002 to 2003), primary: let the shape flow toward its extreme, canonical form, cutting singularities as they form.

## Pattern across instances
Every instance picks the case at the edge of a range, smallest, largest, worst, most degenerate, and discovers that the edge case is not a test of the work but the location of the work. The invariant core: at the extreme, slack disappears, so the structure that was hidden by freedom in normal cases is forced into view. Surface form changes by domain: a minimal distance pair in geometry, polygons pushed to the limit in Archimedes, worst-case inputs in information theory. The extremal example, built concretely, is in every instance the object the rest of the argument stands on.

## Common ways the move goes flat
- Gesturing at "large n" without building one concrete large case.
- Picking an extreme that is extreme in an irrelevant dimension.
- Finding the claim breaks at the extreme and reporting failure, instead of reporting the redrawn boundary, which was the discovery.
