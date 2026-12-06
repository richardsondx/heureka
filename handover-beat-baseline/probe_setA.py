"""Probe for the beat-the-baseline continuation.

Builds one real task prompt from set A (baseline arm, spectral batch
seeds 7000 to 7004, draft call) exactly as runner_v2.run_batch builds
it, sends it at max-tokens 24000, and confirms the reply is non-empty
and parses. On an empty reply, one re-ask at max-tokens 32000, counted.
A successful reply is cached into raw_A.json under the exact key
run_batch uses, so Unit 3 reuses it and never spends twice on it.
A 402 or empty reply is infrastructure, never a proposer result.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import runner_v2 as R
from ym_full_runner import FORMS

def build_draft_prompt():
    tasks = R.spec_tasks([7000, 7001, 7002, 7003, 7004])
    fmt = R.SPEC_FORMAT % ", ".join('"%s"' % k for k in FORMS)
    lines = []
    for t in tasks:
        sh = "; ".join("K=%.4f: E0=%.4f gap=%.4f"
                       % (d["K"], d["E0"], d["gap"]) for d in t["shown"])
        lines.append("Task seed %d: J=%.4f, shown: %s. Held-out K/J "
                     "ratio is not shown." % (t["seed"], t["J"], sh))
    block = "\n".join(lines)
    return (fmt + "\n" + R.BASELINE_MATERIAL + "\n" + R.INSPECT_EXPLAIN
            + "\nTasks:\n" + block + "\nGive your DRAFT proposals now.")

def main():
    cache_path = os.path.join(HERE, "raw_A.json")
    cache = {}
    if os.path.exists(cache_path):
        with open(cache_path) as f:
            cache = json.load(f)
    key = "A-baseline-spectral7000-draft"
    if key in cache:
        print("probe: reply already cached, no call spent")
        text = cache[key]
    else:
        prompt = build_draft_prompt()
        try:
            text = R.call_proposer(prompt, cache, key)
            print("probe: non-empty reply at max-tokens %d, %d chars"
                  % (R.MAX_TOKENS, len(text)))
        except RuntimeError as e:
            print("probe: first attempt failed: %s" % e)
            print("probe: re-asking once at max-tokens 32000 (counted)")
            R.MAX_TOKENS = 32000
            text = R.call_proposer(prompt, cache, key)
            print("probe: non-empty reply at max-tokens 32000, %d chars"
                  % len(text))
        with open(cache_path, "w") as f:
            json.dump(cache, f)
    parsed = R.parse_array(text, [7000, 7001, 7002, 7003, 7004])
    got = sum(1 for v in parsed.values() if v is not None)
    print("probe: parsed proposals for %d of 5 seeds" % got)
    print("probe: calls total now %d" % R.STATE["calls"])
    print("probe: token setting to use for the run: %d" % R.MAX_TOKENS)

if __name__ == "__main__":
    main()
