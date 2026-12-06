"""Runner: baseline and skill-guided strategies against the checkers.

Two strategies face the same seeded problems:

  baseline:      no repo skill. One fixed cheap heuristic per family.
  skill-guided:  a minimal hard-coded procedure version of two repo
                 skills: small-cases-pattern-hunting (compute the table,
                 fit the simplest rule, predict before checking) and
                 invariance-hunting (test every candidate quantity
                 against every example, discard on first disagreement).
                 For the extremal family the guided strategy is
                 extremal-play: push constructions to their edge and
                 improve them systematically.

Neither strategy ever sees a checker or a ground truth. The checkers in
checkers.py grade every artifact after the run. The runner only records
what the checker decided, in the attempts/log.jsonl format defined in
../attempts/README.md, with the generator name, version, and seed carried
in cost_note so every record can be replayed exactly.

Usage: python3 runner.py [--seq N] [--graph N] [--extremal N]
Writes sample_log.jsonl beside this file and prints a summary.
"""

import argparse
import json
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import checkers
import generators

HERE = os.path.dirname(os.path.abspath(__file__))
LOG_PATH = os.path.join(HERE, "sample_log.jsonl")
RUN_DATE = "2026-12-04"


# ---------------------------------------------------------------------------
# Agent-side helpers. The agent has its own implementations of everything
# it uses. Sharing code with the checker would break the trust rule.
# ---------------------------------------------------------------------------


def agent_seq_value_from_fit(kind, params, n):
    if kind == "constant":
        return params["c"]
    if kind == "linear":
        return params["a"] * n + params["b"]
    if kind == "quadratic":
        return params["a"] * n * n + params["b"] * n + params["c"]
    if kind == "geometric":
        return params["a"] * (params["r"] ** n)
    if kind == "periodic":
        return params["cycle"][n % len(params["cycle"])]
    if kind == "recurrence":
        seq = [params["s0"], params["s1"]]
        while len(seq) <= n:
            seq.append(params["p"] * seq[-1] + params["q"] * seq[-2])
        return seq[n]
    raise ValueError(kind)


def agent_graph_adj(n, edges):
    adj = {i: set() for i in range(n)}
    for i, j in edges:
        adj[i].add(j)
        adj[j].add(i)
    return adj


def agent_rule(rule, n, edges):
    adj = agent_graph_adj(n, edges)
    deg = [len(adj[i]) for i in range(n)]
    if rule == "edge_count_even":
        return len(edges) % 2 == 0
    if rule == "has_vertex_degree_at_least_3":
        return any(d >= 3 for d in deg)
    if rule == "edge_count_at_least_n":
        return len(edges) >= n
    if rule == "has_cycle":
        return any(len(adj[i] & adj[j]) > 0 or False for i, j in edges) or _agent_has_cycle(n, edges)
    if rule == "is_complete":
        return len(edges) == n * (n - 1) // 2
    if rule == "bipartite":
        side = {}
        for s in range(n):
            if s in side:
                continue
            side[s] = 0
            stack = [s]
            while stack:
                u = stack.pop()
                for v in adj[u]:
                    if v not in side:
                        side[v] = side[u] ^ 1
                        stack.append(v)
                    elif side[v] == side[u]:
                        return False
        return True
    if rule == "has_triangle":
        return any(k in adj[i] for i, j in edges for k in adj[i] & adj[j])
    if rule == "connected":
        seen, stack = set(), [0]
        while stack:
            u = stack.pop()
            if u not in seen:
                seen.add(u)
                stack.extend(adj[u])
        return len(seen) == n
    if rule == "all_even_degrees":
        return all(d % 2 == 0 for d in deg)
    if rule == "has_leaf":
        return any(d == 1 for d in deg)
    if rule == "is_tree":
        seen, stack = set(), [0]
        while stack:
            u = stack.pop()
            if u not in seen:
                seen.add(u)
                stack.extend(adj[u])
        return len(seen) == n and len(edges) == n - 1
    if rule == "always_true":
        return True
    if rule == "always_false":
        return False
    raise ValueError(rule)


def _agent_has_cycle(n, edges):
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


def agent_no3ap_ok(subset):
    s = sorted(subset)
    present = set(s)
    for x in range(len(s)):
        for y in range(x + 1, len(s)):
            for z in range(y + 1, len(s)):
                if s[x] + s[z] == 2 * s[y]:
                    return False
    return True


def agent_trifree_ok(edges):
    es = set(tuple(sorted(e)) for e in edges)
    nodes = sorted({x for e in es for x in e})
    for i in nodes:
        for j in nodes:
            for k in nodes:
                if i < j < k and (i, j) in es and (j, k) in es and (i, k) in es:
                    return False
    return True


# ---------------------------------------------------------------------------
# Baseline strategies: one fixed cheap heuristic per family.
# ---------------------------------------------------------------------------


def baseline_sequence(problem):
    seen = problem["public"]["seen"]
    d = seen[-1] - seen[-2]
    proposal = {"kind": "linear", "params": {"a": d, "b": seen[-1] - d * (len(seen) - 1)}}
    return proposal, 1, [], "linear extrapolation from the last two seen terms"


def baseline_graph(problem):
    examples = problem["public"]["examples"]
    trues = sum(1 for e in examples if e["label"])
    rule = "always_true" if trues >= len(examples) - trues else "always_false"
    return rule, 1, [], "constant rule: the majority label of the examples"


def baseline_extremal(problem):
    pub = problem["public"]
    if pub["task"] == "no3ap":
        chosen = []
        for x in pub["universe"]:
            if agent_no3ap_ok(chosen + [x]):
                chosen.append(x)
        return {"task": "no3ap", "subset": chosen}, len(pub["universe"]), [], "greedy in natural order"
    chosen = []
    for e in pub["universe"]:
        if agent_trifree_ok(chosen + [e]):
            chosen.append(e)
    return {"task": "trifree", "edges": chosen}, len(pub["universe"]), [], "greedy in natural order"


# ---------------------------------------------------------------------------
# Skill-guided strategies: repo skills as procedures.
# ---------------------------------------------------------------------------


def skill_sequence(problem):
    """small-cases-pattern-hunting: table first, simplest rule that fits
    every seen term, in a fixed simplicity order. Predict, then stop."""
    seen = problem["public"]["seen"]
    ruled_out = []
    tested = 0

    def fits(kind, params):
        return all(
            Fraction(agent_seq_value_from_fit(kind, params, n)) == Fraction(seen[n])
            for n in range(len(seen))
        )

    candidates = []
    candidates.append(("constant", {"c": seen[0]}))
    for period in (2, 3, 4):
        candidates.append(("periodic", {"cycle": seen[:period]}))
    d0 = seen[1] - seen[0]
    candidates.append(("linear", {"a": d0, "b": seen[0]}))
    if seen[0] != 0 and all(s != 0 for s in seen):
        candidates.append(("geometric", {"a": seen[0], "r": Fraction(seen[1], seen[0])}))
    sd = (seen[2] - seen[1]) - (seen[1] - seen[0])
    a = Fraction(sd, 2)
    candidates.append(("quadratic", {"a": a, "b": (seen[1] - seen[0]) - a, "c": seen[0]}))
    # recurrence s[n] = p*s[n-1] + q*s[n-2], solved exactly from terms 0..3
    det = seen[1] * seen[1] - seen[0] * seen[2]
    if det != 0:
        p = Fraction(seen[2] * seen[1] - seen[0] * seen[3], det)
        q = Fraction(seen[1] * seen[3] - seen[2] * seen[2], det)
        candidates.append(("recurrence", {"p": p, "q": q, "s0": seen[0], "s1": seen[1]}))

    for kind, params in candidates:
        tested += 1
        if fits(kind, params):
            clean = {
                k: (int(v) if isinstance(v, Fraction) and v.denominator == 1 else v)
                for k, v in params.items()
            }
            return {"kind": kind, "params": clean}, tested, ruled_out, "simplest rule fitting every seen term: " + kind
        ruled_out.append(kind + " fit failed on the seen terms")
    return None, tested, ruled_out, "no candidate rule fit the seen terms"


GRAPH_CANDIDATE_POOL = [
    "edge_count_even",
    "has_vertex_degree_at_least_3",
    "edge_count_at_least_n",
    "has_cycle",
    "is_complete",
    "bipartite",
    "has_triangle",
    "connected",
    "all_even_degrees",
    "has_leaf",
    "is_tree",
]


def skill_graph(problem):
    """invariance-hunting: test every candidate quantity against every
    example, discard a candidate the first time it disagrees, keep the
    first survivor in pool order."""
    examples = problem["public"]["examples"]
    ruled_out = []
    tested = 0
    for rule in GRAPH_CANDIDATE_POOL:
        tested += 1
        bad = None
        for idx, ex in enumerate(examples):
            if agent_rule(rule, ex["n"], [tuple(e) for e in ex["edges"]]) != ex["label"]:
                bad = idx
                break
        if bad is None:
            return rule, tested, ruled_out, "first candidate surviving every labelled example: " + rule
        ruled_out.append(rule + " disagreed with example " + str(bad))
    return "always_true", tested, ruled_out, "no candidate survived every example, fell back to majority constant"


def skill_extremal(problem):
    """extremal-play: build the extreme construction directly, then try
    to improve it edge by edge and element by element."""
    pub = problem["public"]
    steps = 0
    if pub["task"] == "no3ap":
        n = pub["n"]
        best = []

        def search(start, chosen):
            nonlocal best, steps
            steps += 1
            if len(chosen) + (n - start) <= len(best):
                return
            if start == n:
                if len(chosen) > len(best):
                    best = list(chosen)
                return
            if agent_no3ap_ok(chosen + [start]):
                chosen.append(start)
                search(start + 1, chosen)
                chosen.pop()
            search(start + 1, chosen)

        search(0, [])
        return {"task": "no3ap", "subset": best}, steps, [], "branch and bound search over all subsets, agent side"
    n = pub["n"]
    best = []
    for k in range(1, n):
        left = set(range(k))
        edges = [(i, j) for i in range(n) for j in range(n) if i < j and ((i in left) != (j in left))]
        steps += 1
        if len(edges) > len(best):
            best = edges
    improved = True
    while improved:
        improved = False
        for e in pub["universe"]:
            e = tuple(e)
            steps += 1
            if e not in [tuple(x) for x in best] and agent_trifree_ok(best + [e]):
                best = best + [e]
                improved = True
    return {"task": "trifree", "edges": [list(e) for e in best]}, steps, [], "balanced complete bipartite construction, then greedy edge additions"


STRATEGIES = {
    "baseline": {"sequence": baseline_sequence, "graph": baseline_graph, "extremal": baseline_extremal},
    "skill-guided": {"sequence": skill_sequence, "graph": skill_graph, "extremal": skill_extremal},
}

SKILL_IDS = {
    ("skill-guided", "sequence"): "small-cases-pattern-hunting",
    ("skill-guided", "graph"): "invariance-hunting",
    ("skill-guided", "extremal"): "extremal-play",
    ("baseline", "sequence"): "baseline-no-skill",
    ("baseline", "graph"): "baseline-no-skill",
    ("baseline", "extremal"): "baseline-no-skill",
}

STUCK_STATES = {
    "sequence": "a general rule is wanted and nobody has a guess to test yet",
    "graph": "objects come in endless variety and a way is needed to tell when two are really the same, or really different",
    "extremal": "the largest valid construction is wanted and its size is unknown",
}

DOMAINS = {
    "sequence": "invented sequence rules",
    "graph": "invented graph properties",
    "extremal": "invented extremal problems",
}


# ---------------------------------------------------------------------------
# Grading: the checker decides, the runner only translates its verdict
# into the outcome scale and failure taxonomy of FAILURES.md.
# ---------------------------------------------------------------------------


def grade(family, strategy, problem, proposal, verdict):
    if family == "sequence":
        matched, total = verdict["matched"], verdict["total"]
        if matched == total:
            return "worked", "none", "rule matched all " + str(total) + " hidden terms"
        if matched >= total // 2:
            ft = "small-case-mirage" if strategy == "skill-guided" else "wrong-move"
            return "partial", ft, "rule matched " + str(matched) + " of " + str(total) + " hidden terms, first break at index " + str(verdict["first_break"])
        ft = "small-case-mirage" if strategy == "skill-guided" else "wrong-move"
        return "flat", ft, "rule matched only " + str(matched) + " of " + str(total) + " hidden terms, first break at index " + str(verdict["first_break"])
    if family == "graph":
        agree, total = verdict["agree"], verdict["total"]
        if agree == total:
            return "worked", "none", "rule agreed with the hidden property on all " + str(total) + " test graphs"
        if agree >= int(0.85 * total):
            ft = "small-case-mirage" if strategy == "skill-guided" else "wrong-move"
            return "partial", ft, "rule agreed on " + str(agree) + " of " + str(total) + " test graphs, first miss " + json.dumps(verdict["first_miss"])
        ft = "small-case-mirage" if strategy == "skill-guided" else "wrong-move"
        return "flat", ft, "rule agreed on only " + str(agree) + " of " + str(total) + " test graphs, first miss " + json.dumps(verdict["first_miss"])
    # extremal
    if not verdict["valid"]:
        return "flat", "wrong-move", "construction was not valid"
    if verdict["size"] == verdict["optimum"]:
        return "worked", "none", "construction reached the exhaustive optimum " + str(verdict["optimum"])
    return "partial", "too-costly", "valid construction of size " + str(verdict["size"]) + ", optimum is " + str(verdict["optimum"])


def describe_proposal(family, proposal):
    if proposal is None:
        return "nothing"
    if family == "sequence":
        return "rule " + proposal["kind"] + " " + json.dumps(proposal["params"], default=str)
    if family == "graph":
        return "rule " + str(proposal)
    if proposal["task"] == "no3ap":
        return "subset " + json.dumps(proposal["subset"])
    return "edge set with " + str(len(proposal["edges"])) + " edges"


# ---------------------------------------------------------------------------
# Checker hand tests: known-correct must pass, known-wrong must fail.
# ---------------------------------------------------------------------------


def self_test():
    lines = []
    # Sequence: truth is 2n+3.
    prob = {"truth": {"kind": "linear", "params": {"a": 2, "b": 3}}, "seed": 1}
    good = checkers.check_sequence(prob, {"kind": "linear", "params": {"a": 2, "b": 3}})
    bad = checkers.check_sequence(prob, {"kind": "linear", "params": {"a": 2, "b": 4}})
    lines.append("hand test sequence: correct rule matched " + str(good["matched"]) + "/" + str(good["total"]) + " (pass expected full), wrong rule matched " + str(bad["matched"]) + "/" + str(bad["total"]) + " (pass expected 0)")
    assert good["matched"] == good["total"] and bad["matched"] == 0
    # Graph: hidden property bipartite.
    prob = {"truth": {"property": "bipartite"}, "seed": 7}
    good = checkers.check_graph(prob, "bipartite")
    bad = checkers.check_graph(prob, "has_triangle")
    lines.append("hand test graph: correct rule agreed " + str(good["agree"]) + "/" + str(good["total"]) + " (pass expected full), wrong rule agreed " + str(bad["agree"]) + "/" + str(bad["total"]) + " (pass expected less than full)")
    assert good["agree"] == good["total"] and bad["agree"] < bad["total"]
    # Extremal no3ap: [0,1,4,6,9] has no 3-term progression; [0,1,2] is one.
    prob = {"truth": {"task": "no3ap", "n": 10}}
    good = checkers.check_extremal(prob, {"subset": [0, 1, 4, 6, 9]})
    bad = checkers.check_extremal(prob, {"subset": [0, 1, 2]})
    lines.append("hand test extremal no3ap: valid set size " + str(good["size"]) + " valid=" + str(good["valid"]) + " optimum=" + str(good["optimum"]) + " (pass expected valid), progression set valid=" + str(bad["valid"]) + " (pass expected False)")
    assert good["valid"] and not bad["valid"]
    # Extremal trifree: K_{3,3} is triangle free and optimal on 6 nodes; a triangle is not.
    k33 = [[i, j] for i in range(3) for j in range(3, 6)]
    prob = {"truth": {"task": "trifree", "n": 6}}
    good = checkers.check_extremal(prob, {"edges": k33})
    bad = checkers.check_extremal(prob, {"edges": [[0, 1], [1, 2], [0, 2]]})
    lines.append("hand test extremal trifree: K33 size " + str(good["size"]) + " valid=" + str(good["valid"]) + " optimum=" + str(good["optimum"]) + " (pass expected valid and optimal), triangle valid=" + str(bad["valid"]) + " (pass expected False)")
    assert good["valid"] and good["size"] == good["optimum"] and not bad["valid"]
    lines.append("hand tests: all 4 passed")
    return lines


# ---------------------------------------------------------------------------
# Main run
# ---------------------------------------------------------------------------


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seq", type=int, default=40)
    parser.add_argument("--graph", type=int, default=40)
    parser.add_argument("--extremal", type=int, default=30)
    parser.add_argument("--base-seed", type=int, default=100000)
    args = parser.parse_args()

    out_lines = []
    for line in self_test():
        print(line)
        out_lines.append(line)

    counts = {"sequence": args.seq, "graph": args.graph, "extremal": args.extremal}
    records = []
    stats = {}
    attempt_no = 0
    for family, count in counts.items():
        for i in range(count):
            seed = args.base_seed + {"sequence": 0, "graph": 10000, "extremal": 20000}[family] + i
            problem = generators.make_problem(family, seed)
            for strategy in ("baseline", "skill-guided"):
                attempt_no += 1
                proposal, cost, ruled_out, note = STRATEGIES[strategy][family](problem)
                if family == "sequence":
                    verdict = checkers.check_sequence(problem, proposal)
                elif family == "graph":
                    verdict = checkers.check_graph(problem, proposal)
                else:
                    verdict = checkers.check_extremal(problem, proposal)
                outcome, failure_type, verdict_note = grade(family, strategy, problem, proposal, verdict)
                key = (strategy, family)
                s = stats.setdefault(key, {"attempts": 0, "worked": 0, "partial": 0, "flat": 0, "blocked": 0, "failures": {}})
                s["attempts"] += 1
                s[outcome] += 1
                if failure_type != "none":
                    s["failures"][failure_type] = s["failures"].get(failure_type, 0) + 1
                record = {
                    "attempt_id": "att-" + str(attempt_no).zfill(4),
                    "example": False,
                    "date": RUN_DATE,
                    "problem": family + " problem from " + problem["gen"] + " seed " + str(seed) + ": " + json.dumps(problem["public"], default=str)[:220],
                    "domain": DOMAINS[family],
                    "stuck_state": STUCK_STATES[family],
                    "skill_used": SKILL_IDS[(strategy, family)],
                    "steps_run": list(range(1, max(1, min(cost, 9)) + 1)),
                    "steps_note": note,
                    "produced": describe_proposal(family, proposal),
                    "outcome": outcome,
                    "failure_type": failure_type,
                    "ruled_out": ruled_out + [verdict_note],
                    "cost_steps": cost,
                    "cost_note": "generator " + problem["gen"] + " v" + problem["version"] + ", seed " + str(seed) + ", strategy " + strategy,
                    "next_try": "replay with a different move from the hub table" if outcome in ("flat", "partial") else "hand off the produced artifact to the next loop step",
                }
                records.append(record)

    with open(LOG_PATH, "w") as f:
        for r in records:
            f.write(json.dumps(r) + "\n")

    out_lines.append("")
    out_lines.append("sample run summary")
    totals = {}
    for strategy in ("baseline", "skill-guided"):
        t = {"attempts": 0, "worked": 0, "partial": 0, "flat": 0, "blocked": 0, "failures": {}}
        for family in counts:
            s = stats[(strategy, family)]
            line = (
                strategy + " / " + family + ": attempts " + str(s["attempts"])
                + ", worked " + str(s["worked"]) + ", partial " + str(s["partial"])
                + ", flat " + str(s["flat"]) + ", blocked " + str(s["blocked"])
                + ", worked rate " + format(s["worked"] / s["attempts"], ".2f")
                + ", failures " + json.dumps(s["failures"])
            )
            print(line)
            out_lines.append(line)
            for k in ("attempts", "worked", "partial", "flat", "blocked"):
                t[k] += s[k]
            for fk, fv in s["failures"].items():
                t["failures"][fk] = t["failures"].get(fk, 0) + fv
        line = (
            strategy + " / TOTAL: attempts " + str(t["attempts"])
            + ", worked " + str(t["worked"]) + ", partial " + str(t["partial"])
            + ", flat " + str(t["flat"]) + ", blocked " + str(t["blocked"])
            + ", worked rate " + format(t["worked"] / t["attempts"], ".2f")
            + ", failures " + json.dumps(t["failures"])
        )
        print(line)
        out_lines.append(line)
        totals[strategy] = t
    out_lines.append("total attempts logged: " + str(len(records)) + " to " + LOG_PATH)
    print(out_lines[-1])

    with open(os.path.join(HERE, "sample_run.txt"), "w") as f:
        f.write("\n".join(out_lines) + "\n")


if __name__ == "__main__":
    main()
