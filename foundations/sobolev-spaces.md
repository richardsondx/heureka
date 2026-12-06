# Foundation: Sobolev Spaces

A foundation entry. The breakthrough itself, Sobolev, 1935 to 1938, is a coverage entry in `COVERAGE-MATH.md` section 6 and in `COVERAGE-PHYSICS.md` section 8, an instance of invent-a-new-object. This note records what an agent must know to use it, because constructive field theory and every variational argument in the Yang-Mills chain quietly stand on it.

## What the agent must know

- A Sobolev space W^{k,p} is a space of functions whose derivatives up to order k, taken in the weak sense, are all in L^p. A weak derivative is defined by integration by parts against smooth test functions, so functions with corners and jumps can have derivatives as functions or as distributions.
- Why it exists: variational problems, minimize an energy, naturally produce minimizing sequences with no classical limit. In a Sobolev space the same sequence has a limit, the limit is a weak solution of the Euler-Lagrange equation, and regularity theory then asks whether the weak solution is actually smooth. Existence first, smoothness second: the same two-step shape as constructive-limit-existence.
- The Sobolev embedding theorems say when a Sobolev function is automatically continuous, or has derivatives in a better space than assumed. The critical exponent depends on the dimension, and dimension four, the Yang-Mills dimension, is the borderline case for the embeddings the gauge theory needs. That borderline behavior is one reason four dimensions is the hard dimension.
- The Rellich compactness theorem: bounded sets in a Sobolev space are precompact in the weaker norms below the critical one. This is the compactness that limit arguments in PDE extract subsequences from, the same role tightness plays for measures.
- For gauge theory: connections of finite Yang-Mills action are handled as Sobolev-class connections, instantons are finite-action critical points found variationally, and Uhlenbeck's compactness theorem for connections is the gauge version of Rellich: a sequence of connections with bounded action has, after gauge transformations, a convergent subsequence, with bubbling as the named failure mode.

## The minimum check

An agent understands this foundation when it can say: what a weak derivative is, why a minimizing sequence needs a Sobolev space to converge in, and why dimension four is the critical dimension for the embeddings used in gauge theory.
