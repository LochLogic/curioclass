STATUS: FAIL
Line: unit social-and-emotional-learning-grades-k-to-2 6

Read docs/courses/social-and-emotional-learning-grades-k-to-2/s06.md in full with plan_facts.py, against the frame's unit 6 row and every line naming the unit, the scope's unit 6 section and course-level checks, days.csv days 51 to 64, the eight kindergarten progression rows (and their grade 1 return days), CASEL codes, APPROACH, the lens, UNIT-PLAN and AGENTS read rules (no DEFAULTS.md exists, and the plan claims none). As found, the plan was sound on day span, sections, kinds, retrieval rows, skill arc, the tally limit of ten, safety, timing and the APPROACH fields. It had one FIRM: items 1 (SM4) and 2 (RD7) were scored as whole-class end-of-unit items on day 62, the observe day. The frame takes the page in the Check session, and days.csv puts only the stop-think-choose watched rehearsal on day 62. Day 62 is also the day the model is withdrawn. This is fixed. The verdict as found was FAIL. After the fix, it is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:42 | FIRM | assessed days vs frame | Items 1 and 2 are taken by the whole class as end-of-unit items on day 62 (Application, `observe`). The frame says the page is taken in the Check session, and days.csv day 62 marks only the RD4 rehearsal. | Done: items 1 and 2 are now day 62's exit evidence on the class sheet, with feedback before day 63 and not end-of-unit scores. Items 11 and 10 score SM4 and RD7 on day 63, and the k-sm-set-goal row checks "the goal and the step", which is item 11. Nothing tests less. |
| s06.md:61 | SOFT | reuse (rule 4) | Item 9 (Kit pulls the chalk tub to its lap) reuses the story of day 57's modeled contrast (a puppet keeping the marker tray), with a new object only. The meets sample also names Luz, who is not in the stem. | Use a different unshared-choice story (for example taking the only cushion during story time), and name both puppets in the stem. |
| s06.md:60 | SOFT | key | Item 8 "Tell the result of the vote": after day 59's agreed tiebreaker, "play both games in turn" is a fair answer the key does not list. | Ask "Which has more, or is it the same number?" or accept the tiebreaker after "the same number". |
| s06.md:57 | SOFT | goal fit | Item 5 is recognize ("mark the moment"), while the progression row has the child say which went better and why. days.csv's "which character thought first" supports it. | Optionally add "and say why it went better" as a spoken follow-up. |
| s06.md:98 | SOFT | mechanical facts | "Respond days" and "Day length" facts are written as prose in field 7 rather than rendered from data. | Drop the two lines or render them from data. |
| s06.md:126 | SOFT | sources | Field 10 has no explicit "no claim of effect" line. | Add "No claim of effect is made." |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none
For the layers below: Section plans u06-*.md were not opened. They should treat items 1 and 2 as day 62 exit evidence, not as end-of-unit scores.

Checked:
- Header days 53 to 64, school days 133 to 160, weeks 27 to 32, sections and days, kinds (U3 F4 A3 C1 R1); the day list against days.csv (checker).
- Goals, skills and codes per day; retrieval rows (53 calm-down plus fair rules, 54/57, 55 i-can-try, 60 stay-on-task) against `retrieves`; the conditional health/PE SM4 handoff; the leave-out bridge (10+7+3).
- Skill arc: models on 53/57/60, pairs in Fluency, withdrawn on Application days 56/59/62.
- Items 1 to 11: look-fors, meets and miss with letters; taught before assessed; day 63 page has one prompt per sub-skill (8); the tally is at most ten per choice; votes count pictures.
- Timing: day 62 4+3+10+3 with 12 x 45 s + 1; day 63 4+3+10+3 with 8 x 75 s; day 64 4+3+10+3; marking 30 x 90 s = 45 min; short path (4+2+12+2, 4+10+4+2) and fold-in (day 55 into 56).
- Sensitivity: everyday class choices, the teacher voices any unkind line, invented characters, Ghana listed as the place used. Disclosure route before day 53. Health owns health topics. Two-person results are left to unit 9.
- Field 3 returns (81/82, 83 to 88, 111 to 113, 121 to 126, bridges 76/83/111/118) against days.csv; family note EN/ES with leave-out ids; cue; fidelity; self-check; cost.
- unitplan.py check: PASS on s06.md.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s06.md:42, field 5: items 1 and 2 are now day 62's exit evidence, not end-of-unit scores. The page stays in the Check session (items 4 to 11), and item 3's rehearsal spans days 62 and 63.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:6": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s06.md": "0725fe571202a0f7"}} -->
