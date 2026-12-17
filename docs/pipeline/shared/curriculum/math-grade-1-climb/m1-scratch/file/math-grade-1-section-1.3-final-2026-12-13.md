STATUS: PASS
Line: section math-grade-1 1.3

Read cold: the section plan docs/courses/math-grade-1/u01-3.md in full and its ten pieces (opener.md, displays.md, claim-cards.md, exit-11.md, exit-box-11.md, exit-12.md, exit-13.md, key-exits.md, question-frames.md, practice-question-frame.md). I judged them against the unit plan s01.md, the days.csv rows for days 11 to 13, and the items.csv, wrongs.csv, parts.csv, materials.csv, errors.csv and handbacks.csv rows they use. I also checked DEFAULTS.md, UNIT-PLAN.md, LESSON-DAY.md and the math lens. Days, kinds, goals, codes, part minutes, exit items, tools, supplies and safety all agree with days.csv and the unit plan. The copies of item data (stems, keys, wrongs, letters) match the data word for word. Every tally on every display and exit picture was counted against its key and is right: pets 5/3/1, puppies 3/4/3, games 9/6/2, hats 8/4/2, blocks 9/5/1, exit 11 2/5/1 with a box of 2 turtles and 5 fish, exit 12 7/5/1, exit 13 7/6/5. No child's page prints a key. The read found one FIRM, in field 4 of the plan. Row B routes a "many made it" repair (13 - 10) to the day 13 Warm-up. That contradicts the plan's own day 13 block ("Day 12 exit repair (A, E or H)"), the day 12 exit, which carries no error B, and the data. The day 13 exit's B goes to day 14 with s01-P14-rep-2, 17 - 14. I fixed it in place.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u01-3.md:39 | FIRM | handoff | Row B, "If many made it": "Day 13 Warm-up and repair, 5 min ... (13 - 10: 3)". The day 12 exit has no error B (wrongs.csv s01-X12a/X12b: A, E, H only), the plan's day 13 block repairs only A, E or H, and no 13 - 10 repair item exists. The day 13 exit's B is repaired on day 14 by s01-P14-rep-2 (17 - 14). The plan contradicts itself and the data. | Fixed: "Day 14 Warm-up and repair, 5 min, from the day 13 exit: one dot per step, count the dots (17 - 14: 3). Day 11 misses go to the day 12 group in Teen displays." |
| docs/courses/math-grade-1/u01-3.md:7 | SOFT | other | The 1.MD.C.4 quote ended at "how many more or less" inside the closing quote mark, which drops "are in one category than in another" without marking the cut. | Fixed: the quote now ends with the standard's full wording. |
| docs/courses/math-grade-1/u01-3.md:120 | SOFT | other | Reading load says day 11 claims "are read aloud with their pictures". claim-cards.md and the exit 11 claim boxes print words only. The sort still works because each card starts with a different numeral or word, but the line overstates the piece. | Suggested: "claims on day 11 are read aloud; each card starts with a different number or word to find it by." |
| courses/math-grade-1/u01-3/exit-12.md:16 | SOFT | other | The box for s01-X12b ("Mark how you count on") is 44 px tall, small for a six-year-old to mark a held 7 and six steps. Children will likely mark on the tallies, which the key accepts. | Suggested: raise to about 90 px, or add "mark on the tallies" to the teacher_note. |
| docs/courses/math-grade-1/u01-3.md:26 | SOFT | rule4 | E12's 7, 5, 1 has the same +5, +1 count-on structure as the day 12 practice blocks display 9, 5, 1. The numbers and case are new, so rule 4 holds. | Suggested for a later revision: 7, 4, 2 or similar, with the key and wrongs recomputed. Not changed (not FIRM). |

Counts: 1 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none
For the layers below: day faults are in days-1.3.md: d011 At home 40 minutes and its Exit box not kept covered; d011 Judge claims repair group overlapping card reading; d012 and d013 At home 35 minutes. All are fixed there.
Checked / not checked:
- Checked: plan fields 1 to 11 against s01.md (goal map, U3 exits, U6 day rows, error register) and the days.csv rows (goal, kind, codes, check_min, exit, tools, supplies, safety).
- Checked: every exit item key and wrong answer in the plan, key-exits.md and wrongs.csv agree. The arithmetic of every displayed count and difference is right.
- Checked: every tally count in every SVG on displays.md and exit-11, exit-box-11, exit-12 and exit-13.
- Checked: the repair routing in field 4 against errors.csv, handbacks.csv and the day 14 items (s01-P14-rep-1, s01-P14-rep-2).
- Checked: safety (adult-cut paper pieces larger than a small-parts tube, no food); the pets and games are imaginary; no child discloses home.
- Not checked: the build output or print layout (no build run); the gate, which was not run; other sections' pieces except key-practice.md, record.md and step-boxes.md where these days use them.
The read found 1 FIRM. Fixed and re-checked:
1. u01-3.md field 4, row B: the "If many made it" cell now routes to the day 14 Warm-up with 17 - 14 (s01-P14-rep-2), matching the day 13 block, day 13's Tomorrow and d014.
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-grade-1:1.3": {"courses/math-grade-1/u01-3/claim-cards.md": "b6a6be2d1cf31b42", "courses/math-grade-1/u01-3/displays.md": "7d21d39edc58bc9f", "courses/math-grade-1/u01-3/exit-11.md": "7ef404e3f0689ee4", "courses/math-grade-1/u01-3/exit-12.md": "94395e6b88046a86", "courses/math-grade-1/u01-3/exit-13.md": "1c9a78ae43bf98b4", "courses/math-grade-1/u01-3/exit-box-11.md": "b26ca35d45d0ea4d", "courses/math-grade-1/u01-3/key-exits.md": "8664b5ded4036870", "courses/math-grade-1/u01-3/opener.md": "eb822063a9fa4473", "courses/math-grade-1/u01-3/practice-question-frame.md": "23174bef15b51752", "courses/math-grade-1/u01-3/question-frames.md": "433de15e76416d86", "docs/courses/math-grade-1/u01-3.md": "4e4dd91111d0261b"}} -->
