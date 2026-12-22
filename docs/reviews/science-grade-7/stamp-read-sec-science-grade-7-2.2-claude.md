STATUS: PASS
Line: section science-grade-7 2.2

Read the section plan u02-2.md in full, all 12 non-day pieces, the layers above (s02 fields, days.csv rows 29-33, items, wrongs) and the Codex fail reports r1-r4. Both open Codex FIRMs were real and are fixed. Everything else agrees with the data word for word: five exit stems and keys, the Repeat card (S meets 24 at minute 6 twice), the Rise card (2, 2, 1.5 °C/g), the user cards (20 to 24.5 °C by minute 6, at most 3 g), and the fallback rows against s02 field 10.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-2.md:40 | FIRM | content | Failed-reading fallback named the original 2 g record for every day. Day 30 would repeat day 29's numbers as its "repeat" (false agreement); day 31 would give a 1 g or 3 g group the 2 g temperatures. | Field 5 now names the row per day: day 29 the 2 g rows, day 30 the two repeat rows, day 31 the row of the assigned mass; failed run kept beside it; copies of one row count once. Done. |
| u02-2.md:126 | FIRM | key | Written-task look-for "one change" fails the recorded W32 key, which accepts a matched repeat (no input changes). | Look-fors: whole-gram amount 1 to 3 with fixed conditions, a matched repeat or a mass-only change, a timed reading, a reason beyond the peak. Done; item and key untouched. |
| u02-2.md:39 | SOFT | content | A 1 g display step makes the 1 g run approximate (rounding). | Added: display rounding makes the 1 g run approximate; teacher checks the portion first. Done. |
| pool.md:10 | SOFT | other | Wall has ten rows; a failed run plus replacement needs more. | Added overflow line (failed run stays on trial sheet; tape a second sheet). Done. |
| u02-2.md:145 | SOFT | other | Outstanding list named pieces that exist. | Now lists only the local pretest and the spec-only tool. Done. |
| u02-2.md:1-3 | SOFT | other | Header lacks day range and counts (Codex). | Not changed: unitplan check passes; taste. |

Counts: 2 FIRM, 4 SOFT (3 fixed, 1 left).
Items whose printed task or key changed: none
Data fixes for the lead: none (X31 F example and wrongs row already agree).
For the layer above:
- s02.md:134 and scope-and-sequence.md:171 allow "120 gloves". Ten handlers plus the teacher over six wet days is 11 x 2 x 6 = 132 before any replacement for contamination. Raise the allowance to about 150 and update the cost, or state that the teacher's gloves are separate.
- scope-and-sequence.md:25,107 teaches MS-ETS1-4 on days 26 and 31-40, while days.csv row 30 and s02:178 also code day 30 to it. Add day 30 to the scope line.
For the layers below: none. Day 30 teacher page said "matching Backup trials row"; made explicit (my own day).
Checked / not checked:
- Checked: plan against days.csv and items; piece contents; part minutes (each day sums to 50); sink arithmetic (5 sinks x 6 turns x 50 s = 5 min); mechanical checks.
- Not checked: local stock sheets, real apparatus performance, a full blind key read.
The read found 2 FIRM. Fixed and re-checked:
1. u02-2.md:40 fallback rows per day, re-read against fallback.md and days 29-31.
2. u02-2.md:126 W32 look-fors, re-read against items.csv s02-W32.
Checks after fixes: clean (daycheck 0 FAIL; unitplan check PASS; dayshape triage names none of my days).

<!-- read-hashes {"section:science-grade-7:2.2": {"courses/science-grade-7/u02-2/contrast.md": "09aa93d34777bf18", "courses/science-grade-7/u02-2/fallback.md": "7c2385329c9d7021", "courses/science-grade-7/u02-2/key-rates.md": "04e12c193ee853f0", "courses/science-grade-7/u02-2/opener.md": "dbb1ee5f6c6fc7ad", "courses/science-grade-7/u02-2/plans.md": "f1acb1c15fb18686", "courses/science-grade-7/u02-2/pool.md": "ff3a7e6b2cc82c14", "courses/science-grade-7/u02-2/rates.md": "7c1d914341a2bf84", "courses/science-grade-7/u02-2/ratio.md": "9d507cbb5c92e008", "courses/science-grade-7/u02-2/repeat.md": "d1f95a41c7f4573e", "courses/science-grade-7/u02-2/rise.md": "303cf1885c16fb7f", "courses/science-grade-7/u02-2/trials.md": "2676a701b975194c", "courses/science-grade-7/u02-2/users.md": "4d2469fadcf3dcf3", "docs/courses/science-grade-7/u02-2.md": "9f242988ae17a870"}} -->
