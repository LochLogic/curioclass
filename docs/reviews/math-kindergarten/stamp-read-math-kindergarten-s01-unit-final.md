STATUS: PASS
Line: unit math-kindergarten 01 (trusted final read)

Read docs/courses/math-kindergarten/s01.md in full against the frame's unit 1 row and the lines that name unit 1, the scope and sequence's unit 1 section and the major-work table, days.csv days 1 to 20, progression row mk-one-to-one (with its hand-on to m1-count-to-120 and the same-grade feed to mk-how-many), DEFAULTS.md, the math lens, the rubric and the K.CC.B.4a standard text. Day span, sections, kinds (10 understanding, 7 application, 1 check), codes, the observation roster (8, 8, 8 and 6 children at 3.5 minutes, 105 minutes), the day 18 budget (10 + 40 + 10), the deferred day 19 marking, the day 19 and 20 response slots and the major-work minutes (786 of 936, 84.0 percent) all match the layers above. Every exit and assessment count was redone and is right, every collection stays within ten (scattered nine), all pieces are large cut paper, and each U6 schedule sums to 60. One FIRM was found: the Progressions page citation paired PDF and printed pages with the wrong offset, against the progression rows' own mapping. It is fixed. Verdict as found: FAIL on one FIRM. After the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-kindergarten/s01.md:109 | FIRM | source | "PDF pages 15 to 16 (printed 10 to 11)" pairs the pages one apart. The progression rows map PDF 16 to printed 10 and PDF 17 to printed 11 (mk-one-to-one, mk-how-many), so cardinality (printed 11) is outside the cited PDF range | Changed to "PDF pages 16 to 17 (printed 10 to 11)" (fixed) |
| docs/courses/math-kindergarten/s01.md:81 | SOFT | source | Errors C and E give "From memory" as the source, but E (judging by how groups look) is the key misconception named in row mk-compare-groups | Cite "Progression row mk-compare-groups" for E |
| docs/courses/math-kindergarten/s01.md:22 | SOFT | time | Days 1 to 5 split their "thirty counting minutes" as 5 + 10 + 10 + 5 synthesis, but the timed parts have no synthesis part (Record and tidy 4, Exit 8), so the split cannot be traced to the schedule. The total still holds | Name the counting minutes by timed part (warm-up 5, guided pairing 10, exit 8, and so on) |
| docs/courses/math-kindergarten/s01.md:92 | SOFT | time | When no error reaches a third, up to five separate letter groups (A to E) share one teacher's ten center minutes on day 19 | Say that the teacher takes the two largest groups on day 19 and the rest on day 20 |
| docs/courses/math-kindergarten/s01.md:146 | SOFT | exit | The day 5 exit (mark the tray that keeps track) is a three-choice recognize item that a child can pass by elimination | Have the child show the tracking choice on their own pile |
| docs/courses/math-kindergarten/s01.md:110 | SOFT | source | The safety guide is a science and engineering blog post. The plan says so, and the age-label rule is marked as ours | none needed beyond the safety read |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: data/plans/math-kindergarten/sources.csv row s01-counting-progression says "PDF pages 15 to 16, printed pages 10 to 11"; it should say PDF pages 16 to 17. u01-1.md day 1 hook explores "one then five cubes" where s01 field 2 says three cubes; the section plan should match the unit plan.

Checked:
- Day span 1 to 18, sections 1.1 to 1.5, kinds, goals and codes against days.csv. Exit ids s01-X1 to X17 and check_min schedules match.
- Observation roster and 3.5-minute conference arithmetic (135 + 45 + 30 seconds), day 18 budget, deferred marking and the day 19/20 response, all against the scope.
- Major-work minutes: 150 + 540 + 96 = 786 of 1,020 - 84 = 936 (84.0 percent), the same as the scope table.
- Keys and wrong answers for every exit and for A1a to A1c (counted cases 4, 2, 3, 7, 8, 6, 8 and the reserved 6 and 9). Error examples A to D are arithmetically right.
- Safety: buttons, corks and similar are large cut paper (confirmed in u01-1 and items.csv). The family note keeps small items from younger children.
- Standards text for K.CC.B.4a. No numerals or cardinality are assessed beyond the row.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s01.md line 109: the Progressions citation now reads PDF pages 16 to 17 (printed 10 to 11), aligned to the progression rows' page mapping. The PDF could not be opened from here (the proxy refused it), so the alignment rests on the rows.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-kindergarten:1": {"docs/courses/math-kindergarten/s01.md": "552830edbf6bc1b3"}} -->
