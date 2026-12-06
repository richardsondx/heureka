# Index of Skills

17 full skills, all generative moves. The first 12 were built from mathematics; the last 5 in the table were built from physics, for the Yang-Mills chain. Historical moves are the seed set. The agent's job is to combine and mutate them into new moves, and every invention goes back into the repo in the same format, as a candidate, per `INNOVATE.md`.

An agent does not need to read this table to pick a skill. `index.json` at the repo root is the machine-readable version: match your stuck-state against its stuck_state and triggers fields, then load the one skill file it points to. See `UTILIZATION.md`.

| id | name | domain | power in one line | trigger in one line |
|---|---|---|---|---|
| anomaly-hunting | Anomaly Hunting | all domains | Turns a result that should not happen into a sharp new question | A case keeps giving the wrong-looking answer and the field calls it noise |
| analogy-transfer | Analogy and Transfer | all domains | Imports a solved field's machinery into a stuck problem with the same structure | The problem's structure matches a known structure in another field |
| vary-a-sacred-assumption | Vary a Sacred Assumption | logic, geometry, foundations | Opens the space behind an assumption every approach shares | All attacks share one premise nobody states or defends |
| invent-a-representation | Invent a Representation | geometry, combinatorics, analysis | Makes a hidden pattern visible by changing the encoding | The pattern is suspected but the current notation hides it |
| unify-two-fields | Unify Two Fields | all domains | Merges two fields that study one structure under two names | Parallel results and vocabulary in two fields, same examples |
| thought-experiment | Thought Experiment | foundations, physics bridge | Extracts a principle or a contradiction from an imagined extreme case | A principle has never been tested in a case built to stress it |
| extremal-play | Extremal and Worst-Case Play | combinatorics, geometry, analysis | Finds a claim's true boundary, or the key object, at the extreme case | A size or quality parameter can be pushed to its limit |
| small-cases-pattern-hunting | Small Cases and Pattern Hunting | number theory, combinatorics | Produces a conjecture with data behind it from the first few cases | A size parameter n exists and small cases are computable |
| diagonal-invention | Diagonal Invention | set theory, logic, computation | Builds the object that escapes any system claiming to cover everything | A claim says a list or system handles all cases |
| invariance-hunting | Invariance Hunting | algebra, geometry, topology | Finds the quantity that never changes, which classifies and blocks | Objects transform repeatedly and reachability is in question |
| contradiction-as-exploration | Contradiction as Exploration | logic, number theory, geometry | Maps the world where the claim is false, which either collapses it or becomes a new field | The negation is a concrete, workable assumption |
| invent-a-new-object | Invent a New Object | algebra, number theory, analysis | Defines the object whose absence is blocking the work | A needed property keeps failing for the existing objects |
| renormalization-group-flow | Renormalization Group Flow | statistical mechanics, quantum field theory | Follows what survives when detail is thrown away scale by scale | Systems with different microscopics share exponents, ratios, or scaling laws |
| systematic-renormalization | Systematic Renormalization | quantum field theory | Turns structured divergences into a subtraction scheme with measured constants | Infinities recur in finitely many shapes and nest in patterns |
| constructive-limit | Constructive Limit | functional analysis, field theory | Builds the limit object at finite cutoff and removes the cutoff under uniform estimates | The target exists only as a limit and the estimates might depend on the cutoff |
| constructive-limit-existence | Constructive Limit Existence | field theory, probability | Proves the limit object exists, by tightness and compactness, before its properties are studied | Everyone reasons about a limit object nobody has proved exists |
| limit-from-structure | Limit from Structure | quantum mechanics | Proves a trade-off from the structure of the representation itself, with its equality cases | Every method hits the same wall and nobody knows if the wall is real |

## How the 12 cover the foundation

- Finding questions: anomaly-hunting, small-cases-pattern-hunting.
- Reframing: vary-a-sacred-assumption, contradiction-as-exploration, thought-experiment.
- Importing and merging: analogy-transfer, unify-two-fields.
- Building: invent-a-representation, invent-a-new-object, diagonal-invention.
- Probing structure: invariance-hunting, extremal-play.

Every landmark breakthrough in `COVERAGE-MATH.md` maps to at least one of the first 12 as its closest skill, even where its own full skill is still queued. Every prerequisite in the Yang-Mills chain in `COVERAGE-PHYSICS.md` now maps to a full skill among the 17. That mapping is what makes the coverage a contract instead of a reading list.
