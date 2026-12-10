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

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("records",help="JSON Lines records to validate")
    p.add_argument("--finalization",action="store_true",help="enforce continuation/terminal gate")
    a=p.parse_args()
    result=0
    with open(a.records) as f:
        for n,line in enumerate(f,1):
            if not line.strip():continue
            try:
                r=json.loads(line)
                if not isinstance(r,dict):raise ValueError("record must be an object")
                print(json.dumps({"line":n,**(finalization(r) if a.finalization else {"action":check(r)})}))
            except (ValueError,TypeError,AttributeError,KeyError) as e:
                print(json.dumps({"line":n,"rejected":str(e)}))
                result=1
    raise SystemExit(result)
if __name__=="__main__":main()
