# Job: delta reads of two math-grade-1 section nodes (Claude final read)

Repository /home/user/curioclass. Never run git. Read cold: do not open docs/reviews/, _scratch/, /mnt/project-files/ or
earlier reports. Edit only the files of sections 3.4 and 3.6 (docs/courses/math-grade-1/u03-4.md, u03-6.md and
courses/math-grade-1/u03-4/, u03-6/), never a CSV.

For each node, section:math-grade-1:3.4 and section:math-grade-1:3.6, run
`python -X utf8 scripts/stamp.py line "delta <node>"` and follow its "brief" field exactly: read only what changed
(its "diff"), plus what the changed lines copy (the items.csv, wrongs.csv, handbacks.csv and errors.csv rows they name)
and the plan or day lines that copy the same rows. A change is right when it matches the data and the section plan
above it, the math is right, and nothing on a child's page now gives an answer away. FIRM and SOFT as AGENTS.md "What a
read fails on". Fix a FIRM in those files with the smallest change; a fault only a CSV can fix stays FAIL and goes
under "Data fixes for the lead".

Write two reports, /tmp/m1/r/delta-3.4.md and /tmp/m1/r/delta-3.6.md, each:
STATUS: PASS (or FAIL)
RIPPLE: none (or yes: what below needs a look)
Line: delta section:math-grade-1:<n>
One paragraph: what changed and the verdict. Then a findings table (file:line | FIRM or SOFT | what | fix), Data fixes
for the lead, and Fixed and re-checked. No footer (the lead adds it).

Last message under 80 words: both STATUS and RIPPLE lines and any data fixes.
