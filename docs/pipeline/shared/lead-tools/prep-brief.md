# Key read preparation brief (Curio Class)

You prepare a unit for its blind answer key readers. You are not a blind reader. Nothing you write may help one.
Work only in the folder you are given (a git worktree on its own branch). No stash, push or branch switch. Set PYTHONUTF8=1.
Never open .claude/, docs/Return/, Gemini/ or Gemini.*. Never run scripts/lesson.py with no page names, or with check, build or --help.

1. Read AGENTS.md, docs/pipeline/briefs/key-read.md, S:/CurioClass/_scratch/repair-brief.md, and the examples S:/CurioClass/_scratch/keydir/pe-u14.md
   and S:/CurioClass/_scratch/keyjobs/health-u14-b.md.
2. List the items that need a read: `python scripts/keyread.py status <course>`, and the unit's items in data/plans/<course>/items.csv.
   If a unit was read before and only some items changed, list only the changed or unsettled ones.
3. For each listed item look at what the student holds. Compare the question with its key, as a teacher would. A clear fault is: the question never asks for
   something the key scores, the key refuses a sound answer, the page gives this same answer away, a printed key disagrees with the row, or marking notes sit inside a
   sample answer. Fix only clear faults, in the smallest way, everywhere the wording stands (steps 3 and 4 of the repair brief). List doubts, do not fix them.
4. Write S:/CurioClass/_scratch/keydir/<name>.md. For each item: what students hold, what is put away, the teacher's exact words, turns and time order.
   Where the answer comes from earlier teaching, quote the taught line that a student heard. Where a child's own result is needed, give a labeled made-up sample.
   Never an answer, a scoring rule, or a hint that the class does not get. Say which taught material a reader may take as known. Every listed item needs to be solvable from it.
   Then `python -X utf8 scripts/keyread.py draw <course> <unit> --directions <that file>` must say failed 0. Do not run pack.
5. Write job files S:/CurioClass/_scratch/keyjobs/<name>.md in the example's layout, at most 40 items in each (<name>-1, <name>-2 ... for more), each with its own report
   path docs/reviews/<course>/key-read-u<unit>-20261227-<letter>.md and its own helper folder. No answers in them.
6. If you changed files, do steps 7 and 8 of the repair brief. Then commit: title without any answer, last line Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>.
   Never add data/index.*.tmp* files. Leave nothing running.

Hand back at most 200 words: items listed, faults fixed (file:line, no long quotes), doubts, checks, sections and days held, commit id, job file paths, anything for the lead.
