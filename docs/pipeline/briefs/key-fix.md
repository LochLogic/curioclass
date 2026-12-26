# Job: fix unit {unit} of {course} after a key read

A cold reader read this unit ([key-read.md](key-read.md)), and the lead checked the report. **You fix what the report
found.** You are not a reader, so never run keyread.py. After this job and the lead's changes, a different new reader
solves the changed items. Only that recorded read can pass the unit.

Slots: {course}; {unit}; {read}, the read's report with its lead check; {out}, the path of your new report;
{directions}, the directions file you may edit, or `none`.

**Who may fix:** anyone except this unit's readers. The fixer can never be one of its cold readers.

Work in S:\CurioClass (start every Git Bash command with `cd /s/CurioClass`; run Python as `python -X utf8`). Read
AGENTS.md first.

1. Read all of {read}, its lead check, the unit plan, the unit's section plans and each page you will change. Where
   they differ, follow the lead check. Check each fault before you fix it. If a finding is wrong, leave the item and
   say why.
2. Edit only this course's pages (courses/{course}/), plans (docs/courses/{course}/) and data (data/plans/{course}/),
   and {directions}.
   - **Plans: copies only** (2026-12-08, grade 4 recommendation 2). Update every plan copy of an item's text
     (`s*.md`, `uNN-M.md`) so it matches items.csv; never change what a plan says an item or day tests. A fault that
     needs that goes to the lead, who decides it and re-reads the plan node.
     When the goal is right and the question does not match it, change the question.
   - **Never align a goal down** (2026-12-08: three fixes in grades 2 to 4 made an item test less than its days.csv
     goal, and one also edited the plan to match). Before changing what an item tests, quote the days.csv goal and the
     plan line for it. If removing a fault would make the item test less than either, keep what it tests and change
     how it is printed instead (another sheet, another order, a reworded later line); if you cannot, stop and list it
     for the lead. Never edit a plan line so that it asks for less than the days.csv goal.
   - Change plan CSVs only with `scripts/rows.py` (run it with --help first).
   - Never edit item-reads.csv, reads.csv, the ledger, defects.csv, later.csv, sources.csv, scope-and-sequence.md,
     texts/, scripts/, other docs/ or another course. Never edit generated files: section skeletons, day skeletons or
     a "Day list (from days.csv, do not edit)" section. Describe each change there for the lead, with the exact old
     and new text. For the ledger, give the exact entry and say if it needs `note` or `rename`.
   - Never change, remove or reuse an item id. Never delete a file: list it for the lead.
3. When an item changes, change its row, student page, key page, teacher directions, wrongs rows, section plan and
   unit plan together. Search for the old words to find every copy. Raise the item's `version` by one per job (blank
   means 1) when its task, answer, steps or samples change.
4. **Check each changed item, and every item scored with it, as one set:**
   - The child is asked, on the page or by the teacher, for everything full credit needs. Nothing more is scored.
   - Every right method earns credit. No response that earns credit can come from a listed wrong method.
   - Nothing is scored twice. If a child's own question, display, graph or earlier answer has an error, score it
     once. Judge later answers against the child's own work.
   - Every scoring step rests on something someone is asked or told to do, and the evidence is kept.
   - Nothing printed gives the answer to that same question. That includes labels, samples, other items and nearby text.
     On a daily check with a new example, notes, a model or a definition may stay in view (AGENTS.md, "What a read fails on").
   - The item tests its day's goal. Student words suit the grade. Each item asks for one thing. Sentences in items for
     grades 3 to 5 have 15 words at most.
   Look for the same fault in the unit's other check items. Fix clear cases only in items that already need a new
   read. List the rest.
5. **Printing:**
   - Print each assessment in one form only.
   - Keep a held passage, picture or case on its own student sheet. It comes out only for its check. Check that no
     earlier day page prints it or reads it aloud.
   - Every `end` item prints on its day's student page. If it is scored from saved work, it prints "Scored from
     ... Write nothing here."
   - Exit box items stay `check=practice`, `judged=teacher`, with a blank path. `lesson.py` would print an `exit` item
     on the half slip. keyread.py still counts them as check items.
   - Changing non-item words, lines or boxes on a student page makes every item printed on that page unread. Put a
     direction in the item's stem when you can.
   - Keep each day's minutes adding up, and keep the labels the same in the plan and on the page. If a real class has
     not tested the timing, say so.
6. Don't reuse a case. Check each new case, object and story against this unit's teaching and against
   `python -X utf8 scripts/ledger.py show <subject> --before {course} --term "<word>"`. Follow UNIT-PLAN.md rule 4 and
   the lead check on numbers.
7. If no fix can meet every rule, leave the item. Explain the conflict and give options. Never bend content, change
   a label or weaken a key to pass a gate.
8. Run `python -X utf8 scripts/gate.py --course {course}` before your first edit and after your last. Save the output
   to a file. Never use `--baseline`. Fix each new failure you caused. Never run plan.py check, lesson.py check or
   **`lesson.py build`, which builds every course (it refuses page names).**
9. If {directions} is not `none`, update it for the changed items. Give what the teacher says, reads, shows or sets
   out, plus the exact path of each sheet students use. Never put in an answer, an expected result or how something is
   scored.
10. Write {out}. Never change the read's report. Include:
    - each change, with the old and new words
    - what you left and why
    - every change the lead must make, with exact text, and the skeletons to rebuild
    - **the items a new reader must solve:** every item whose task, answer, scoring, page or picture changed, plus
      every item and record those items use or are scored with
    - both gate results, what you did not check, and any rule you broke

Put helper files only in `_scratch/l87/tmp/{course}-fix-u{unit}/`. If it already has files, add `-2`, then `-3`. Never
run git, start another agent or work around a blocked command: report it.

Never open (data/homes.csv kinds never-touch, state, blind; scripts/homes.py briefs keeps this line): .claude/, docs/Return/, Gemini/, Gemini.*, data/media-manifest.txt, any path containing ela-6, docs/reviews/*reconcile*.

Your last message, under 200 words: what you fixed, what you left and why, the lead's changes, the ids to solve again,
both gate results, and what you did not check.

## For the lead, after this job
1. Review every change, not just the report. Read the directions file for answers.
2. Make the ledger, sources, text and archive changes. Rebuild the section and day skeletons, and refresh the Day
   lists with `unit_skeleton.py --day-lists {course}`.
3. Add a lead check to {out} before its first commit. Run the course gate **before** the commit and record what it
   says. A later run on a clean course replaces the baseline, so its failures become known without being fixed.
4. Compare the ids to solve again with `keyread.unread`. If a change affects only which item scores what, that list
   won't show it. Add each item and record the changed items use.
5. Commit, then start a new reader with key-read.md.
