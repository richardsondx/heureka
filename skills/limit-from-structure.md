# Limit from Structure

- id: limit-from-structure
- name: Limit from Structure
- power: Unlocks impossibility that is not a lack of cleverness. When a limit on what can be known, built, or measured keeps appearing in practice, this move proves the limit follows from the structure of the representation itself: the definitions force it, for every method, forever. The output is a boundary with a reason, which redirects all future effort to the other side of the boundary.
- prerequisites: invent-a-representation (the limit lives in a representation, and the representation must be the one the problem actually uses), invariance-hunting (the proof usually runs through a quantity the representation conserves), contradiction-as-exploration (the standard shape: assume both sides of the limit are beaten and let the structure collide).

## Source breakthroughs
- Heisenberg, 1927, with the rigorous form by Kennard, 1927: the uncertainty principle. Stuck on a disturbance picture that would not settle: measuring position disturbs momentum, but the size of the disturbance depended on the apparatus, so the principle looked like engineering. Kennard proved it from the representation itself: position and momentum are operators that do not commute, and for any state whatever, the product of their spreads is at least hbar over 2. No apparatus appears in the proof. The limit is a theorem about the representation quantum mechanics is written in, not about measurement technology.
- Hardy, 1933: a function and its Fourier transform cannot both decay faster than a Gaussian. Stuck on the question of how localized a signal and its frequency content can simultaneously be. The proof runs through complex analysis: the decay conditions force the function to be a Gaussian or zero, so the boundary case is a single named family and everything beyond it is empty. The uncertainty idea, proved as a structural limit inside pure mathematics, with the extremal object identified.
- Hirschman, 1957, completed by Beckner, 1975: entropic uncertainty. The spread measures used in the original principle are one choice among many; Hirschman conjectured, and Beckner proved, that the sum of the entropies of the position and momentum distributions has a positive lower bound. The limit survives a change of the measuring stick, which showed it belongs to the structure and not to the definition of spread.

## Stuck-state it resolves
- Practitioners keep hitting the same wall: every method fails to achieve two desirable things at once, and nobody knows whether the wall is real or a shared blind spot.
- A proposed device, algorithm, or measurement would, if it worked, violate a trade-off that the formalism seems to impose, and the field argues case by case.
- The limit is believed, quoted, and used, but only as a slogan with a disturbance story attached, not as a theorem about the structure in use.

## Trigger signs
- The trade-off is between two quantities that are transforms of each other, or that fail to commute, or that are conjugate in the problem's own formalism.
- Failures to beat the limit are universal across very different methods, which suggests the methods share a structural constraint rather than a common weakness.
- The extremal cases, the objects that come closest to the boundary, form a recognizable family: Gaussians, coherent states, equality cases with names.
- A proof attempt that assumes the limit beaten quickly produces an object the representation cannot contain, like a state with two sharp values for non-commuting observables.

## Generative moves
1. State the limit as a precise inequality or impossibility inside the representation: which quantities, which bound, for which class of objects. Slogans do not count.
2. Find the structural fact the limit should follow from: a commutation relation, a transform pair, a conservation law, a counting identity. Name it before proving anything.
3. Assume an object beats the limit and push it through the structural fact until it collides: the collision point is the proof's skeleton.
4. Identify the equality cases: the objects that saturate the bound. A structural limit with no named extremals is unfinished, because the extremals are where the boundary is real.
5. Vary the measuring stick: restate the limit with a different measure of the same quantities, entropy for spread, a different norm for size, and check whether the limit survives. Surviving restatement is the evidence the limit is structural and not definitional.
6. State what the limit forbids and what it permits, in one paragraph each, so the boundary redirects work instead of merely discouraging it.

## Questions the agent must ask itself
- What is the exact inequality I believe, and in which representation is it stated?
- What structural fact, commutation, duality, conservation, would force this limit if anything does?
- If an object beat the limit, what impossible object would the structure force it to be?
- Which objects saturate the bound, and what family do they form?
- Does the limit survive when I measure the same quantities differently?

## Invention step
Create the bound as a named object: the inequality, its constant, and its equality cases, stated so later work can cite it and aim at it. In the historical instances the invention is often a new measure of the quantities themselves: Kennard's use of standard deviation as the spread, Hirschman's entropy as the spread. Choosing the measure in which the structure becomes visible is the creative step, and it is a representation invention inside the proof.

## Worked discovery story
Heisenberg introduced the uncertainty principle in 1927 through a thought experiment: a microscope that locates an electron with gamma rays, whose recoil disturbs the electron's momentum. The argument persuaded many and settled nothing, because it mixed the principle with one apparatus, and critics could always propose a cleverer apparatus. Kennard, the same year, gave the proof that ended the argument. In the operator representation, position and momentum satisfy a commutation relation, x p minus p x equals i hbar. From that relation and the Cauchy-Schwarz inequality alone, for every state, the product of the standard deviations of position and momentum is at least hbar over 2. No microscope, no recoil, no disturbance: the spreads are properties of the state, and the bound is a property of the algebra the state lives in. The equality cases are the Gaussian states, which is why Gaussians sit at the center of signal analysis as well. Hardy proved the Fourier twin in 1933: a nonzero function and its transform cannot both beat Gaussian decay, and the Gaussian is the unique boundary object. Hirschman and Beckner later showed the limit survives replacing spread by entropy. Three generations of the same move: find the structural fact, derive the wall from it, name the objects that touch the wall. The principle stopped being a story about measurement and became a theorem about representations, and that is why it could be trusted to redirect a century of effort.

## Output type
A proved limit: the inequality or impossibility statement, the structural fact it follows from, and its equality cases. Output type: new result of a special kind, a boundary, which functions as a new object other work must route around.

## Next skills
- invent-a-representation: a limit proved in one representation invites the question of which representation would move the wall, and several fields began exactly there.
- extremal-play: the equality cases are extremal objects; playing with them is how the sharpness of a bound gets tested and how near-boundary constructions are found.
- anomaly-hunting: an experimental claim that beats a proved structural limit is the strongest anomaly there is; either the claim or the identification of its representation with the theorem's is wrong, and both outcomes are discoveries.

## Historical instances

Instances from `COVERAGE-PHYSICS.md`, where this skill is the primary move.

- **Uncertainty principle** (Heisenberg, 1927; Kennard, 1927), primary: the spread bound proved from the commutation relation of the representation, for all states, with no apparatus in the argument.
- **Hardy's uncertainty principle** (Hardy, 1933), primary: a function and its Fourier transform cannot both decay super-Gaussianly; the Gaussian is the unique boundary case.
- **Entropic uncertainty relations** (Hirschman, 1957; Beckner, 1975), primary: the limit restated and proved with entropy as the measure, showing the wall belongs to the structure and not to the choice of spread.

## Pattern across instances
Every instance moves a limit from folklore to structure by the same route: state it as an inequality in the representation actually in use, find the one structural fact that forces it, and name the extremal objects. The invariant core: the bound is never about effort or ingenuity; it is the shadow of a relation, commutation or duality, that the representation cannot escape. Surface form changes: operator algebra in quantum mechanics, complex analysis for Fourier pairs, entropy inequalities for the restated version. In every instance the equality cases turned out to be a famous family in their own right, which is a reliable sign the limit found is the real one.

## Common ways the move goes flat
- Proving the limit for one method and announcing it for all methods: a disturbance argument is not a structural proof.
- Stating the bound without its equality cases, so nobody can tell whether it is sharp or loose by a factor of a thousand.
- Choosing a measure of spread or size that makes the inequality true by definition, then claiming depth.
- Treating the proved limit as a stop sign for the whole subject, when it is a wall in one representation: the permitted side of the boundary is usually where the next field starts.
