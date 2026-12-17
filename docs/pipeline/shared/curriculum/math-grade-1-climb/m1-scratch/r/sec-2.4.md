STATUS: PASS
Line: section math-grade-1 2.4

Read cold: the section plan docs/courses/math-grade-1/u02-4.md in full and all eleven pieces (opener, role-cards, equality-strip, unknown-strip, picture-game, exit-33, exit-box-33, exit-34, exit-35, exit-36, key-exits). I checked them against s02.md, the days.csv rows for days 33 to 36, and the items, wrongs, errors, materials, handbacks and parts rows they use, plus DEFAULTS.md, UNIT-PLAN.md, LESSON-DAY.md "The day shape", the math lens and AGENTS.md. Days, kinds, goals, codes, exits, the Q and N items, the error letters (J included), safety and the family-free scope all agree with the data. Every picture count is right: equality strip rows 8|8, 9|12 minus 3 crossed, 6+2|2+6, 4+3|6+2, 11 minus 4 crossed|3+4, 5|8 minus 2 crossed; exit 33 13 stay and 7 leave, 7 open and 13 dark; Exit box 19 pins and 18 tags; exit 34 4, 16, 20; game scenes 14, 2, 16 and 19, 3, 16. The read found two FIRM faults, where files of the layer contradicted the data or each other. Both are fixed. Verdict as found: FAIL. After fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u02-4.md:133 | FIRM | content | The Day 35 On your own block names a third card pair, 19 − 14 = 5 and 5 + 14 = 19. The data item the day prints for that slot, s02-P35c (items.csv, day 35), is 5 + 12 = 17 and 17 − 5 = 12 for Kai's cars, so the plan contradicts its data and its day. | Replaced it with "then 5 + 12 = 17 and 17 − 5 = 12 for Kai's five cars and twelve more". It still tests the same thing. Goal (days.csv 35): "Connect a situation equation and a solution equation to the same story". Plan: "each child traces the same group through two completed cards". |
| courses/math-grade-1/u02-4/picture-game.md:7 | FIRM | content | The teacher_note says "Partners choose the picture ... Partners trace the moved group". Plan field 6 day 35 and items s02-P35a and s02-P35b ("each child alone on the sheet") put the matching in On your own, each child alone. | Now reads "On day 35, in On your own, each child alone puts each equation card beside its scene ... The child traces the moved group in both cards; in Partners each explains one scene." |
| courses/math-grade-1/u02-4/opener.md:22 | SOFT | other | "in Synthesis" is a stale part name. The day shape has Partners. | Changed to "in Partners" (fixed). |
| courses/math-grade-1/u02-4/role-cards.md:11-15 | SOFT | other | Plan field 3 calls them "picture labels", but the labels are words only ("Comparing" is hard for a grade 1 reader; the teacher reads them aloud). The third SVG (two circles and a square becoming three ringed circles) has no stated use and shows joining, which has no label in the bank. | Add a small icon to each label, and cut the third SVG or name its use. |
| courses/math-grade-1/u02-4/exit-33.md:13, exit-36.md:13 | SOFT | key | The panel captions "Stay"/"Leave" (E33a) and "Join" (E36) hint at the relationship or action the item asks for. Plan field 3 asks for picture spaces "without answers" (E33) and "blank picture space" (E36). | Drop the captions, or use neutral ones ("1", "2", "3"). |
| docs/courses/math-grade-1/u02-4.md:174 | SOFT | other | Field 10 splits day 35 At home as "retrieval 5, ... practice 4". The day's At home has no retrieval and uses those 5 minutes for the s02-P35r fresh try. | Field 10: "fresh try 5" in place of "retrieval 5", or the day adds retrieval. |
| docs/courses/math-grade-1/u02-4.md:162 | SOFT | other | Field 8 gives three warm-up topics ("both sides, unknown roles and a related fact on days 33 to 36, in that order") for four days. Day 33's warm-up is counting on (days.csv retrieves m1-count-on). | "Counting on day 33; both sides, unknown roles and a related fact on days 34 to 36." |

Counts: 2 FIRM, 5 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead:
- materials.csv, "match-a-picture game": per `pair` → `student`. Day 35 cuts a set for each child, and s02-P35a/P35b are done alone.
- materials.csv, "paper role and relationship labels": per `pair` → `student`. On day 34 each child alone moves a First, Change and Result label (s02-P34a to P34c).
- handbacks.csv, row 34→35 (s02-Q34a to Q34f, 3 min): where `own` → `warm-up`. Plan field 6 and day 35 hold the revision in the Warm-up.
- handbacks.csv, row 35→36 (s02-N35a to N35f, 4 min): where `N` → `warm-up`. `N` is not a slot; day 36 holds the revision in the Warm-up.
- items.csv, s02-P35c: its stem prints 5 + 12 = 17 and 17 − 5 = 12, and that is the answer to s02-P35r (Kai, 5 cars, now 17), which is on the same student page. Suggested change: P35c stem "19 − 14 = 5 and 5 + 14 = 19. Ring each 14.", answer "Both 14s ringed; they went in the box.", compute 19-5, value 14. If taken, put the plan line back to its original pair.
For the layer above: s02.md field 6, register rows C and F, give "7 + __ = 12, wrong 12 right 5" and "4 = 1 - 3 / 4 = 7 - 3". errors.csv (stretch 2) and this section use "7 + □ = 17: wrong 17, right 10" and "15 = □ - 2: wrong 13, right 17". Change the s02 examples to the errors.csv ones, or the reverse, so the two agree.
For the layers below: day faults are in /tmp/m1/r/days-2.4.md. In short: day 34 had no label set for each child; day 35's On your own put the teacher reading asks while running small groups and handed out no materials; on day 35, s02-P35c gives away s02-P35r. All three are fixed in the days.
Checked / not checked:
- Checked: plan fields 1 to 11 against s02.md and the days.csv rows; every Q, N and exit stem, key and wrong-answer letter against items.csv and wrongs.csv; error table against errors.csv; picture counts in every SVG; safety; minutes of each day block (60 each, in the day shape).
- Not checked: the blind solve of every item (the key read does that); key-assessment.md beyond finding that its Q and N entries are there; the lines on other units' gates; the u01-3 claim-card reference in field 8.
The read found 2 FIRM. Fixed and re-checked:
1. u02-4.md:133: the day 35 third card pair now matches s02-P35c.
2. picture-game.md:7: the teacher_note now says each child alone in On your own, then Partners explain.
daycheck.py after fixes: clean (no FAIL lines; NOTEs only, on student-page order for days 33 and 35)
