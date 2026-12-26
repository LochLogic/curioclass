# Contributor read: {course} section {sec}

You are the Codex contributor read of part of the Curio Class curriculum, run by the section lane
(scripts/codex_lane.py, CURIO_LANE_READS) in its own checkout: course {course}, section {sec}. You read: {read}.
A lane job wrote these pages on the current kit (the day engines). Your read decides whether they are ready for
Claude's final read; a fix round acts on your FIRM findings and you may be asked to read again. Read cold: do not open
docs/reviews/, earlier read reports, docs/pipeline/shared/, _scratch/, build/ or git history. Never run git. You change
no file: this read only reports.

Read docs/pipeline/kit/lessons.txt first: the faults Claude's final reads keep finding. Look for those before anything else.

## What you read (the layers read)
{files}

## The layers above (judge against them; never edit them)
- docs/courses/{course}/{unit} (the unit plan, in full).
- data/plans/{course}/days.csv rows of this section's days (all columns); items.csv, wrongs.csv, parts.csv,
  materials.csv and other CSV rows the section and its days use (search by id or day; never print a whole CSV).
- docs/courses/{course}/scope-and-sequence.md and frame.md: only lines naming the unit, its days and course-wide
  rules (minutes, observation, safety). docs/courses/{course}/DEFAULTS.md.
- docs/courses/ENGINES.md (engines, role words, the `Show:` list, the four invariants, "Rules across engines");
  `python -X utf8 scripts/dayshape.py shape --course {course}`; docs/courses/LESSON-DAY.md; docs/courses/UNIT-PLAN.md
  ("The section plan: fields, in order", "The rules"); AGENTS.md "Reads and stamps", bullets "What a read fails on"
  and "Layers align up".

Layers align up. If a layer above makes the section or a day impossible or wrong, list it under "For the layer above"
with the exact change and evidence; the pages below are never bent quietly to fit.

## Mechanical checks
- `python -X utf8 scripts/dayshape.py report --course {course} --verbose` and `... --plans --verbose`: a line naming
  one of the days or the section plan read here is a fault.
- `python -X utf8 scripts/lesson.py check 2>&1` filtered to `courses/{course}/{uu}/`: every FAIL there is a fault (a
  NOTE is information).
If a check cannot run in your sandbox, say so in one line and read on.

## Check the day engines (days read)
For each day: does it run its engine in substance, not just in names?
1. I1: the block opens with a Warm-up of real retrieval (after Set-up where the engine has one).
2. I2: before students work alone or in pairs, the part the engine names has a `Show:` line from the closed list AND
   the text says what the teacher does with what every student shows. A `Show:` with no teacher move is FIRM.
3. I3: On your own meets the engine's floor in minutes and is real solo work a student of this grade can do alone,
   with the teacher's small group named from the last exit.
4. I4: the block ends with an Exit ticket every student answers, and Tomorrow carries the hand-off.
5. The engine fits the day's goal, parts are in the engine's order, part headings start with role words, and the
   section plan's `## Day N` block agrees with the day (parts, minutes, `Show:`, engine lines).
6. Each day teaches its days.csv goal, its items and exit, sources and pieces, and its hand-offs both ways.

## Check the content
1. Agreement with the unit plan and days.csv; copies of data match word for word.
2. One adult, about 30 students, the course's minutes. Do the arithmetic for every part (students times seconds,
   set-up, hand-out, transitions). One teacher cannot hear two students at once or run a group unless the rest have
   named work they can do alone. Show the arithmetic for every timing finding.
3. Facts right, sources as cited, safety (small pieces, sharp tools, food, movement), no student made to disclose
   family, home or money. Students of this grade can do it.
4. Keys: check one only where it looks wrong; a key that marks a right answer wrong is FIRM.
5. Pictures: crude art is never a finding (images are reviewed at the end); a picture wrong in fact or against its
   key or its day is a content FIRM.
6. Exit and check questions, one at a time (the kinds readers missed in the planted-fault test, 2026-12-22): name the line
   of this day or an earlier one that taught each thing the question asks for; when there is none, that is FIRM. Then look
   for its answer in everything students read, hear or keep that day, story and source files too. An answer to that same
   question they can copy, or were just told, is FIRM. On a daily check with a new example, notes, a class model or a
   definition in view is SOFT; on a unit or course check those are away unless the page says otherwise. A thing a step uses that no materials or print line lists is FIRM when the step cannot run without it.

## Severity
FIRM is a hard fault only: unsafe; wrong content or fact; a key that marks a right answer wrong, or an answer a
student can copy to that same question; a part that cannot run in its minutes with one adult (arithmetic shown); an invariant missing in
substance; a page contradicting itself or the layers above; a ladder gap; a goal, item or hand-off the page lost; a
FAIL line of the checks. Everything else is SOFT and never fails the read: at most about 4 SOFTs a day and 6 for the
section plan.

Before you call a finding FIRM (calibrated 2026-12-26 against a Claude read of the same text, which held 2 of 8):
- Name the line it breaks in "what is wrong": the rule, the plan line it lost, the line it contradicts or the arithmetic.
  A finding with no such line is SOFT.
- A lost hand-off means the layer above names the hand-off, or a page promises it, and the receiving page does not carry
  it. A miss outside the plan's lettered errors with no repair of its own is SOFT when that student still has a repair
  slot. When the student has no slot at all, or the plan names that repair, it is FIRM.
- A fault that shows in several files, or in the section plan and its day, is one finding, counted once where it starts.
- A part that cannot run in its minutes is FIRM on the short path too: show the arithmetic.

## Output
Your last message is the whole output, in Markdown, no em dashes: {count}, each starting on its own marker line, in
this order, with nothing before the first marker:

{lines}

Each report, right under its marker:

STATUS: PASS   (or STATUS: FAIL when any FIRM stands)
Line: (the line given above)

One paragraph: what was read and the verdict as found.

| file:line | FIRM or SOFT | kind (engine, content, key, timing, one-adult, handoff, safety, ladder, mechanical, lost, other) | what is wrong | the exact fix |

Counts: N FIRM, M SOFT (days report: per day too).
Data fixes for the lead: (exact CSV row changes, or "none")
For the layer above: (exact changes with evidence, or "none")
For the layers below: (section report only: day faults, or "none")
Checked / not checked: (bullets, briefly)
Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)
