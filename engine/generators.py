"""Problem generators for the discovery engine.

Each generator makes a problem whose ground truth it knows and the agent
does not. A generator never grades anything. Grading lives in checkers.py,
which recomputes every answer from the problem definition on its own code
path.

Every problem is a dict with at least:
  family:    which problem family made it
  seed:      the exact seed that made it
  gen:       the generator name
  version:   the generator version (GENERATOR_VERSION)

Replay rule: same seed, same version, same problem. Always.
"""

import random
from fractions import Fraction

GENERATOR_VERSION = "1.0.0"


# ---------------------------------------------------------------------------
# Family A: sequence rule discovery
#
# The generator picks a hidden rule, shows the agent the first SEE terms,
# and keeps the rest. The agent must propose a rule (see checkers.py for
# the proposal format). The hidden rule is stored as plain parameters,
# never as a callable the agent could inspect at grading time.
# ---------------------------------------------------------------------------

SEQ_SEE = 6
SEQ_GEN = "sequence-rules"


def gen_sequence(rng):
    kind = rng.choice(["linear", "quadratic", "geometric", "periodic", "recurrence"])
    if kind == "linear":
        params = {"a": rng.randint(-4, 5), "b": rng.randint(-6, 9)}
    elif kind == "quadratic":
        params = {"a": rng.choice([1, 1, 2, -1]), "b": rng.randint(-3, 4), "c": rng.randint(-4, 6)}
    elif kind == "geometric":
        params = {"a": rng.choice([1, 2, 3]), "r": rng.choice([2, 3, -2])}
    elif kind == "periodic":
        period = rng.randint(2, 4)
        params = {"period": period, "cycle": [rng.randint(0, 9) for _ in range(period)]}
    else:  # recurrence: s[n] = p*s[n-1] + q*s[n-2]
        params = {
            "p": rng.choice([1, 1, 2]),
            "q": rng.choice([1, -1, 1]),
            "s0": rng.randint(0, 3),
            "s1": rng.randint(1, 4),
        }
    truth = {"kind": kind, "params": params}
    seen = [_seq_value(truth, n) for n in range(SEQ_SEE)]
    return {
        "family": "sequence",
        "gen": SEQ_GEN,
        "version": GENERATOR_VERSION,
        "public": {"seen": seen, "see_count": SEQ_SEE},
        "truth": truth,
    }


def _seq_value(truth, n):
    kind, p = truth["kind"], truth["params"]
    if kind == "linear":
        return p["a"] * n + p["b"]
    if kind == "quadratic":
        return p["a"] * n * n + p["b"] * n + p["c"]
    if kind == "geometric":
        return p["a"] * (p["r"] ** n)
    if kind == "periodic":
        return p["cycle"][n % p["period"]]
    # recurrence, computed iteratively from the seeds
    if n == 0:
        return p["s0"]
    prev2, prev1 = p["s0"], p["s1"]
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, p["p"] * prev1 + p["q"] * prev2
    return prev1


# ---------------------------------------------------------------------------
# Family B: graph invariant hunt
#
# The generator picks a hidden property, shows the agent a small set of
# labelled graphs (property true or false), and keeps the property secret.
# The agent must propose a rule from the candidate pool named in
# runner.py. The checker tests the rule against the property on every
# graph on 4 nodes and on a seeded sample of graphs on 5 nodes.
# ---------------------------------------------------------------------------

GRAPH_GEN = "graph-properties"
GRAPH_PROPERTIES = [
    "bipartite",
    "has_triangle",
    "connected",
    "all_even_degrees",
    "has_leaf",
    "is_tree",
]


def all_edges(n):
    return [(i, j) for i in range(n) for j in range(i + 1, n)]


def gen_graph_problem(rng):
    prop = rng.choice(GRAPH_PROPERTIES)
    examples = []
    seen_graphs = set()
    tries = 0
    # 8 labelled examples, a mix of true and false, never repeated.
    while len(examples) < 8 and tries < 400:
        tries += 1
        n = 4
        edges = frozenset(e for e in all_edges(n) if rng.random() < 0.45)
        if edges in seen_graphs:
            continue
        seen_graphs.add(edges)
        label = _property_value(prop, n, edges)
        examples.append({"n": n, "edges": sorted(edges), "label": label})
    return {
        "family": "graph",
        "gen": GRAPH_GEN,
        "version": GENERATOR_VERSION,
        "public": {"examples": examples, "example_nodes": 4},
        "truth": {"property": prop},
    }


def _property_value(prop, n, edges):
    """Generator-side property definition. The checker has its own."""
    adj = {i: set() for i in range(n)}
    for i, j in edges:
        adj[i].add(j)
        adj[j].add(i)
    deg = {i: len(adj[i]) for i in range(n)}
    if prop == "has_triangle":
        return any(adj[i] & adj[j] for i, j in edges)
    if prop == "bipartite":
        color = {}
        for start in range(n):
            if start in color:
                continue
            color[start] = 0
            stack = [start]
            while stack:
                u = stack.pop()
                for v in adj[u]:
                    if v not in color:
                        color[v] = 1 - color[u]
                        stack.append(v)
                    elif color[v] == color[u]:
                        return False
        return True
    if prop == "connected":
        reached = set()
        stack = [0]
        while stack:
            u = stack.pop()
            if u not in reached:
                reached.add(u)
                stack.extend(adj[u])
        return len(reached) == n
    if prop == "all_even_degrees":
        return all(d % 2 == 0 for d in deg.values())
    if prop == "has_leaf":
        return any(d == 1 for d in deg.values())
    if prop == "is_tree":
        reached = set()
        stack = [0]
        while stack:
            u = stack.pop()
            if u not in reached:
                reached.add(u)
                stack.extend(adj[u])
        return len(reached) == n and len(edges) == n - 1
    raise ValueError(prop)


# ---------------------------------------------------------------------------
# Family C: extremal small cases
#
# Two alternating tasks, both small enough for the checker to find the
# true optimum by exhaustive search:
#   no3ap:    largest subset of {0..N-1} with no 3-term arithmetic
#             progression
#   trifree:  most edges in a triangle-free graph on n nodes
# The agent proposes a construction. Validity is public (anyone can test
# the property); the optimum is what the checker alone computes.
# ---------------------------------------------------------------------------

EXTREMAL_GEN = "extremal-small"


def gen_extremal(rng):
    task = rng.choice(["no3ap", "trifree"])
    if task == "no3ap":
        n = rng.randint(10, 14)
        public = {"task": task, "n": n, "universe": list(range(n))}
    else:
        n = rng.choice([5, 6])
        public = {"task": task, "n": n, "universe": all_edges(n)}
    return {
        "family": "extremal",
        "gen": EXTREMAL_GEN,
        "version": GENERATOR_VERSION,
        "public": public,
        "truth": {"task": task, "n": n},
    }


# ---------------------------------------------------------------------------
# Entry point used by runner.py
# ---------------------------------------------------------------------------

FAMILIES = {
    "sequence": gen_sequence,
    "graph": gen_graph_problem,
    "extremal": gen_extremal,
}


def make_problem(family, seed):
    rng = random.Random(seed)
    problem = FAMILIES[family](rng)
    problem["seed"] = seed
    return problem
