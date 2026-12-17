# Job: delta reads of nine math-grade-1 nodes after key fixes (Claude final read)

Repository /home/user/curioclass. Never run git. Read cold: do not open docs/reviews/, _scratch/, /mnt/project-files/ or
earlier reports. Edit only the files of the nodes below (their section plan, pieces and day files), never a CSV.
The days follow docs/courses/LESSON-DAY.md "The day shape" (Warm-up, Teach, Together, On your own, Partners, Exit ticket).

Nodes: section:math-grade-1:2.4, 3.1, 3.5, 3.6, 4.4 and 4.5 (section:math-grade-1:<n>), day:math-grade-1:33,
day:math-grade-1:83, day:math-grade-1:111. The changes come from a key-read fix: stems of s02-X33c, s03-P67,
s03-S67-story, s03-X67, s03-S63, s04-X83a/b and s04-X88 gained the missing ask; check each new ask is answerable,
matches its key, and gives nothing away.

For each node run `python -X utf8 scripts/stamp.py line "delta <node>"` and follow its "brief" field exactly: read only
what changed (its "diff"), plus what the changed lines copy (the items.csv, wrongs.csv, handbacks.csv, materials.csv and
errors.csv rows they name) and the plan or day lines that copy the same rows. A change is right when it matches the data
and the section plan above it, the math is right, the part's minutes still add up, and nothing on a child's page now
gives an answer away or shares an exit's or check item's case (rule 4). FIRM and SOFT as AGENTS.md "What a read fails
on". Fix a FIRM in those files with the smallest change; a fault only a CSV can fix stays FAIL and goes under "Data
fixes for the lead". Run `python -X utf8 /tmp/m1/daycheck.py <section>` for 2.4, 3.1, 3.5, 3.6, 4.4, 4.5 and 6.1 at the end.

Write one report per node, /tmp/m1/r/delta-<tag>.md with tag k-sec-2.4, k-sec-3.1, k-sec-3.5, k-sec-3.6, k-sec-4.4, k-sec-4.5, k-day-33, k-day-83, k-day-111, each:
STATUS: PASS (or FAIL)
RIPPLE: none (or yes: what below needs a look)
Line: delta <node>
One paragraph: what changed and the verdict. Then a findings table (file:line | FIRM or SOFT | what | fix), Data fixes
for the lead, and Fixed and re-checked. No footer (the lead adds it).

Last message under 100 words: each STATUS and RIPPLE line and any data fixes.
