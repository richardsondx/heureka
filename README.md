# Heureka

Heureka holds two narrow tools for AI agents, plus the test record that shaped them.

Named for Archimedes' word at the moment of discovery: heureka, I have found it. Built with Steward, an agent coordination method that separates proposer, grader, and judge.

## How Heureka works now

Each tool is opt-in. A tool runs only when its stated trigger fires on a named task.

1. The agent names the task, or one open leaf of a larger goal.
2. The agent checks the tool triggers against that task.
3. When no trigger fires, the agent uses its plain default and the tools stay silent.
4. When a trigger fires, the agent runs the tool steps inside the stated scope.
5. A separate checker or verifier grades the result.
6. A partial result saves one exact next step, and the parent goal stays unresolved.

That is the whole system today. The earlier general discovery system is gone from this repo. The section below gives the reason and the date.

## The two tools

### H3N Pocket Check

- Path: `tools/h3n-pocket-check/TOOL.md`
- Status: promoted narrow tool, Dec 8, 2026
- Trigger: method-choice tasks in the pockets its rules name, with a mechanical band check first
- What it does: it locks a simple default, then runs a two-step check on load-bearing claims and the strongest counter-case, only inside its band
- Test record: 108 of 112 fresh tasks solved, against a plain baseline at 84 of 112, on a bar of +15 set before the run. The margin was +24. An independent judge recount ruled PASS.
- Full record: `eval/steward-skill-2/`
- Limits: the tasks are synthetic and checker-graded. The confirmation set contains the pockets the rules target, with the rules stated in advance and tested on fresh seeds. One proposer type ran, one run per stage. The claim covers this task suite at this sample.

### Forge the Missing Instrument

- Path: `tools/forge-the-missing-instrument/SKILL.md`, with the candidate record at `candidates/forge-the-missing-instrument.md`
- Status: candidate, merged Dec 9, 2026. Promotion needs a fresh baseline win under a bar set before the run.
- Trigger: a named proof step stays open because the current measurement cannot decide it. The block can be a blind spot, an uncontrolled error, a wrong regime, a prohibitive cost, or a missing theorem.
- What it does: it runs a perfect-instrument question first. When a perfect measurement still leaves the step open, the tool names the missing theorem and attacks that statement. When a measurement can decide the step, the tool specifies the smallest instrument that removes the blind spot, with inputs, coverage, error budget, and refusal cases stated before any build.
- Gate: `tools/forge-the-missing-instrument/scripts/referee.py` checks each cycle record. The gate refuses a final report while eligible work remains. A budget stop or a missing prerequisite must save an exact resume step, and the parent goal stays unresolved.
- Controls run at merge: the referee test file passed all 5 test groups. The two-stage Wilson replay routed to build, then to attack the theorem, and the finalization gate refused a terminal report on both records.
- Limits: the Wilson replay is one retrospective control. It gives the candidate no baseline win and no promotion. The replay covers one finite open square and one named missing input. It says nothing about the Yang-Mills problem itself.

## Why the repo changed

Heureka began as a general discovery system: a library of discovery moves taken from historical breakthroughs, coverage maps for mathematics and physics, and a loop that picked a move by trigger signs.

A pre-registered test on Dec 7, 2026 judged that system. The test used 30 new tasks, a family no rule was built for, exact checkers, and a baseline run twice.

- Baseline: 51 of 60 pooled
- Discovery moves given before a choice: 26 of 30
- Discovery moves given after a choice: 26 of 30, with 0 answers changed
- The generic H3N procedure, stripped of its pocket rules: 48 of 60 pooled

Earlier tests gave the same shape of result. The moves tied or lost against a plain baseline in every completed test.

On Dec 7, 2026, the general discovery system was deprecated. On Dec 9, 2026, at the owner's direction, the deprecated material was removed from this repo: the moves library, the coverage maps, the simulation engine, the Discovery Loop workflow, the schema, the indexes, and the design files for the general system. That material stays reachable in git history. The last tree that holds it is commit 0810442, the merge of the Forge candidate.

## The test record stays

The `eval/` folder stays in full. It holds the negative record for the general system and the positive record for H3N.

- `eval/FAILURES.md` and the result files: the failure library and the scored runs
- `eval/RESULTS-PLACEBO.md`, `eval/RESULTS-GAP-LEDGER.md`, `eval/RESULTS-LIMITS-LEDGER.md`, `eval/RESULTS-MATH-ARMS.md`, `eval/ERROR-ANALYSIS.md`: the runs where the moves tied or lost
- `eval/steward-skill/`: the first controlled win for the two-step check with a default-lock, 40 of 40 against baseline 32 of 40
- `eval/steward-skill-2/`: the H3N significance run, with the full graded log and the seed ledger

The evaluation standard in this repo: a tool counts only when it beats a plain baseline on fresh tasks it was designed away from, graded by a checker that shares no code with the strategies, under a bar fixed before the run. Graders in the scored runs were exact checkers. Proposers were Muse subagents, one round, no revision, under a no-tools rule.

## What Heureka claims

- H3N Pocket Check beats the baseline on its task suite, at the stated sample, with a Muse subagent proposer.
- Forge the Missing Instrument passed its own referee controls at merge. Its value on fresh tasks is untested.
- Heureka has produced no proof of any open problem. The Yang-Mills runs in the record solved no part of that problem.

## Layout

- `README.md`: this file
- `tools/h3n-pocket-check/`: the promoted H3N tool, one file
- `tools/forge-the-missing-instrument/`: the candidate tool, its referee script, its tests, and its Wilson replay records
- `candidates/forge-the-missing-instrument.md`: the candidate record for Forge, in the skill format the general system used
- `eval/`: the full test record, negative and positive

## Author

**Richardson Dackam**

- X: [x.com/richardsondx](https://x.com/richardsondx)
- GitHub: [github.com/richardsondx](https://github.com/richardsondx)
- LinkedIn: [linkedin.com/in/richardsondx](https://www.linkedin.com/in/richardsondx)
