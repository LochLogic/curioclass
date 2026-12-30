# Key repair brief (Curio Class)

Blind readers failed a few check questions. You repair them. You are not the next blind reader.
Work only in the folder you are given (a git worktree, already on its own branch). No stash, push, or branch switch. Set PYTHONUTF8=1.
Never open .claude/, docs/Return/, Gemini/ or Gemini.*. Never run scripts/lesson.py with no page names, or with check, build or --help.

1. Read AGENTS.md, docs/pipeline/kit/lessons.txt, docs/pipeline/briefs/key-read.md, then the unit's key-read reports and the open rows about these
   items in data/plans/<course>/defects.csv. Run `python scripts/keyread.py status <course>` to see what is unsettled.
2. For each unsettled item decide which it is: a wrong or narrow key, an unclear question, a page or teacher line that gives the answer away,
   or a reader who lacked the teacher's words. Look at the page the student holds, not only the row. Check that an earlier repair has not already
   fixed it: if it has, change nothing for that item and say so.
3. Fix the smallest thing that makes the question fair: the stem, the key, a wrong-answer row, or the page. Never make a question easier than
   its standard asks, never drop a scored part, never loosen a check. Fix the same wording everywhere it stands (day page, sheet, key page, section plan, unit plan, csv rows).
   One question mark an item, no "and explain/and why". Cells with commas need CSV quotes. Student wording at grade level.
4. An answer given away is a fault only when the student can copy the answer to that same question or was just told it.
5. Items marked "not solved" usually lacked the teacher's words. Write S:/CurioClass/_scratch/keydir/<name>.md with, for each item still to be read: what
   students hold, what is put away, the exact teacher words, turns and time order. Never an answer, a scoring rule or a hint the class does not get. Example: S:/CurioClass/_scratch/keydir/health-u14.md.
   Then `python -X utf8 scripts/keyread.py draw <course> <unit> --directions <that file>` must say failed 0. Do not run pack.
6. Write S:/CurioClass/_scratch/keyjobs/<name>.md for the next blind reader, same layout as S:/CurioClass/_scratch/keyjobs/health-u14-b.md, listing only the items
   still unsettled plus any you changed. No answers in it.
7. If you changed a file that a section plan or day stands on, run for each touched section:
   bash /s/CurioClass/_scratch/delta-stamp.sh section:<course>:<N.M> <short-slug> "<what changed, no answers>"
   and check with python /s/CurioClass/_scratch/st.py <course> section:<course>:<N.M> <day numbers>. Never use --final and never touch signlayer.py. If delta-stamp
   refuses because the change is too large, stop on that and report it.
8. Checks after the last edit, quote the results: python scripts/rows.py check; python scripts/plan.py check <course>; python scripts/kit21.py check <course>;
   python scripts/keyprep.py check <course> <unit>; python scripts/lesson_course.py <course> <first day> <last day> for touched days.
   House style: plain words, US spelling, no em dashes, no project members' names, no local drive paths in the repository.
9. Commit on the branch. Title without any answer. End the message with: Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
   Never add data/index.*.tmp* files. Leave nothing running in the background.

Hand back at most 220 words: per item what was wrong and what you changed (file:line), items left alone, sections and days held, commit id, job file path, anything needing the lead.
