STATUS: FAIL
Line: unit health-grades-k-to-2 8

I read docs/courses/health-grades-k-to-2/s08.md in full, with its data facts from plan_facts.py. I judged it against the frame's unit 8 row and every frame line that names the unit: the influence-check and decision-steps carried rows, the seams to units 7 and 12, the food sensitivity read and the grade 1 year-end check. I also checked the scope and sequence's unit 8 section and its retrieval rows, days.csv days 41 to 45, the four progression rows the unit owns (one hop to k-phw-sleep-rest and g2-fn-pick-best-snack), and the standards and HECAT lines for the codes it names. The day list matches days.csv word for word (compared by script), and so do the span, kinds, codes, all five retrieval tasks, the card's return on day 41, the card withdrawn on Application day 43, the decision card turned over on day 44, the self-checks on days 42 and 44, and the check day 45 with a pictured home, school and street prompt, none of them the child's own, plus "How could this touch you if it happened?". The food controls hold: no good or bad foods, no weight or body talk, invented ads with no product names, no tasting, and the breakfast scene kept to a character. Day 45 comes to 2+6+4+5+6+2+5 = 30 minutes. The one fault as found: day 41 states that clean hands help prevent illness from germs, and field 10 named no source that supports it (FIRM, unsupported claim).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:10,107 | FIRM | fact source | Day 41's claim that clean hands help prevent illness from germs had no named source in field 10. The listed CDC pages cover drinking water, play, sleep and school water. | Field 10: add "CDC on handwashing to prevent the spread of germs (2024)" and the link [Clean Hands](https://www.cdc.gov/clean-hands/). The page was opened 2026-12-10: last reviewed February 2024, and it says handwashing prevents the spread of infections. Done. |
| s08.md:85 | SOFT | time | Ten produced items in 21 minutes is about 2 minutes an item for grade 1 children who sketch or write a phrase. "Take short dictation" names no budget, and the teacher cannot scribe for many children while also reading every prompt. | Name a second adult or a pointing response sheet for children who need a scribe, or move items 7 and 10 to picture-choice responses. |
| s08.md:12 | SOFT | HBO | Day 42 is about sleep, but it ties to PHW.HBO1 (hygiene) through a camper hand-washing scene added on, because days.csv and the progression row tag HBO1. | See "For the layer above". Once that tag changes, drop the camper scene. |
| s08.md:24 | SOFT | words | The taught words leave out progression words: neighborhood, clean air, affect, plate, water and because. | Add "clean air" and "plate" to the picture word bank. |
| s08.md:45 | SOFT | check | Items 7, 8 and 10 are open asks. A child who cannot write must rely on sketches, and that is not stated for the facts-in-use items. | State that sketches with a teacher label count for items 7 to 10. |

Counts: 1 FIRM, 4 SOFT.

For the layer above:
- Advisory, not a fail. In data/progressions/health.csv row g1-phw-how-things-touch-me, notes, change "Serves HECAT.PHW.HBO1." to "Serves HECAT.PHW.HBO1, HECAT.PHW.HBO2." In days.csv day 42, note, change "HECAT.PHW.HBO1." to "HECAT.PHW.HBO1, HBO2." The day's own example is sleep (HBO2).
- Advisory. The words column of progression row g1-fn-plate-and-water lists "food group", but the frame's unit 8 row says "Out: food groups by name (grade 3)". Replace it with "range of foods", or have the frame say that the word may be heard without naming the groups.
For the layers below: none. I did not open the section plans, days or items.

Checked:
- The day list, span, kinds, codes, retrieval days, card use and self-check days against days.csv, the frame and the scope and sequence.
- The skill arc: the influence check (modeled on day 42, withdrawn on day 43) and decision step 3 (modeled on day 44, turned over in the last rehearsal).
- Items 1 to 10: one ask each, new cases, look-fors with a meets and a miss sample, error letters A to I filed once each, and every part of S1.2.6, S2.2.2 and S5.2.3 covered.
- The day 45 minutes and the marking budget (30 sheets at 2 minutes each).
- APPROACH.md unit field 2 fields.
- Food and body-talk controls, the family note (sent on day 41, about no one's own home) and sources with years. One web fetch: the CDC Clean Hands page.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s08.md field 10, line 107: added CDC handwashing (2024) to the US government sources sentence and the Clean Hands link before the Safe drinking water link.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-k-to-2:8": {"docs/courses/health-grades-k-to-2/s08.md": "4ac43445863d6d45"}} -->
