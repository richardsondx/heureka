"""Dump VARIANTS.md from the harness material constants, so the file
quotes the exact texts the proposers receive."""
import os
import harness as h

HERE = os.path.dirname(os.path.abspath(__file__))

HEAD = """# Variants under test: discovery skill material vs baseline

## Families and labels

- control: arm B, the baseline instruction alone, exactly as in the
  earlier runs (brief static text taken from engine/ll_briefs/).
- ladder: arm FP, the First Principles ladder alone, the current
  champion (plus 5 on 18 in RESULTS-HANDOVER-FP.md). Control arm on
  the Stage 1 sets. A discovery or hybrid variant must beat the
  baseline to survive, and its score is also reported next to the
  ladder's score on the same set.
- discovery: arms D1 to D4, built from the Heureka discovery skills.
- hybrid: arms H1 and H2, the ladder as Heureka's reasoning core,
  with the discovery moves inside it (H1), or the ladder improved
  from the failure evidence (H2).

## Why this order, from the evidence

- ERROR-ANALYSIS.md: pre-choice prose moved choices off the simple
  default exactly where the default won (4 departures, 4 worse), and
  a remedy prescribed in prose was picked 0 of 8 times. So the
  variants either wire the moves into steps with required outputs
  (D2, H1), shrink them to a checklist (D3), move them after the
  choice (D4), or lock the default and apply material selectively
  (H2).
- The one-card test: the invent-a-representation card tied the
  generic arm 8 of 12 and beat placebo 5 of 12; all its failures
  were small-case-mirage, and its inspect step showed one plaquette
  only. D1 is that card, verbatim, plus the two-size inspect repair
  from handover-beat-baseline/runner_v2.py.
- RESULTS-MATH-ARMS.md: pre-choice skill material lost 20 to 22 on
  math tasks; the post-choice check tied with 0 switches in 24.
  D4 tests the post-choice placement on the Yang-Mills families with
  the distilled checklist as the check material.
- RESULTS-HANDOVER-FP.md: the ladder's 5 wins were all near-balanced
  estimation tasks, coupling ratios 0.94 to 1.05, where the baseline
  picked a regime truncation and missed, and the ladder arm picked
  the local method. H2 keeps only the two steps those rationales
  used, adds the default-lock, and applies the material only inside
  the mechanical band below.
- REDESIGN-FROM-EVIDENCE.md: 20-task runs are kill screens; a claim
  needs a fresh 40-task confirmation.

## H2 selectivity rule, mechanical, from task features alone

A task is marked CHECK when its target coupling ratio lies in
[0.8, 1.25]: K over J for an estimation task, held-out K over J for
a spectral task. Otherwise it is marked DIRECT, and the proposer
answers it from the baseline instruction alone. The band is
log-symmetric and contains all 5 ladder wins from the FP test
(ratios 0.94 to 1.05). On the standard spectral construction the
held ratios are 0.35, 0.45, and 2.0, so every spectral task is
DIRECT under this rule; the rule's action is on near-balanced
estimation tasks. The marks are computed by the harness and printed
in the brief; the proposer does not compute them.

## Default-winning tasks, defined offline

- Estimation: single_plaquette with sp_branch electric is among the
  task's solvers under the 100-state cap.
- Spectral: the form pair (aK2/J+b, aK2/J+b) solves the task.
A loss on a default-winning task: the arm fails a default-winning
task that the baseline arm solved.

## Bars

- Stage 1 kill screen, 20 tasks: a variant survives at 3 or more
  solved above baseline on the same set, with 0 losses on
  default-winning tasks.
- Stage 2 confirmation, 40 fresh tasks: the claim is earned at 5 or
  more solved above baseline, with at most 1 loss on
  default-winning tasks.

## Note on the FP text

The side-chat run that produced RESULTS-HANDOVER-FP.md did not save
its arm brief files. The FP text below is a faithful reconstruction
from the First Principles Questions ladder section of
~/workspace/custom-skills/local-handover/SKILL.md, sized to the
recorded prompt lengths of that run (ladder material added about
2,276 characters over baseline in both families). V1-style exact
replication is therefore not claimed; the text is the ladder as
written in the skill, compressed into guidance form.

## Arm texts, exact

What follows is the exact material inserted into the baseline brief
for each arm and family, dumped from harness.py constants. The
baseline brief static text (rules header, expert instruction, system
description, method menu, forms list) is taken byte for byte from
engine/ll_briefs/ll_brief_baseline_spectral.txt and
ll_brief_baseline_estimation.txt and is not repeated here.
"""

SECTIONS = [
    ("FP, ladder control, both families", h.FP_LADDER),
    ("D1, discovery: the card verbatim (both families), then the "
     "inspect explanation", h.CARD + "\n\n" + h.INSPECT_EXPLAIN),
    ("D2, discovery: forced procedure (both families), with required "
     "output fields in the reply", h.D2_PROC),
    ("D3, discovery: distilled checklist, spectral (small cases)",
     h.D3_SPEC),
    ("D3, discovery: distilled checklist, estimation "
     "(invent-a-representation)", h.D3_EST),
    ("D4, discovery: post-choice check. Phase 1 is the baseline brief "
     "unchanged. Phase 2 brief body, before the checklist above",
     h.D4_CHECK_INTRO),
    ("H1, hybrid: reasoning core (both families), with required "
     "output fields in the reply", h.H1_CORE),
    ("H2, hybrid: selective check (both families)", h.H2_MAT),
]


def main():
    parts = [HEAD]
    for title, text in SECTIONS:
        parts.append("\n### %s\n\n```\n%s\n```\n" % (title, text))
    with open(os.path.join(HERE, "VARIANTS.md"), "w") as f:
        f.write("\n".join(parts))
    print("VARIANTS.md written")


if __name__ == "__main__":
    main()
