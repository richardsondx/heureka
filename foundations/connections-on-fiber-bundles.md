# Foundation: Connections on Fiber Bundles

A foundation entry, not a skill. Several skills and the whole Yang-Mills chain rest on this geometry. An agent that does not know what is written here will misuse the word gauge field and will not be able to state what a Yang-Mills field is.

## What the agent must know

- A fiber bundle is a space built from a base space, the points, with a copy of one fixed space, the fiber, attached at every point. The total space is locally base times fiber, and globally it can twist. A tangent bundle and a Möbius band are the first examples: same local picture, different global twist.
- A section is a choice of one point in every fiber, varying continuously. A gauge field's matter field is a section. The field itself is not a section; it is the next item.
- Fibers at different points are separate spaces. Nothing in the bundle alone says how to compare a vector in one fiber with a vector in another. That comparison rule is extra data, and the extra data is the physics.
- A connection is that rule. Given a path in the base, the connection says how to carry a fiber element along the path: parallel transport. Equivalently, the connection is a Lie-algebra-valued one-form, usually written A, that splits every direction in the total space into a vertical part, along the fiber, and a horizontal part, the direction of transport.
- Curvature is the failure of parallel transport around a small closed loop to return a fiber element to itself. It is a two-form, usually written F, built from A. In gauge theory F is the field strength: the electromagnetic tensor in the abelian case, the Yang-Mills field strength in the non-abelian case. Zero curvature means the bundle's transport is path independent, which means the field is pure gauge, which means there is no field.
- A gauge transformation is a change of the local identification of the fibers, a change of frame at every point. A changes by a stated formula under it; F transforms in the adjoint representation; gauge-invariant quantities, traces of holonomies like Wilson loops, do not change at all. This is the invariance the skill invariance-hunting hunts in this geometry.
- For Yang-Mills specifically: the base is spacetime, the fiber carries a Lie group, usually SU(2) or SU(3), the connection is the gauge field, its curvature is the field strength, and the Yang-Mills action is the integral of the norm squared of F. The Clay problem asks about the quantum theory of exactly this object in four dimensions.

## Where it is used in this repo

- `COVERAGE-PHYSICS.md` sections 2, 6, 7, and 9: gauge invariance, Yang-Mills theory, lattice gauge theory (a lattice connection is the transport rule restricted to links, which is why Wilson's variables are group elements on links), and instantons (connections on bundles over the four-sphere, classified by an integer, the second Chern number).
- Skills: invariance-hunting (gauge invariance is invariance under change of frame), invent-a-representation (the lattice representation is transport data on links), limit-from-structure (the index theorem counts zero modes of operators coupled to a connection).

## The minimum check

An agent understands this foundation when it can do three things without prompting: state what changes and what does not under a gauge transformation; say why curvature, not the connection, is the physical field; and say what a Wilson loop measures. If it cannot, this file is the prerequisite task, per the foundation check.
