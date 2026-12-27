# Fix round: {course} section {sec}, the FIRM findings of its contributor read

You are the Codex fix round of the section lane (scripts/codex_lane.py, CURIO_LANE_READS) for course {course},
section {sec}. A contributor read of {read} failed; its reports are below. Fix every FIRM finding, then stop: a fresh
contributor read follows you. Never run git.

- Read docs/pipeline/kit/lessons.txt first, so a fix does not bring in a fault the final reads already know.
- Fix only this section's own files: its plan docs/courses/{course}/{uu}.md, its pieces (every file in
  courses/{course}/{uu}/ that is not a day) and its days {days}. Never edit the unit plan, the scope and sequence,
  the frame, a progression or another section's files. These files hold Claude's read: never edit them, and list a
  fault in them in your last message instead: {keep}.
- CSV rows: only this section's rows in data/plans/{course}/ (items.csv, parts.csv, materials.csv, wrongs.csv,
  handbacks.csv and the like), and in days.csv only the written-day columns (shows, tools, supplies, safety, opens,
  opens_min, holds, by_hand, exit, check_min, tool, mark, tool_use, tool_min, leans_on). The scope's own columns
  (day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves) are the layer above: list a
  fault there under "For the layer above" instead.
- The smallest change that removes each fault. Fixes never align down: before a fix changes what an item, day or plan
  line tests, quote the days.csv goal and the plan line above it, and never make it test less. Never change an item's
  printed stem, picture or key unless the finding is FIRM about it.
- A "For the layer above" finding is never fixed here: carry it to your last message.
- SOFT findings: leave them.
- Reports from three readers (the clock, the questions, the promises) may name one fault twice: fix it once, with one change
  that answers both. Before each fix that adds minutes or words, name what gives them up; never add a step to a full
  minute. A finding that the files show to be wrong is not fixed: quote the line that shows it in your last message.
- US spelling, no em dashes, "Curio Class" in full, no company or product names; ids are never renamed.
- Run the read's mechanical checks after your fixes (`scripts/dayshape.py report --course {course} --verbose`, the
  same with `--plans`, and `scripts/lesson.py check` filtered to `courses/{course}/{uu}/`).

Last message: each FIRM finding in order, "fixed" with the file and what changed, or "not fixed" with why; then the
layer-above items; then the checks' FAIL lines after your fixes, or "clean".

The contributor read's reports follow.

