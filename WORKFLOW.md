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
Mandatory final step. Before the loop closes, append one attempt record to `attempts/log.jsonl`, in the format defined in `FAILURES.md` and `attempts/README.md`. The record covers the pass just run: the problem, the stuck state, the skill used, the steps actually run, what it produced, the outcome (worked, partial, flat, or blocked), the failure type if any, what was ruled out, the cost, and what to try next.

This step is not optional and it is not only for successes. A pass that produced nothing still gets a full record, with "nothing" in the produced field and an honest failure type. A loop pass with no attempt record did not finish, whatever else it produced: the record is what lets the repo learn from its own attempts, per `SELF-LEARNING.md`, instead of only from history's successes.

Output: one appended line in `attempts/log.jsonl`, and the file checked to still parse, one JSON object per line.

## Worked loop: Yang-Mills mass gap

The problem: show that a 4-dimensional quantum Yang-Mills theory, for a compact simple gauge group, has a Hamiltonian whose spectrum above the vacuum starts at some Delta greater than 0. No state has energy between the vacuum and Delta.

1. Map: lattice gauge theory (Wilson, 1974) gives finite versions of the theory. Scalar field models in lower dimensions have been constructed and do have gaps. The continuum limit in 4 dimensions, with a gap that survives the limit, is where current methods stop. In Richardson's Physics in Lean work, the gap is proved for a two-state toy system only, and the real-problem analysis names the continuum limit as the blocking step, with 45 missing pieces listed. That list is part of the map.
2. Tension: finite and lattice versions show gap-like behavior, and physical reasoning expects a gap, yet every attempt to carry a gap through the continuum limit loses it. The gap is visible at every finite stage and unproven in the limit. That mismatch is the anomaly.
3. Pick the move: the stuck-state matches vary-a-sacred-assumption (which properties of the finite theories is the limit allowed to change?) and invent-a-representation (is there a representation of the theory in which the gap is a visible, stable feature instead of a limit artifact?). Pick invent-a-representation first, because the problem is missing a way to see the gap, not missing effort.
4. Run the moves and 5. Create: the agent's job in this pass is to build candidate representations, for example a representation of states organized by an energy-like quantity that is defined before the limit is taken, and to name what a gap would look like inside that representation. Several candidates are expected to fail step 7. That is normal.
6. Hypothesis, as the kind of sentence this step must produce: "In representation R, the finite-volume gap is bounded below by a quantity that R makes computable at every cutoff, and that quantity does not go to 0 as the cutoff is removed." Note this is a hypothesis shape, not a result. No such R is currently known.
7. Explore: test each candidate R on the scalar models where the answer is known. A representation that cannot reproduce the known gap in the scalar case fails play and gets logged with the case that killed it.
8. Hand off: whatever survives is a research lead, stated as such.
9. Log: every candidate representation, what it reproduced, and where it failed. The log is the asset. A future pass, possibly by a different agent, starts from the failure list instead of rebuilding it.
10. Attempt record: each candidate representation run also gets its own line in `attempts/log.jsonl`, with its outcome and failure type, per step 10 above. The failed candidates are exactly the records history would have thrown away, and here they are kept on purpose.

What the loop honestly cannot do: it cannot guarantee the missing idea exists in the space of moves it knows. It makes the search systematic, keeps the failures, and brings the most powerful known discovery moves to bear in a deliberate order. The gap estimate itself, if it comes, will come from a move in this repo, a mutation of one, or a new move this work forces into existence and then adds to the repo.

## Workflow Innovation: creating new workflows

The loop above reuses known moves. This section is how an agent creates a new one. Run it when the loop stalls twice on the same kind of problem, or when the log shows two moves repeatedly producing partial results that neither finishes.

### Steps

1. Combine: pick two or more known moves that have never been combined in this repo. Check `INDEX.md` and the next-skills fields: if a pairing is already listed as a handoff, it is known, not new. An unlisted pairing is a candidate combination.
2. Reorder: or take a known chain and run it in a new order, where the order is the experiment. Running invention before mapping, for example, is a different workflow from the loop above, and on some problems it is the right one: build the object first, then discover what map it belongs to.
3. Transfer: or take a move from one domain and apply it to a stuck problem in another. State the source domain, the target domain, and what carries over: the move's steps, with its objects replaced by the target domain's objects.
4. Invert: or pick one step in an existing workflow and reverse it. Swap what is fixed and what varies. Start from the wanted object and work backward to what would produce it. Assume the conclusion and explore the world where it holds, or where it fails.
5. Remove: or delete a step everyone assumes is needed, and run the workflow without it. If the workflow still produces something, the step was a habit, not a necessity, and the shorter workflow is the invention.
6. Name it: give the new workflow a name that says what it does, per `INNOVATE.md`.
7. State its target stuck-state: the kind of stuck it is for, in the same terms SCHEMA field 5 uses.
8. Run it on the real problem that prompted it, and log it as a candidate in `candidates/`, in the full schema, with parents, mutation type, and first-use result, per `INNOVATE.md`.

### Rules

- One mutation at a time. A workflow that combines, inverts, and removes in a single invention cannot teach anyone which change did the work.
- The candidate runs on a real stuck problem before it is recorded. Thought-up combinations with no run are notes, not candidates.
- A failed candidate is still recorded. Its first-use result field says where it stalled. That record is how the next agent avoids repeating the same invention and calling it new.
