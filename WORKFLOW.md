# The Discovery Loop

A repeatable loop an agent runs on a hard problem. Each pass through the loop should end with something new in hand: an object, a framing, a hypothesis, or a sharper question. A pass that ends with only a summary of what was already known was not a discovery pass, and the log should say so.

## The loop

### 1. Observe and map what is known
Write down the objects in the problem, the standard approach, and where the standard approach is known to work. List solved special cases, known examples, and the exact point where current methods stop. Keep the map factual: each entry names its source or is marked as recalled and unchecked.

Output: a map of the known, with the frontier marked.

### 2. Find the tension or anomaly
Look for what does not fit: a case the standard approach cannot handle, two results that pull in opposite directions, a pattern in examples that no current definition explains, a quantity that behaves differently than the theory says it should. Use the anomaly-hunting skill here if the tension is not already visible.

Output: one tension, stated in one or two sentences, with the concrete case that shows it.

### 3. Pick the move by trigger

Start from the plain default approach and state it first. A move is picked only when the tension gives a named reason to leave the default. The testing in `eval/` showed why: material loaded before the choice tends to talk an agent off a working default, so the default is the committed starting point and the move must earn its place against it.
Go through `INDEX.md`. For each skill, compare its trigger signs and its stuck-state against the tension from step 2. Pick the one skill whose stuck-state matches best. If two match, pick the one whose invention step creates the kind of thing the problem is missing: a missing object, a missing representation, a missing question.

Output: the chosen skill id, and the trigger sign that matched, written out.

### 4. Run the generative moves
Run the skill's generative moves in order. Record what each move produces as you go, including dead ends inside the move. Answer the skill's self-questions in writing.

Output: a move log, one line per move.

### 5. Create the new object or framing
Do the skill's invention step. This is the center of the loop. Build the object, coin the notation, draw the representation, state the new definition, or write the new question. Give it a name, even a working name, so later steps and later sessions can refer to it.

Output: the new thing, written down in full, with its working name.

### 6. State the new hypothesis plainly
Say what the new object or framing suggests, in plain sentences, with no hedging words doing the work of missing content. A good hypothesis names what would be true if the idea is right, specifically enough that step 7 can explore it.

Output: one hypothesis paragraph.

### 7. Explore its consequences
Play with the new thing: run it on small cases, on extreme cases, on the case that created the tension. See what it predicts, what it simplifies, what it breaks. Use small-cases-pattern-hunting and extremal-play here. Consequences that survive play become the working content of the idea. Consequences that fail are information: they show where the new object needs repair.

Output: a consequence list, marked as survived play or failed play, with the case that decided each one.

### 8. Hand off
Verification is a later, separate, optional step, outside this loop. The loop hands off its hypothesis and its surviving consequences, and stops there.

### 9. Log the move and what it produced
Record: the date, the problem, the tension, the skill used, the new thing created, the hypothesis, and what survived step 7. The log is what makes the loop compound: the next pass starts from the log, not from memory, and a move that produced something once gets tried earlier next time.

Output: one log entry. Over many passes, the log is also the raw material for Workflow Innovation below.

### 10. Log the attempt, win or lose
Mandatory final step. Before the loop closes, append one attempt record to `eval/attempts/log.jsonl`, in the format defined in `eval/FAILURES.md` and `eval/attempts/README.md`. The record covers the pass just run: the problem, the stuck state, the skill used, the steps actually run, what it produced, the outcome (worked, partial, flat, or blocked), the failure type if any, what was ruled out, the cost, and what to try next.

This step is not optional and it is not only for successes. A pass that produced nothing still gets a full record, with "nothing" in the produced field and an honest failure type. A loop pass with no attempt record did not finish, whatever else it produced: the record is what lets the repo learn from its own attempts, per `eval/SELF-LEARNING.md`, instead of only from history's successes.

Output: one appended line in `eval/attempts/log.jsonl`, and the file checked to still parse, one JSON object per line.

## Worked loops

No single open problem is built into this runtime file. A worked loop belongs in the evaluation record for the task it ran on, with its outcome and its checker or review standard stated there. That keeps the loop general and keeps an untested example from standing in for evidence.

## Workflow Innovation: creating new workflows

The loop above reuses known moves. A new workflow is created by one mutation at a time: combine two moves, reorder a chain, transfer a move to a new domain, invert one step, or remove a step everyone assumes is needed. The full recording rules are in `INNOVATE.md`.

A new workflow is a candidate, nothing more. It is promoted only by the tested rule: beat the plain baseline on fresh, checker-graded tasks under a bar fixed before the run, with the result in `eval/`. A candidate that has not passed that test stays marked as a candidate, and a failed candidate is still recorded, because its failure tells the next agent where that combination breaks.
