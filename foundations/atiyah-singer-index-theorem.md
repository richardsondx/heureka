# Foundation: The Atiyah-Singer Index Theorem

A foundation entry. The breakthrough, Atiyah and Singer, 1963, is a coverage entry in `COVERAGE-MATH.md` section 11 and in `COVERAGE-PHYSICS.md` section 9, an instance of unify-two-fields. This note records what an agent must know to use it in gauge theory.

## What the agent must know

- An elliptic operator, the Dirac operator is the central example, has a kernel, its zero modes, and a cokernel. The analytic index is the dimension of the kernel minus the dimension of the cokernel: solutions counted with a sign.
- The topological index is computed from the geometry of the underlying bundle and manifold, by characteristic classes, with no analysis and no solving of any equation.
- The theorem: the two indices are equal. A count that seems to require solving a partial differential equation is already fixed by topology, so it cannot change under continuous deformations of the operator or the metric.
- Why gauge theory cares: couple the Dirac operator to a gauge connection. Its zero modes in an instanton background are counted by the instanton number. The count is exact, deformation-proof, and it is the input to anomaly computations: the axial anomaly is, at root, the statement that the measure over fermion zero modes is not invariant, and the index is what makes that statement a number instead of an argument.
- The theorem is also the template for a family: the heat kernel proof shows the index as a short-time limit in which a trace localizes, which is a constructive-limit shape inside a unification result.

## The minimum check

An agent understands this foundation when it can say: what the analytic and topological indices are, why their equality makes zero mode counts in instanton backgrounds exact, and where the count enters the anomaly.
