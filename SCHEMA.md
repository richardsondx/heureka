# Skill Schema

Every file in `skills/` follows this format exactly, in this order. Every candidate file in `candidates/` follows it too, with the candidate fields at the end filled in. A file missing a field is not finished.

The schema is built around one idea: a skill is a generative move. It starts from a stuck-state and ends with something new existing that did not exist before the move ran: a hypothesis, an object, a representation, or a question.

## Fields for every skill

### 1. id
Lowercase words joined by hyphens, for example `vary-a-sacred-assumption`. The id never changes after the file is added, so other skills can hand off to it by id.

### 2. name
The plain name of the move, for example Vary a Sacred Assumption. A reader should get the move from the name alone.

### 3. power
One or two sentences: what kind of discovery this move unlocks. State the kind, not a promise. Example: "Unlocks new fields. When a result is blocked by one unprovable assumption, varying that assumption can turn one blocked problem into a whole new structure to explore." Power explains why the move is in the repo at all.

### 4. source breakthroughs
Two or three historical cases of this move in action. Each case gets: who, when, what they were stuck on, and what the move produced. These cases are examples and lineage, not monuments. The move is the reusable thing, the breakthroughs show it is real and show its range: the same move in two different domains is stronger evidence than two cases in one domain.

### 5. stuck-state it resolves
The specific kind of stuck this move is for, stated as a situation a working agent can recognize: "every approach uses the same assumption and all of them stall," or "the objects in the problem cannot express the pattern the data shows." One skill can list two or three stuck-states if the move genuinely resolves each one.

### 6. trigger signs
Observable signs in a problem, in partial work, or in a field's literature that this move fits. Signs must be checkable from the work itself: "the same quantity is computed in two notations and the answers disagree," not "the problem feels deep."

### 7. generative moves
Numbered steps, in order, that an agent runs today on a new problem. Each step is an action that produces something: a list, a varied assumption, a drawn picture, a table of small cases, a candidate object. "Think about the structure" is not a step. "Write down every assumption the standard approach uses, then rank them by how often each one is actually justified" is a step.

### 8. questions the agent must ask itself
The questions that drive the move, in the discoverer's spirit, stated so the agent asks them verbatim during the run. Examples: "What am I assuming that the problem never stated?" "What would this look like if the opposite were true?" "What object, if it existed, would make this pattern obvious?" The agent records its answers. Unanswered questions are a result too: they mark where the move stalled.

### 9. invention step
The step where the agent must try to create something new: an object, a notation, a representation, a definition, a question. This field names what kind of thing to create and what job it must do. A run that completes every other step but creates nothing has not run the skill. It has imitated it.

### 10. worked discovery story
A short story of one source breakthrough, told in order: the stuck-state, the question, the reframing, the invention, and what appeared that was not visible before. Keep it factual: names, dates, the actual problem. The story is the calibration for the generative moves. If the moves in field 7 would not have produced the story in field 10, one of them is wrong and the file is not done.

### 11. output type
What the move delivers when it works: a new hypothesis, a new object, a new representation, a new definition, a new question, or a new field. Name the type and describe the specific output for a run. The output is never a proof and never a certificate. Proof, when wanted, is a separate later activity that takes the output as its input.

### 12. next skills
Skill ids this move hands off to, with one line each on what the handoff passes along. Discovery moves chain: anomaly hunting finds the tension, analogy transfer imports a structure, inventing a representation makes the imported structure usable. The handoff field records those chains so the Discovery Loop can follow them.

### 13. common ways the move goes flat
Ways this move gets imitated without working: copying the surface of a breakthrough, running the steps with no invention step, producing a restatement of the problem dressed as a new framing. Each entry names the flat version and how to spot it. The most common flat pattern across all skills: no new object was created.

## Optional field: known failures

### known failures
Optional, and empty for all v1 skills. When present, this field sits after field 13 and before the candidate fields. It is fed only from the repo's own attempt log, `eval/attempts/log.jsonl`, by the aggregation rules in `eval/SELF-LEARNING.md`. It is never written from history and never written from opinion: history's failures were not recorded, which is the gap `eval/FAILURES.md` describes.

Each entry in this field names: a failure type from the taxonomy in `eval/FAILURES.md`, how many logged attempts show it for this skill, the domains those attempts were in, what the failure looked like during the run, what the records say to try instead, and the attempt ids the entry came from. An entry with no attempt ids is not a known failure, it is a guess, and it belongs nowhere in the file.

Example shape, with invented ids: "surface-analogy: 3 attempts (att-0103, att-0111, att-0118) across physics, biology, economics. The dictionary translated terms but not relations, visible at the dictionary step. Try instead: rebuild the dictionary at the level of relations before running later steps."

A skill with no logged failures keeps this field empty or absent. Empty here means untested by us, not safe. The hub and the selecting agent should read an empty known failures field as no data, never as a clean record.

## Extra fields for a candidate or invented skill

A candidate is a workflow an agent invented, by the process in `INNOVATE.md`, instead of one extracted from history. Candidates live in `candidates/` and carry these extra fields after field 13.

### 14. status
The word `candidate`, until promotion. Promotion rule is in `INNOVATE.md`.

### 15. parents
The moves the candidate came from: skill ids, two or more for a combination, one for a mutation.

### 16. mutation type
One of: combine, reorder, transfer, invert, remove.
- combine: two or more moves run as one workflow for the first time.
- reorder: known moves in a new order, where the order change is the point.
- transfer: a move applied in a domain it did not come from.
- invert: one step of a parent move reversed: assume the opposite, swap what is fixed and what varies, work from the target back to the start.
- remove: a step everyone assumes is needed, deleted, and the workflow run without it.

### 17. invented on
The problem the candidate was invented on, stated plainly, with the stuck-state that prompted it.

### 18. first-use result
What the candidate produced on its first use: the new object, hypothesis, representation, or question, or an honest "produced nothing, and here is where it stalled." A candidate with a recorded failure is worth more than a candidate with a vague success claim, because the failure tells the next agent where the move breaks.

## Required for every skill and every card: prerequisites

Every skill file and every deck card carries one more required field, `prerequisites`. In a skill file it sits after field 5 (stuck-state it resolves). In a card it is added to the card's six fields. The field lists, as coverage ids from `index.json`, the concepts, objects, and prior moves the skill assumes as foundations. Before a move is selected, the prerequisite check resolves each id against `index.json` and the coverage maps to one of four states: full (a full skill or full coverage entry exists), mapped (recorded in a coverage map, no home entry and no skill file), queued (named, nothing written), or missing (no entry anywhere). A move may run on full and mapped prerequisites, with mapped ones logged as warnings. A queued prerequisite triggers a foundation task before the move runs. A missing prerequisite stops the run and is recorded as a foundation gap in the attempt log. A skill or card with no prerequisites field, or with a list its author cannot defend item by item, is not finished.

```yaml
prerequisites:
  - cov-spectral-theory-of-self-adjoint-operators-stones-theorem
  - cov-renormalization-group-explains-universality
```

## Rules for writing a new historical skill

1. Start from the breakthrough stories, not from a technique name. Find the stuck-state first.
2. Write the generative moves so they would have produced the story, then check them against a second source breakthrough in a different area if one exists.
3. The invention step must name a thing to create. If you cannot name it, the move is not understood yet.
4. Keep the language plain. Define any term the file needs, in the file.
5. The output is a discovery product, not a verdict on truth. Do not write verification steps into a skill. One handoff line to a later verification step is allowed in field 12, nothing more.
