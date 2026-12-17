STATUS: PASS
Line: section math-grade-1 1.1

Read cold: the section plan docs/courses/math-grade-1/u01-1.md in full and its 24 pieces (opener, family, record, key-exits, key-practice, exit-01 to exit-06, cards-counting and its six day decks, retrieval-strip, collection-record, ten-frame, step-boxes, method-mats, partner-record), against s01.md, the days.csv rows of days 1 to 7, the items.csv, wrongs.csv, handbacks.csv, parts.csv, materials.csv and errors.csv rows the section uses, DEFAULTS.md, UNIT-PLAN.md (fields and rules), LESSON-DAY.md (with "The day shape") and the math lens. Days, kinds, goals, codes, exits and their keys, tools, supplies, safety and the family note agree with the unit plan and data; the exit stems in field 3 match items.csv word for word, every practice fact in the day blocks matches its items.csv row, and every number, picture (exit SVGs, day 2 frame cards counted by hatching: 5+1, 3+3, 7+3, 1+6, 4+2, 8+2) and key checks out. One FIRM was found and fixed: field 4 put the leftover five-minute repairs in the Together activities (Match and record, Covered-group addition, Remove and say, Sort and solve), which contradicts the plan's own day blocks and the day shape (repairs go in the Warm-up or the small group during On your own). Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u01-1.md:44 | FIRM (fixed) | other | "For remaining needs reserve five minutes in Match and record, Covered-group addition, Remove and say, Sort and solve, Retry missed cards or day 7 Sort and count" names the Together activities (old part names) as the repair slot; the plan's own day blocks put the 5-minute group in On your own, and LESSON-DAY "The day shape" puts repairs only in the Warm-up or the On your own small group. | Replaced with "For remaining needs reserve the five-minute small group during On your own on days 2 to 6, and on day 7 (section 1.2)." (day 7 has that group: u01-2/d007.md line 54). |
| docs/courses/math-grade-1/u01-1.md:24-29 | SOFT | rule4 | E1 (5 + 4), E2 (4 + 5), E3 (8 + 1) and E6a (6 + 3) all total 9, and E2 reuses E1's addends; a remembered 9 can stand in for a count. Rule 4 covers worked and wrong examples, not other exits, so not a fault. | At the next plan revision, vary one total (for example E3 7 + 1, choices 7 to 10). |
| courses/math-grade-1/u01-1/cards-counting-d01.md:7 (and d03, d04, d05, d06 line 7) | SOFT | other | teacher_note says "day 2 frames are pictured without expressions" on decks that have no frames (copied from d02). | Drop that clause from the five notes. |
| courses/math-grade-1/u01-1/retrieval-strip.md:14 | SOFT | other | The five-square picture for "Write how many squares" prints after its answer box, directly above "Mark the answer to 2 + 2", so it can read as the 2 + 2 picture. | Move the svg above the third box. |
| courses/math-grade-1/u01-1/family.md:14 | SOFT | other | Drops the unit note's invitation to have the child explain how the covered group was kept in mind (s01 field 9). | Add "Ask how they kept the covered group in mind." |

Counts: 1 FIRM (fixed), 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- data/plans/math-grade-1/days.csv day 1 `note`: "Hook first; five-minute retrieval of ..." contradicts its own check_min (Warm-up 5; Teach 9) and opens Teach; change to "Five-minute Warm-up retrieval of ..., then the hook in Teach;".
- days.csv days 1 to 6 `note`: "Hear a rotating six in Synthesis" (written twice in each note) becomes "Hear a rotating six in Partners", once.
- items.csv s01-Ret1a to s01-Ret1e `steps`: "route a miss to day 2 Match and record" becomes "route a miss to the day 2 On your own group".
- items.csv s01-P1-collection `steps`: "Pair practice, not judged assessment." becomes "Solo practice, not judged assessment." (day 1 has it in On your own, each child alone).
- items.csv s01-P3-card-7 `steps`: "the partner uncovers the start" becomes "the child uncovers the start" (plan day 3 and d003 have each child alone).
For the layer above:
- docs/courses/math-grade-1/s01.md field 4, retrieval row for day 1: "After the hook, continue from 5 to 8, ..." becomes "In the Warm-up, before the hook, continue from 5 to 8, ...". Evidence: LESSON-DAY.md "The day shape" (Lemay, 2026-12-14) puts the Warm-up first; days.csv day 1 check_min starts "Warm-up 5; Teach 9" with opens Teach.
For the layers below: day faults are all SOFT (see days-1.1.md): day 1 Warm-up exactly full before its review sentence; day 2 drawings returned "at their seats" while the teacher sits with a group; day 4 small group repeats the Warm-up's practice card.
Checked / not checked:
- Checked: every field against s01 and days.csv; every exit stem, key, wrong answer and letter against items.csv and wrongs.csv; every practice fact per day against items.csv; handbacks.csv rows for days 1 to 6; all exit SVGs and day 2 frame pictures counted; key-practice sums, including the later-section blocks; the record's rotating six; safety (adult-cut squares larger than a small-parts tube, trays, no food); squares per pair (20 covers two children each building up to 10); section plan word count outside fields 3, 4 and 6: 1,068 of 1,600; spelling, em dashes, "Curio Class".
- Not checked: the blind solve of every item (the key read follows); later units' gate lines; the base text (not reachable).
The read found 1 FIRM. Fixed and re-checked:
1. docs/courses/math-grade-1/u01-1.md field 4, last paragraph: the repair slot now names the On your own small group on days 2 to 6 and day 7, matching the day blocks and the day shape.
daycheck.py after fixes: clean
