# Adding a Science: The Repeatable Procedure

This file is the plug-in procedure for a new science. Mathematics went through it first and is the worked example: `coverage/COVERAGE-MATH.md` is what a finished pass looks like. Physics is partway through it: its coverage map exists, its skills are queued. Astrophysics, chemistry, and biology have starter files in `sciences/` and have not started step 3 yet.

## The design principle

The discovery moves are shared across sciences. Anomaly hunting in mathematics and anomaly hunting in biology are the same core move with a different surface form: in math the misfit is a statement the system cannot settle, in biology it is an organism or a count that the current theory says should not exist.

So a new science does not get its own separate skill set. A new science gets:

1. Its own coverage map, with every foundational area and every landmark breakthrough in it listed.
2. Each breakthrough mapped to an existing skill where the move matches, and recorded as a new instance of that skill.
3. A new skill only when a breakthrough used a move no existing skill covers.
4. Its instances fed into `PARENT-HUB.md`, so patterns seen in more than one science strengthen the hub.

If a science seems to need mostly new skills, that is a signal the mapping in step 4 was done by surface form instead of by core move. Redo the mapping before creating skills.

## The procedure

Run these steps in order. Do not skip step 2: a map built area by area from memory will silently drop the areas the builder knows least.

### Step 1. Name the science and its scope line
State what counts as inside the science and what sits on its border with a neighbour. Border areas get listed in both sciences' maps, marked as shared, rather than fought over or dropped. Example: cosmology sits in both physics and astrophysics.

### Step 2. Survey the field's foundations
List the foundational areas of the science before listing any breakthroughs. Use at least two independent sources for the area list, for example a standard textbook's table of contents and a history of the field, and reconcile them. An area belongs on the list if removing it would leave a gap a practitioner would notice. Record the area list first, in the coverage file, with no breakthroughs yet. This is the checklist the rest of the procedure is judged against.

### Step 3. List the landmark breakthroughs per area
For each area, list the breakthroughs that founded it or changed its direction. Each entry needs: what was found, who, and when. A breakthrough qualifies if later work in the area depends on it, not only if it is famous. Aim for the set a historian of the science would name. If an area ends this step with no breakthroughs, that is a finding to state in the file, not a gap to hide.

### Step 4. Map each breakthrough to a move
For each breakthrough, work out the generative move behind it, using the same questions as `SCHEMA.md`: what was the discoverer stuck on, what did not fit, what did they stop assuming, what did they import, what new thing did they create. Then match that move against the existing skills in `skills/`:

- If an existing skill's core move matches, the breakthrough becomes an instance of that skill. Status: `full`.
- If the move is real but no skill covers it yet, status: `queued`, and name the closest existing skill, so an agent has something runnable today.
- Judge the match by the core move, never by surface form. A null experiment in physics and a paradox in logic can be the same move. Two breakthroughs in the same laboratory technique can be different moves.

### Step 5. Group, and add instances to the skill files
For every breakthrough mapped to an existing skill, add it to that skill: as a source breakthrough if it is among the strongest examples, otherwise in the skill's Pattern across instances section, as a one or two line instance entry naming the science, the breakthrough, and what surface form the move took there. Then re-read the Pattern section. If the new instances change what the instances share, rewrite the pattern statement to fit all of them, not only the original science's.

### Step 6. Create new skills only for uncovered moves
If step 4 left queued entries whose move no existing skill covers, write those skills to `SCHEMA.md`, in the usual way, with the new science's breakthroughs as source breakthroughs. A queued entry whose move is covered by an existing skill is a mapping error: fix the mapping, do not write a duplicate skill under a science-specific name.

### Step 7. Update index.json
Add a coverage entry in `index.json` for every breakthrough, with the same fields as the mathematics entries, plus `science` set to the new science. Set `science` on every entry in the file, old and new: no entry may lack it. Placeholder entries for areas that have a starter file but no finished map use status `queued`, kind `coverage`, and `file` pointing at the starter file. Update the `counts` block to match a mechanical recount.

### Step 8. Update the parent hub
Re-read `PARENT-HUB.md` against the enlarged instance set:

- Note which moves now have instances in the new science, and in how many sciences each move is now seen.
- If a meta-pattern gains cross-science support, say so in its section.
- If a meta-pattern turns out to hold in only one science, mark it as science-specific instead of letting it pose as universal.
- Add rows to the stuck-state choice table only when the new science produced a stuck state the table does not cover.

### Step 9. Update the coverage counts and the README
Every coverage file ends with its own count: areas covered, breakthroughs mapped, full skills, queued entries. `README.md` carries the one line summary per science in its Sciences section. The counts in the coverage file, in `index.json`, and in `README.md` must agree. If they disagree, the mechanical recount of the files wins and the other two get fixed.

## The coverage file template

One file per science, named `COVERAGE-<SCIENCE>.md` at repo root when the map is finished, with a starter file at `sciences/<science>.md` until then. The finished file follows the mathematics format:

- Title and a short contract paragraph: what this map claims to cover, and the grouping rule.
- One section per foundational area, in dependency order where the field has one.
- One table per area with exactly these columns:

| breakthrough | who and when | move it used | status | closest full skill |
|---|---|---|---|---|

- A bridges section for breakthroughs that sit between areas of the science, as its own section, the way mathematics treats its bridges.
- A closing count block: areas covered, breakthroughs mapped, full skills, queued entries.

Status values are only `full` and `queued`. `full` means the breakthrough maps to a skill file that exists. `queued` means the move is named and the closest full skill is named, and no skill file covers the move yet.

## When a science counts as covered

A science is covered only when all of these hold:

1. Every foundational area from step 2 appears in the coverage file. None is silently missing. An area deliberately excluded is named in the file with the reason, which is different from missing.
2. Every area has its landmark breakthroughs mapped, each with a move, a status, and a closest full skill.
3. Every `full` entry points at a skill file that exists and carries the instance, in its source breakthroughs or its Pattern section.
4. The counts in the coverage file, `index.json`, and `README.md` agree.
5. The parent hub has been updated per step 8.

Until all five hold, the science is described as mapped, scaffolded, or in progress, with the missing step named. Partial coverage presented as full coverage is the failure this procedure exists to prevent.
