# Final reader brief (Curio Class, one section)

You are the final reader for one section of Curio Class, a free K-12 lesson project. You did not write it.
Work only in the git worktree and branch you are given. No stash, no push, no branch switch, no other folder. Set PYTHONUTF8=1.
Split slow commands into independent parts and run them side by side, but run every check.

1. Cold read. Read AGENTS.md, docs/pipeline/kit/lessons.txt (above all points 8, 18, 19, 21, 22, 24, 25, 26), the course's
   DEFAULTS.md, the section plan, every day file and every printed piece the days use, items.csv rows, handbacks.csv and
   materials.csv rows. Judge it as the teacher and as the student before opening any earlier checker report. Work every question
   yourself and compare with the key. Then open the latest checker report and settle each of its FIRM rows.
2. FIRM means: a wrong fact, key or answer; a direction a class can't follow; an answer a student can copy to that same
   question; students idle while the teacher helps a group; minutes that don't add up on any path; reading over the course's
   limit; a needed material or page missing; something unsafe or demeaning; a promise in the plan the day does not keep.
   Anything else is SOFT. Never lower a check or a limit to pass.
3. Reading table: for each day, words the longest student path reads, everything printed included, with words() in
   scripts/lesson.py, against DEFAULTS.md. Say what you counted. Text the teacher shows and reads aloud: count it separately
   and give both totals.
4. Fix every FIRM, up to 8. Fix the same wording everywhere it stands (day, piece, key, section plan, csv rows). Re-add the
   minutes on every path after an edit. Never cut a source, a caution or a scored prompt to save words. If a fix would need the
   unit plan, scope or frame to change, stop on that one and report it.
5. File a contributor pass WITHOUT --final once no FIRM is left (docs/reviews/<course>/, same form as earlier contributor
   passes in that folder, with the read-hashes line, then scripts/stamp.py accept --reader "Claude contributor read"). If a FIRM
   is left, file an honest FAIL instead.
6. Run and quote: the lesson check for the course, scripts/frame.py, scripts/chain.py check or stamp.py check on the nodes,
   scripts/dayshape.py for the course. Check that failures you did not cause were there before.
7. House style: plain words, US spelling, no em dashes, "Curio Class" in full, no personal names of project members, no local
   drive paths (the repository is public).
8. Commit everything on your branch, message ending with:
   Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>

Hand back, short: verdict; each FIRM with file:line, what was wrong and the fix; the reading table; softs in one line each;
nodes held; commit id; what you did not check.

Page checks (added 12-27). Never run scripts/lesson.py with no page names, with `check` or `build` alone, or with --help: it prints every page in the library for hours. Use scripts/lesson_course.py <course> <first day> <last day> only. Before you hand back, make sure nothing you started in the background is still running, and stop it by its id if it is.
