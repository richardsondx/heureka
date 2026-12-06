# Attempts: The Append-Only Log

This directory holds the repo's own attempt record: every run of every skill on every problem, win or lose. The design and the failure type taxonomy live in `../FAILURES.md`. How the repo learns from the log lives in `../SELF-LEARNING.md`.

## The file

`log.jsonl` is the log. One line per attempt, one JSON object per line, no commas between lines, no wrapping array. New attempts are appended at the end. Lines are never edited or deleted after they are written, except to fix a wrong attempt id or a broken line. A correction is a new line that names the attempt it corrects.

## The keys

Each line has exactly these keys, matching the fields in `FAILURES.md`:

- `attempt_id`: string, `att-` plus a zero padded number, assigned in order, never reused.
- `example`: boolean. True only for the marked example line that ships with the repo. Real attempts are false, and aggregation in `SELF-LEARNING.md` skips example lines.
- `date`: string, ISO date.
- `problem`: string, the short problem statement.
- `domain`: string, the problem's domain.
- `stuck_state`: string, the stuck state the agent believed it was in.
- `skill_used`: string, the skill id or candidate id.
- `steps_run`: array of numbers, the generative moves actually run, plus skipped steps noted in `steps_note`.
- `steps_note`: string, which steps were skipped and why, or an empty string.
- `produced`: string, the new thing created, or the word "nothing".
- `outcome`: one of "worked", "partial", "flat", "blocked".
- `failure_type`: one of "none", "wrong-move", "right-move-wrong-surface", "flat-imitation", "load-bearing-assumption", "surface-analogy", "inert-object", "small-case-mirage", "too-costly", "misread-stuck-state", "missing-piece".
- `ruled_out`: array of strings, each item naming one thing eliminated and the case or step that eliminated it.
- `cost_steps`: number, steps run.
- `cost_note`: string, wall clock time or tokens where known, or an empty string.
- `next_try`: string, what the agent would try next, given this outcome.

## How to add an attempt

1. Finish the Discovery Loop pass. The logging step is step 10 of `WORKFLOW.md` and the loop is not closed until the line is written.
2. Take the next attempt id in order.
3. Fill every key. An honest "nothing" and an honest failure type are complete entries. A vague entry is a broken entry.
4. Append the line. Then check the file still parses, one JSON object per line, before moving on.

## How to read the log

- By skill: filter lines on `skill_used` to see a move's real track record, beside its famous historical one.
- By failure type: filter on `failure_type` to find the traps. Three records with the same failure type on different problems is a pattern, and `SELF-LEARNING.md` says what happens then.
- By problem: filter on `problem` to see everything tried on one problem, in order, including what was ruled out. A new pass on an old problem starts here, not from memory.
