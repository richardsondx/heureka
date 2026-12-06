# Utilization: How an Agent Loads This Repo in Practice

This file is the operating instructions. The repo is built for agent use, not for reading only. An agent that reads every file before starting has already wasted its budget.

## The short version

1. Match your stuck-state against `index.json`.
2. Load the one skill file it points to.
3. Run its generative moves in order.
4. Log what the move produced.
5. Hand off to the next skill the file names, if the work continues.
6. If no skill matches, invent one with the Workflow Innovation section of `WORKFLOW.md` and log it as a candidate.

## Step 1: match the stuck-state

Open `index.json`. It has one entry per full skill and one entry per coverage item. Each entry carries: id, name, domain, triggers, stuck_state, output_type, file path, and status (full or queued).

State your current stuck-state in one sentence before you search. Then compare that sentence against the stuck_state and triggers fields. Pick the entry with the closest match. Rules:

- A full skill beats a queued coverage item when both match, because a full skill has moves you can run.
- A queued item still helps when nothing full matches: its entry names the closest full skill, and its breakthrough entry tells you which historical case to study for the pattern.
- If two full skills match equally, pick the one whose output_type is the kind of thing your problem is missing: a missing object, a missing representation, a missing question.

Do not read skill files at this stage. The index exists so selection costs one small file, not the whole repo.

## Step 2: load one skill file

Load only the chosen skill's file. Read it completely, it is short by design. Note four things before you start: the generative moves, the self-questions, the invention step, and the output type. If the file's trigger signs, on a careful read, do not match your situation after all, go back to step 1 once. Two failed matches in a row is a signal, not bad luck: your stuck-state sentence is probably wrong, so restate it from the anomaly, not from the method you were trying.

## Step 3: run the moves in order

Run the generative moves in the order the file gives them. Do not skip the invention step: a run with no new object, representation, hypothesis, or question created is a flat run, and the skill file's last section describes exactly that failure. Answer the self-questions in writing as you go. Keep the outputs of each move, numbered to match the file, so the run can be reviewed or resumed.

## Step 4: log the output

Append one entry to your working log: date, problem, stuck-state sentence, skill id, the new thing created (with its working name), the hypothesis stated, and what survived when you played with it. The log format is step 9 of the Discovery Loop in `WORKFLOW.md`. The log is not paperwork. It is how the next session, or the next agent, starts from your frontier instead of from zero, and it is the raw material for inventing new workflows.

## Step 5: hand off

If the work continues, the skill file's next-skills field names where to go, and what the handoff passes along. Follow it the same way: check the index entry, load that one file, run it. A chain of skills should be a chain of index lookups and single-file loads, never a full repo read.

## Step 6: when no skill matches, invent one

A non-match is a real outcome and it has a procedure, in the Workflow Innovation section of `WORKFLOW.md`: combine two known moves, reorder a chain, transfer a move across domains, invert a step, or remove a step. Name the new workflow, state the stuck-state it targets, run it on your actual problem, and record it in `candidates/` in the full schema with its parents and mutation type, per `INNOVATE.md`. Then continue your problem with it. The repo grows because agents hit its edges and build past them, on real problems, with the results logged either way.

## What utilization is not

- Not a literature review. The coverage maps are for selection and for gap-finding, not for reading cover to cover during a run.
- Not a proof pipeline. Skills produce discovery products. Checking a product is a separate, later activity outside this loop.
- Not a prompt to load everything "for context." Context spent on files you will not run is budget taken from the moves you will.
