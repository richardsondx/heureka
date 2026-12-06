# Self-Learning: How the Repo Learns From Its Own Attempts

The historical skills in this repo come from other people's successes. That source has a built-in flaw, named in `FAILURES.md`: it has no failures in it, so it cannot teach an agent when a move does not work, how often it goes flat, or what its failures look like from inside a run.

This file is the second source of knowledge, and the only one that can fix that flaw: the repo's own attempts. Every Discovery Loop pass logs one attempt record in `attempts/log.jsonl`, win or lose. This file states how those records change the repo: when aggregation happens, what gets computed, and the exact rules by which an attempt changes a skill, the parent hub, or the index.

The governing rule, stated once and applied everywhere below: no silent edits. Every learned change to a skill file, the hub, or `index.json` cites the attempt ids it came from, in the file, next to the change. A change with no attempt ids behind it is an opinion, and it follows the normal editing process for opinions, not this one.

## The loop

1. Attempt. An agent runs the Discovery Loop on a problem and logs the attempt, per `WORKFLOW.md` step 10 and the format in `FAILURES.md`.
2. Aggregate. After every 20 new real attempts (example lines never count), or before any hub rewrite, whichever comes first, the log is aggregated per skill and per failure type, as described below.
3. Apply the rules. The aggregation triggers the specific changes listed under Aggregation rules. Each change is written with its attempt citations.
4. Re-run. Later attempts run against the updated skills and hub. Their records show whether the learned change helped, hurt, or did nothing, and the next aggregation can keep, extend, or reverse it, again with citations.

The loop never edits the log itself. The log is the evidence. Everything else in the repo is a claim the evidence can revise.

## What aggregation computes

For each skill id that appears in the log, over all its real attempts:

- attempts: the total count.
- worked rate: worked attempts divided by total attempts. Partial, flat, and blocked are reported as their own counts beside the rate, never folded into it.
- failure type histogram: the count of each failure type for that skill, in descending order.
- domains tried: the distinct domains in the problem field, with counts.
- stuck states tried: the distinct stuck states, with each one's worked rate. This is the selection data: which stuck states this move actually resolves, measured, beside the ones its skill file claims it resolves.
- average cost: mean cost in steps across attempts, split by outcome, so a move that works at three times the cost of another move is visible as exactly that.

For the repo as a whole, aggregation also computes the same histogram across all skills: which failure types are common everywhere, which are specific to one move, and which stuck states produce flat outcomes no matter the move. That last list is a research result in itself: stuck states where every known move fails are where new moves are needed, and they are the first inputs to Workflow Innovation in `WORKFLOW.md`.

## Aggregation rules

### Rule 1: Known failures sections grow from attempts
Each skill file carries the optional known failures field defined in `SCHEMA.md`. Aggregation feeds it: for each failure type with at least 2 attempts for that skill, the skill's known failures section gains or updates an entry naming the type, the count, the domains it happened in, and the attempt ids. An entry is written in the discoverer's terms, as a warning a future runner can act on: what the failure looked like, and what the record says to try instead, taken from the records' next try fields.

### Rule 2: Hub routing ranks by attempts, corrects by history
The choosing table in `PARENT-HUB.md` starts from history: famous instances say a move can work on a kind of stuck state. Aggregation corrects that ranking with our own record. When a skill has at least 5 real attempts on a stuck state, its position in the row for that stuck state is set by its measured worked rate and cost on that stuck state, not by its historical fame. Where attempts and history disagree, the table shows both and marks the disagreement. History gives the prior, attempts give the correction, and the hub says which is which.

### Rule 3: A repeated failure type becomes a trap detector
When one failure type appears in at least 3 attempts, across at least 2 different problems and at least 2 different domains, aggregation adds a trap detector entry to `PARENT-HUB.md`. A trap detector entry names: the failure type, the observable sign that the trap is forming during a run (taken from the records, the earliest step where the failure was visible in hindsight), the attempt ids, and the counter-move the records support. The point is timing: a trap detector lets the next agent spot the failure while it is happening, at the step where the sign appears, instead of at the end of a wasted run.

### Rule 4: Three flat outcomes in a row flag the skill for that stuck state
When a skill records 3 flat outcomes in a row, with no worked or partial outcome between them, on attempts whose stuck state is the same, aggregation sets a warning flag for that skill and stuck state in `index.json`: a `warnings` entry on the skill's record naming the stuck state, the 3 attempt ids, and the date flagged. The flag does not delete or demote the skill. It tells the selecting agent: on this stuck state, this move has gone flat 3 times running here, pick it only with a stated reason, and log the reason in the new attempt's steps note. A later worked attempt on the same stuck state clears the flag, and the clearing is recorded with its attempt id.

### Rule 5: Selection errors are fixed at the index, not blamed on the move
Attempts whose failure type is misread-stuck-state or wrong-move are selection data, not move data. Aggregation counts them against the trigger signs and stuck state wording in `index.json` and the skill's fields 5 and 6, not against the skill's worked rate for its true stuck states. When the same trigger sign misleads selection 3 times, aggregation proposes a wording change to that trigger sign, written into the skill file with the attempt citations. This rule keeps one distinction clean: a move can be good and badly routed, and the fix belongs to the router.

### Rule 6: Candidates learn faster, on the same rules
Invented workflows in `candidates/` are attempts too, and their records carry the candidate id as the skill used. The promotion rule in `INNOVATE.md` (two productive uses on different problems) is checked against the log, not against memory or a candidate file's own claims. A candidate whose log shows 3 flat attempts with no productive use stays a candidate with its track record updated, per `INNOVATE.md`, citing the attempt ids.

## One concrete example

A worked walkthrough, with invented attempt ids, showing exactly how one aggregation changes the repo. The ids are examples, marked as such, and no real file changes come from this paragraph.

Suppose attempts att-0103, att-0111, and att-0118 all run analogy-transfer on stuck states about quantities that behave differently than theory predicts, in physics, biology, and economics. All three end partial or flat with failure type surface-analogy: the imported structure matched words and not relations, and in all three records the failure was first visible at the dictionary step, where a relation in the source field had no counterpart in the target.

Aggregation then makes three cited changes. First, the analogy-transfer skill file gains a known failures entry: surface-analogy, 3 attempts, domains listed, ids cited, with the warning that the dictionary step is where this failure is decided. Second, because the failure type now meets Rule 3 (3 attempts, different problems, different domains), `PARENT-HUB.md` gains a trap detector: when an analogy dictionary translates a term but the relation around that term has no target counterpart, stop and rebuild the dictionary at the level of relations before running any later step. Third, the hub's choosing table keeps analogy-transfer in its rows but adds the correction beside it: strong historically, surface-analogy failures in 3 of our attempts, check the dictionary first. A future agent reading any one of the three files meets the lesson, with the evidence attached.

## What this loop cannot do

It cannot learn from attempts nobody logged, and it cannot learn faster than attempts accumulate. Twenty honest attempts teach more than two hundred vague ones, because every rule above runs on the ruled out and failure type fields. The loop also cannot fix a missing move: when aggregation shows a stuck state where every skill fails, the honest output is a call for invention, and the invention process is Workflow Innovation in `WORKFLOW.md`, fed by exactly that failure record.

## Engine attempts count

Attempts produced by the simulation engine in `ENGINE.md` count as real attempts for every aggregation and rule in this file. An engine record is marked as one by the generator name, generator version, and seed in its `cost_note` field (see `engine/README.md`), and aggregation must be able to state, for any number it publishes, how many of the attempts behind it were engine attempts and how many were real loop attempts. The two sources are never silently mixed into a single rate.

Engine attempts carry the same weight as real attempts in Rules 1 to 6, with one difference in interpretation: an engine worked rate is a fact about the engine's worlds, so when Rule 2 corrects a hub ranking, a correction backed only by engine attempts is written as an engine correction, labelled with the generator and version, beside the historical prior. When real attempts on the same stuck state later accumulate, they outrank the engine correction, because they were earned on the kind of problem the hub actually routes. Engine volume finds the patterns and forms the trap detectors early; real attempts confirm, refine, or overturn them.
