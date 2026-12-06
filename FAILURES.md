# Failures: The Library Beside the Success Library

History only records the moves that worked. Published papers, textbooks, and this repo's coverage maps all keep the successes and drop the failures. That leaves a hole no historical research can fill: there is no record of how often a move was tried and went flat, on what kind of problem, and why. Without that record, an agent cannot learn when not to use a move. It only learns that the move worked once, somewhere famous.

Richardson's answer to that hole: capture our own failures. From now on, every attempt an agent makes with this repo gets logged, win or lose, in one format, in `attempts/log.jsonl`. The failure library grows beside the success library, one attempt at a time, and `SELF-LEARNING.md` is the rule for how the repo learns from it.

This file is the design: the record format, the outcome scale, and the failure type taxonomy.

## The attempt record

One attempt is one run of one skill on one problem, inside one Discovery Loop pass. Every attempt produces exactly one record, written before the loop closes (see `WORKFLOW.md`, final step).

Each record has these fields:

- attempt id: `att-` plus a zero padded number, for example `att-0007`. Ids are assigned in order and never reused.
- date: the date the attempt ran, ISO format.
- problem: a short statement of the problem, plus its domain. Short means the agent could state it to a colleague in two sentences. Long problem files get linked by name, not pasted.
- stuck state: the stuck state the agent believed it was in, copied from the skill's field 5 wording where possible. This field matters because a wrong stuck state is itself a common failure.
- skill used: the skill id, or the candidate id for an invented workflow.
- steps actually run: which of the skill's generative moves were run, by number, and which were skipped and why. Steps planned but not run do not count.
- what it produced: the new thing the run created, described plainly. If it created nothing, this field says "nothing" and the outcome cannot be better than flat.
- outcome: one of worked, partial, flat, blocked. Defined below.
- failure type: one type from the taxonomy below, or "none" for a worked outcome. A partial outcome still names the failure type that limited it.
- what was ruled out: the specific options, assumptions, objects, or pairings this attempt eliminated, stated so a later agent does not try them again in the same form. "Several approaches" is not an entry. Each ruled out item names the thing and the case or step that killed it.
- cost: what the attempt cost, in steps run and in wall clock time or tokens where known. Cost is recorded so the hub can compare moves on results per cost, not on results alone.
- what to try next: the agent's best statement of the next move, given this outcome. For a worked outcome, this is the handoff. For a failure, this is the correction the failure suggests.

The same fields, as JSON keys, are the line format of `attempts/log.jsonl`. See `attempts/README.md` for the key list and an example line.

## The outcome scale

- worked: the run produced a new object, representation, hypothesis, or question that later work in the same loop actually used. Produced and used, both. A nice object nobody used is partial, not worked.
- partial: the run produced something real but limited: a framing that covered only some cases, an object that worked on small cases only, a question that sharpened the problem without opening it. Partial records name what limited the result, in the failure type field.
- flat: the run completed its steps and produced nothing new. Restatements of the problem, renamings, summaries of known work, and imitations of a famous breakthrough all land here. Flat is the most valuable outcome to log honestly, because flat is the outcome history never records.
- blocked: the run could not complete. A needed object, tool, fact, or step was missing, and the record names the missing thing exactly. Blocked is not flat: flat means the move ran and gave nothing, blocked means the move could not run.

## Failure type taxonomy

Ten types. Every non-worked record picks the one type that best explains the limit. If two types fit, pick the one that happened first in the run, and mention the second inside what was ruled out.

### 1. wrong-move
The move does not fit this stuck state. The steps ran cleanly and produced material that does not touch the actual block. Sign: the output could have been produced without knowing the specific problem. Correction: re-read the stuck state, re-pick from `index.json`, and log which trigger sign misled the first pick.

### 2. right-move-wrong-surface
The move is right, but the domain surface it was applied to is wrong. The same move in a different representation, scale, or subfield is the untried version. Sign: the move's historical instances are all in a surface form unlike this one, and the run kept translating back into the home surface. Correction: name the surface the instances used, and rerun on that surface or log why it is unavailable.

### 3. flat-imitation
The run copied the surface of a famous instance and created nothing new. This is SCHEMA field 13, recorded as data: a renaming, a restatement, or a retelling of the source breakthrough with the problem's nouns swapped in. Sign: the invention step output is a label, not a thing that can be used, tested, or built on. Correction: rerun the invention step alone, with the rule that the output must be usable by the next step of the loop.

### 4. load-bearing-assumption
The move varied an assumption, and the assumption turned out to be load-bearing: removing it collapsed the structure the problem needs, not just the structure that was blocking it. Sign: after the variation, basic facts the problem relies on stop holding, and no replacement structure appeared. Correction: restore the assumption, mark it load-bearing in the problem map, and vary the next assumption on the list instead. A load-bearing finding is real information, and the record should say what the assumption was holding up.

### 5. surface-analogy
An imported analogy matched surface features and not structure. The dictionary between fields translated words and not relations. Sign: the analogy's predictions or constructions do not survive translation back, or survive only for the example that suggested the analogy. Correction: rebuild the dictionary at the level of relations, or abandon the source field and log which relation failed to carry.

### 6. inert-object
A new object, notation, or representation was created, and nothing followed from it. No new question became askable, no case became computable, no pattern became visible. Sign: after the invention step, steps 6 and 7 of the loop had nothing specific to work with. Correction: state the job the object was meant to do, check it against that job, and either repair the object or log it as inert so no later agent rebuilds it under a new name.

### 7. small-case-mirage
A pattern seen in small cases broke at larger cases. The pattern was an artifact of the small range, the small sizes, or the examples chosen. Sign: the breaking case is concrete and recorded, and the pattern has no version that survives it. Correction: keep the breaking case in the problem map, state the range where the pattern does hold if it holds anywhere, and treat any revival of the pattern as a new attempt that must face the breaking case first.

### 8. too-costly
The move worked, or was working, at a cost the problem cannot pay: too many steps, too much computation, too many subcases, relative to the budget the loop had. Sign: the record shows real partial output and a cost that grows faster than the progress. Correction: log where the cost blew up, and whether a cheaper surface, a smaller case set, or a different move reaches the same place. A too-costly record is a success with a price tag, and the hub needs the price.

### 9. misread-stuck-state
The attempt failed before it started: the stuck state recorded at the start was not the stuck state the problem was actually in. Sign: the failure explanation keeps pointing at a different block than the one named, or a later pass re-states the stuck state and the whole attempt reads as aimed elsewhere. Correction: correct the stuck state in the problem map, and treat the re-pick as a new attempt with its own record. This type exists so selection itself can be measured and improved, separate from how well moves run.

### 10. missing-piece
The run blocked on a specific missing thing: a fact not in the map, a tool the repo does not have, a construction nobody in the run could supply. This is the failure type behind a blocked outcome. Sign: the record can name the missing thing in one sentence, and the sentence is checkable: either the thing exists somewhere and can be fetched, or it does not and must be built. Correction: log the missing thing as an open need on the problem, not as a verdict on the move. The move gets retested once the piece exists.

## Rules for the failure library

1. Every attempt gets a record, including the embarrassing ones. A log with only successes is the history problem all over again, rebuilt by us.
2. Flat is a result. Record it in the same detail as a worked attempt. The steps run, the nothing produced, and what was ruled out are the content.
3. No record gets edited after the loop closes, except to fix a wrong attempt id or a broken JSON line. Corrections and second thoughts are new records that name the attempt they correct. The log is append-only, like the history it supplements.
4. Ruled out items are commitments. A later attempt that retries a ruled out item must say so in its steps, and say what changed. Silent retries waste the whole library.
5. Failure types are claims, and they can be wrong. A later attempt may reclassify an earlier failure, in its own record, citing the earlier attempt id. The taxonomy improves the same way the skills do: from attempts, with citations.

## The fast source: the engine

Real loop passes produce attempts at the speed of real research: a few a day, on problems nobody can grade quickly. The engine in `ENGINE.md` is the fast source of trusted failures beside that slow one. It runs attempts in small invented worlds whose ground truth a generator knows and a mechanical checker enforces, hundreds to thousands of runs at a time, every outcome decided by the checker and never by the agent that made the attempt.

Engine attempts are real attempts for this library. They use this file's record format, outcome scale, and failure taxonomy without change, and they carry their generator name, generator version, and seed in the record, so any engine failure can be replayed exactly. What the engine adds is volume and trust: failure clusters, worked rates, and move pairings that fail only in combination become visible in an afternoon instead of a year. What it does not add is proof about real problems. Its failures are trusted about its worlds, and they correct the skills and the hub the same way real failures do, under the rules in `SELF-LEARNING.md`.
