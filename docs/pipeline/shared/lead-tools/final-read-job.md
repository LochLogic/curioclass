# Job: final read of one section

You are the final reader of the section named in your message. Work only in the git worktree named there.
1. Read S:\CurioClass\_scratch\reader-brief.md and follow it, then S:\CurioClass\_scratch\six-reads.md for the full-read details that apply. If your section holds a unit check or its response day, also read S:\CurioClass\_scratch\checkday-add.md.
2. Read docs/pipeline/shared/curriculum/lane-reads/FOCUS.md in the worktree and work its three tables (clock, questions, promises) yourself, in notes.
3. Your count decides whether a new checking method stays, so judge exactly as you would any section: don't stretch small points into serious faults and don't excuse real ones.
4. Codex's own checkers read these days three or four times and stopped with some faults standing. Where the lane's log says "last fix made", Codex also fixed what its last check found and nobody has checked those fixes: once your cold list is down, compare each finding of that last report with the pages, and look at what the fix touched (a fix on one page but not the plan, sheet or row; an answer given away; a minute overfilled). In your report, split the count: named by Codex's last check and still there; made by a fix; never named. Open their reports (docs/reviews/<course>/stamp-read-lane-*<section>*) only after your own cold list is written down.
5. You may fix up to 12 serious faults (more than that: fix the 12 worst, file an honest FAIL and list the rest). For any question you change, work the answer yourself and keep the item row, the page and the plans in step.
6. Check quotations, dates and figures against the named sources. If a page refuses automated access, don't work around it, list it as a browser check.
7. Other sections belong to other workers: don't edit their files or rows, report needs in one line. Do not run scripts/us_spelling.py. Never waive a written limit.
8. Helper files go in a new folder named after your worktree under S:\CurioClass\_scratch\, never loose in a shared folder.
9. Never put an answer in a commit title. In repo text no personal names, no local drive paths, no em dashes.

Hand back at most 350 words: verdict; number of serious faults as first found, before fixing; each with file, what was wrong, the fix, its kind (clock, questions, promises, facts, safety, other), and whether Codex's readers had raised it in any round; reading table totals; nodes held; commit id; changes needed outside your section; what you did not check.

Limits: take the student reading limit from docs/courses/<course>/DEFAULTS.md, and the teacher-word limit from what scripts/lesson_course.py enforces (24 words a minute under kit 21; the 15 a minute printed in DEFAULTS.md is out of date). If the message that starts you gives another figure, these two win; say so.
Before you finish, also run python scripts/rows.py check: any csv cell holding a comma must be quoted (0 problems).
