from copy import deepcopy
import unittest
from pathlib import Path
import json
import subprocess
import sys
import tempfile
from referee import check, finalization, progress

SCOPE=dict(law="Wilson SU(2)",quantifier="one matched matrix",regime="finite",limit_order="none")
def record(**changes):
    r=dict(leaf="retained-response",baseline="raw projection",fingerprint="v2",acceptance="prove count increases by one",
           required_scope=SCOPE.copy(),test_scope=SCOPE.copy(),used=1,cap=3,
           witness="exact signed contrast",gap="measurement",perfect_measurement_decides=True)
    r.update(changes)
    return r

class TestReferee(unittest.TestCase):
    def test_routes(self):
        for gap,action in {
            "existing":"reuse","implementation":"repair","measurement":"build",
            "inputs":"obtain_inputs","cost":"optimize","mathematics":"attack_theorem",
            "invalid_proxy":"change_measurement",
        }.items():
            with self.subTest(gap=gap):self.assertEqual(action,check(record(gap=gap)))

    def test_stop_and_resume(self):
        for args,name in [
            (dict(used=3),"stop_budget"),(dict(paused=True),"stop_paused"),
            (dict(prerequisite_unavailable=True),"stop_prerequisite"),
            (dict(distinct_next_probe=False),"stop_no_distinct_probe"),
        ]:
            with self.subTest(args=args):
                with self.assertRaisesRegex(ValueError,"checkpoint"):check(record(**args))
                self.assertEqual(name,check(record(**args,resume="recheck specified Wilson input; require exact lag")))

    def test_proof_claims(self):
        verified=dict(close_leaf=True,evidence="Wilson packet",implication="verified exact PSD lemma",
                      independent_verification="cross-check receipt",evidence_type="certified_enclosure")
        r=record(**verified)
        self.assertEqual("close_verified_leaf",check(r))
        wrong=deepcopy(r);wrong["test_scope"]["regime"]="synthetic"
        with self.assertRaisesRegex(ValueError,"scope"):check(wrong)
        wrong=deepcopy(r);wrong["evidence_type"]="monte_carlo"
        with self.assertRaisesRegex(ValueError,"evidence category"):check(wrong)
        wrong=deepcopy(r);wrong["independent_verification"]=False
        with self.assertRaisesRegex(ValueError,"separately verified"):check(wrong)

    def test_repeat_running_and_theorem(self):
        with self.assertRaisesRegex(ValueError,"repeat"):check(record(failed_fingerprints=["v2"]))
        self.assertEqual("build",check(record(failed_fingerprints=["v1"])))
        with self.assertRaisesRegex(ValueError,"receipt"):check(record(started=True))
        self.assertEqual("build",check(record(started=True,execution_receipt="job log ID")))
        with self.assertRaisesRegex(ValueError,"even if perfect"):check(record(perfect_measurement_decides=False))
        self.assertEqual("attack_theorem",check(record(gap="mathematics",perfect_measurement_decides=False)))

    def test_autonomy_finalization(self):
        r=record(goal_id="clay",next_action="run signed control against a matched reference")
        self.assertFalse(finalization(r)["terminal_allowed"])
        with self.assertRaisesRegex(ValueError,"terminal report refused"):
            finalization(dict(r,terminal_requested=True))
        verification=dict(r,close_leaf=True,evidence="checked witness",implication="scope-matched inference",
                          independent_verification="verified packet",evidence_type="proof")
        self.assertEqual("replan_from_closed_leaf",finalization(verification)["action"])
        self.assertFalse(finalization(verification)["terminal_allowed"])
        with self.assertRaisesRegex(ValueError,"terminal report refused"):
            finalization(dict(verification,terminal_requested=True))
        exhausted=dict(verification,used=3,resume="run the next named checkpoint after approval")
        self.assertEqual("unresolved",finalization(exhausted)["goal_status"])
        proof=dict(target_id="different conjecture",verdict="proved",evidence="proof.md",independent_verifier="audit receipt")
        with self.assertRaisesRegex(ValueError,"does not settle"):
            finalization(dict(verification,verified_goal=proof))
        proof["target_id"]="clay"
        self.assertEqual("finish_verified_goal",finalization(dict(verification,verified_goal=proof))["action"])

def checkpoint(id="c1", run="run-a", kind="research", **kwargs):
    return record(next_action="test the predeclared estimate", progress=dict(
        id=id,run_id=run,kind=kind,blocker_id="wilson:released-collar:maximal-correlation",
        decision="Which bound survives a physically fixed collar?",
        counts=dict(research_completed=0,controls_completed=0),**kwargs))

class TestProgress(unittest.TestCase):
    def test_cross_run_relabel(self):
        a=checkpoint(); h=[]
        progress(a,h)
        b=checkpoint("c2","run-b")
        b["fingerprint"]="renamed mechanism"; b["leaf"]="A new-looking leaf"
        with self.assertRaisesRegex(ValueError,"same blocker"):progress(b,h)

    def test_new_input_and_replayed_delta(self):
        h=[];progress(checkpoint(),h)
        delta=dict(against="c1",kind="input",before="two-dimensional control",
                  after="matched four-dimensional certified collar table",receipt="artifact:matched-table",
                  decision_effect="apply the uniform margin threshold to the matched law")
        b=checkpoint("c2","run-b",delta=delta)
        self.assertEqual("c2",progress(b,h)["checkpoint"])
        with self.assertRaisesRegex(ValueError,"already used"):
            progress(checkpoint("c3","run-c",delta=dict(delta,against="c2")),h)

    def test_control_only_scale_up(self):
        h=[];progress(checkpoint(),h)
        a=checkpoint("c2","run-b")
        a["progress"]["counts"]["controls_completed"]=1000
        a["execution_receipt"]="exact arithmetic log"
        with self.assertRaisesRegex(ValueError,"same blocker"):progress(a,h)
        a["progress"]["kind"]="control"
        self.assertEqual(dict(research_completed=0,controls_completed=1000),progress(a,h)["counts"])
        b=checkpoint("c3","run-c",kind="control")
        b["execution_receipt"]="arithmetic log with new label"
        b["progress"]["counts"]["research_completed"]=1
        with self.assertRaisesRegex(ValueError,"cannot count"):progress(b,h)

    def test_cli_preserves_referee_and_optional_meaningful_updates(self):
        report=dict(kind="blocker",finding="simulated tape lacks physical scope",
                    action="obtain matched input",proof_effect="target open",receipt="scope-mismatch")
        a=checkpoint(report=report); b=checkpoint("c2","run-b",kind="control",report=report)
        c=checkpoint("c3","run-c")
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"history.jsonl"
            path.write_text("".join(json.dumps(r)+"\n" for r in (a,b,c)))
            tool=Path(__file__).parent/"referee.py"
            new=subprocess.run([sys.executable,str(tool),"--finalization","--progress",str(path)],
                               check=False,capture_output=True,text=True)
            old=subprocess.run([sys.executable,str(tool),"--finalization",str(path)],
                               check=False,capture_output=True,text=True)
        rows=[json.loads(line) for line in new.stdout.splitlines()]
        self.assertEqual(1,new.returncode);self.assertEqual(0,old.returncode)
        self.assertIs(rows[0]["terminal_allowed"],False)
        self.assertEqual(report,rows[0]["progress"]["report"])
        self.assertNotIn("report",rows[1]["progress"])
        self.assertIn("same blocker",rows[2]["rejected"])

if __name__=="__main__": unittest.main()
