# Job: apply the lead's data fixes for math-grade-1, units 3 and 4

Repository /home/user/curioclass (cloud, Linux, `python -X utf8`). Never run git. Helper scripts only in /tmp/g1/datafix-u34/.
You apply fixes final readers asked for; you are not a reader. Read the "Data fixes for the lead" lines, any FIRM rows
marked not fixed, and the "For the layers below" lines in: /tmp/m1/r/days-3.2-r2.md, /tmp/m1/r/sec-3.1-r2.md,
/tmp/m1/r/sec-4.1.md, /tmp/m1/r/days-4.1.md, /tmp/m1/r/sec-4.2.md, /tmp/m1/r/days-4.2.md, /tmp/m1/r/sec-4.3.md,
/tmp/m1/r/days-4.3.md, /tmp/m1/r/sec-4.4.md, /tmp/m1/r/days-4.4.md, in full.

1. Apply every FIRM fix with `scripts/rows.py upsert` (dry run first; full ids; raise `version` when a printed task or
   key changes). This includes s03-P46r-1 (and its wrongs row), the day 48 note and P48 steps from days-3.2-r2, the
   day 86 safety and bags note from days-4.4, and the wrong day 75 move keys in courses/math-grade-1/u04-1/key-practice.md
   that sec-4.2 reports (fix that key page to match items.csv; if items.csv itself is wrong, fix the row and the page).
2. Apply a SOFT or optional fix only when it is a stale copy, a wrong key wording, or a number a reserved check holds;
   skip the rest and say why.
3. keyprep.py fails courses/math-grade-1/u04-5/packet-mental.md: its title hides the whole page from blind key readers.
   Run `python -X utf8 scripts/keyprep.py check math-grade-1 4` and fix the title the way keyprep asks, without
   changing what the page asks of a child.
4. Before changing what an item tests, quote its days.csv goal and plan line; never make it test less.
5. Run `python -X utf8 /tmp/m1/daycheck.py` for 3.2, 4.1, 4.2, 4.4 and 4.5, `python -X utf8 scripts/keyprep.py check
   math-grade-1 3` and `... 4`, and `python -X utf8 scripts/gate.py --course math-grade-1`; report new failing lines.
   Other agents write days 93 to 107 and read section 4.5 at the same time: touch only unit 3 and 4 rows and the
   files named here.

Last message under 150 words: each fix (file, id, old to new), the files you edited, item ids whose printed task or key
changed, skipped fixes and why, gate result.
