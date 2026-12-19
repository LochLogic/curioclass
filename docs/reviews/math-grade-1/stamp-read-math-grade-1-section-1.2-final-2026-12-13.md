STATUS: PASS
Line: section math-grade-1 1.2

Read cold, in full: the section plan docs/courses/math-grade-1/u01-2.md and its 13 pieces in courses/math-grade-1/u01-2/ (opener, retrieval-mat, category-mats, display-sheet, cards-shapes, color-slips, cards-comparison, practice-puzzles, exit-07 to exit-10, key-exits), against the unit plan s01.md, the days.csv rows of days 7 to 10, the items.csv, wrongs.csv, handbacks.csv and errors.csv rows the section uses, DEFAULTS.md, LESSON-DAY.md, UNIT-PLAN.md and the math lens. The plan agrees with the unit plan and data on days, kinds, goals, codes, exits E7 to E10 and their keys, retrieval, the tool (bar-graph, light), supplies, safety and the family note. Every count in every picture was checked against the plan and keys. As found, the read had four FIRM faults, all in pieces or plan lines: label pictures in exit-10 and cards-shapes looked the same as the counted pictures, so the printed counts were ambiguous; category-mats had two mats where the section sorts into up to three groups; and the plan's E9 and day 7 retrieval lines asked for an order and a timing that could not run as written. All four are fixed, so the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-grade-1/u01-2/exit-10.md:13 | FIRM | content | Each row shows a label picture just like the marks (a boat or plane icon next to its word), then the marks. A child who counts every boat sees 4 boats and 7 planes (total 11), while the key reads 3 and 6. The exit picture's counts are ambiguous. | Put a box (`<rect ... fill="none"/>`) around each icon-and-word label. teacher_note: "Say that each boxed picture and word is a label, not a mark." Stems and key unchanged. |
| courses/math-grade-1/u01-2/cards-shapes.md:13,17,21 | FIRM | content | Same fault on the s01-P8 piles: with its label icon, round 1 shows 6 squares, 2 circles and 5 triangles, against the plan's 5, 1, 4 (and 3, 5, 6 / 7, 4, 2 in rounds 2 and 3). | Put a box around each row's label in all three rounds. teacher_note now says the boxed picture and word are the label, not part of the pile. |
| courses/math-grade-1/u01-2/category-mats.md:11 | FIRM | content | Two mats only. The plan sorts into at most three groups; day 7 tables sort ten objects of three kinds, and day 9 uses three color mats. The day 7 student page cannot hold the natural three-group sort. | Three mats, 185 wide each. Note: "At most three groups, one mat each." |
| docs/courses/math-grade-1/u01-2.md:27 | FIRM | key | E9 read the list before ask (a), so there was no pause to mark during it. This contradicts the key and the exit-09 note ("pausing for one mark each") and made (a) a memory task. | "(a) 'Make one mark for each answer I read.' Then read 'drum, bell, drum' slowly, pausing for one mark after each." |
| docs/courses/math-grade-1/u01-2.md:66 | FIRM | one-adult | Within 5 minutes the teacher read three asks and also scanned and noted all 30 mats. About 3.5 minutes go to asks and ordering, which leaves about 90 seconds for 30 mats (3 seconds each, with a record entry). The plan also said to slide printed mats, which cannot be done. | "Point to the groups in count order ... The teacher collects the mats and notes each child after class." |
| docs/courses/math-grade-1/u01-2.md:57 vs 68 | SOFT | other | "Give each pair its own tray", but day 7 sorts on table trays of five. | Say "each pair or table" next time the plan is edited. |
| courses/math-grade-1/u01-2/practice-puzzles.md | SOFT | rule4 | The partly matched pictures are close in shape to X10b's match-on-a-picture. The plan allows it ("partly linked puzzles"), and the pictures are squares and circles, not a display. | None needed. |
| courses/math-grade-1/u01-2/exit-07.md:13 | SOFT | other | The stripes on the striped oval run past its outline. | Clip the stripes to the ellipse when the picture is next redrawn. |
| courses/math-grade-1/u01-2/color-slips.md:7 | SOFT | other | It is unclear whether each child gets all three slips to choose from or one slip. | Say "each child takes one slip of the color chosen from the group's pile". |

Counts: 5 FIRM, 4 SOFT.
Items whose printed task or key changed: s01-X10a, s01-X10b (picture only: label boxes); s01-P8 (practice picture only: label boxes). No stem or key changed.
Data fixes for the lead: none required. Optional (SOFT, day 9): items.csv s01-P9-rep-1 samples use 4, 3, 1, the same counts as exit s01-X8, while handbacks.csv asks for a fresh repair case. If changed (for example to 5 circles, 2 squares, 1 triangle; 5, 2, 1 marks, still 8), d009.md line 26 "4, 3, 1 marks" follows.
For the layer above: none.
For the layers below: day 7 retrieval scan timing and day 9 exit order (fixed in d007.md and d009.md; see the days report).
Checked / not checked:
- Checked: every field of the plan against s01.md fields 2 to 8, U3, U6 and the days.csv rows (goal, kind, codes, check_min, exit, opens, retrieves, tools, supplies, safety).
- Checked: every picture count in all pieces (retrieval 2/4; exit-07 2 striped hex, 1 plain hex, 1 crescent, 1 striped oval, 1 plain oval; exit-08 4/3/1; exit-10 3/6; cards-shapes three rounds; cards-comparison eight pairs; practice-puzzles 9/1, 7/3, 6/2, 3/3).
- Checked: key-exits.md word for word against items.csv and wrongs.csv; no child page prints a key.
- Checked: safety (large pieces, trays, no food or sharp edges); sorting objects only; optional anonymous choice.
- Not checked: the blind solving of every key (the key read does it); other sections' pieces beyond u01-1/record.md and the leans_on lines.
The read found 5 FIRM. Fixed and re-checked:
1. exit-10.md: label boxes and a teacher_note line.
2. cards-shapes.md: label boxes in all three rounds and a teacher_note line.
3. category-mats.md: three mats.
4. u01-2.md E9: the ask comes before the list, with a pause for each mark.
5. u01-2.md day 7 Sorting retrieval: point in count order; mats collected and noted after class.
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-grade-1:1.2": {"courses/math-grade-1/u01-2/cards-comparison.md": "e0628ab03a28e797", "courses/math-grade-1/u01-2/cards-shapes.md": "dcf79445245ca0e7", "courses/math-grade-1/u01-2/category-mats.md": "7b3c4e05a958827e", "courses/math-grade-1/u01-2/color-slips.md": "bd29e63b227c16eb", "courses/math-grade-1/u01-2/display-sheet.md": "9c1eeb9c74689782", "courses/math-grade-1/u01-2/exit-07.md": "1706ab8f7cf856de", "courses/math-grade-1/u01-2/exit-08.md": "435070c1253148b4", "courses/math-grade-1/u01-2/exit-09.md": "227d907cfc0b0558", "courses/math-grade-1/u01-2/exit-10.md": "e0104fe0de7dba9c", "courses/math-grade-1/u01-2/key-exits.md": "476ed58877d895ab", "courses/math-grade-1/u01-2/opener.md": "6ecebee2da7bd020", "courses/math-grade-1/u01-2/practice-puzzles.md": "241437a20083bbf7", "courses/math-grade-1/u01-2/retrieval-mat.md": "9cf20498f7f7e623", "docs/courses/math-grade-1/u01-2.md": "539648a67aecb7ea"}} -->
