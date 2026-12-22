STATUS: PASS
Line: section math-grade-3 6.2

Read in full: the section plan docs/courses/math-grade-3/u06-2.md; its pieces (opener, cards, doubled, groups, ticket-98 to ticket-103) and the 6.1 pieces the days use (bounded, tapes, record); the unit plan s06.md, the days.csv rows 98 to 103, items, wrongs, handbacks, materials, errors and source-map rows; DEFAULTS, ENGINES, LESSON-DAY, UNIT-PLAN. I re-derived every figure on every ticket (grid spaces, tick coordinates, 13/8, 7/8, 2/1, the 16-space whole) and solved all six exit keys and all 37 practice keys. The plan agrees with the unit plan and days.csv on days, kinds, codes, exits, error letters, handbacks (97 to 98 E; 98 to 99 D and E; 99 to 100 D; 100 to 101 F; 101 to 102 I; 102 to 103 D; 103 to 104 G), tools, 55/5 focus budget and the reserved assessment cases. One FIRM found and fixed: Ticket 103 printed six bars with no sign of which two make a pair, and the sheet holds true matches across rows (2/4 = 4/8, 3/3 = 6/6, 6/6 = 8/8), so a right answer would be marked wrong against the key "middle pair". Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-grade-3/u06-2/ticket-103.md:13 | FIRM | key | Six bars in two columns, no pairing marked. Across rows 2/4 equals 4/8 and 6/6 equals 3/3 and 8/8, so a correct match outside the key's row pair fails the key "middle pair". | Added three light frames, one per row, so each row reads as one pair. Bars, names and stem unchanged. |
| docs/courses/math-grade-3/u06-2.md:32 | FIRM (agreement with the fixed ticket) | other | The X103 print line did not say the pairs are framed. | "Print three pairs, each in its own frame, with equal blank bars under every name." Plan still PASS. |
| docs/courses/math-grade-3/u06-2.md:section 3 X102 and day 102 | SOFT | other | The lesson's middle line (2/4 at 8 spaces) puts one whole at space 16, and the exit key also puts 1 at space 16. Denominators and clue differ, so it is new, but the answer number repeats. | None needed; if a lane revises, make the lesson's middle line 2/4 after six spaces (whole at 12). |
| docs/courses/math-grade-3/u06-2.md:section 6 day 99 | SOFT | timing | Day 99's named solo work is 14 minutes (10 + 4) inside a 24-minute On your own with two five-minute groups. A child in no group has about 10 spare minutes. | Name an extension: cover the three names on the intact Jump Lines copy and recover each from its arches, with "I made ___ jumps of size ___." |
| piece set | SOFT | other | Day 102's three-segment grid sheet has no piece; it is described only in the day's Before class. Day 101's Grouped Steps prints the whole-number labels that practice 5 asks the child to restore, and relies on paper covers. | Add a printable "Missing Whole" grid piece. Keep the covers on Grouped Steps (named on the piece). |

Counts: 2 FIRM (one ticket and its plan line, same fault), 3 SOFT.
Items whose printed task or key changed: none (the stem and key of s06-X103 are unchanged; only the piece layout).
Data fixes for the lead:
- days.csv row 102, `supplies`: add "grid paper". The day, the opener and the ticket all need it; the row lists only paper, pencils, folders and a folded edge.
- items.csv s06-P98-4 stem: "Arch thirds above and sixths below. Label the first landing on each line." reads as one line with arches above and below; the day teaches thirds on the top line and sixths on the line below. Suggested stem: "Arch thirds on the top line and sixths on the line below. Label the first landing on each line."
- Optional, items.csv s06-X103 stem: "All bars have the same whole. Each frame is one pair. Show the matching pair on its bars." (Day 103 now says the frame sentence aloud; the stem would carry it on the page.)
For the layer above:
- s06.md "Limits": "Keep the greater-than-one extension inside day 100." Days.csv row 99 ("3.NF.A.2b includes fractions greater than one; preserve the same unit length past one") and source-map IM G3 U5 L7 ("continuing beyond one when needed") put fractions beyond one on day 99, day 101 labels 12/4 and whole numbers past one, and item 7 (8/2) needs it. Suggested wording: "Keep non-whole fractions greater than one to day 100; days 99 and 101 may go past one with whole-number points only."
- s06.md "Carried": "replace tapes with number lines on day 99" while days 100 and 101 still lay folded tapes on the line (days.csv supplies for 100 list paper fraction strips). Say "number lines are the main model from day 99; tapes stay as a check until day 102".
For the layers below: none beyond the day fixes in the days report (day 98 and day 103 wording).
Checked / not checked:
- Checked: every figure and key; reserved cases against items 3 to 7 (7/4, 3/4 and 6/8, 8/2 and 2/2, 5/1, 1/3 to 2/6 appear nowhere in 6.2); errors table against the days; 1,600-word cap; US spelling, no em dashes.
- Not checked: art quality of any piece; 6.1 pieces beyond what 6.2 uses; the docs/reviews and git history (not opened by instruction).
The read found 2 FIRM. Fixed and re-checked:
1. ticket-103.md:13: three row frames added; coordinates checked against the label baselines (rows y 1 to 23, 25 to 46, 48 to 69, bars unchanged).
2. u06-2.md:32: print line now names the frames; unitplan.py check still PASS.
Checks after fixes: clean (daycheck 0 FAIL, dayshape no line for 6.2, unitplan PASS).

<!-- read-hashes {"section:math-grade-3:6.2": {"courses/math-grade-3/u06-2/cards.md": "23db3f3de1b6517b", "courses/math-grade-3/u06-2/doubled.md": "96efc6ff2c37e3f5", "courses/math-grade-3/u06-2/groups.md": "f0f926a94ccff40c", "courses/math-grade-3/u06-2/opener.md": "a744b2772120d1da", "courses/math-grade-3/u06-2/ticket-100.md": "e1012ee02f6f94f8", "courses/math-grade-3/u06-2/ticket-101.md": "bee01dfa9c010c61", "courses/math-grade-3/u06-2/ticket-102.md": "0165dfa364d93333", "courses/math-grade-3/u06-2/ticket-103.md": "832a26e2c82358ca", "courses/math-grade-3/u06-2/ticket-98.md": "12d956fc4224f209", "courses/math-grade-3/u06-2/ticket-99.md": "dc7fadb8bfb5964f", "docs/courses/math-grade-3/u06-2.md": "a07a54840dca69f9"}} -->
