STATUS: FAIL
Line: unit physical-education-grades-6-to-8 1

I read s01.md in full with its generated facts (plan_facts.py). I judged it against the frame's unit 1 row and the lines that name unit 1 (readiness, carried models, seams, devices), the scope's unit 1 section, the shorter paths and the mid-year check, the days.csv rows for days 1 to 13 and the progression rows g6-analyze-skill, g6-throw-roll-form and g6-rules-safe, with one hop along assumes and hands_on. The day list matches days.csv word for word, and so do the kinds (3 understanding, 4 fluency, 3 application, 2 check, 1 respond). The readiness check is on day 1, and its minutes add up: 4 + 5 + 23 + 3 + 10 = 45. The retrieval on day 2 matches. The check days hold the four forms marked apart, the knowledge task and one conduct mark, and they fit their minutes: day 11 is 3 + 5 + 24 + 5 + 5 + 3, day 12 is 4 + 5 + 24 + 8 + 4, and the rotation is 6 x 4 = 24. The cue card goes away on day 9, before the check, and the safety controls are complete. The read found one FIRM: "Comes back" said skill analysis returns in unit 2 on day 14, the fitness-parts sort day. Skill analysis is in fact used from day 16, the skill-related technique day. I fixed it. The verdict as found was FAIL on that one fact. After the fix it is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:27 | FIRM | wrong fact vs days.csv | "Skill analysis returns with fitness movements (unit 2, day 14)": day 14 is the fitness-parts sort. Skill-related technique and analysis start on day 16. | "(unit 2, day 16)" (done) |
| s01.md:104 vs s01.md:70 | SOFT | clarity | Field 7's opposite-foot step count (two sends: met, partly, not yet) and field 5's form mark (all look-fors on drill and game, plus 3 of 5 hits) both say "met". A teacher could take them for one mark. | Name the step count as the baseline-cue growth mark, kept apart from the form mark. |
| s01.md:112 | SOFT | layers above | "Tools: None" while days.csv day 3 and the frame name an optional skill clip on the teacher's device. The plan replaces the clip with a live demonstration, which is allowed, but it should say the clip is optional (light, show why) or dropped on purpose. | "Tools: an optional skill clip on the teacher's device (light), day 3, show why; the paper path uses the cue picture." |
| s01.md:27 | SOFT | completeness | "Comes back" leaves out the grade 6 mid-year check (days 49 and 50: two throwing forms, part to fix, rules and equipment) and team talk in unit 4 (day 39). | Add "the mid-year check (days 49 and 50)" and "unit 4 (day 39)". |
| s01.md:48 | SOFT | time | Day 10 has six five-minute visits (30) on top of set-up 4, warm-up 5, retries 2 and cool-down 3, which leaves about 1 minute for closure. This is tight. | Section plan: use 4.5-minute visits or count the pair retries as closure. |
| s01.md:61, 66 | SOFT | one ask | The knowledge item asks to label phases, name the phase to fix and give its cue. The S3.8.7 item asks about four scenes. All are teacher judged and fit the goal, but each holds several asks. | Keep them, or split the S3.8.7 naming into two short prompts. |
| s01.md:54 | SOFT | time | On check days, five sends in 48-second rounds per group of five is tight for watching the step, the hips and the finish. | Section plan: stagger lanes so each send is about 8 seconds. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: the day 10 minutes (about 1 minute left for closure) and the timing of check-day sends go to u01-1 and the days.

Checked:
- Day list, kinds, codes, assessed, readiness and retrieval days against days.csv, the frame and the scope.
- The skill arc: the teacher watches first tries on days 2 and 3, drills on days 4, 5, 7 and 9, games on days 6, 8 and 10, the card withdrawn on day 9, and the check on days 11 and 12.
- Check items: the left- and right-handed foot facts, the samples and the error letters, the 3-of-5 rule, conduct marked once, and the baseline cue repeated.
- Minutes on days 1, 11, 12 and 13, and at least half the lesson at moderate to vigorous activity.
- Safety: one direction, buffers, fetch signal, no human targets, heat, lightning, water on dry land, medical needs, body talk, changing.
- APPROACH unit fields 2, 5, 7, 8, 9 and 10, including the low-equipment and wet-weather versions.
- Standards ids against shape-pe-2024.txt. unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s01.md field 3 "Comes back": unit 2 day 14 changed to day 16.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:1": {"docs/courses/physical-education-grades-6-to-8/s01.md": "a99e88e039ee94c2"}} -->
