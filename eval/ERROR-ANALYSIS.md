# Error Analysis: Why Added Material Made Choices Worse

Offline analysis of the run logs only. No new runs, no new claims beyond what the logs and briefs contain.

## Scope and method

- Runs covered: the limits-ledger test (clean, no contamination reported), the gap-ledger test (contaminated, marked everywhere below), the one-card test, and the full three-arm run.
- A divergence is a task where the material arm and the baseline arm made a different operative choice. Operative choice means the fields the runner executes: basis, keep, sp_branch in the ledger tests; basis, keep, sp_branch in the full run; family, w, max_violations in the card run. Free-text notes and rationales do not count, because in the card run every note differs while the executed choice is often the same.
- Errors are relative errors against exact diagonalization. Solved means E0 within 5 percent and gap within 15 percent.
- One caution on the card run: on seeds 1000, 1009, and 1010 the card arm and the generic arm made identical operative choices with identical errors, and the log still labels the card arm small-case-mirage and the generic arm wrong-move. Failure-type labels in that run were not assigned consistently across arms, so this analysis does not use card-run failure-type counts as evidence.

## Divergence table

### Limits test (clean). Baseline 18 of 18, limits 15 of 18

18 paired tasks. 4 divergences, all in the estimation family. Spectral: 0 divergences in 10 tasks, both arms picked the form pair "aK2/J+b" on every seed, errors identical line by line.

| Task | Branch | Baseline choice | Limits choice | Solved | E0 err, baseline vs limits | Gap err, baseline vs limits | Failure type, limits |
| --- | --- | --- | --- | --- | --- | --- | --- |
| seed 12000 (att-6021, att-6029) | electric | single_plaquette, sp_branch electric | electric_x, keep 3 | both | 0.0030 vs 0.0444 | 0.0717 vs 0.0770 | none |
| seed 12003 (att-6023, att-6031) | magnetic | single_plaquette, sp_branch electric | single_plaquette, sp_branch magnetic | baseline only | 0.0078 vs 0.2862 | 0.1443 vs 0.4123 | small-case-mirage |
| seed 12029 (att-6027, att-6035) | electric | single_plaquette, sp_branch electric | electric_x, keep 3 | baseline only | 0.0053 vs 0.0598 | 0.1076 vs 0.1020 | small-case-mirage |
| seed 12030 (att-6028, att-6036) | magnetic | single_plaquette, sp_branch electric | electric_x, keep 3 | baseline only | 0.0060 vs 0.0640 | 0.1183 vs 0.1091 | wrong-move |

Pattern in one line: the baseline chose the local method, single_plaquette electric, on exactly these 4 tasks, and on all 4 the limits arm left that choice. On the other 14 tasks the two arms chose identically and scored identically.

### Gap test (contaminated, do not read as clean evidence). Baseline 18 of 18, gap-ledger 18 of 18

18 paired tasks. 3 divergences, all in estimation, all on deep-electric seeds. All four proposers in this run reported running exact diagonalization themselves, so the choices may reflect the proposers' own computation rather than the material.

| Task | Branch | Baseline choice | Gap-ledger choice | Solved | E0 err, baseline vs gap | Gap err, baseline vs gap |
| --- | --- | --- | --- | --- | --- | --- |
| seed 10002 (att-6027, att-6028) | electric | electric_x, keep 3 | single_plaquette, sp_branch electric | both | 0.0092 vs 0.00015 | 0.0178 vs 0.0105 |
| seed 10003 (att-6025, att-6026) | electric | electric_x, keep 3 | single_plaquette, sp_branch electric | both | 0.0058 vs 0.000057 | 0.0112 vs 0.0063 |
| seed 10024 (att-6033, att-6034) | electric | electric_x, keep 3 | single_plaquette, sp_branch electric | both | 0.0061 vs 0.000064 | 0.0119 vs 0.0067 |

Direction is the reverse of the limits test: the material arm moved toward the simple local method and its errors fell. Because of the contamination, this counts for neither side.

### Card run. Card 8 of 12 worked, generic 8 of 12 worked, identical solved sets

12 paired tasks, card arm against generic baseline arm. 3 operative divergences, all on magnetic tasks. No divergence changed a solved or failed outcome.

| Task | Branch | Card choice | Generic choice | Outcome | Errors (E0, gap), card vs generic | Failure types |
| --- | --- | --- | --- | --- | --- | --- |
| seed 1004 (att-0004, att-0016) | magnetic | sector_and_weight, w 3, max_violations 2 | electric_weight, w 4 | both worked | (0.0446, 0.0129) vs (0.0308, 0.0936) | none, none |
| seed 1007 (att-0008, att-0020) | magnetic | electric_weight, w 4 | dual_weight, w 4 | both partial | (0.0683, 0.2491) vs (0.0170, 1.5114) | small-case-mirage, wrong-move |
| seed 1008 (att-0010, att-0022) | magnetic | sector_and_weight, w 4, max_violations 2 | electric_weight, w 4 | both worked | (0.0370, 0.0440) vs (0.0338, 0.0390) | none, none |

The placebo prose arm in the same run diverged in a different way: on 6 of 12 seeds (1006, 1007, 1008, 1009, 1010, 1011) it returned no valid proposal at all, logged as proposal none, failure type flat-imitation. The card and generic arms returned valid proposals on all 12.

### Full run. Completed pairs only

25 of 60 records are blocked by infrastructure failures (failure type missing-piece), spread across all three arms including the baseline, so only completed pairs can be compared. Family 1: 8 completed pairs, 0 divergences, every arm chose the full space and scored exact. Family 3: no completed pair exists. Family 2: 3 completed pairs, 3 divergences.

| Task | Branch | Baseline choice | Heureka choice | Solved | Errors (E0, gap), baseline vs heureka | Failure type |
| --- | --- | --- | --- | --- | --- | --- |
| seed 3000 (att-2025, att-2027) | electric | electric_x, keep 8 | electric_x, keep 7 | both | (0, 0) vs (0.0003, 0.0012) | none |
| seed 3001 (att-2028, att-2030) | electric | electric_x, keep 8 | electric_x, keep 7 | both | (0, 0) vs (0.0009, 0.0043) | none |
| seed 3002 (att-2031, att-2033) | magnetic | electric_x, keep 8 | electric_x, keep 7 | both | (0, 0) vs (0.0049, 0.0296) | none |

The placebo arm in the full run made the same keep 7 choice as the heureka arm on all 3 family 2 pairs, with identical errors.

## The 3 clean misses in detail

The limits log records the chosen spec but not the proposer's rationale, so steering can only be judged by matching the material's text against the direction of the move. Each miss is labelled direct, indirect, or speculative on that basis.

### Seed 12003, magnetic (J = 0.9698, K = 1.0447). Baseline solved, limits missed badly

- Baseline: single_plaquette, sp_branch electric. E0 err 0.0078, gap err 0.1443.
- Limits: single_plaquette, sp_branch magnetic. E0 err 0.2862, gap err 0.4123. Failure type small-case-mirage.
- What the material contains that points this way. LIMIT 2 of the limits brief: "When K dominates, the low states live on a manifold of 32 plaquette satisfied configurations, and the true gap is a small collective splitting inside that manifold." The attack plan: "(1) name the branch and which limits bite on it; (2) run the pre-flight witness check on your first candidate." The LIMIT 3 counter: "Prefer a form whose structure matches the regime: in the magnetic regime the gap is driven first by K with a correction in J, in the electric regime the reverse."
- The menu text in both briefs describes the chosen option as: sp_branch "magnetic" "expands around the plaquette-satisfied manifold with a second-order correction in J." The word manifold appears in LIMIT 2 and in this menu line, and nowhere else in the menu.
- Against a direct reading: LIMIT 2's own named remedy is a different option. "Note the menu arithmetic: the magnetic_z basis at keep 0 or 1 holds exactly that 32 state sector at cost 32... on a magnetic task the manifold respecting choice is a deliberate one, never a default." The limits arm never picked magnetic_z, on this task or any other.
- Label: indirect. The branch-first procedure and the regime-matching line fit the move, and the shared word manifold links the limit text to the one menu option the arm switched to. No line in the material names single_plaquette magnetic.

### Seed 12029, electric by a hair (J = 0.6197, K = 0.6009). Baseline solved, limits missed

- Baseline: single_plaquette, sp_branch electric. E0 err 0.0053, gap err 0.1076.
- Limits: electric_x, keep 3. E0 err 0.0598, just over the 5 percent line. Failure type small-case-mirage.
- What the material contains that points this way. LIMIT 1: a result at one scale "bites everywhere, hardest when a truncation feels comfortable at the visible couplings." LIMIT 4: "A truncation's error is not a constant: it grows as the couplings move toward the regime where the sector it cut away starts to matter," with the counter "switch sectors before committing, even when its error at the nearer calibration point is small."
- Against: the only sentence in the material that disparages local methods, "local methods and truncations that cut the manifold price the gap wrong by construction," sits inside LIMIT 2, which scopes itself to magnetic tasks, and this task is electric. No line names electric_x or keep 3. The limits arm also picked electric_x keep 3 on 7 of its 8 estimation tasks, including 4 where the baseline picked the same and solved, so a blanket preference for that option explains this pick without any task-specific steering.
- Label: speculative. The generic cautions fit the direction of the move, but no textual link ties the material to this choice on this task.

### Seed 12030, magnetic by a hair (J = 1.2582, K = 1.2623). Baseline solved, limits missed

- Baseline: single_plaquette, sp_branch electric. E0 err 0.0060, gap err 0.1183.
- Limits: electric_x, keep 3. E0 err 0.0640. Failure type wrong-move.
- What the material contains that points this way. Same texts as seed 12029, with one difference: this task's branch is magnetic, so LIMIT 2's anti-local sentence is in scope by the material's own branch rule. LIMIT 2 opens: "This bites on magnetic tasks (K greater than J): local methods and truncations that cut the manifold price the gap wrong by construction."
- Against a direct reading: LIMIT 2's named remedy is again magnetic_z at keep 0 or 1, not electric_x keep 3. The arm followed the caution and not the remedy.
- Label: indirect. The caution is in scope and fits the move away from the local method. The destination choice is not named anywhere in the material.

## Mechanism tests

Each mechanism is tested against all divergences in all four runs, not only the misses.

### (a) Anchoring: the material names a sector or method, and the arm picks it more often than baseline

Counts:
- Limits test: the material names one method as its remedy, magnetic_z at keep 0 or 1. Limits arm picks: 0 of 8 estimation tasks. Baseline picks: 0 of 8. The one magnetic-labelled pick in the run, sp_branch magnetic on seed 12003, went to an option the material does not name: limits arm 1, baseline 0.
- Limits spectral: identical form choices on 10 of 10 tasks, so no differential anchoring is measurable there.
- Card run: the card arm picked the sector_and_weight family on 2 of 12 tasks, the generic arm on 0 of 12. Both picks solved. The card's own text was not part of the brief files read for this analysis, so only the pick counts are recorded, not a textual link.
- Full run: heureka and placebo picked the same option on all 3 divergent pairs, so nothing in those picks is specific to the heureka material.

Verdict: unsupported. In the clean test, the strongest named anchor in the material produced zero picks of the named option. The arm did not go where the material pointed; it went elsewhere.

### (b) Prompt dilution: material arms err more on tasks where the solving method is the simple default

The simple default here is single_plaquette electric, the cheapest local method on the menu, cost 16 states. It is a graded, known winner only where the baseline chose it and solved, which is the honest limit of this count.

Counts:
- Limits test: 4 tasks where the baseline's winning choice was the simple default (seeds 12000, 12003, 12029, 12030). The limits arm diverged on 4 of 4 and did worse on 4 of 4: 3 misses and 1 solved task whose E0 error grew from 0.0030 to 0.0444. On the other 14 tasks, choices and outcomes were identical.
- Gap test: points the other way. On its 3 divergences the material arm moved toward the simple default and its errors fell. Contaminated, so it supports neither side.
- Full run: consistent in error terms only. On the 3 divergent family 2 pairs the material arms left the maximal default, keep 8, for keep 7, and their errors rose from exactly 0 to between 0.0003 and 0.0049 on E0. No misses.
- Card run: no menu default of this kind exists in its format, so it adds no count.

Verdict: supported, on the clean test. Every task in that test where the simple default was the graded winner, the added material moved the choice off it and the result got worse. The support rests on 4 tasks in one run.

### (c) Caution shift: material arms pick truncated or sector-restricted methods more often on balanced or magnetic tasks

Counts:
- Limits estimation: electric_x keep 3, the heaviest global truncation under the cost cap at 93 states, was picked on 7 of 8 tasks by the limits arm and 4 of 8 by the baseline. On the 3 balanced or magnetic tasks (12003, 12029, 12030), the limits arm left the local method 3 of 3 times and the baseline stayed on it 3 of 3 times. On the 2 magnetic-branch estimation tasks, the limits arm diverged 2 of 2, and both divergences missed.
- Card run: the sector-restricted family, sector_and_weight, was picked on 2 of 6 magnetic tasks by the card arm and 0 of 6 by the generic arm. Both picks solved.
- Full run: on the 3 completed family 2 pairs the heureka arm picked the more truncated option, keep 7 against keep 8, 3 of 3 times. All solved.
- Gap test: the shift ran the other way, toward the local method. Contaminated.

Verdict: supported as a pick pattern. Material arms in three separate runs shifted toward truncated or sector-restricted options on the tasks where the shift was available. The outcome harm from the shift is established only in the limits run, where the shifted picks produced the 3 misses. In the card and full runs the shifted picks solved. Note that mechanisms (b) and (c) are two readings of the same 4 limits divergences: the arm both left the simple default and arrived at heavier or sector options on the same tasks. These counts do not separate the two.

### (d) Procedure load: material arms produce more invalid or flat proposals

Counts of invalid or missing proposals:
- Limits test: limits arm 0 of 18, baseline 0 of 18.
- Gap test: gap arm 0 of 18, baseline 0 of 18.
- Card run: card arm 0 of 12, generic arm 0 of 12. Placebo prose arm 6 of 12, each logged as proposal none with failure type flat-imitation.
- Full run: 0 invalid proposals among the 35 completed records in any arm. The 25 blocked records are infrastructure failures, spread across all arms, baseline included, and are not proposals at all.

Verdict: unsupported for the skill and ledger materials. The one arm that produced invalid proposals at scale was the placebo prose arm in the card run, which is prose without a procedure, a different thing from the materials under test here.

## Wins

Tasks where a material arm solved and the baseline arm failed on a graded choice:

- Limits test: none. The baseline solved 18 of 18, so no material-arm-only win was possible.
- Gap test: none. Both arms solved 18 of 18.
- Card run: none. The card and generic arms solved identical seed sets, 8 each. The placebo arm solved a subset of the same set.
- Full run: none in completed pairs. Every completed heureka-baseline pair has both arms worked. The one family 3 task any arm completed, seed 4000, was completed by the baseline alone while both material arms were blocked by infrastructure. That is a completion artifact, not a choice win for anyone.

Total across all four runs: zero tasks where added material solved a task the baseline failed.

## What we are doing that makes choices worse

Stated only at the strength the counts support:

- In the one clean test, the added material changed the choice on exactly the tasks where the baseline's simple local method was already the graded winner, and every one of those changes made the result worse: 3 misses and 1 larger error, against 0 wins anywhere in four runs. On the other 14 of 18 tasks it changed nothing at all. The measured net effect of the material was minus 3 tasks.
- The material did not steer the proposer to the method it prescribed. Its named remedy was picked 0 times. Its measurable effect was departure from a working default, not arrival at the prescribed method.
- The shift that did the damage was consistent across runs: away from the simple or maximal default, toward heavier truncations and sector-restricted options, on balanced and magnetic tasks. In two of the three runs that shift cost nothing. In the clean run it cost the test.
- Nothing in the logs supports the idea that the material failed because its procedures were too heavy to follow. No material arm produced a single invalid proposal. The failures are choice failures, not format failures.

Design changes the supported mechanisms imply:

- From (b): added material must be tested as an intervention, on the tasks where the default already wins, not only on tasks where the default fails. A component that only gets tried on hard tasks can look neutral while it is quietly taxing the easy ones. The 4 taxed tasks in the clean test were all tasks the baseline had already solved.
- From (b) and (c) together: present limits as post-choice checks instead of pre-choice reading. Let the proposer commit to its default first, then run the witness check against that committed choice, and allow a switch only when a named criterion fires. In the clean test the material acted before the choice and displaced a working default on 4 of 4 tasks where that default won. A post-choice position is the change that directly targets that pattern.
- From (c): gate the shift itself. A move away from the default on a balanced or magnetic task should require the material's own named criterion to be met. For LIMIT 2 that criterion points at magnetic_z keep 0 or 1. A general caution was enough to move the choice on 3 of 3 balanced or magnetic tasks, and the destination it moved to was never the option the caution's own text prescribes.
- From (a): naming a method in prose does not make a proposer use it, 0 picks of 8 chances in the clean test. If a prescribed method matters, it has to be wired into the procedure or the menu, not described in reading material.
- From (d): no design change follows for the skill and ledger materials. The placebo prose result, 6 of 12 non-proposals, is a fact about prose without a procedure, and it was already priced into how the arms were built.
