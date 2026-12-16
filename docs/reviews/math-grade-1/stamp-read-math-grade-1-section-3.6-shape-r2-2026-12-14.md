STATUS: PASS
Line: section math-grade-1 3.6

I read the section plan docs/courses/math-grade-1/u03-6.md in full and all 19 pieces in courses/math-grade-1/u03-6/ (opener, key-exits, the five half slips, s64-slip, sort-cards, unknown-equation-sheet, related-story-cards, deck-66, m3-private-cards, m3-paper-panels, three-group-story, story-fragments, closing-ten-sheet, split-removal-slip, make-ten and reach-ten closing slips). I judged them against s03.md, the days.csv rows for days 64 to 68, the items.csv, wrongs.csv and deck-60 rows the section uses, DEFAULTS.md, LESSON-DAY.md ("The day shape"), UNIT-PLAN.md and AGENTS.md. Days, kinds, goals, codes, minutes, exits and owned items match days.csv. Every key, count and picture is right: dot counts on the S64 slip, both kite panels, the double frame and the ten-strip. I found two FIRMs, both places where a file contradicts the layer above or another file of the section. Both are fixed. The verdict is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u03-6.md:175 | FIRM | other | "Use the 35-minute path in s03.md U10" contradicts DEFAULTS.md "At home. 15 to 30 minutes". | Now reads "Use s03.md U10's path, cut to DEFAULTS.md's 15 to 30 minutes (each day's At home block runs 23 to 30)." The days run 25, 23, 25, 27 and 30 minutes. |
| courses/math-grade-1/u03-6/opener.md:24 | FIRM | content | "M3 (days 66 and 67 ...)" contradicts the plan's "M3, days 66 to 68" and days.csv rows 66 to 68 (roster 28 to 30 on day 68). | Now reads "M3 (days 66 to 68, M1's protocol: roster 1 to 15 on day 66, 16 to 27 on day 67, 28 to 30 on day 68)". |
| docs/courses/math-grade-1/u03-6.md:186 | SOFT | other | Field 11 "Make the S64, N65 ... slips ..." is stale: every piece it lists now exists. | Reword it as a list of pieces made. |
| u03-6.md:93, items s03-X67 | SOFT | rule4 | E67 (3 + 6 + 7) shares the 7 + 3 ten pair with K67-1 (7, 4, 3) and with Frag67-2 (7 + 5 + 3). The number set is new and the total is not required, so the rule is not broken. | Next revision of the plan: an exit triple without 7 and 3, such as 4 + 6 + 8. |
| story-fragments.md:11-14 | SOFT | other | The three strips and the three equations on the board come in the same order with the same numbers in the same order, so a child can match by copying. | Print or write the equations in a mixed order. |
| sort-cards.md:11; d064 student page | SOFT | other | The headings are word labels only. The picture cues are drawn on the board, but they are not printed on the cards or on the child's page. | Print the three picture cues (equal dot groups, step boxes, strip with an arrow) beside the labels. |

Counts: 2 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- items.csv s03-M3a to s03-M3f, `steps` cell: replace "Days 66 (roster 1 to 15) and 67 (roster 16 to 30)" with "Days 66 (roster 1 to 15), 67 (roster 16 to 27) and 68 (roster 28 to 30)". This matches days.csv rows 66 to 68. Raise the version.
- days.csv row 66, `codes` (SOFT): day 66 teaches no place value, so drop "1.NBT.B.2a; 1.NBT.B.2b". The plan's field 1 gives NBT to days 67 and 68 only.
For the layer above:
- s03.md:63 (M3 "days 66 and 67, fifteen minutes each for fifteen children"), :200 (day 67 "Private M3 for roster 16 to 30 in fifteen minutes"), :280 (day 67 "15 for the remaining mental observations ... and 8 for invented story exchanges") and :289 ("once on days 66 to 67") should match days.csv: roster 16 to 27 on day 67 and 28 to 30 in day 68's Settle. Evidence for day 67 in the new shape: 60 − 5 warm-up − 15 Teach and Together (the minimum) − 5 exit = 35 minutes. The read-aloud products take 22 of those, so 13 are free; 1 goes on reading the page cards, which leaves 12 for M3, at one minute a child.
- s03.md:72 says day 68 has "No reteaching or new interview". Add "except the M3 turns and S67-story tellings carried from day 67". Both run on day 68.
- s03.md:297 (U10) sets a "thirty-five-minute path", but DEFAULTS.md says 15 to 30. Make it "a thirty-minute path: five retrieval, fifteen modeling and paper work, five discussion, five exit".
For the layers below: day 66 told children not reached in M3 to go "first on day 67", but day 67 has no minutes for them. This is fixed in d066 (see the days report).
Checked / not checked:
- Checked: every plan field against s03.md and days.csv; every key and wrong answer against items.csv and wrongs.csv; the pictures on the pieces; that day 68's decks hold neither 8 + 5 nor 14 − 6; that the M3 facts appear in no deck; that no child's page prints a key.
- Not checked: a blind solve of every item (keyread does that); pieces of other sections beyond deck-60 and the day 63 hand-off.
The read found 2 FIRM. Fixed and re-checked:
1. u03-6.md field 10: At home cut to DEFAULTS.md's 15 to 30 minutes.
2. opener.md "Checks in this section": the M3 days and rosters now match the plan and days.csv.
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-grade-1:3.6": {"courses/math-grade-1/u03-6/closing-ten-sheet.md": "2eb045218b2545d2", "courses/math-grade-1/u03-6/deck-66.md": "6da7edc945eb2036", "courses/math-grade-1/u03-6/exit-64.md": "b7d7889ce2ea5aff", "courses/math-grade-1/u03-6/exit-65.md": "11695698d5d1a3c3", "courses/math-grade-1/u03-6/exit-66.md": "34d19d6cc1f403ad", "courses/math-grade-1/u03-6/exit-67.md": "7233a76ad5c7b1be", "courses/math-grade-1/u03-6/key-exits.md": "4730281015bbe7ab", "courses/math-grade-1/u03-6/m3-paper-panels.md": "235cc0b4e01f09c7", "courses/math-grade-1/u03-6/m3-private-cards.md": "251684c3cc185aff", "courses/math-grade-1/u03-6/make-ten-closing-slip.md": "9cd76e5e3172ea2d", "courses/math-grade-1/u03-6/opener.md": "feacc3d095b3d095", "courses/math-grade-1/u03-6/reach-ten-closing-slip.md": "6e1a75fbeeaf423d", "courses/math-grade-1/u03-6/related-story-cards.md": "9df7f05756cc407f", "courses/math-grade-1/u03-6/s64-slip.md": "91da6dd9d3ea2fac", "courses/math-grade-1/u03-6/sort-cards.md": "187af24992d3c4f7", "courses/math-grade-1/u03-6/split-removal-slip.md": "042bd03abd037960", "courses/math-grade-1/u03-6/story-fragments.md": "07d0d53a20f21b9e", "courses/math-grade-1/u03-6/three-group-story.md": "5bba863884ae2cfe", "courses/math-grade-1/u03-6/unknown-equation-sheet.md": "4ff95166ac20334b", "docs/courses/math-grade-1/u03-6.md": "cde946335d1e2c9d"}} -->
