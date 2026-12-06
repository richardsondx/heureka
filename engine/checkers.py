"""Exact checkers for the discovery engine.

Trust rule: an attempt outcome counts only when code in this file decided
it. Checkers share no code with the agent strategies in runner.py, and for
the graph and extremal families they recompute the ground truth from the
problem definition instead of trusting the generator's stored answer.

Everything here is exact: integers, fractions, exhaustive search. No
floating point, no sampling where enumeration is affordable, and where a
sample is used (graphs on 5 nodes) the sample is seeded and replayable.
"""

import itertools
import random
from fractions import Fraction

# ---------------------------------------------------------------------------
# Family A: sequence rules
#
# A proposal is a dict {"kind": ..., "params": {...}} using the same rule
# kinds the generator uses, plus "constant". The checker evaluates the
# proposal and the hidden truth as two separate functions and compares
# them on indices the agent never saw.
# ---------------------------------------------------------------------------

SEQ_HIDDEN = range(6, 21)  # indices 6..20, never shown to the agent


def _proposal_value(prop, n):
    kind, p = prop["kind"], prop["params"]
    if kind == "constant":
        return p["c"]
    if kind == "linear":
        return p["a"] * n + p["b"]
    if kind == "quadratic":
        return p["a"] * n * n + p["b"] * n + p["c"]
    if kind == "geometric":
        return p["a"] * (Fraction(p["r"]) ** n)
    if kind == "periodic":
        return p["cycle"][n % len(p["cycle"])]
    if kind == "recurrence":
        if n == 0:
            return p["s0"]
        prev2, prev1 = p["s0"], p["s1"]
        for _ in range(2, n + 1):
            prev2, prev1 = prev1, p["p"] * prev1 + p["q"] * prev2
        return prev1
    raise ValueError(kind)


def _truth_value(truth, n):
    # Deliberately a second, separate implementation of the same maths.
    kind, p = truth["kind"], truth["params"]
    if kind == "linear":
        return n * p["a"] + p["b"]
    if kind == "quadratic":
        return p["c"] + n * (p["b"] + n * p["a"])
    if kind == "geometric":
        out = p["a"]
        for _ in range(n):
            out *= p["r"]
        return out
    if kind == "periodic":
        return p["cycle"][n % p["period"]]
    if kind == "recurrence":
        seq = [p["s0"], p["s1"]]
        while len(seq) <= n:
            seq.append(p["p"] * seq[-1] + p["q"] * seq[-2])
        return seq[n]
    raise ValueError(kind)


def check_sequence(problem, proposal):
    """Returns matched count over the hidden indices."""
    if proposal is None:
        return {"matched": 0, "total": len(SEQ_HIDDEN), "first_break": SEQ_HIDDEN[0]}
    matched = 0
    first_break = None
    for n in SEQ_HIDDEN:
        try:
            got = _proposal_value(proposal, n)
        except Exception:
            got = None
        if got is not None and Fraction(got) == Fraction(_truth_value(problem["truth"], n)):
            matched += 1
        elif first_break is None:
            first_break = n
    return {"matched": matched, "total": len(SEQ_HIDDEN), "first_break": first_break}


# ---------------------------------------------------------------------------
# Family B: graph properties and candidate rules
#
# Checker-side definitions use adjacency matrices. The agent's candidate
# rules live in runner.py with their own implementations; the names are
# the shared contract, the code is not.
# ---------------------------------------------------------------------------


def _matrix(n, edges):
    m = [[0] * n for _ in range(n)]
    for i, j in edges:
        m[i][j] = 1
        m[j][i] = 1
    return m


def property_holds(prop, n, edges):
    m = _matrix(n, edges)
    deg = [sum(row) for row in m]
    if prop == "has_triangle":
        for i, j, k in itertools.combinations(range(n), 3):
            if m[i][j] and m[j][k] and m[i][k]:
                return True
        return False
    if prop == "bipartite":
        # A graph is bipartite iff it has no odd cycle; check via BFS layers.
        layer = [-1] * n
        for s in range(n):
            if layer[s] != -1:
                continue
            layer[s] = 0
            queue = [s]
            while queue:
                u = queue.pop()
                for v in range(n):
                    if m[u][v]:
                        if layer[v] == -1:
                            layer[v] = layer[u] ^ 1
                            queue.append(v)
                        elif layer[v] == layer[u]:
                            return False
        return True
    if prop == "connected":
        seen = [False] * n
        seen[0] = True
        queue = [0]
        while queue:
            u = queue.pop()
            for v in range(n):
                if m[u][v] and not seen[v]:
                    seen[v] = True
                    queue.append(v)
        return all(seen)
    if prop == "all_even_degrees":
        return all(d % 2 == 0 for d in deg)
    if prop == "has_leaf":
        return 1 in deg
    if prop == "is_tree":
        return property_holds("connected", n, edges) and len(edges) == n - 1
    raise ValueError(prop)


def rule_predicts(rule, n, edges):
    """Checker-side evaluation of a named candidate rule."""
    m = _matrix(n, edges)
    deg = [sum(row) for row in m]
    if rule in (
        "bipartite",
        "has_triangle",
        "connected",
        "all_even_degrees",
        "has_leaf",
        "is_tree",
    ):
        return property_holds(rule, n, edges)
    if rule == "edge_count_even":
        return len(edges) % 2 == 0
    if rule == "has_vertex_degree_at_least_3":
        return max(deg) >= 3
    if rule == "edge_count_at_least_n":
        return len(edges) >= n
    if rule == "has_cycle":
        # A cycle exists iff edges >= vertices in some component; for these
        # small graphs: edges - n + (number of components) >= 1.
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for i, j in edges:
            ri, rj = find(i), find(j)
            if ri == rj:
                return True
            parent[ri] = rj
        return False
    if rule == "is_complete":
        return len(edges) == n * (n - 1) // 2
    if rule == "always_true":
        return True
    if rule == "always_false":
        return False
    raise ValueError(rule)


def _all_graphs(n):
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    for mask in range(1 << len(pairs)):
        yield [pairs[b] for b in range(len(pairs)) if mask & (1 << b)]


def check_graph(problem, rule):
    """Agreement of a proposed rule with the hidden property.

    Exact on every graph on 4 nodes (64 graphs). Then a seeded sample of
    200 graphs on 5 nodes, replayable from the problem seed.
    """
    prop = problem["truth"]["property"]
    agree = 0
    total = 0
    first_miss = None
    for edges in _all_graphs(4):
        total += 1
        if rule_predicts(rule, 4, edges) == property_holds(prop, 4, edges):
            agree += 1
        elif first_miss is None:
            first_miss = {"n": 4, "edges": edges}
    rng = random.Random(problem["seed"] * 7919 + 13)
    pairs5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    for _ in range(200):
        edges = [e for e in pairs5 if rng.random() < 0.45]
        total += 1
        if rule_predicts(rule, 5, edges) == property_holds(prop, 5, edges):
            agree += 1
        elif first_miss is None:
            first_miss = {"n": 5, "edges": edges}
    return {"agree": agree, "total": total, "first_miss": first_miss}


# ---------------------------------------------------------------------------
# Family C: extremal small cases
#
# The checker finds the true optimum by exhaustive search, on its own.
# Optima are cached per (task, n) because the exhaustive search is the
# expensive part and the optimum is a fact about the task, not the run.
# ---------------------------------------------------------------------------

_optimum_cache = {}


def _no3ap_valid(subset):
    s = set(subset)
    for a in s:
        for b in s:
            if a < b and (a + b) % 2 == 0 and (a + b) // 2 in s and (a + b) // 2 not in (a, b):
                return False
    return True


def _no3ap_optimum(n):
    key = ("no3ap", n)
    if key in _optimum_cache:
        return _optimum_cache[key]
    best = 0
    for mask in range(1 << n):
        size = bin(mask).count("1")
        if size <= best:
            continue
        subset = [i for i in range(n) if mask & (1 << i)]
        if _no3ap_valid(subset):
            best = size
    _optimum_cache[key] = best
    return best


def _trifree_valid(edges):
    edge_set = set(tuple(sorted(e)) for e in edges)
    nodes = sorted({x for e in edge_set for x in e})
    for i, j, k in itertools.combinations(nodes, 3):
        if (i, j) in edge_set and (j, k) in edge_set and (i, k) in edge_set:
            return False
    return True


def _trifree_optimum(n):
    key = ("trifree", n)
    if key in _optimum_cache:
        return _optimum_cache[key]
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    best = 0
    for mask in range(1 << len(pairs)):
        size = bin(mask).count("1")
        if size <= best:
            continue
        edges = [pairs[b] for b in range(len(pairs)) if mask & (1 << b)]
        if _trifree_valid(edges):
            best = size
    _optimum_cache[key] = best
    return best


def check_extremal(problem, proposal):
    task, n = problem["truth"]["task"], problem["truth"]["n"]
    if task == "no3ap":
        subset = proposal.get("subset", []) if proposal else []
        valid = (
            len(set(subset)) == len(subset)
            and all(0 <= x < n for x in subset)
            and _no3ap_valid(subset)
        )
        return {"valid": valid, "size": len(subset), "optimum": _no3ap_optimum(n)}
    edges = proposal.get("edges", []) if proposal else []
    edges = [tuple(sorted(e)) for e in edges]
    valid = (
        len(set(edges)) == len(edges)
        and all(0 <= i < j < n for i, j in edges)
        and _trifree_valid(edges)
    )
    return {"valid": valid, "size": len(edges), "optimum": _trifree_optimum(n)}
