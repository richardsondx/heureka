"""Fail-closed consistency checks for opt-in Heureka instrument cycles."""
import argparse
import json

NEXT = {
    "existing": "reuse",
    "implementation": "repair",
    "measurement": "build",
    "cost": "optimize",
    "inputs": "obtain_inputs",
    "mathematics": "attack_theorem",
    "invalid_proxy": "change_measurement",
}
SCOPE = ("law", "quantifier", "regime", "limit_order")
STOPS = {"stop_budget", "stop_paused", "stop_prerequisite", "stop_no_distinct_probe"}

def check(r):
    for key in ("leaf", "baseline", "fingerprint", "acceptance"):
        if not isinstance(r.get(key), str) or not r[key].strip():
            raise ValueError("missing " + key)
    for group in ("required_scope", "test_scope"):
        if not all(isinstance(r.get(group, {}).get(k), str) and r[group][k].strip() for k in SCOPE):
            raise ValueError("incomplete " + group)
    used, cap = r.get("used"), r.get("cap")
    if type(used) is not int or type(cap) is not int or not 0 <= used <= cap:
        raise ValueError("invalid cycle budget")
    receipt = r.get("execution_receipt")
    if r.get("started") and not (isinstance(receipt, str) and receipt.strip()):
        raise ValueError("started without a receipt")
    if r.get("close_leaf"):
        if not all(isinstance(r.get(k), str) and r[k].strip() for k in ("evidence", "implication", "independent_verification")):
            raise ValueError("closure requires separately verified evidence and implication")
        if r["test_scope"] != r["required_scope"]:
            raise ValueError("wrong scope for closure")
        if r.get("evidence_type") not in {"proof", "counterexample", "certified_enclosure"}:
            raise ValueError("evidence category may not close a leaf")
        return "close_verified_leaf"
    stop = None
    if r.get("paused"): stop = "stop_paused"
    elif used == cap: stop = "stop_budget"
    elif r.get("prerequisite_unavailable"): stop = "stop_prerequisite"
    elif not r.get("distinct_next_probe", True): stop = "stop_no_distinct_probe"
    if stop is not None:
        if not isinstance(r.get("resume"), str) or not r["resume"].strip():
            raise ValueError("stop without exact continuation checkpoint")
        return stop
    if r["fingerprint"] in r.get("failed_fingerprints", []):
        raise ValueError("repeat of a failed probe with no change")
    kind = r.get("gap")
    if kind not in NEXT:
        raise ValueError("name a blocker before choosing an action")
    if r.get("perfect_measurement_decides") is False and kind in {"existing","implementation","measurement","cost"}:
        raise ValueError("instrument cannot decide this leaf even if perfect")
    if not r.get("witness"):
        raise ValueError("missing concrete witness to the blocker")
    return NEXT[kind]

def finalization(r):
    """Runner gate: a report or leaf receipt is never a parent-goal verdict."""
    action=check(r)
    if r.get("verified_goal"):
        g=r["verified_goal"]
        proof_fields=("target_id","verdict","evidence","independent_verifier")
        if not isinstance(g,dict) or not all(isinstance(g.get(k),str) and g[k].strip() for k in proof_fields):
            raise ValueError("incomplete parent-goal verifier receipt")
        if action!="close_verified_leaf" or g["target_id"]!=r.get("goal_id") or g["verdict"] not in {"proved","disproved"}:
            raise ValueError("receipt does not settle this parent goal")
        return {"action":"finish_verified_goal","terminal_allowed":True}
    if action in STOPS:
        return {"action":action,"terminal_allowed":True,"goal_status":"unresolved"}
    if action=="close_verified_leaf":
        if r["used"]==r["cap"] or r.get("paused") or r.get("prerequisite_unavailable") or not r.get("distinct_next_probe",True):
            reasons=dict(r,close_leaf=False)
            stop=check(reasons)
            if stop in STOPS:return {"action":stop,"terminal_allowed":True,"goal_status":"unresolved"}
        action="replan_from_closed_leaf"
    if not isinstance(r.get("next_action"),str) or not r["next_action"].strip():
        raise ValueError("unsettled goal without executable next action")
    if r.get("terminal_requested"):
        raise ValueError("unsettled goal with eligible work: terminal report refused")
    return {"action":action,"terminal_allowed":False,"next_action":r["next_action"]}

CHANGE_KINDS = {"mechanism", "input", "coverage"}
REPORT_KINDS = {"changed", "retired", "build", "blocker"}

def _nonempty(obj, keys):
    return all(isinstance(obj.get(k), str) and obj[k].strip() for k in keys)

def progress(r, history):
    """Check one progress record against all earlier admitted checkpoints.

    This checks declared deltas, not semantic identity or scientific merit.
    """
    p = r.get("progress")
    if not isinstance(p, dict) or not _nonempty(p, (
            "id", "run_id", "blocker_id", "decision", "kind")):
        raise ValueError("missing progress checkpoint fields")
    p = dict(p, **{k: p[k].strip() for k in ("id","run_id","blocker_id","decision","kind")})
    if p["id"] in {h["id"] for h in history}:
        raise ValueError("duplicate checkpoint id")
    if p["kind"] not in {"research", "control"}:
        raise ValueError("progress kind must be research or control")
    counts=p.get("counts")
    if not isinstance(counts,dict) or set(counts)!={"research_completed","controls_completed"} or any(
        type(n) is not int or n < 0 for n in counts.values()
    ):
        raise ValueError("record separate nonnegative completed research and control counts")
    if any(counts.values()) and not _nonempty(r, ("execution_receipt",)):
        raise ValueError("completed counts require an execution receipt")
    if p["kind"] == "control" and counts["research_completed"]:
        raise ValueError("controls cannot count as original research")
    if p["kind"] == "control" and (r.get("close_leaf") or r.get("verified_goal")):
        raise ValueError("a control checkpoint cannot close a proof step")
    claims = [h for h in history if h["blocker_id"] == p["blocker_id"] and h["kind"] == "research"]
    delta = p.get("delta")
    if p["kind"] == "research" and claims:
        if not isinstance(delta, dict) or not _nonempty(delta, (
                "against", "kind", "before", "after", "receipt", "decision_effect")):
            raise ValueError("same blocker: no decision-changing delta; replan before launching")
        if delta["against"] != claims[-1]["id"] or delta["kind"] not in CHANGE_KINDS:
            raise ValueError("compare with the latest research checkpoint; need mechanism, input or coverage")
        if delta["before"].strip() == delta["after"].strip():
            raise ValueError("relabeling is not a decision-changing delta")
        if any((h.get("delta") or {}).get("receipt") == delta["receipt"] for h in claims):
            raise ValueError("delta receipt already used for this blocker")
    elif delta is not None:
        raise ValueError("delta requires an earlier research checkpoint for this blocker")
    out={"checkpoint":p["id"],"blocker":p["blocker_id"],"kind":p["kind"],"counts":counts}
    report = p.get("report")
    if report is not None:
        if not isinstance(report,dict) or not _nonempty(report,(
                "kind","finding","action","proof_effect","receipt")) or report["kind"] not in REPORT_KINDS:
            raise ValueError("incomplete meaningful update")
        if p["kind"] == "control" and report["kind"] != "blocker":
            raise ValueError("control-only checkpoints cannot promote a research update")
        if report["receipt"] not in {(h.get("report") or {}).get("receipt") for h in history}:
            out["report"]=report
    history.append(p)
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("records",help="JSON Lines records to validate")
    p.add_argument("--finalization",action="store_true",help="enforce continuation/terminal gate")
    p.add_argument("--progress",action="store_true",help="require cross-run progress checkpoints in the ordered ledger")
    a=p.parse_args()
    history=[]
    result=0
    with open(a.records) as f:
        for n,line in enumerate(f,1):
            if not line.strip():continue
            try:
                r=json.loads(line)
                if not isinstance(r,dict):raise ValueError("record must be an object")
                outcome=finalization(r) if a.finalization else {"action":check(r)}
                if a.progress:
                    if result:
                        raise ValueError("earlier checkpoint rejected; repair the ledger before continuing")
                    outcome["progress"]=progress(r,history)
                print(json.dumps({"line":n,**outcome}))
            except (ValueError,TypeError,AttributeError,KeyError) as e:
                print(json.dumps({"line":n,"rejected":str(e)}))
                result=1
    raise SystemExit(result)
if __name__=="__main__":main()
