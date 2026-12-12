STATUS: FAIL
Line: unit social-and-emotional-learning-grades-9-to-12 10

I read s10.md in full with its facts from data (plan_facts.py). I judged it against the frame's unit 10 row, the Grade 10 year-end check row and the Sensitivity, Disclosure and Leave-out bullets; the scope's unit 10 section; days.csv days 96 to 106 and 127; and the six g10 progression rows with their g9 assumes and g11 hands_on. I also read the health 9 to 12 unit titles and the health APPROACH disclosure steps. As found, the plan matches the layers above. The day span is 96 to 106 with the Check on 105 and the Respond on 106. The sections are 10.1 to 10.3 (10.3 holds 102 to 106). The Check covers RS6 and RS2 on an unseen refusal page plus the card rehearsal. The I-statement, the second push and the refusal options match STANDARD section 7 word for word. The teacher or a card plays all pressure and the mocked classmate, and every minute budget sums to 40. Day 104 takes 12 pairs in 26 minutes, and the day 105 split of 5/10/20/5 matches days.csv. The Application products on days 101 and 104 get written feedback and are revised on a later day. One FIRM: field 3 claimed that unit 11 uses limits on day 107, but neither days.csv nor the progression has that return. It is now fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:44 | FIRM | claim not in data | "Unit 11 uses limits on day 107": day 107 retrieves g9-rel-teamwork, g9-sm-plan-and-tidy and g9-sm-set-goal, and no unit 11 day names a limit or refusal. | Delete the sentence and keep "Day 127, the year-end check, samples refusal." (done) |
| s10.md:59 | SOFT | readiness | The conditional two-grade-gap check takes the last ten minutes of day 95, the mid-year Respond, which s09 budgets fully. The frame's grade 10 to 12 fallback places no check. | Fold the one-step check into day 96's ten-minute bridge. |
| s10.md:48 | SOFT | time | Retrieval gives each partner 90 seconds for two multi-part prompts (a five-part limit plus a refusal plan). | Cut each prompt to one ask. |
| s10.md:76 | SOFT | item | Items 1 and 2 ask many parts each (one ask per item is the ideal). | Accept as plan pages, or split the verdict onto the reveal slip. |
| s10.md:63 | SOFT | evidence | Days 101 and 104 are used as evidence points, while days.csv marks only 104 as `end`. This is consistent with UNIT-PLAN's feedback-and-revise rule but not named by the scope. | None needed in the plan. Days below could note it. |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none
For the layers below: Section plans u10-1 to u10-3 should keep the private-turn flap rule and the health unit titles. In the generated field 5, plan_facts prints two "Time" skel lines, one reading "(5 minutes, 40-minute)", which is a tooling matter.

Checked:
- Day list against days.csv (unitplan.py PASS), kinds, codes, assess (104 and 105 end) and retrieves (96, 99, 102).
- The Check content and minutes against the day 105 note, and the year-end sample (RS6) on day 127.
- The skill arc (shown 96/99/102, pairs 97/100/103, withdrawn 98/101/104) and the shared cards against STANDARD section 7.
- Every exit and item for its goal, look-fors, meets and miss samples and error letter, and the A to H register against at most four groups.
- Rehearsal capacity (45 s per student, 30 s per pair) and the day 104 and 105 arithmetic.
- Health boundaries (units 10, 12, 19, 20 and 21 titles checked), the disclosure steps with the hotline and 988 by purpose, and role-play safety.
- The family note in English and Spanish with the leave-out ids and the 18-or-over line, the sources table and the no-effect claim.
- Comes back days 127, 129, 150, 163, 171 and 188 against the days.csv retrieves.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s10.md:44 (field 3, Comes back): removed the unsupported "Unit 11 uses limits on day 107" and reworded the next sentence to "Day 127, the year-end check, samples refusal."
unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-9-to-12:10": {"docs/courses/social-and-emotional-learning-grades-9-to-12/s10.md": "81a4c41a7ff15c09"}} -->
