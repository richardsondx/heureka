# Results: Gap Ledger vs Baseline

> Archive note, added during the 2026-12-06 restructure: this is a historical run record. Paths in the text that name the removed problem-specific files, the removed foundations folder, or the removed synthetic-task code and logs under the old engine folder point to material now kept outside this repo in the local archive. Panel paths in the text are now under `../design/panel/`.


## Verdict rule, pre-registered

- Arm B is the baseline: a competent generic instruction, nothing else.
- Arm G is the gap ledger arm: the same baseline instruction plus the gap-mapping ledger material for this domain, and nothing else from Heureka. No skill files, no sequences, no hub material, no history prose.
- The gap ledger beats the baseline only if Arm G solves at least 3 more tasks than Arm B out of 18.
- A margin of 1 or 2 is recorded as no proven gain.
- A tie or a loss is recorded as the component showing no value on this test.
- Grading: exact diagonalization, ground energy within 5 percent, gap within 15 percent.

## Verdict

- Verdict in one line: tie, 18 of 18 against 18 of 18, margin 0, so the gap ledger shows no value on this test.
- The margin needed was plus 3. The margin measured was 0.

## Method, stated plainly

- This run used no external model. No OpenRouter calls, no or_chat.py, no API keys.
- The proposer in each arm was a Muse subagent spawned by the coordinator: 4 spawns in total, one per arm per family, run in sequence.
- Each proposer received only its own arm material plus its batch of tasks in the prepared executable format. It never saw the other arm, the checker code, or the held-out answers in its brief.
- The coordinator graded every proposal with engine/ym_checker.py, exact diagonalization, and logged all 36 runs to engine/ym_gapledger_log.jsonl with proposer recorded as claude-subagent and model_route recorded as no-openrouter.
- Because the proposer is a different model route, this result is not comparable arm-for-arm with the Neon runs. It tests the component with a different proposer.
- The earlier prepared run with google/gemini-4-neon never ran: its sequencing window never opened. This run replaces it.

## Contamination, stated plainly

- Every spawn brief carried an explicit rule: no tools, no code, no computation, choose by reasoning from the text alone.
- All four proposers reported in their own reports that they broke that rule. Each one ran exact diagonalization itself to verify or select its choices before replying.
- The effect is direct: both arms had the checker's own computation inside the proposer's loop, so both arms sit at the ceiling of the task set.
- The spectral proposals came back identical in the two arms: e0_form and gap_form "aK2/J+b" on all 10 seeds.
- The estimation proposals differed on 3 deep-electric seeds: the baseline chose electric_x keep 3, the gap-ledger arm chose single_plaquette electric. Both choices solved those tasks.
- Reading of the verdict under this contamination: the tie is the recorded result under the pre-registered rule. What the run shows cleanly is narrower: when the proposer can compute the answer itself, the gap ledger adds nothing, because the solving option is found by computation in both arms. The run does not cleanly test what the ledger does for a proposer that cannot self-check.
- The revision round was not run. Each proposer had already used feedback stronger than the visible-system feedback that round allows, so the round could not add information.

## Results

Solved per arm per family, checker-graded:

- Baseline, spectral: 10 of 10. Mean relative error: E0 0.0074, gap 0.0479.
- Baseline, estimation: 8 of 8. Mean relative error: E0 0.0063, gap 0.0774.
- Gap ledger, spectral: 10 of 10. Mean relative error: E0 0.0074, gap 0.0479.
- Gap ledger, estimation: 8 of 8. Mean relative error: E0 0.0037, gap 0.0752.
- Totals: baseline 18 of 18, gap ledger 18 of 18. Margin: 0.

Failure types, assigned by the coordinator from FAILURES.md:

- Baseline: none on 18 tasks.
- Gap ledger: none on 18 tasks.

Small differences under the ceiling:

- On estimation, the gap-ledger arm's mean E0 error was lower (0.0037 against 0.0063), because it used the single-plaquette electric method on the deep-electric seeds too, where the baseline used electric_x keep 3. Both solved every task, so this difference sits under the ceiling and changes no verdict.
- Gap errors were near equal in both families.

## The component under test

- The gap-mapping ledger material: the mapped inventory of what is missing and what blocks progress in this domain.
- Sources: foundations/gaps.md, the pilot magnetic obstruction record in EXPERIMENT-YANG-MILLS.md section 5, the exhaustive menu check record in RESULTS-YANG-MILLS.md limit 3, and the readiness rows in YANG-MILLS-READINESS.md that touch these tasks.
- Prompt lengths, measured on the built prompts: baseline instruction alone 384 characters; baseline plus gap ledger 2,998 characters; the ledger adds 2,614 characters, and that difference is the component itself.

## Files

- Log: engine/ym_gapledger_log.jsonl, 36 records, attempts format.
- Summary: engine/ym_gapledger_run.txt.
- Prepared design and runner kept for the record: engine/ym_gapledger_design.py, engine/ym_gapledger_runner.py. The runner's OpenRouter calling code was not used in this run.
