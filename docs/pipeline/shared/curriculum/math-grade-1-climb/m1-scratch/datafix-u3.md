# Job: apply the lead's data fixes for math-grade-1 unit 3

Repository /home/user/curioclass (cloud, Linux, `python -X utf8`). Never run git. Helper scripts only in /tmp/g1/datafix-u3/.
You are not a reader: you apply fixes final readers asked for and that they could not make themselves (CSV rows and
the pieces or day lines that copy them). Read the "Data fixes for the lead" lines and any FIRM rows marked "not fixed"
in these reports, in full: /tmp/m1/r/sec-3.1.md, /tmp/m1/r/days-3.2.md, /tmp/m1/r/sec-3.2.md, /tmp/m1/r/days-3.3.md,
/tmp/m1/r/sec-3.3.md, /tmp/m1/r/days-3.1.md.

1. Apply every FIRM data fix exactly (items.csv, wrongs.csv, days.csv, handbacks.csv, materials.csv) with
   `scripts/rows.py upsert` (dry run first; match full ids like s03-K48-1; raise `version` on an item whose printed task or
   key changes). To delete a row that no page uses, read the file whole with the csv module, drop the row, write a temp
   file and replace it; never truncate. Then make the day and piece lines that copy those rows match (for example
   d048.md and key-assessments.md, as the reports say), and nothing else in those files.
2. Apply a SOFT or optional data fix only when it is a stale copy or a number a reserved check holds; skip the rest.
3. Also fix these two stale copies reported by the day writers: courses/math-grade-1/u03-4/d056.md tells the teacher to
   write 7 + 4 on the split sheet master and docs/courses/math-grade-1/u03-4.md still says 6 + 5; make both match
   courses/math-grade-1/u03-4/split-and-trace.md (which now prints 7 + 4).
4. Before any change to what an item tests, quote its days.csv goal and plan line; never make it test less.
5. Run `python -X utf8 /tmp/m1/daycheck.py 3.1` (and 3.2, 3.3, 3.4) and `python -X utf8 scripts/gate.py --course
   math-grade-1`; report new failing lines. Other agents read sections 3.4 to 3.6 and write unit 4 days at the same
   time: touch only unit 3 rows and the files named above.

Last message under 150 words: each fix applied (file, id, old to new), item ids whose printed task or key changed,
fixes skipped and why, gate result.
