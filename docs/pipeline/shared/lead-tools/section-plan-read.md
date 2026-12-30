# Section plan reads (no lessons written yet)

You are the first independent reader of sections whose plan and printed pieces were written by another writer. The lessons come
next and are written from this plan, so a fault you catch here saves every lesson under it.

Work only in the worktree and branch you are given. No stash, push, branch switch or other folder. export PYTHONUTF8=1. Run
independent commands side by side, and run every check.

For each section:
1. Read AGENTS.md, docs/courses/UNIT-PLAN.md (section plan part), docs/courses/LESSON-DAY.md, docs/pipeline/kit/lessons.txt, the course's
   DEFAULTS.md, the unit plan (docs/courses/<course>/s<NN>.md), then the section plan (docs/courses/<course>/u<NN>-<n>.md), every piece in
   courses/<course>/u<NN>-<n>/, and its rows in data/plans/<course>/ days.csv, items.csv, materials.csv, handbacks.csv, sources.csv.
2. Work every question, number and key yourself before looking at the key. Read each piece as the student who gets it cold.
3. FIRM: wrong fact, key or number; a question a student can't follow, or stuffed with labels ("Net. Fit. Remainder."); the answer
   printed or said in the stem of that same question; plan and unit plan or pieces disagree; a promised piece missing; minutes that
   can't add up; an everyday reading load over the course limit (count only what a student must read alone; teacher read-aloud
   doesn't count when the plan says so and the minutes hold it; over the limit means the day must be split, so report it);
   turns that don't fit the largest class; something unsafe or demeaning; a care note lost; a source claimed for more than it says.
   Everything else is SOFT: fix it if it takes one line, otherwise list it.
4. Fix every FIRM, everywhere the wording stands (plan, pieces, csv rows, unit plan). If a fix changes a unit plan that already
   passed, file its small-change read with `bash /s/CurioClass/_scratch/delta-stamp.sh unit:<course>:<n> <slug> "<text>"`. If a fix needs the
   scope or frame, or one more day, stop on that one and report it. Don't change a written lesson (d*.md) unless it holds a wrong fact.
   Never lower a check or a limit. Never cut a source, a caution or a scored prompt to save words.
5. Then read your fixed text once more, start to end, and file a full contributor pass: a report starting `STATUS: PASS`, then
   `Line: section <course> <n.n>`, `RIPPLE: none`, a body saying what you worked, what you fixed and what is soft, and the read-hashes
   footer from stamp.line_info('section <course> <n.n>')['nodes'] as `<!-- read-hashes {json} -->`; save it under _scratch/ and run
   `python scripts/stamp.py accept --reader "Claude contributor read" <report>`. If a FIRM is left, file nothing and report it.
6. At the end: the course's plan, frame, row and gate checks (python scripts/plan.py check <course>, frame.py check <course>,
   rows.py check, gate.py --course <course>); show that no failure is new.
Commit after each section. Message ends with: Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Never put a question's answer in a commit message. No em dashes, US spelling, plain words, "Curio Class" in full, no personal names of
project members, no local drive paths: the repository is public.

Hand back, under 600 words: sections held; each FIRM (file:line, wrong, fix); sections not finished and why; anything that needs a
decision above section level; softs in one line each; commit ids; what you did not check.
