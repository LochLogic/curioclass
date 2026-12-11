STATUS: PASS
Line: unit physical-education-grades-3-to-5 1

Read cold: docs/courses/physical-education-grades-3-to-5/s01.md in full with its facts from plan_facts.py, against the frame row and every frame line naming unit 1 (seams, models carried, readiness, cross-subject health rows, safety), the scope's unit 1 section, the shorter path and the course-level checks, days.csv days 1 to 11, the progression rows g3-warm-cool, g3-safe-movement and g3-stay-safe-own with one hop back to g2-stretch-why, g2-chase-flee, g2-show-ideas and g2-rules-fair, the three SHAPE ids in shape-pe-2024.txt, and the PE approach, lens, standard and UNIT-PLAN.md. No DEFAULTS.md exists for the course and the plan makes no defaults or lens claim. The day list matches days.csv; retrieval days 1, 2 and 5 match the `retrieves` column; check days 9 and 10 and respond day 11 match; the cue card goes away on day 8 before the check; every check part is taught first; every teacher-judged item has look-fors and a meets and a miss sample; the check and respond day arithmetic sums to 35 (day 9: 2 + 5 + 24 + 3 + 1; day 10: 2 + 4 + 9 + 8 + 8 + 3 + 1; day 11: 2 + 5 + 23 + 3 + 2; visit math 5 x 40 s + 40 s = 4 min, 5 x 25 s + 55 s = 3 min). Safety controls (tag light touch on shoulder or back, no one out, jump task and rejoin, one direction first, static stretch after warm-up, no bouncing, water and shade, the one water line) match the frame. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:51 | SOFT | new case | Item 3 pictures a dance, the same activity type the day 3 sort used (a run, a throwing day, a dance), so half the knowledge task is a near-repeat of practice. | Replace "dancing with side steps" with an activity the unit has not used (for example a jump-rope round) and rewrite the two sample answers to match. |
| s01.md:51-52 | SOFT | content | Tossing a scarf into a basket is so light that asking for a cool-down after it implies every activity needs one, while the standard asks when one is needed. | Picture a brisker second activity, or accept "little or none needed" with a reason as a meets answer. |
| s01.md:26 | SOFT | where it sits | "Comes back" omits the grade 3 mid-year check (days 43 and 44), which samples S2.5.1, S3.5.4 and S2.5.11. | Add "The mid-year check samples the turn and conduct on day 43 and the warm-up and cool-down on day 44." |
| s01.md:92 | SOFT | supplies | "Borrow cones and pinnies" without the frame's buy (30 pinnies, about $35, reused across the band). | Add "or buy 30 pinnies (about $35, reused across the band)". |
| s01.md:3 | SOFT | header | Field 1 gives no days by kind. | Add "Understanding 4, fluency 3, application 1, check 2, respond 1." |
| s01.md:88 | SOFT | supports | "At home an adult watches the retry" assumes an adult at home. | Make it "Where a family can, an adult watches the retry at home." |
| s01.md:40, 47 | SOFT | time | No 25-minute version for the two check days; day 9's 24 minutes of visits cannot fit a 25-minute period (the scope's shorter-period rule names one-check-day units only). | Add a 25-minute line, for example 2 + 2 + 16 (four visits) + 2 + 1 + the last two groups moved to day 10. |

Counts: 0 FIRM, 7 SOFT.

For the layer above: none required. Note for the progression owner: g3-warm-cool lists "dynamic; static" in `words` while the frame row puts "dynamic and static stretch types by name" out until grade 6; suggest dropping "dynamic; static" from the row's words, or the frame saying they are heard, not taught.
For the layers below: none (no section plans exist for unit 1). Generator note: plan_facts.py renders the field 5 "Time: 35 minutes a day" skel line twice.

Checked:
- Day list, kinds, codes, assessed days and retrieval days against days.csv.
- Frame row 1: cues, settings, check tasks, candidate (day 7, 15 minutes = 3 + 10 + 2), out-of-scope stretch types, tools, safety and cost.
- Scope unit 1 arc, shorter path (days 4, 6, 7 dropped, folded into day 8) and the health seams.
- Skill arc: solo turns and stations, changing tag (day 7), cue card withdrawn day 8, baseline day 2 and repeat on check.
- Items: one ask each, look-fors and two samples, error letters filed by their text, rule 5 coverage of all three ids.
- Time arithmetic on days 7, 9, 10, 11 and the marking tallies.
- APPROACH fields: standards in own words, cues, setting, grade outcomes, knowledge and conduct tasks, baseline and growth, words and frame, injury role, wet day and low-equipment path, family note in English and Spanish, sources with "from memory" marks.
- unitplan.py check: PASS on s01.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:1": {"docs/courses/physical-education-grades-3-to-5/s01.md": "8875521b457939f3"}} -->
