# Parent Hub: The Meta-Patterns of Discovery

This hub reads across all the skill groups. The skills give an agent moves. This hub gives the agent intuition: the patterns that the moves themselves share, and a way to choose a move from a stuck state that is faster than scanning every skill.

Read this file once, at the start of a research project, not before every move. For per-move selection during work, use `index.json` and `design/UTILIZATION.md`.

## The meta-patterns

These are patterns across the 12 moves, visible only when the instances in `coverage/COVERAGE-MATH.md` are grouped by move and compared. Each one is stated as a rule an agent can use.

### 1. Discovery starts from a misfit, not from a blank page
Every grouped move has instances that begin with something wrong: a null result, a failed law, a pattern with no explanation, a world that will not collapse. Even the constructive moves, inventing objects and representations, begin with a failure of the current objects or the current notation. Practical rule: if you cannot state the misfit in one sentence with its numbers or its smallest case, you are not ready to pick a move. Run anomaly-hunting or small-cases-pattern-hunting first, because those two moves manufacture the starting misfit when none is visible.

### 2. The creative step is always a construction, never a mood
Across all instances, the turn happens when someone builds a thing: a number, a coloring, a dictionary, a table, a falling chest, a set of numbers acting as a factor. No instance turns on deciding to be more creative. Practical rule: judge any run of any skill by one test, what new thing exists at the end that did not exist at the start. A run with no new thing was imitation, whatever its notes say.

### 3. Outsiders' tools do most of the heavy lifting
Transfer and unification instances account for a large share of the biggest breakthroughs in the coverage map: Riemann importing analysis into primes, Galois importing permutation structure into equations, Shannon importing entropy into communication. The home field's own tools usually produced the stuck state, so they rarely produce the exit. Practical rule: when two direct attacks on a problem have failed in the same place, the next move to try is analogy-transfer, not a third direct attack.

### 4. Assumptions are the highest-leverage target
Varying one assumption created geometry, relativity, and set theory's independence results. The pattern across instances: the assumption that falls is never the one the field was debating. It is the one built into the notation or the definitions, which is why listing assumptions, including ones hiding in definitions, is step 1 of vary-a-sacred-assumption. Practical rule: when a problem is old and heavily worked, spend the first session on the assumption list, not on new attacks. Old problems are old because the wall is load-bearing and invisible.

### 5. Extremes and small cases are the same instinct at two ends
Extremal-play and small-cases-pattern-hunting look different and share a core: replace the general problem with concrete instances you can fully control, and let the instances argue back. The pattern across instances: the discoverer learned something from the concrete case that no amount of general reasoning had produced, usually because the concrete case could not be argued with. Practical rule: alternate. A pattern from small cases gets stress-tested at the extremes. An extremal example gets explained by the small case table around it. One without the other produces either fragile conjectures or isolated examples.

### 6. New objects and new representations are the durable outputs
Theorems get absorbed and forgotten as separate events. Objects and notations, groups, ideals, coordinates, generating functions, entropy, stay in daily use for centuries. The pattern: the instances with the longest lives in the coverage map are the ones whose output was a thing other people could pick up. Practical rule: when choosing between two moves, prefer the one whose output is a reusable thing, an object or a representation, over the one whose output is a single answer. Reusable things compound across problems, and compounding is the point of this repo.

### 7. The negated world is a place, not a trap
Contradiction and diagonal instances share a finding: treating the false world, or the complete system, as real enough to build in is what produces the result. Shallow versions, assuming the opposite and waiting for it to collapse, produced nothing for 2,000 years on the parallel postulate. Practical rule: in any contradiction-shaped work, spend at least half the effort building the negated world's objects before looking for the collapse. The collapse, if it exists, lives inside those objects.

## Choosing a move from a stuck state

Use this table first. It compresses `index.json` into the seven situations that cover most stuck states in practice.

| your stuck state sounds like | first move | if that stalls, then |
|---|---|---|
| "Something here is wrong and nobody will look at it" | anomaly-hunting | vary-a-sacred-assumption on the assumption the anomaly violates |
| "I have no guess at all, not even a wrong one" | small-cases-pattern-hunting | invent-a-representation when the table shows a shape you cannot express |
| "Every approach I know starts the same way and dies in the same place" | vary-a-sacred-assumption | contradiction-as-exploration, live in the world where the shared start is false |
| "This reminds me of something, but not from this field" | analogy-transfer | unify-two-fields if the dictionary survives translation both ways |
| "The tools cannot say what I mean" | invent-a-representation | invent-a-new-object if the failure is a missing thing, not a missing notation |
| "A law or property keeps breaking for the objects I have" | invent-a-new-object | invariance-hunting to find what the broken law was protecting |
| "It should be impossible, or it should always work, and I cannot tell which" | extremal-play | invariance-hunting for the quantity that decides reachability |
| "The system claims to handle everything" | diagonal-invention | thought-experiment to state the limit in plain terms |
| "Two principles both feel right and I cannot reconcile them" | thought-experiment | anomaly-hunting to file the collision as a named anomaly |

## What historically came next

From `coverage/SEQUENCES.md`, mined from the ledger in `coverage/DISCOVERIES.md`. When you have just run a move, this table says which move most often came next in the discoveries that used it, and how many ledger discoveries support that step. Steps with fewer than 2 supporting discoveries are not listed. This is sequence guidance, not a rule: it says what worked next historically, in this ledger.

| you just ran | historically came next | times in the ledger | example discoveries |
|---|---|---|---|
| analogy-transfer | unify-two-fields | 6 | Zeta function links primes to analysis, Analysis Situs, algebraic topology founded, Probability axiomatized as measure |
| analogy-transfer | invent-a-representation | 4 | Univalent foundations, Representation theory, Quantum factoring |
| anomaly-hunting | invent-a-new-object | 7 | Unique factorization fails, ideals invented, Category theory, Fractal geometry and Hausdorff dimension |
| anomaly-hunting | unify-two-fields | 2 | Local-global principle, Fermat's Last Theorem via modularity |
| contradiction-as-exploration | invent-a-new-object | 3 | Infinitude of primes, Banach-Tarski paradox, Transcendence of e and pi |
| diagonal-invention | contradiction-as-exploration | 3 | Russell's paradox breaks naive set theory, Incompleteness theorems, Computability and the halting problem |
| diagonal-invention | invent-a-new-object | 2 | Diagonal argument, reals uncountable, Godel numbering, programs as numbers |
| extremal-play | invariance-hunting | 5 | Infinite descent, Sylvester-Gallai theorem, Poincare conjecture proved by Ricci flow |
| extremal-play | analogy-transfer | 3 | Brouwer's fixed point and degree theory, Central limit theorem, Probabilistic combinatorics: randomness as a proof and object source |
| invariance-hunting | extremal-play | 4 | Euclidean algorithm, Impossibility of solving the general quintic by radicals, Fixed point theorems |
| invariance-hunting | analogy-transfer | 4 | Quadratic reciprocity, Projective duality, Theorema Egregium, intrinsic curvature |
| invent-a-new-object | invariance-hunting | 9 | Infinitude of primes, Unique factorization fails, ideals invented, Transcendence of e and pi |
| invent-a-new-object | analogy-transfer | 5 | Independence of the continuum hypothesis, Linear algebra as a standalone subject, Public key cryptography |
| invent-a-representation | invent-a-new-object | 5 | Formal symbolic logic, Machine checked proof at research scale, Comparing infinite sets by bijection |
| invent-a-representation | small-cases-pattern-hunting | 4 | Cardinal and ordinal numbers, Calculus, independently twice, Fourier series |
| small-cases-pattern-hunting | invariance-hunting | 9 | Reverse mathematics: calibrating axiom strength, Euclidean algorithm, Quadratic reciprocity |
| small-cases-pattern-hunting | extremal-play | 5 | Probabilistic method, Szemeredi's theorem on arithmetic progressions, Law of large numbers |
| thought-experiment | invent-a-new-object | 2 | Public key cryptography, Zero knowledge proofs |
| unify-two-fields | invent-a-representation | 4 | Zeta function links primes to analysis, Analytic geometry, Calculus, independently twice |
| unify-two-fields | analogy-transfer | 4 | Prime number theorem, Fermat's Last Theorem via modularity, Analytic number theory: zeta function and prime distribution |
| vary-a-sacred-assumption | invent-a-new-object | 6 | Independence of the continuum hypothesis, Quaternions, Abstract algebra: structures as objects |
| vary-a-sacred-assumption | invent-a-representation | 3 | Large cardinals and inner models, Fourier series, Tropical geometry: algebra over a semifield shadows classical geometry |

## Counts with physics included

The tables above are mathematics only: they are mined from the 87-discovery ledger in `coverage/DISCOVERIES.md`. Physics instances now exist in the skill files (the Physics instances sections) and in `index.json`, where 60 physics entries carry a skills_used list. Counting those lists the same way gives physics counts, and adding them changes several rankings materially. Both counts stay visible: math is the ledger count, physics is the index count, combined is the sum. The physics counts are coarser than the ledger counts, because a physics skills_used list records the moves a breakthrough used, in order, but with less sequence detail than a ledger entry.

Pairs that change materially when physics is included:

| pair | math | physics | combined |
|---|---|---|---|
| invariance-hunting + invent-a-new-object | 12 | 8 | 20 |
| analogy-transfer + invent-a-new-object | 13 | 3 | 16 |
| analogy-transfer + invariance-hunting | 14 | 1 | 15 |
| analogy-transfer + invent-a-representation | 11 | 4 | 15 |
| invent-a-representation + small-cases-pattern-hunting | 9 | 6 | 15 |
| invariance-hunting + invent-a-representation | 3 | 8 | 11 |

The pair to notice is the last one. In mathematics, invariance-hunting and invent-a-representation barely travel together: 3 discoveries, the bottom of the ledger's pair list. In physics they are one of the strongest pairs: 8 entries, because physics repeatedly builds a representation in order to carry an invariance: Wigner's representations, the Hilbert space formalism, gauge theory itself. A hub trained on mathematics alone would underrate the first move to try on a physics stuck state.

Sequences that change materially when physics is included:

| sequence | math | physics | combined |
|---|---|---|---|
| invent-a-new-object then invariance-hunting | 9 | 2 | 11 |
| small-cases-pattern-hunting then invariance-hunting | 9 | 1 | 10 |
| invariance-hunting then invent-a-new-object | 3 | 6 | 9 |
| invent-a-representation then small-cases-pattern-hunting | 4 | 5 | 9 |
| invent-a-representation then invariance-hunting | 0 | 7 | 7 |
| anomaly-hunting then invent-a-new-object | 7 | 1 | 8 |

Two readings. First, the combined top sequence is unchanged in kind: build the object, then hunt what it preserves. Second, physics reverses one direction: in mathematics, invariance-hunting then invent-a-new-object is a minor sequence at 3; in physics it is 6, because the invariance demand comes first and forces the object: Weyl's demanded field, the gauge field, the Faddeev-Popov ghosts. And invent-a-representation then invariance-hunting, a sequence the mathematics ledger never shows, appears 7 times in physics. On a physics problem, after building a representation, the historically productive next move is to hunt its invariances, a routing the math-only table above does not contain.

## Routing learns from attempts

The choosing table above starts from history: famous instances, the prior. History gives the prior, and attempts give the correction. Every Discovery Loop pass now logs an attempt record in `eval/attempts/log.jsonl`, win or lose, per `eval/FAILURES.md`. As those records accumulate, the table's rankings are re-set by our own measured record: worked rate and cost per stuck state, per `eval/SELF-LEARNING.md`, with history and attempts shown side by side where they disagree. A move that is famous and repeatedly flat here gets ranked by the flat record, not by the fame.

The sharpest product of the attempt log is the trap detector. When one failure type repeats across different problems, the hub gains an entry that names the failure, the earliest observable sign that it is forming during a run, and the counter-move the records support. A trap detector turns a past failure into a mid-run warning: the next agent can spot, for example, a surface analogy at the dictionary step and rebuild the dictionary there, instead of discovering at the end that the whole run was flat. Trap detectors are added only by the aggregation rules in `eval/SELF-LEARNING.md`, and each one cites the attempt ids it came from.

## How intuition grows in this repo

Intuition, here, has a concrete meaning: choosing the right move on the first try more often over time. It grows from the log, not from rereading this hub. Every Discovery Loop log entry records the stuck state and the move that produced something. After enough entries, the log itself becomes training data for selection: which stuck-state phrasings led to which productive moves. When a selection pattern repeats three times in the log and is not in the table above, add it to the table. When a logged invention works twice, it is a candidate for promotion per `INNOVATE.md`. The hub is rewritten from the log, not from opinion.

## How cross-science instances change the hub

The sequence and pair tables above were built from mathematics instances. Physics instances have now joined the skill files and the index, and the section "Counts with physics included" above gives the combined counts where they change the picture; astrophysics, chemistry, and biology remain scaffolded in `sciences/`. As those sciences are mapped per `ADDING-A-SCIENCE.md`, their breakthroughs join the existing skills as instances, and that changes what the hub can claim.

A move seen in one science is a habit of that science. A move seen in three sciences, with a different surface form in each, is stronger evidence that the move is a real discovery pattern and not a local custom. Anomaly hunting is the early example to watch: a paradox in logic, a null result in physics, a contaminated plate in biology. If the core holds across all three, the hub can recommend it on a stuck state in a fourth science with a straight face.

So the hub tracks, for each move, two things it does not track yet: in how many sciences the move has instances, and whether any instance breaks the move's pattern statement. When the data exists, each meta-pattern above gets labelled universal (seen across sciences), science-specific (seen in one, with a reason it belongs there), or untested outside its home science. Until then, the seven meta-patterns above should be read as mathematics-tested, and the pair and sequence counts as mathematics-plus-physics, with the two counts always shown separately so the difference stays visible. A pattern that fails in a new science is not an embarrassment to hide: it gets rewritten to fit all its instances, or split, and the change is the hub learning where the pattern's edge is.

## What this hub cannot do

It cannot rank moves for a problem it has not seen stated. A stuck state described vaguely gets a vague row of the table. The hub's first demand is always the same: state the misfit exactly, then choose.
