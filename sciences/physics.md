# Physics: Starter File

Status: the Yang-Mills prerequisite chain is mapped in full, and the rest of physics is mapped at landmark depth. The full physics coverage map is `../coverage/COVERAGE-PHYSICS.md`: 12 areas, 62 breakthrough entries, each with who and when, the move it used, a status, and the closest full skill. Of the 62: 54 full against existing skills, 7 queued with a named move, and 1 open problem, the mass gap itself. In `index.json`, 61 of the 62 are physics entries with discoverer, year, and skills used; distributions is the exception, already carried there under mathematics.

## Foundational areas, as listed in the full map

| area | full map section | in the Yang-Mills chain | existing skills its breakthroughs draw instances from |
|---|---|---|---|
| Mechanics and classical field theory | COVERAGE-PHYSICS.md section 1 | yes | unify-two-fields, extremal-play, invent-a-representation, invariance-hunting, analogy-transfer |
| Electromagnetism and gauge invariance | section 2 | yes | unify-two-fields, invariance-hunting, vary-a-sacred-assumption, invent-a-new-object |
| Thermodynamics and statistical mechanics | section 3 | yes | invent-a-new-object, invent-a-representation, analogy-transfer, invariance-hunting |
| Relativity | section 4 | no | anomaly-hunting, vary-a-sacred-assumption, small-cases-pattern-hunting, contradiction-as-exploration |
| Quantum mechanics | section 5 | yes | vary-a-sacred-assumption, invent-a-representation, invariance-hunting, analogy-transfer |
| Quantum field theory | section 6 | yes | invent-a-new-object, invent-a-representation, invariance-hunting, anomaly-hunting |
| Lattice gauge theory | section 7 | yes | invent-a-representation, analogy-transfer, small-cases-pattern-hunting |
| Functional analysis and PDE for fields | section 8 | yes | invent-a-new-object, vary-a-sacred-assumption, analogy-transfer, small-cases-pattern-hunting |
| Topology in physics | section 9 | yes | invent-a-new-object, unify-two-fields, anomaly-hunting, invariance-hunting |
| Particle physics | section 10 | no | invariance-hunting, unify-two-fields, anomaly-hunting |
| Cosmology | section 11 | no | anomaly-hunting, invent-a-new-object |
| Condensed matter | section 12 | no | invent-a-new-object, invariance-hunting |

## What the Yang-Mills chain now has

The top section of `../coverage/COVERAGE-PHYSICS.md`, What Yang-Mills needs, states the chain in order and what is missing. Short version: 47 chain entries, 41 full, 5 queued, 1 open problem. The five queued chain moves are the renormalization group flow move, systematic renormalization, the constructive limit move, constructive limit existence, and the limit-from-structure move behind the uncertainty principle.

## What remains for physics

1. Write skill files for the 7 queued moves, chain moves first, per step 6 of `../ADDING-A-SCIENCE.md`. Until then each queued entry names its closest full skill, so an agent has something runnable today.
2. Add the physics instances to the skill files they map to, per step 5 of the procedure: source breakthroughs or Pattern across instances entries. The mapping exists in the coverage map and in `index.json`; the skill files do not carry the physics instances yet.
3. Update `PARENT-HUB.md` with the physics instances, per step 8: which moves now have physics instances, and whether the meta-patterns hold outside mathematics.
4. Close the mathematics gaps the chain exposed: Sobolev spaces and the Atiyah-Singer index theorem need entries in `COVERAGE-MATH.md`, and connections on fiber bundles, the geometry a gauge field is, has no entry in either map yet.
5. Deepen the areas outside the chain. Relativity, particle physics, cosmology, and condensed matter are landmark-deep, not foundation-complete, and nuclear and atomic physics and optics have no section yet. Until those are done, physics is mapped and in progress, not covered, by the rule in `../ADDING-A-SCIENCE.md`.
