STATUS: PASS
Line: section math-grade-1 5.3

Read cold in full: docs/courses/math-grade-1/u05-3.md and its twelve pieces (opener, completed-mats, compare-moves, two-method-cards, endpoint-audit, caption-record, exit-104 to exit-107, key-exits, key-practice), against s05.md, the days.csv rows 104 to 107, their items.csv, wrongs.csv, materials.csv and errors.csv rows, DEFAULTS.md, LESSON-DAY.md "The day shape" and the u05-4 plan lines on day 108. Every number, picture count (strips and squares counted in each SVG) and key checks out; codes, goals, exits and minutes match the data. As found, the plan had three FIRM faults: its repair timing contradicted itself and the day shape, its E107 hand-off could not run as written and did not match day 108's plan, and its closed list of practice cases left out a case its own day 105 uses. All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u05-3.md:42 | FIRM | timing | "Each Warm-up or small group is 10 minutes, five for the move and five for the retry" contradicts the field 4 table (5 minutes), LESSON-DAY's warm-up repair of 5 minutes at most, and the days (2-minute move plus 3-minute retry = 5). The small group is said to be "in the same slot", but the days hold it in On your own. | Now: "Each Warm-up repair is 5 minutes at most, two for the move and three for the retry (the retry takes all five when there is no repair); fewer than a third, a small group during On your own." |
| docs/courses/math-grade-1/u05-3.md:18, :40 | FIRM | handoff | "E107 goes to day 108 Warm-up or small group, after the Addition record is collected" cannot happen, because day 108's Warm-up comes before the record. It also contradicts u05-4.md day 108: E107 is returned in the Warm-up on separate practice paper, the E retry 56 + 39 is a Together label, and there is no small group. | Field 2 now says E107 goes back in day 108 Warm-up on separate practice paper, Together retries error E as a label, and there is no small group. The E row now reads: "Day 108 Together, a label check: split 56 + 39 = 86 = 95 into separate true equations, 56 + 30 = 86, 86 + 9 = 95." |
| docs/courses/math-grade-1/u05-3.md:22 | FIRM | other | The list says the practice, model and retry cases are "only" the ones named, yet day 105 Warm-up (plan line 72) uses 63 + 20, so the plan contradicts itself. | Added "63 + 20 (whole tens, Warm-up)" to the list. It is not a reserved assessment case. |
| courses/math-grade-1/u05-3/key-practice.md | SOFT | key | Keys every T and P item except the warm-up, retry and model items (P10Nw1/w2, P10Nr, P105-model). Their answers are only in the items and the day Check lines. | Add their keys when the key pages are next rebuilt. |
| courses/math-grade-1/u05-3/opener.md:14 | SOFT | other | "if there are no connecting cubes": the unit kit is paper strips and squares, not cubes. | Change to "Supply paper, pencils, adult-precut marked strips and large paper squares." |

Counts: 3 FIRM, 2 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: days.csv row 105: add "Match the pieces sheet; Completed trade diagrams" to supplies, and "courses/math-grade-1/u05-1/caption-practice.md; courses/math-grade-1/u05-2/completed-trades.md" to leans_on. Day 105 Partners uses both, and materials.csv already lists both for day 105.
For the layer above: s05.md field 3 exit table, lines 162 and 165, does not match items.csv. Day 104 says "Draw and explain 39 + 25 ... 64; 54 is A", but s05-X104 is 29 + 57 = 86 (wrong answers 76 A, 96 B). Day 107 says "Show 85 + 15 ... 90 + 10 = 100 ... 85 + 15 = 90 = 100 is E", but s05-X107 is 79 + 13 = 92 (70 + 10 = 80, 9 + 3 = 12, 80 + 12 = 92; wrong answers 79 + 13 = 80 = 92 E, 82 A). Rewrite both rows from the items.
For the layers below: day 107's Tomorrow did not match u05-4.md day 108 (fixed; days report). Note for section 5.4, not edited: u05-4.md line 16 says day 108 receives E107 "after the record is collected", but its line 67 returns it in the Warm-up, before the record.
Checked / not checked:
- Checked: every field against s05.md and the data; all case arithmetic; strip and square counts in every SVG; keys against items.csv and wrongs.csv; that no reserved assessment combination (54+3, 36+20, 48+5, 23+34, 56+27, 58+17) appears; safety and supplies.
- Not checked: a blind solve of every item (the key read does that); other sections' pieces beyond the day 105 center sheets.
The read found 3 FIRM. Fixed and re-checked:
1. u05-3.md field 4 line 42: repair timing set to 5 minutes, small group in On your own.
2. u05-3.md field 2 line 18 and the E row at line 40: E107 hand-off matches u05-4.md day 108.
3. u05-3.md field 3 line 22: 63 + 20 added to the case list.
daycheck.py after fixes: clean (only NOTEs that day 108 is not written yet)
