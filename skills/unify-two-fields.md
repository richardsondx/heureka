# Unify Two Fields

- id: unify-two-fields
- name: Unify Two Fields
- power: Unlocks scale. When two fields are secretly about one structure, results double overnight: each field's hard problems become the other field's routine exercises, and questions neither field could ask become stateable.

## Source breakthroughs
- Maxwell, 1865: electricity, magnetism, and optics became one theory. Light turned out to be an electromagnetic wave, a claim neither electricity nor optics could have made alone.
- Descartes, 1637, and later algebraic geometry: geometry and algebra as two views of one subject. Grothendieck, 1960s, rebuilt algebraic geometry on schemes so number theory and geometry share one language, which is the road that led to the proof of Fermat's Last Theorem by Wiles, 1994 to 1995, via modularity.
- Shannon, 1948: communication engineering and probability became information theory, with entropy imported from statistical mechanics as the central quantity.

## Stuck-state it resolves
- Two areas have parallel results, parallel vocabulary, or the same examples wearing different clothes.
- One field is rich in examples and poor in theory, the other is the reverse.
- A problem sits exactly on a border and belongs fully to neither side.

## Trigger signs
- The same structure is named twice: a "potential" here, a "height function" there, same equations.
- A theorem in field A, translated word by word, is a famous open problem in field B.
- Practitioners from both fields, shown the same example, describe it in incompatible terms and both are right.

## Generative moves
1. Pick the shared example: one concrete object both fields study. Work only with it until the unification is concrete.
2. Build the dictionary for that example (analogy-transfer gives the method). Mark where it is exact and where it is loose.
3. Translate one hard result from each field into the other field's language. Keep the translations that survive.
4. Look for the quantity or structure that both fields are measuring under two names. That shared quantity is usually the heart of the unified theory.
5. State the unification as a claim about the shared example first, then about the class it belongs to.
6. Generate one question that only makes sense in the unified view. If no such question exists, you have a translation, not a unification, and that is still worth recording as one.

## Questions the agent must ask itself
- What is the one object both fields are looking at from two sides?
- Which field's trash is the other field's treasure: trivial there, deep here?
- What quantity do both fields compute without knowing they agree?
- What question becomes askable only when the two vocabularies merge?

## Invention step
Create the shared language: a definition or framework in which both fields' objects on the shared example are the same object. Schemes did this for arithmetic and geometry. Entropy did this for heat and messages. The shared language, written down, is the invention.

## Worked discovery story
Before Maxwell, electricity and magnetism were separate experimental sciences, and optics was a third. Maxwell's equations, completed in 1865, predicted waves traveling at a speed computed from electric and magnetic constants measured in laboratories. The computed speed matched the measured speed of light. Maxwell concluded light is an electromagnetic wave. One move unified three fields, predicted radio waves, which Hertz produced in 1887, and turned optics into a chapter of electromagnetism. The invention step was the displacement current: a term Maxwell added to the equations because the unified structure required it for consistency, before any experiment demanded it.

## Output type
A shared framework or language, plus questions only stateable inside it. Output type: new representation at field scale, often also a new field.

## Next skills
- invent-a-representation: the shared language needs notation that serves both sides.
- invent-a-new-object: unified fields usually need new objects that neither parent field had.
- anomaly-hunting: the seams of a unification, where the dictionary is loose, are prime anomaly sites.

## Historical instances

Every discovery in `DISCOVERIES.md` where this skill appears, primary or supporting. 17 instances. The full entry for each, with its whole sequence, is in `DISCOVERIES.md`.

- **Analytic geometry** (Descartes, 1637), supporting: saw curves and equations as two views of one thing.
- **Calculus, independently twice** (Newton and Leibniz, 1665 to 1675), supporting: saw tangents and areas as inverse views of one process.
- **Zeta function links primes to analysis** (Riemann, 1859), primary: one function, zeta, becomes the shared object of analysis and arithmetic.
- **Analytic number theory: zeta function and prime distribution** (Riemann and Hadamard, 1859 and 1896), primary: zeta is the shared object both fields study.
- **Erlangen Program** (Klein, 1872), supporting: geometry and group theory merge into one classification scheme.
- **Analysis Situs, algebraic topology founded** (Poincare, 1895), primary: topology and algebra merge, each space gains algebraic invariants.
- **Algebraic topology: homology unites geometry with algebra** (Poincare, Eilenberg and Steenrod, 1895 and 1945), primary: homology becomes the merged subject.
- **Prime number theorem** (Hadamard and de la Vallee Poussin, 1896), supporting: used Riemann's zeta as the bridge object.
- **Local-global principle** (Hasse, 1920s), supporting: local and global became two views of one problem.
- **Probability axiomatized as measure** (Kolmogorov, 1933), primary: probability and measure merge, random variables become measurable functions.
- **Category theory** (Eilenberg and Mac Lane, 1945), primary: whole theories now transfer between fields along functors.
- **Information theory** (Shannon, 1948), primary: communication and probability merge into information theory.
- **Schemes and modern algebraic geometry foundations** (Grothendieck, 1960s), supporting: number theory and geometry now share one foundation.
- **Algebraic geometry: schemes unite number theory and geometry** (Grothendieck, 1960s), primary: the dictionary becomes a foundation, not a metaphor.
- **Langlands program: a dictionary between number theory and harmonic analysis** (Langlands, 1967), supporting: the two fields become one program with a shared agenda.
- **Fermat's Last Theorem via modularity** (Wiles, 1994 to 1995), primary: merged elliptic curves with modular forms through the modularity theorem.
- **Univalent foundations** (Voevodsky, 2006 onward), supporting: type theory and homotopy theory merge into univalent foundations.

## Physics instances

Instances from `COVERAGE-PHYSICS.md`, where this skill is the move the breakthrough used. These are not in the mathematics ledger in `DISCOVERIES.md`; they are the physics record of the same move. 3 instances.

- **Laws of motion and universal gravitation** (Newton, 1687), primary: earth and sky unified under one law, the founding unification of physics.
- **Electric and magnetic fields as one field** (Maxwell, 1865), primary: two fields merged into one object with one set of equations, and the merged object predicted waves neither field showed alone.
- **Atiyah-Singer index theorem at work in gauge theory** (Atiyah and Singer, 1963; physics use from the 1970s), primary: analysis unified with topology, then used to count the zero modes of gauge fields exactly; see `foundations/atiyah-singer-index-theorem.md`.

## Pattern across instances
Every instance finds one object studied under two names, builds the dictionary on that shared example, and discovers a quantity or law that both fields were already tracking. The invariant core: the unification is proved by translation of hard results in both directions, not by shared vocabulary. Surface form changes by domain: waves for Maxwell, schemes for arithmetic geometry, entropy for Shannon. The new questions that only exist inside the merged view are the signature that a unification, not a translation, happened.

## Common ways the move goes flat
- Declaring two fields unified because they share a metaphor, with no shared example worked in full.
- A dictionary that translates nouns but no theorems. Translation of results is the test.
- Forcing the merger: flattening real differences that were carrying information.
