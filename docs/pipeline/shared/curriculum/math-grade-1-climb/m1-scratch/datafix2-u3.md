# Job: second round of lead data fixes for math-grade-1 unit 3

Repository /home/user/curioclass (cloud, Linux, `python -X utf8`). Never run git. Helper scripts only in /tmp/g1/datafix2-u3/.
You apply fixes final readers asked for; you are not a reader. Read the "Data fixes for the lead" lines in
/tmp/m1/r/sec-3.4.md, /tmp/m1/r/days-3.4.md, /tmp/m1/r/sec-3.5.md, /tmp/m1/r/days-3.5.md, /tmp/m1/r/sec-3.6.md and
/tmp/m1/r/days-3.6.md, in full, and apply each one that is a stale copy, a wrong key or wrong answer, a wrong timing or a
reserved-number clash (rows.py upsert, dry run first, full ids, raise `version` when a printed task or key changes).
Skip a purely optional one and say why.

Also: the course gate now fails "s03-S67 reuses the numbers of s03-K48-2: 5, 6" (K48-2 is a day 48 model, its numbers
were just changed by an earlier fix; S67 is a reserved check). Fix the model, never the check: choose a day 48 model
case inside the section 3.2 plan's limits whose numbers no unit 3 exit or check item uses (check items.csv with a
script), change s03-K48-1/K48-2 (and any day 48 line or piece that copies them) consistently, and keep error letters
right. Before changing what an item tests, quote its days.csv goal and plan line; never make it test less.

Then run `python -X utf8 /tmp/m1/daycheck.py 3.2` (and 3.4, 3.5, 3.6) and `python -X utf8 scripts/gate.py --course
math-grade-1`; report new failing lines. Other agents write unit 4 days and unit 8 data at the same time: touch only
unit 3 rows and the day and piece lines that copy them.

Last message under 150 words: each fix (file, id, old to new), item ids whose printed task or key changed, skipped
fixes and why, gate result.
