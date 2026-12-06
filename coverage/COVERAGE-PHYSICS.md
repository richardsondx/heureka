# Coverage Map: Physics

Physics is the second science in this repo, mapped with the procedure in `ADDING-A-SCIENCE.md`. The Yang-Mills prerequisite chain is now mapped in full: every area the chain passes through has its foundational breakthroughs listed, each with the discovery move it used, a status, and the closest full skill. The areas outside the chain (relativity, particle physics, cosmology, condensed matter) are mapped at the same standard for their landmark entries, but physics as a whole is not yet covered: the count block at the end says exactly what is full, what is queued, and what is still missing.

Status values follow the template: `full` means the breakthrough maps to a skill file that exists in `skills/`, `queued` means the move is named and the closest full skill is named, and no skill file covers the move yet.

## What Yang-Mills needs

The Clay problem asks for two things: build a quantum Yang-Mills theory in four dimensions that satisfies the standard axioms, and prove its spectrum has a gap above the vacuum, Delta greater than 0. No single breakthrough supplies that. It sits at the end of a chain of prerequisites, and the chain is what this map now covers. In order:

1. Classical fields: least action, Lagrangian and Hamiltonian form, Noether's link between symmetry and conservation. Section 1.
2. Gauge invariance: electromagnetism shows a local symmetry forcing a field into existence. Weyl names the principle, Aharonov and Bohm show the potential is physical. Section 2.
3. Quantum mechanics with symmetry built in: Hilbert space, spectra of operators, particles as representations of a symmetry group. Section 5, with Wigner's two entries as the load-bearing ones.
4. Statistical mechanics of change at scale: phase transitions, the order parameter, universality, and the renormalization group, which is the tool that says what survives when scale changes. Section 3.
5. Quantized fields: field quantization, diagrams, renormalization. Section 6.
6. The non-abelian step: Yang and Mills, 1954, then Faddeev and Popov, 't Hooft, and asymptotic freedom make the theory computable. Section 6.
7. A finite definition to take limits from: Wilson's lattice, Wilson loops, strong coupling, Monte Carlo. Section 7. The continuum limit of the lattice theory is where the existence half of the problem lives, and it behaves like a critical phenomenon, which is why link 4 is in the chain.
8. The mathematics of fields as rigorous objects: distributions, Sobolev spaces, the Wightman axioms, Osterwalder-Schrader reconstruction, constructive field theory. Section 8.
9. The topology of gauge fields: monopoles, instantons, index theory. These do not prove the gap, but any four-dimensional gauge theory has to contain them. Section 9.

What is now covered:

- All 9 links have their foundational breakthroughs mapped, with moves: 47 entries in the chain sections, 46 of them `full` against skill files that now exist, and 1 entry that is the open problem itself. The chain has no queued entries left.
- Most chain breakthroughs are instances of skills built from mathematics. The moves traveled: invariance hunting, inventing a representation, and inventing a new object do most of the work in physics too.

What is still missing for Yang-Mills:

- The five chain moves that were queued now have skill files: `renormalization-group-flow`, `systematic-renormalization`, `constructive-limit`, `constructive-limit-existence`, and `limit-from-structure`, all in `skills/`.
- The three mathematics prerequisites the chain exposed now have entries in `COVERAGE-MATH.md`: Sobolev spaces (section 6), connections on fiber bundles (section 5), and the Atiyah-Singer index theorem (section 11), with note files in `foundations/`.
- Coverage of prerequisites is not progress on the gap itself. What is missing mathematically is a controlled continuum limit in four dimensions: the lattice theory is defined at every spacing, and no one has yet carried its limit, with a gap, to zero spacing. The skills name the moves that built every link of the chain. None of them supplies the missing limit argument.

Prerequisites mathematics already covers, cross-referenced instead of duplicated:

- Distributions: `COVERAGE-MATH.md` section 6, full, skill invent-a-new-object. The physics entry in section 8 below points there.
- Functional analysis, functions as points in Hilbert space: `COVERAGE-MATH.md` section 6, full, skill analogy-transfer. Von Neumann's formalism in section 5 is the physics instance.
- Representation theory: `COVERAGE-MATH.md` section 4, full, skill analogy-transfer. Wigner's entries in section 5 are the physics instances.
- Fourier series and harmonic analysis: `COVERAGE-MATH.md` section 6, full. Field decompositions throughout sections 6 to 8 use it.

## 1. Mechanics and classical field theory

| breakthrough | who and when | move it used | status | closest full skill |
|---|---|---|---|---|
| Laws of motion and universal gravitation unify earth and sky | Newton, 1687 | unify two domains under one law | full | unify-two-fields |
| Least action principle | Maupertuis, 1744; Euler and Lagrange, 1750s onward | find the one quantity nature extremizes, and rebuild the laws from it | full | extremal-play |
| Lagrangian and Hamiltonian reformulations | Lagrange, 1788; Hamilton, 1834 | change the representation until the structure shows | full | invent-a-representation |
| Noether's theorem: every continuous symmetry gives a conserved quantity | Noether, 1918 | hunt what a transformation leaves unchanged, at the level of the action | full | invariance-hunting |
| Klein-Gordon equation, the first relativistic field equation | Klein and Gordon, 1926 | transfer the wave equation onto relativistic energy | full | analogy-transfer |

## 2. Electromagnetism and gauge invariance

| breakthrough | who and when | move it used | status | closest full skill |
|---|---|---|---|---|
| Electric and magnetic fields as one field | Maxwell, 1865 | unify two fields into one object with one set of equations | full | unify-two-fields |
| Displacement current added so that charge conservation holds, predicting electromagnetic waves | Maxwell, 1861 to 1865 | add the term the invariant requires | full | invariance-hunting |
| Gauge invariance identified as the organizing symmetry of a field theory | Weyl, 1918 and 1929 | demand the theory stay unchanged under a local change, and let that demand force a new field into existence | full | invariance-hunting |
| Aharonov-Bohm effect: the potential itself is physical | Aharonov and Bohm, 1959 | vary the sacred assumption that only the field strengths are real | full | vary-a-sacred-assumption |

## 3. Thermodynamics and statistical mechanics

| breakthrough | who and when | move it used | status | closest full skill |
|---|---|---|---|---|
| Entropy and the second law | Carnot, 1824; Clausius, 1850 to 1865 | find the quantity that can only move one way, and name it | full | invent-a-new-object |
| Statistical explanation of entropy | Boltzmann, 1872 to 1877 | count the microstates behind a macrostate, and let the count define the quantity | full | invent-a-new-object |
| Gibbs ensembles | Gibbs, 1902 | replace one system by an imagined ensemble of copies, and compute on the ensemble | full | invent-a-representation |
| Landau theory of phase transitions: the order parameter | Landau, 1937 | invent the one quantity whose value marks which phase the system is in | full | invent-a-representation |
| Exact solution of the two-dimensional Ising model | Onsager, 1944 | solve the simplest case that still shows the transition, by transferring it to an algebra problem | full | analogy-transfer |
| Block spins: group sites and rescale | Kadanoff, 1966 | invent a representation where a block of the system acts as one site | full | invent-a-representation |
| Renormalization group explains universality | Wilson, 1971 | coarse-grain, rescale, and follow the flow of the couplings to its fixed points | full | renormalization-group-flow |

## 4. Relativity

| breakthrough | who and when | move it used | status | closest full skill |
|---|---|---|---|---|
| Special relativity from two postulates, after the Michelson-Morley null result of 1887 | Einstein, 1905 | take the null result seriously and rebuild kinematics on it | full | anomaly-hunting |
| Equivalence principle leads to gravity as geometry | Einstein, 1907 to 1915 | extend an invariance until it forces geometry | full | vary-a-sacred-assumption |
| Schwarzschild solution and black hole geometry | Schwarzschild, 1916 | solve the symmetric case first | full | small-cases-pattern-hunting |
| Kerr solution for rotating black holes | Kerr, 1963 | guess the symmetric form of the answer, then check it solves the equations | full | invent-a-representation |
| Singularity theorems from energy conditions and trapped surfaces | Penrose, 1965; Hawking and Penrose, 1970 | assume the opposite and derive that the geometry still traps itself | full | contradiction-as-exploration |
| Kerr stability problem | Klainerman and collaborators, 2000s onward | bootstrap and decay estimates | queued | extremal-play |

## 5. Quantum mechanics

| breakthrough | who and when | move it used | status | closest full skill |
|---|---|---|---|---|
| Quantization resolves the blackbody spectrum | Planck, 1900 | vary the sacred assumption that energy is continuous | full | vary-a-sacred-assumption |
| Wave-particle duality and the Schrodinger equation | de Broglie, 1924; Schrodinger, 1926 | change the representation from particles to waves | full | invent-a-representation |
| Uncertainty principle | Heisenberg, 1927 | prove a limit from the structure of the representation itself | full | limit-from-structure |
| Dirac equation predicts antimatter | Dirac, 1928 | build the representation the symmetry requires, then trust it past its intent | full | invent-a-representation |
| Hilbert space formalism for quantum mechanics | von Neumann, 1932 | give the theory one rigorous representation, states as vectors and observables as operators | full | invent-a-representation |
| Spectral theory of self-adjoint operators, Stone's theorem | Stone and von Neumann, 1930 to 1932 | represent an operator by its spectrum, so time evolution becomes multiplication | full | invent-a-representation |
| Symmetry and group representations in quantum mechanics | Wigner, 1931 | hunt the invariances, then let the representation theory of the symmetry group do the classifying | full | invariance-hunting |
| Particles classified as representations of the Poincare group | Wigner, 1939 | define a particle as an irreducible representation of the spacetime symmetry group | full | invariance-hunting |
| Path integrals | Feynman, 1948 | sum over all histories as the representation of one transition | full | invent-a-representation |

## 6. Quantum field theory

| breakthrough | who and when | move it used | status | closest full skill |
|---|---|---|---|---|
| Quantization of the radiation field | Dirac, 1927 | promote the field itself to an operator, a new kind of object | full | invent-a-new-object |
| Feynman diagrams | Feynman, 1948 | invent a picture language where each picture is one term of the computation | full | invent-a-representation |
| Renormalization makes QED predictions finite and accurate | Feynman, Schwinger, Tomonaga, Dyson, 1947 to 1949 | subtract the divergence systematically, and let measured values fix the constants | full | systematic-renormalization |
| Yang-Mills theory proposed: local symmetry made non-abelian | Yang and Mills, 1954 | generalize a symmetry: demand local invariance under a non-commuting group, and let it force the gauge field and its self-interaction | full | invariance-hunting |
| Faddeev-Popov quantization of gauge fields | Faddeev and Popov, 1967 | invent the object, ghost fields, that makes the path integral over gauge fields countable | full | invent-a-new-object |
| Yang-Mills theory proved renormalizable, with dimensional regularization | 't Hooft and Veltman, 1971 to 1972 | invent a representation, dimension as a variable, where the divergences can be isolated without breaking the symmetry | full | invent-a-representation |
| Asymptotic freedom makes QCD calculable at short distance | Gross, Wilczek, Politzer, 1973 | compute the running coupling and take its unexpected sign seriously: the anomaly is the discovery | full | anomaly-hunting |

## 7. Lattice gauge theory

| breakthrough | who and when | move it used | status | closest full skill |
|---|---|---|---|---|
| Lattice gauge theory gives a finite definition; Wilson loops and the strong coupling area law | Wilson, 1974 | discretize the continuum keeping the symmetry exact, and read confinement off the loop variable in the solvable strong coupling limit | full | invent-a-representation |
| Hamiltonian lattice gauge theory | Kogut and Susskind, 1975 | change the representation to a Hamiltonian on the lattice, so quantum mechanics applies directly | full | invent-a-representation |
| Monte Carlo computation of lattice gauge theory | Creutz, 1980 | transfer the sampling methods of statistical mechanics onto gauge fields | full | analogy-transfer |

## 8. Functional analysis and PDE for fields

| breakthrough | who and when | move it used | status | closest full skill |
|---|---|---|---|---|
| Distributions | Schwartz, 1945 | invent the object physics was already using. Covered by mathematics: see COVERAGE-MATH.md section 6 | full | invent-a-new-object |
| Sobolev spaces: weak solutions become first class objects | Sobolev, 1935 to 1938 | widen what counts as a solution until the variational problem has one | full | invent-a-new-object |
| Wightman axioms state what a quantum field theory is | Wightman, with Garding, 1950s to 1964 | state the axioms a theory must satisfy before building one, and let the axioms define the target | full | vary-a-sacred-assumption |
| Osterwalder-Schrader reconstruction: Euclidean data rebuilds the relativistic theory | Osterwalder and Schrader, 1973 to 1975 | transfer the problem to Euclidean space, where probability methods work, and prove the way back | full | analogy-transfer |
| Constructive field theory: interacting theories built rigorously in two and three dimensions | Glimm and Jaffe, 1968 to 1977 | build the theory with cutoffs in place, then remove the cutoffs under uniform estimates | full | constructive-limit |
| Existence of a four-dimensional Yang-Mills theory as a scaling limit, in the OpenAI submission assessed by the Gross panel | OpenAI, 2026 submission; panel assessment, 2026 | constructive limit existence | full | constructive-limit-existence |
| Mass gap, Delta greater than 0 | Jaffe and Witten statement, 2000 | target problem, not a discovery: see the What Yang-Mills needs section above and WORKFLOW.md | open problem | none |

## 9. Topology in physics

| breakthrough | who and when | move it used | status | closest full skill |
|---|---|---|---|---|
| Dirac monopole: one monopole anywhere forces charge quantization | Dirac, 1931 | invent the object whose consistency condition, an unobservable string, quantizes charge | full | invent-a-new-object |
| Non-abelian monopoles as smooth field solutions | 't Hooft and Polyakov, 1974 | build the finite energy object the topology of the vacuum forces to exist | full | invent-a-new-object |
| Instantons: finite action solutions of the Euclidean gauge equations | Belavin, Polyakov, Schwarz, Tyupkin, 1975 | find the object that minimizes the action inside one topological sector | full | invent-a-new-object |
| Atiyah-Singer index theorem at work in gauge theory: zero modes counted by topology | Atiyah and Singer, 1963; physics use from the 1970s | unify analysis with topology, then read the count of solutions off the unified object | full | unify-two-fields |
| Theta vacuum and the strong CP problem, from instantons | 't Hooft, 1976 | take the anomaly seriously: the U(1) problem forces a new vacuum structure | full | anomaly-hunting |

## 10. Particle physics

| breakthrough | who and when | move it used | status | closest full skill |
|---|---|---|---|---|
| Quark model organizes the hadron zoo | Gell-Mann and Zweig, 1964 | classify by representation of the symmetry group | full | invariance-hunting |
| Electroweak unification and the Higgs mechanism | Glashow, 1961; Higgs, Englert, Brout, 1964; Weinberg, 1967; Salam, 1968 | break the symmetry with a new field, and let the masses follow | queued | unify-two-fields |
| Neutrino oscillation proves neutrinos have mass | Super-Kamiokande, 1998; SNO, 2001 | let two careful counts disagree, and follow the disagreement | full | anomaly-hunting |

## 11. Cosmology

| breakthrough | who and when | move it used | status | closest full skill |
|---|---|---|---|---|
| Expanding universe solutions and Hubble's observations | Friedmann, 1922; Lemaitre, 1927; Hubble, 1929 | read the unwanted solution of the equations as a prediction | full | anomaly-hunting |
| Cosmic microwave background predicted, then found | Gamow, Alpher, Herman, 1948; Penzias and Wilson, 1965 | an old prediction meets a new instrument, and a noise anomaly becomes the signal | full | anomaly-hunting |
| Inflation proposed to explain flatness and horizon problems | Guth, 1981 | add a phase to the early universe that sets the initial conditions | full | invent-a-new-object |
| Accelerating expansion from supernova distances | Riess et al. and Perlmutter et al., 1998 | trust the distance ladder when it contradicts the expected deceleration | full | anomaly-hunting |

## 12. Condensed matter

| breakthrough | who and when | move it used | status | closest full skill |
|---|---|---|---|---|
| BCS theory of superconductivity | Bardeen, Cooper, Schrieffer, 1957 | pair the instability: let the electrons bind into the new object that carries the current | full | invent-a-new-object |
| Integer quantum Hall effect and topological order | von Klitzing, 1980; Thouless et al., 1982 | extract the topological invariant the conductance is secretly counting | full | invariance-hunting |
| Renormalization group explains universality across materials | Wilson, 1971; Kadanoff, 1966, earlier | same breakthrough as section 3, counted once there | full | invariance-hunting |

## Coverage count for this map

- Areas covered: 12 sections. Sections 1, 2, 3, 5, 6, 7, 8, 9 are the Yang-Mills chain, mapped in full. Sections 4, 10, 11, 12 are mapped for their landmark entries.
- Breakthroughs mapped: 62 entries, counted from the tables above, with the condensed matter renormalization group row as a cross-reference to section 3 and not a second entry. Of the 62: 59 full, 2 queued, 1 open problem (the mass gap itself). The 2 queued entries are outside the Yang-Mills chain: the Kerr stability problem (section 4) and the Higgs mechanism (section 10). In `index.json`, 61 of the 62 are physics entries with discoverer, year, and skills used; distributions is the exception, already carried there under mathematics.
- Yang-Mills chain: 47 entries, of which 46 full, 0 queued, 1 open problem. The open problem is the target itself, the mass gap, not a prerequisite.
- Full skills: 17, of which 5 were built from physics for this chain: renormalization-group-flow, systematic-renormalization, constructive-limit, constructive-limit-existence, limit-from-structure.
- Queued entries remaining: 2, each with a named move and a closest full skill, neither of them in the Yang-Mills chain.
- Still missing for full physics coverage: the chain is done, but whole foundational areas outside it are only landmark-deep (relativity, cosmology, condensed matter), and nuclear and atomic physics and optics have no section yet. The mathematics gaps named at the top are closed: all three now have mathematics entries and foundations notes.

## Sequencing note

The order this map once recommended has now been carried out: the queued chain moves were written first as skill files, the physics instances of invariance (Noether, gauge invariance, Wigner) and of the other heavily used mathematics skills were added to those skills' Physics instances sections, and the mathematics gaps were closed in `COVERAGE-MATH.md` with notes in `foundations/`. The re-audit is in `READINESS-UPDATE.md`. What remains in physics, in order: the 2 queued entries outside the chain (Kerr stability estimates, the Higgs mechanism move), then depth in the landmark-only areas, then sections for nuclear and atomic physics and optics.
