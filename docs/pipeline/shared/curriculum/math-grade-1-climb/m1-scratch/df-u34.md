# Job: apply the final readers' data fixes for math-grade-1, units 3 and 4

Repository /home/user/curioclass (cloud, Linux, `python -X utf8`). Never run git. Helper scripts only in /tmp/g1/df-u34/.
You apply fixes final readers asked for; you are not a reader. The days were rebuilt today to the new day shape
(docs/pipeline/LESSON-DAY.md "The day shape": Warm-up, Teach, Together, On your own, Partners, Exit ticket; there is no
"Synthesis" or "Practice return" any more). Read the "Data fixes for the lead" lines, any FIRM rows marked not fixed,
and the "For the layers below" lines in these reports, in full: /tmp/m1/r/sec-3.1.md /tmp/m1/r/days-3.1.md /tmp/m1/r/sec-3.2.md /tmp/m1/r/days-3.2.md /tmp/m1/r/sec-3.3.md /tmp/m1/r/days-3.3.md /tmp/m1/r/sec-3.4.md /tmp/m1/r/days-3.4.md /tmp/m1/r/sec-3.5.md /tmp/m1/r/days-3.5.md /tmp/m1/r/sec-3.6.md /tmp/m1/r/days-3.6.md /tmp/m1/r/sec-4.1.md /tmp/m1/r/days-4.1.md /tmp/m1/r/sec-4.2.md /tmp/m1/r/days-4.2.md /tmp/m1/r/sec-4.3.md /tmp/m1/r/days-4.3.md /tmp/m1/r/sec-4.4.md /tmp/m1/r/days-4.4.md /tmp/m1/r/sec-4.5.md /tmp/m1/r/days-4.5.md

1. Apply every data fix the reports ask for with `scripts/rows.py upsert` (dry run first; full ids; raise `version`
   when a printed task or key changes) and `scripts/ledger.py` for ledger rows. Typical ones: days.csv notes that
   repeat a sentence (keep one copy) or still name old parts (Synthesis -> Partners, Practice return -> the part that
   now holds it, "hook first" -> warm-up first); handbacks.csv `where` that no longer matches the day; materials.csv
   `per` pair -> student where each child now works alone; stale `steps` text; wrong answer wording.
2. Also sweep days.csv `note` for every day of your units for tripled sentences and old part names, even where no
   report names the row, and fix them the same way. Never change `shows`, `opens` or minutes columns unless a report
   asks and the day file agrees.
3. Apply a SOFT or optional fix only when it is a stale copy, a wrong key wording, or a number a reserved check holds;
   skip the rest and say why. Never edit docs/courses/math-grade-1/sNN.md (unit plans) or any scope file: those are
   listed for the layer above.
4. Before changing what an item tests, quote its days.csv goal and plan line; never make it test less. If a fix
   changes a printed task or key, update the day or piece page that prints it so the two agree.

4b. Section 3.6 failed its read on one FIRM: M3 (the day 67 observation rotation for 15 children) gets 12 teacher
   minutes but needs 15, and day 67 cannot hear roster 13 to 18 as days.csv asks. Fix it the way the reader proposes:
   split M3, roster 16 to 27 on day 67 and 28 to 30 in day 68's first minutes (use the minutes the reader names, or the
   nearest that fit the day's parts), and say plainly in day 67 that roster 13 to 18 is heard again in unit 4.
   Edit docs/courses/math-grade-1/u03-6.md, courses/math-grade-1/u03-6/d067.md and d068.md, and the days.csv notes for
   days 67 and 68 to match; keep each day's parts summing to its minutes and under the 900-word teacher prose cap.
   Also u04-1/d069.md should name "day 68's assessment" (daycheck asks), and s03-Match57-3's answer is backwards
   (days-3.4). Do not touch s03.md.

5. Run `python -X utf8 /tmp/m1/daycheck.py <sec>` for every section of your units, `python -X utf8 scripts/keyprep.py
   check math-grade-1 <unit>` for each unit, and `python -X utf8 scripts/gate.py --course math-grade-1`; fix any new
   failing line that names your units. Another agent fixes the other units at the same time: touch only your units'
   rows and files.

Last message under 200 words: fixes applied (file, id, old to new, grouped), files edited, item ids whose printed task
or key changed, skipped fixes and why, gate result.
