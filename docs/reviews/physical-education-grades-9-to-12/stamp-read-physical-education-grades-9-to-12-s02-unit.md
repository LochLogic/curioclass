STATUS: PASS
Line: unit physical-education-grades-9-to-12 2

I read s02.md in full, both as written and with plan_facts.py, against the grade 9 course records and PE guidance. As found it failed. The file was a starter with 25 writer placeholders, a correct day list and no usable assessment or complete teaching sequence. The table uses original file lines. I completed the missing work in the single-section plan and rechecked it as a contributor.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:78-88 | FIRM | Safety | The starter leaves resistance setup, peer boundaries, adaptations and hazard sources unwritten. The day notes alone do not establish how to run a row safely. | Require teacher station and anchor checks, discard worn bands, keep people clear of recoil and use the standing or equipment-free path when needed. Supply medical alternatives, home limits, family guidance and sources. |
| s02.md:10-22 | FIRM | Skill ladder | There is no model, observed first attempt, cue guide or withdrawal point for five exercises. | Model on days 14, 15 and 17, watch individuals before pairs, compare squat form with day 14, change conditions in a partner routine and withdraw cards before day 21 closure. |
| s02.md:35 | FIRM | Retrieval | Day 15 names prior learning but gives no way to observe or repair it. | Have each partner lead a familiar circuit and adjust a FITT choice by effort. Model a missed step and retry before stations. |
| s02.md:39-57 | FIRM | Assessment | All six code rows lack tasks or keys. Without a practice record on the short path, neither conduct behavior can be marked as specified. | Supply five form observations, an unseen alignment case per day and two distinct conduct criteria with samples. Use day 19 observations, or day 20 when 19 is dropped. Swap halves on day 23. |
| s02.md:59 | FIRM | Daily evidence | No goal map or exits connect the eight teaching days to the check in this merged plan. | Supply a distinct practice and transfer exit for days 14 to 21 with the matching cue, examples and error. |
| s02.md:65-74 | FIRM | Response | The empty register and allocation leave no route from a missed cue to day 24 practice. | Link A through I to repairs, budget marking separately and reserve the last ten minutes for unit 3. |

Counts: 6 FIRM, 0 SOFT.

For the layer above: In days.csv day 23 replace the first sentence of the note with “Groups 4 to 6 do the skill task, watched about five minutes a group, while groups 1 to 3 write the knowledge task.” The repeated rotation description starts with day 22. The day 23 goal and scope line 9 already specify the swap, so this clarification does not block the unit.
For the layers below: none

Checked:
- PE STANDARD, lens, APPROACH, UNIT-PLAN, DEFAULTS and the two read rules. Matched frame, scope, progression rows 161 and 169 and their immediate handoffs, plus SHAPE.S1.12.6, SHAPE.S3.12.3 and SHAPE.S3.12.4.
- Confirmed all 11 day rows verbatim by CSV comparison, section 2.1 throughout, kinds 3/3/2/2/1, retrieval 15, checks 22 and 23, response and outgoing readiness 24. Checked SEL timing, short paths and grade 9 check windows.
- Checked form, breathing, control, conduct, adaptations, privacy, weather, surfaces, dry-land limits and band guidance cited in field 10. No cultural activity or water task. The pre-release safety and sensitivity reads remain separate.
- Baseline takes 6 groups of 5 at 1 minute each. Conduct takes 15 pairs at 1 minute each within 25. Each check day uses 3 groups of 5 at 5 minutes each. Five exercises each take 20 seconds for setup and reset plus 5 turns of 8 seconds. Writing runs in parallel. Equipment, opening, warm-up, focus, cool-down and closure total 4 + 4 + 6 + 25 + 3 + 3 = 45. Day 24 uses 4 + 4 + 6 + 16 + 3 + 2 + 10 = 45. Moderate activity target is 23 minutes.
- Initial unitplan.py check reported s02.md rendered lines 29, 30, 31, 32 and 35 with TODO(writer), line 36 summarizing 20 more, line 126 missing Spanish, FAIL s02.md (7) and FAIL exit-kind for the missing goal map. Final output was PASS docs/courses/physical-education-grades-9-to-12/s02.md. No u02 section lines.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:
1. Fields 8 to 10 and U9 to U11 specify equipment, alternatives, family communication and safety references.
2. Fields 2 and 3 and U5 to U8 establish the modeled progression, handoffs and withdrawal.
3. Field 4 supplies day 15 retrieval and a retry.
4. Field 5 and U6 give both check days, teacher criteria, cases and conduct coverage.
5. Field 5 and U3 map eight exits to practice and cues.
6. Fields 6 and 7 and U4 route the marks to timed repairs.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-9-to-12:2":{"docs/courses/physical-education-grades-9-to-12/s02.md":"0b0aaa8329d2b4cb"}} -->
