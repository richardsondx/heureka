# Constructive Limit Existence

- id: constructive-limit-existence
- name: Constructive Limit Existence
- power: Unlocks the right to talk about the limit at all. Before a limit object can be studied, someone must prove it exists: that the approximating objects, pushed along, actually accumulate on something. This move proves existence first, by tightness and compactness, extracts the limit from subsequences, and only then asks whether the limit is unique and what it is. Half of the move is knowing that existence and identification are separate jobs.
- prerequisites: constructive-limit (its sibling move, which controls the limit's properties once it exists), invent-a-new-object (the candidate limit object and the space it must live in), Sobolev spaces and weak compactness from `foundations/sobolev-spaces.md`.

## Source breakthroughs
- Wiener, 1923, and Donsker, 1951: Brownian motion and the invariance principle. Stuck on a basic embarrassment: everyone used Brownian paths, and everyone believed a random walk with smaller and smaller steps should become one, but the limiting object, a probability measure on continuous paths, had to be built. Wiener constructed the measure in 1923. Donsker proved in 1951 that rescaled random walks converge to it: tightness of the approximating measures gives subsequential limits, and the finite-dimensional distributions identify every subsequential limit as Wiener's. Existence by compactness, identification by finite-dimensional data, in that order.
- OpenAI submission, assessed by the Gross panel, 2026: a four-dimensional Yang-Mills theory as a scaling limit. Recorded in this repo's coverage map from the submission and the panel assessment: a quantum Yang-Mills theory built as a limit of lattice theories, satisfying the standard axioms, by the existence half of the constructive program. The repo records this as the existence move run at the largest scale it has ever been run at, and records equally plainly what it is not: it proves no mass gap and no uniqueness of the limit, and the gap half of the Clay problem remains open.

## Stuck-state it resolves
- Everyone reasons about a limit object, a continuum theory, a scaling limit, an infinite system, and nobody has proved there is anything there.
- Approximations exist at every finite stage and behave well, but they might oscillate, escape to infinity, or accumulate on several different objects.
- Arguments about the limit's properties keep collapsing because the object's existence was smuggled in as an assumption.

## Trigger signs
- The literature uses the limit object in every sentence and cites its existence to a belief, a formal computation, or a physics argument.
- Approximating sequences are known to be bounded in some norm but no one has extracted a convergent subsequence.
- Two groups obtain different answers for the limit and the dispute is really about which subsequence, scaling, or topology was silently chosen.
- Finite-dimensional or finite-volume data of the approximations converge, while the objects themselves are uncontrolled.

## Generative moves
1. Name the space the limit must live in and the topology on it. Existence is meaningless until the space and the sense of convergence are stated.
2. Prove tightness or boundedness: show the approximating objects put almost all their mass, or almost all their size, in a compact part of that space, uniformly in the approximation parameter.
3. Extract subsequential limits by compactness. Record openly that at this stage there may be several, and they may differ.
4. Identify the limits: compute the finite-dimensional data, the correlation functions, or the projections of any subsequential limit, and show they are forced to one set of values. If they are forced, every subsequence has the same limit and existence of the object is proved. If they are not, the honest output is the family of possible limits, named as such.
5. Verify the limit lies in the space and satisfies the defining properties, checking them in the limit's own terms, not inherited by wish from the approximations.
6. State what existence does not give: uniqueness beyond the identification step, regularity, and every quantitative property, including any gap. Each is a separate claim with its own move.

## Questions the agent must ask itself
- In what space, and in what topology, is this limit supposed to exist?
- Are my approximations tight: can mass or size escape to infinity as the parameter moves?
- What compactness theorem gives me a subsequential limit here?
- What data identify a limit uniquely, and do those data converge for my approximations?
- What exactly have I proved exists, and what am I tempted to claim beyond it?

## Invention step
Create the compactness argument as an object: the tightness estimate and the identifying data, packaged so the existence claim can be checked without rerunning the whole program. In the strongest instances the invention is a new space or a new measure: Wiener's measure on path space was the created thing, and the existence of Brownian motion was its corollary.

## Worked discovery story
A random walk takes steps of size one. Shrink the steps, speed up the clock to match, and the path should approach a continuous random curve, the trajectory of Brownian motion. In 1900 Bachelier and in 1905 Einstein used the limit freely, and physics ran on it. The mathematical object, a probability distribution on the space of continuous paths, did not exist until Wiener built it in 1923, defining the measure that now carries his name. The second half came a generation later. Donsker, in 1951, proved the invariance principle: take any random walk with finite variance steps, rescale space by the square root of the number of steps, and the resulting path-valued random variables converge in distribution to Wiener's object. The proof is this move in pure form. Tightness first: the rescaled walks cannot wander off, because a modulus of continuity estimate holds uniformly. Then identification: the finite-dimensional distributions of any subsequential limit are Gaussian with the right covariances, and those determine Wiener measure uniquely. Existence and uniqueness are separated, compactness does the existence, finite-dimensional data do the identification. The same two-step shape runs through every later existence theorem of this family, up to the four-dimensional Yang-Mills existence result recorded in this repo's coverage map, where the limit of lattice theories was the object and the axioms were the identifying data, and where the separation matters most: existence was proved, the mass gap was not, and confusing the two is the exact error this skill exists to prevent.

## Output type
An existence theorem with its machinery: the space, the topology, the tightness estimate, the identifying data, and a precise statement of what the limit is not yet known to be. Output type: new object (the limit), with its limits stated.

## Next skills
- constructive-limit: existence gives the object; uniform estimates give its properties, and the two moves alternate until both are done.
- invariance-hunting: the identifying data are usually invariants of the approximations that survive the limit; hunting more of them strengthens the identification.
- anomaly-hunting: a subsequential limit that differs from the expected one is an anomaly with an address, and it usually marks a phase transition or a missing coupling.

## Historical instances

Instances from `COVERAGE-PHYSICS.md` and `COVERAGE-MATH.md`, where this skill is the primary move.

- **Wiener measure constructed** (Wiener, 1923), primary: the limiting object of all random walks built as a measure on path space, before any convergence theorem used it.
- **Invariance principle** (Donsker, 1951), primary: rescaled random walks proved to converge to Wiener's object, by tightness plus finite-dimensional identification.
- **Scaling limit of the two-dimensional Ising model** (Chelkak and Smirnov, 2000s to 2012), supporting: subsequential limits of lattice interfaces extracted and then identified as SLE curves, the two steps of the move run in modern form.
- **Existence of a four-dimensional Yang-Mills theory as a scaling limit** (OpenAI submission, assessed by the Gross panel, 2026), primary: a Yang-Mills theory obtained as a limit of lattice theories and checked against the axioms; recorded here as an existence result only, with no mass gap and no uniqueness of the limit claimed.

## Pattern across instances
Every instance runs the same two steps in the same order and refuses to swap them: compactness for existence, identifying data for uniqueness. The invariant core: bounded approximations in the right topology cannot disappear; they can only accumulate, and what they accumulate on is decided by finitely checkable data. Surface form changes: tightness of measures for Donsker, uniform bounds on correlation functions for field theory, discrete complex analysis for the Ising scaling limit. The pattern also has a constant companion: every honest instance ends with a list of what existence did not settle, and that list is where the next problem lives.

## Common ways the move goes flat
- Assuming the limit exists and proving properties of it, which is the standard shape of a formal argument and proves nothing.
- Extracting a subsequential limit and writing as if it were the limit, with no identification step.
- Choosing a topology weak enough that existence is easy and the limit is too flabby to have the wanted properties, without saying so.
- Reporting an existence result as progress on a quantitative property, a gap, a rate, a regularity, that the existence proof never touched.
