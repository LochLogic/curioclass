STATUS: FAIL
Line: unit social-and-emotional-learning-grades-9-to-12 14

Read cold: docs/courses/social-and-emotional-learning-grades-9-to-12/s14.md in full, with its facts from plan_facts.py. I judged it against the frame's unit 14 row and the lines that name it (sensitivity reads, the health and PE seams, Library), the scope's unit 14 section and course-level checks, days.csv days 139 to 149, the sel.csv g10 and g11 rows for SM4, SM5, SM3, SA7, SA8, SM2, SM1 and SA3, SEL STANDARD, APPROACH, the lens, UNIT-PLAN.md, DEFAULTS.md and the AGENTS.md read rules. Verdict as found: one FIRM. Item 6 (SM2) used the same three settings as the day 142 worked model: before exams, before shifts, before games. It also used the same lost long break and the same "missed breaks on game days" review, so the model's tools copied word for word would pass (UNIT-PLAN rule 4). Fixed in the plan. Everything else matches the layers above, the minutes fit, and the safety and disclosure controls are complete.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s14.md:98, 100, 107 | FIRM | check reuses the worked example (rule 4) | Item 6's case gives Val the model's settings (exams, shifts, team games) and the model's review ("missed breaks on game days"). The meets sample is the day 142 model's tool list (pause before exams, breathing before shifts, seated stretch before games, counting as backup). A remembered answer passes. | Fixed: Val's settings are now class presentations, the crowded bus ride home with the sibling and swim meets. The fold reads "missed rest breaks on meet days". The meets and miss samples are rewritten for those settings. |
| s14.md:150 | SOFT | no slack | The once-a-week merged Application hears 15 pairs x 120 s = 30 minutes in a 30-minute block, with no spare time. | Use 110 s a pair (27.5 minutes) or name written turns for the last pair. |
| s14.md:83 | SOFT | echo of the model | Item 2's ending (judges give comments only to entrants who bring drawings) repeats the model's move ("Can I see the comments?"). Card C does the same ("only those present hear the tips"). | Give item 2 an ending that rewards a different kept action. |
| s14.md:137 | SOFT | passable by elimination | The 140 exit has only two options (print or the movie), so the cut is given. | Add a third commitment so the student has to choose which one to cut. |
| s14.md:138 | SOFT | two skills in one ask | The 141 slip asks for SM4 and SM5 in one plan. | Split it, or keep it and say the exit samples both. |
| s14.md:109 | SOFT | tight minutes | The 148 page gives 4 minutes for each of three full plans in phrases. Item 6 lists six parts. It fits for eleventh graders in phrases, but it is tight. | State that the plans may be written in phrases or arrows (already said), and let item 6's backup be one word. |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (no unitplan.py lines name u14-*.md). The section plan u14-2 or u14-3, and any day page that prints item 6, must use the new Val settings.

Checked:
- Header counts (3, 3, 3, 1, 1 = 11) and section days against days.csv; day list matches (unitplan.py PASS).
- Codes per day; assessed days 147 (end: SA3, SM1) and 148 (Check: SM4, SM5, SM2, SM1) covered by items 1 to 6; Respond 149.
- Retrieval openings on 139, 142 and 145 against the retrieves column and the g10 rows (units 11, 12, 8 correct); PE g10-rest retrieved on 142 with a fallback; 1 + 3 + 1 = 5 minutes.
- Comes back: 150, 158 and 159 (SM4 sampled), 197, 203, 206, 209 and 246 confirmed; core link ela:e11-research after the unit.
- Skill arc: models on 139, 142 and 145; pairs hold the card on 140, 143 and 146; card withdrawn on 141, 144 and 147. Goal steps, coping plan (five steps, three settings, backup, review date) and feelings faces match STANDARD section 7 and the frame. AASL V.D.1 and V.D.2 ride with SM3 and SA8.
- Items and exits: one ask each, fresh invented cases, look-fors, two samples, error letters. SA7 is private and verified for steps only. SA8 is never belief alone.
- Minutes: 147 (5 + 2 + 28 + 5; 11 pairs x 130 s = 23 min 50 s of 28), 148 (5 + 10 + 20 + 5; 4 pairs = 8 min 40 s of 10; page 4 + 12 + 4), 149 (40), teaching days (5 + 28 + 5 + 2), 30-minute periods (9 x 130 s = 19.5 of 20; 4 pairs into 149's 10; 2 pairs written), once a week (five sessions, matches the scope). No fold-in falls in this unit (scope).
- Safety: invented cases, no clinical words, secular body tools with "stop at discomfort", the health units named (grade 9 units 7, 12, 19, 20, 21), complete disclosure steps (next adult, reporting, counselor, hotline and 988 by purpose).
- APPROACH fields: before you teach, carry-out cue, the family's busiest month activity, EN and ES note with the SM1 to SM5, SA3, SA7 and SA8 leave-out ids, error register, response allocation, fidelity checklist, sources with no effect claim and the C16 line.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s14.md field 5, The Weaving Certificate case, its fold and item 6's meets and miss: Val's three settings changed from exams, shifts and games to presentations, the bus ride home and swim meets, so item 6 no longer reuses the day 142 model.
unitplan.py check: 0 failures on s14.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-9-to-12:14": {"docs/courses/social-and-emotional-learning-grades-9-to-12/s14.md": "d23ae51f3f4814bc"}} -->
