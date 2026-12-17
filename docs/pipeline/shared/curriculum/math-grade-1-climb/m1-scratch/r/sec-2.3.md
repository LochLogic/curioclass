STATUS: PASS
Line: section math-grade-1 2.3

I read the section plan docs/courses/math-grade-1/u02-3.md in full, along with its 17 pieces: opener, retrieval-spacing, matching-mat, art-display, comparison-cards, exit-27 to exit-32, key-exits and story-booklet-30 and 31a to 31d. I counted every picture's shapes in its SVG. I judged the section against s02.md, the days.csv rows for days 27 to 32, the items.csv and wrongs.csv rows for days 27 to 32, handbacks.csv, DEFAULTS.md, UNIT-PLAN.md, LESSON-DAY.md "The day shape" and the math lens. The plan's header, kinds, minutes per part, codes, exit copies (E27 to E32), S30 and S31 copies, safety and supplies agree with the data. Every exit, booklet and card picture prints the counts the plan and items give (for example 13 triangles and 1 square; 16, 1 and 3 choices; 18 leaves matched to 10 flowers; 20 spoons and 10 forks; 10 triangles and 7 circles; flags 11+3, 16 take 7, 8 to 14, 17 to 9). The art display shows 12, 2 and 3 marks, the clips card 15 and 11, and the pegs card 14 and 12. No child's page prints a key. As found, the read failed: the plan's On your own lines for days 27 to 31 named practice cases that the items.csv practice rows and the days do not use. These lines were left from before the rebuild and contradicted the data above them. All five are fixed in the plan, so the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u02-3.md:92 | FIRM | content | Day 27 On your own named tabs and lids 13/10, clips and tags 15/13, squares 7/5 and circles and squares 5/2, plus "10 + 3 = 13". items.csv s02-P27b, P27c, P27d and P27r (16 stars/12 moons, 17 cups/12 lids, 12 + 4 = 16, 15 with 8 showing) and d027 use other cases, so the plan contradicts the data. | Replaced with: rows of sixteen stars and twelve moons (four) and seventeen cups and twelve lids (five); ring the extra stars' number in 12 + 4 = 16; draw the hidden part when eight of fifteen show (seven), the E26 fresh try. |
| docs/courses/math-grade-1/u02-3.md:107 | FIRM | content | Day 28 On your own named clips and tags, squares 7/5 and 10/6 (those are Together cases). Items P28r, P28b, P28c and P28f and d028 use shells and pails 18/13 and bells and drums 19/14. | Replaced with: shells 18/13 already linked (five), fix the swapped labels on bells 19 and drums 14, ring the five bells, ring the row "five fewer drums" names. |
| docs/courses/math-grade-1/u02-3.md:122 | FIRM | content | Day 29 On your own named lines and curls (nine) and "curls and dots (one more curl)". Items P29d, P29f, P29e and P29r and d029 use the swapped "10 more dots" caption, one fewer dot, 2 + 10 = 12 and kites 17/5. | Replaced with those four cases. |
| docs/courses/math-grade-1/u02-3.md:137 | FIRM | content | Day 30 On your own named 15 + 4 = 19, 2 + 10 = 12 and 12 + 2 = 14. Items P30a, P30b and P30r and d030 use hats and scarves 14 + 4 = 18, beads and strings 19 − 16 = 3, and suns and moons 16/13. | Replaced with those cases. |
| docs/courses/math-grade-1/u02-3.md:152 | FIRM | content | Day 31 On your own named an equation-card sort. Items P31a and P31r and d031 use "ring each 2 in 12 + 2 = 14 and 14 − 12 = 2" and, for the E30 group, cups 17/lids 12. The sort (P31c) is in Partners. | Replaced with those two items. |
| courses/math-grade-1/u02-3/opener.md:22 | SOFT | other | Says the rotating six are heard "in Synthesis". The new day shape has no Synthesis part; the days hear them in Partners. | Changed to "in Partners". |
| docs/courses/math-grade-1/u02-3.md:30 | SOFT | other | "twelve rung as the difference" is a typo. | Changed to "ringed". |
| docs/courses/math-grade-1/u02-3.md:137 | SOFT | timing | The plan says "First four minutes: S30a to S30d". d030 gives the booklet 5 minutes because the 5 include handing out and collecting the page; the asks still take about 4 (the unit plan says 4). | None needed; could say "four minutes of asks, plus hand-out". |
| courses/math-grade-1/u02-3/story-booklet-30.md | SOFT | other | The plan asks for "two aligned rows of empty spots". The piece prints two row lines with picture keys (12, 8). Children can still make one stroke per object. | None needed. |
| docs/courses/math-grade-1/u02-3.md:132,147 | SOFT | other | The "Paper tool" header gives 17 min on day 30 and "Together, 10 min" on day 31. The other days say On your own 21, and days.csv tool fields are empty. | None needed; tidy on a later pass. |

Counts: 5 FIRM, 5 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- handbacks.csv row `30,31,s02-S30a; s02-S30b; s02-S30c; s02-S30d,own,4,,...`: `where` own -> warm-up. Row `31,32,s02-S31a; s02-S31b; s02-S31c; s02-S31d,own,5,,...`: `where` own -> warm-up. The days.csv shows give Warm-up 9 and 10 to hold these revisions; the plan, d031 and d032 place them there; and On your own is already full (day 31: 16 + 5 = 21; day 32: 1 + 4 + 5 + 5 + 5 = 20 of 21).
- days.csv rows 29, 30 and 31: the `note` repeats the same two sentences three times ("Use the invented display master...", "Retain S30 for day 31 revision...", "S31 is retained. Revise on day 32..."). Keep one copy of each.
For the layer above (docs/courses/math-grade-1/s02.md):
- Field 4, day 27 row: "six tightly spaced circles and four widely spaced squares ... circles, with two unmatched" -> "five tightly spaced circles and two widely spaced squares ... circles, with three unmatched". Evidence: items.csv s02-P27a (compute 5-2, value 3) and the section plan field 11 ("Retain the five-and-two spacing probe so six and four stay off practice for E21").
- U3 exit table, day 27: "eight triangles and one square ... Seven unmatched triangles. Answer eight is E." -> "thirteen triangles and one square ... Twelve unmatched triangles. Answer thirteen is E." Evidence: s02-X27 version 2 (13-1 = 12).
- U3 exit table, day 29: "nine choices for stars, one for moons and two for suns ... Eight fewer ... Answer nine is E." -> "sixteen red, one blue and three green choices ... Fifteen fewer ... Answer sixteen is E." Evidence: s02-X29 (16-1 = 15).
- Field 6 register, H: "Day 19: contrast wrong 4 + 3 = 6 with right 7" -> "Day 19: contrast wrong 2 + 3 = 4 with right 5". Evidence: courses/math-grade-1/u02-1/d019.md line 24.
- U10: "At home, use 35 minutes". DEFAULTS.md says At home is 15 to 30 minutes. Proposed: "At home, use 30 minutes" (drop model 5 or discussion 5). The days themselves keep to 25 to 30.
For the layers below: none. Each day now matches its plan block. The day faults found (day 29 Together timing) are in days-2.3.md.
Checked / not checked:
- Checked: header, kinds, codes, minutes per part against days.csv `shows`; exit copies against items.csv and wrongs.csv word for word in substance; S30 and S31 against the unit plan field 5; error table against d018 to d024 puppet cases; every piece picture count; safety, no food or staples, no personal choices; rule 4 for every exit against every practice row of days 27 to 32; handbacks.csv rows for days 26 to 33.
- Checked: the hand-off in from d026 (E26 error D group on day 27, roster group 1) and out to d033 (E32 E and H group, roster group 2).
- Not checked: the blind solve of every item (key read follows); unit 1 day pages named in reviews (only their days.csv goals); u02-1 key-assessment.md content.
The read found 5 FIRM. Fixed and re-checked:
1. u02-3.md:92, day 27 On your own now names P27b, P27c, P27d and P27r cases.
2. u02-3.md:107, day 28 On your own now names P28r, P28b, P28c and P28f cases.
3. u02-3.md:122, day 29 On your own now names P29d, P29f, P29e and P29r cases.
4. u02-3.md:137, day 30 On your own now names P30a, P30b and P30r cases.
5. u02-3.md:152, day 31 On your own now names P31a and P31r.
daycheck.py after fixes: clean
