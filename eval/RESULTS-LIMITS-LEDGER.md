# Results: The Limits-Ledger Solo Test

> Archive note, added during the 2026-12-06 restructure: this is a historical run record. Paths in the text that name the removed problem-specific files, the removed foundations folder, or the removed synthetic-task code and logs under the old engine folder point to material now kept outside this repo in the local archive. Panel paths in the text are now under `../design/panel/`.


## The verdict rule, pre-registered

The component under test is the honest-limit material of `YANG-MILLS-SYSTEM.md` and `YANG-MILLS-DESIGN.md`, condensed to the limits that can bite on these finite tasks, each limit paired with its attack plan: the finite-stage trap with rung tagging, the degenerate manifold with the pre-flight witness check, the small-case mirage with probes used as falsifiers only, scaling breaks with the inspection read as a scaling probe, statement sensitivity with per-quantity choice, and no checker at the top with the ladder of checkable subproblems. The limits arm gets the baseline instruction plus that map and plan, and nothing else from Heureka: no skill files, no discovery history, no sequences, no gap inventory.

The rule: the limits ledger plus attack plan beats the baseline if the limits arm solves at least 3 more tasks than the baseline arm out of 18. A margin of 1 or 2 is no proven gain. A tie or a loss means the component shows no value on this test.

## Verdict

- Verdict in one line: loss, limits 15 of 18 against baseline 18 of 18, margin minus 3, so the component shows no value on this test.
- The margin needed was plus 3. The margin measured was minus 3.

## Method, stated plainly

- This run used no external model. No OpenRouter calls, no or_chat.py, no API keys.
- The proposer in each arm was a Muse subagent spawned by the coordinator: 4 spawns in total, one per arm per family, run in sequence.
- Each proposer received only its own arm material plus its batch of tasks in the prepared executable format. It never saw the other arm, the checker code, or the held-out answers in its brief.
- One round only: no inspection feedback and no revision round, to limit self-check opportunities.
- The coordinator graded every proposal with engine/ym_checker.py, exact diagonalization, ground energy within 5 percent and gap within 15 percent, and logged all 36 runs to engine/ym_limitsledger_log.jsonl with proposer recorded as claude-subagent and model_route recorded as no-openrouter.
- Because the proposer is a different model route, this result is not comparable arm-for-arm with the Neon runs. It tests the component with a different proposer.
- The earlier prepared run with google/gemini-4-neon never ran: its sequencing window never opened. This run replaces it.
- The spectral family is the primary evidence by design, because its held-out couplings are graded against data the proposer only saw as tables. The estimation family is secondary: its tasks hand the proposer a menu of methods, so a strong proposer can reason its way to the solving method from the menu text alone, and the family separates arms less cleanly. In this run the roles reversed in practice, and the results section says why.

## Contamination guard, and what it caught

- Every spawn brief carried an explicit rule: no tools, no code execution, no computation beyond mental arithmetic, and the reply had to end with a compliance line.
- Three of the four batches ended with the exact line: Tools used: none.
- The fourth batch, baseline spectral, ended with: Tools used: muse.read. That tool only opened the batch's own attached brief file, the delivery route for that one spawn. It is not a computation tool, and no exact diagonalization or other computation was reported by any batch.
- No batch reported any computation tool use, so no batch was invalidated and no respawn was needed. Zero contamination records sit in the log.
- This is the direct contrast with the sibling gap-ledger run, where all four proposers ran exact diagonalization themselves and both arms hit the ceiling. The guard held here because the briefs for three batches carried the full text inline and the fourth batch's only tool use was opening its own brief.

## Results

Solved per arm per family, checker-graded:

- Baseline, spectral: 10 of 10. Mean relative error: E0 0.007, gap 0.048.
- Limits, spectral: 10 of 10. Mean relative error: E0 0.007, gap 0.048.
- Baseline, estimation: 8 of 8. Mean relative error: E0 0.014, gap 0.076.
- Limits, estimation: 5 of 8. Mean relative error: E0 0.068, gap 0.108.
- Totals: baseline 18 of 18, limits 15 of 18. Margin: minus 3.

Failure types, assigned by the coordinator from FAILURES.md:

- Baseline: none on 18 tasks.
- Limits: none on 10 spectral tasks; on estimation, small-case-mirage on 2 tasks and wrong-move on 1 task.

How the families behaved:

- Spectral tied at the ceiling. Both arms chose the same form pair on all 10 seeds, e0_form and gap_form "aK2/J+b", so their errors are identical line by line. The design scan had shown the magnetic held tasks admit exactly 1 solving form pair of 100, and both proposers found that pair by reasoning from the shown points. A family where both arms pick the unique winner cannot separate them, so the spectral tie carries no information about the component, in either direction.
- Estimation separated the arms, against the limits arm. On the three balanced or magnetic-leaning seeds (12003, 12029, 12030) the baseline chose single_plaquette with the electric branch and solved all three. The limits arm chose single_plaquette magnetic on seed 12003 and electric_x keep 3 on seeds 12029 and 12030, and missed tolerance on all three. On the five electric seeds both arms chose electric_x keep 3 and solved.
- Reading of the loss: on this test the limits material did not merely add nothing, it moved three choices away from the method that solved. The pre-flight witness check points at the magnetic_z sector on magnetic tasks, and on seed 12003 the limits arm followed the manifold argument to the magnetic single-plaquette branch, which missed. The attack plan's regime language appears to have pulled the balanced seeds toward sector arguments and away from the local method that priced both couplings at once. That reading is an interpretation of three tasks, stated as such, not a measured mechanism.

## The component under test

- The honest-limit map and attack plan, condensed from YANG-MILLS-SYSTEM.md and YANG-MILLS-DESIGN.md to the limits that can bite on these finite tasks.
- Prompt lengths, measured on the built briefs: baseline material 384 characters; limits arm material 4,606 characters (the baseline plus 4,220 of limits ledger and attack plan). Full briefs: spectral baseline 4,358 and limits 8,580; estimation baseline 3,598 and limits 7,820.

## Files

- Log: engine/ym_limitsledger_log.jsonl, 36 records, attempts format.
- Summary: engine/ym_limitsledger_run.txt.
- Proposer briefs kept for the record: engine/ll_briefs/.
- Prepared design and runner kept for the record: engine/ym_limitsledger_design.py, engine/ym_limitsledger_runner.py. The runner's OpenRouter calling code was not used in this run.
