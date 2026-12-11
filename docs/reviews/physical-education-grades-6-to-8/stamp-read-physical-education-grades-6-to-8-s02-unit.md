STATUS: FAIL
Line: unit physical-education-grades-6-to-8 2

The cold read found a starter plan. Its 11 day rows matched days.csv, but its instructional and assessment fields were largely empty. The unit file now supplies the missing work for section 2.1 and passes the mechanical checker. A fresh rendering still gives the teacher three instructions or facts that contradict the green scope and day rows. The locations marked “original” refer to the starter. Rendered locations identify the field and its source row.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv:25 / rendered s02.md field 4 | FIRM | Retrieval day | The rendered table calls day 24 a retrieval day for g5-fitt, g4-pulse-body, g5-tech and g5-food-drink. Day 24 has an empty retrieves cell. Its note explains why unit 3 retrieves the pulse row on day 25. The scope reserves all of day 24 for response. | Derive current-day retrieval from the retrieves cell. Exclude prior-use explanations and next-unit references. Keep FITT on day 15, the rules review on day 22 and pulse retrieval on day 25. Open. |
| days.csv:24 / rendered s02.md field 5 | FIRM | Assessment time | The generated direction budgets eight minutes for the items across four codes. Only the knowledge task gets eight minutes. The frame gives six groups about four minutes each for the physical rotation, already 24 minutes. | Limit the generated eight-minute instruction to the knowledge task. Show the separate rotation and the conduct mark carried from day 22. Open. |
| days.csv:15 / rendered s02.md field 8 | FIRM | Supplies | The rendered field says the columns, notes and goals name no supplies. Every unit day note names tape ladders and activity sort cards. | List those two supplies from the day notes, with the digital tool entry left empty. Open. |
| s02.md:70, 78 (original) | FIRM | Safety and access | The safety and supplies fields offered no runnable hard-floor or limited-space alternative, injury role, private pulse procedure or source trail for the power-jump watch. | Added surface checks, deferral of unsafe jumps, grounded and seated roles, a weather plan, privacy controls, usable supplies and the named pre-use safety and sensitivity reads. |
| s02.md:10 (original) | FIRM | Skill progression | The plan did not tell the teacher how to introduce the drills, watch first tries and the baseline, vary the conditions, or withdraw the card before the check. Field 2 omitted the conduct review code. | Added the day 14 hook, watched first tries, the day 16 landing baseline, partner practice, day 22 withdrawal and conduct review, and the unaided day 23 demonstration. |
| s02.md:43 (original) | FIRM | End-of-unit assessment | Each day 23 item cell was a placeholder. There was no sort to take, stretch task to judge, landing guide or executable schedule for 30. | Wrote the section-owned prompts, ten sort cases, keys, wrong examples and cue guide. Separated the eight-minute written task from six four-minute rotations and the prior conduct observation. |
| s02.md:52 (original) | FIRM | Daily evidence | No teaching day had a specified exit or a practice task against which to check it. | Supplied the nine-row goal map and one fresh prompt, look-for and two example responses per day in the merged unit file. |
| s02.md:58, 66 (original) | FIRM | Marking and response | The respond day specified no errors, marking rule or new task for a missed cue. | Added seven distinct errors with repairs, compared each child's two landing marks, and allocated the full day 24 period to response. |
| s02.md:1, 21 (original) | FIRM | Identity and handoffs | “Unit 2” stood in for the scope title. No written handoff told the teacher what to retrieve or what the mid-year check samples. | Restored “Fitness parts and the warm-up” and placed the incoming cues, later retrieval, mid-year drill and sort, and grade 7 uses. |
| s02.md:35 (original) | FIRM | Retrieval evidence | The actual day 15 FITT and pulse prompt and the response to a miss were empty. The written field offered no way to retrieve the day 22 safe-space rule. | Supplied a FITT case, a private pulse demonstration, on-the-spot repairs and the day 22 safe-start prompt. |
| s02.md:74 (original) | FIRM | Family note | Both language versions required by PE field 9 were absent. | Added a short home active break in English and Spanish. |

Counts: 11 FIRM, 0 SOFT.

For the layer above: Correct the shared plan-facts rendering against the existing day rows. Field 4 should schedule no retrieval on day 24. Field 5 should say “Eight minutes for knowledge, 24 minutes for the skill rotation. Close the day 22 conduct mark.” Field 8 should list “flat tape ladders, activity sort cards.” The scope and CSV already supply these facts.

For the layers below: none.

Checked:

- Read s02.md in full and with plan_facts.py, the applicable frame and scope, all unit 2 CSV rows, progression rows and handoffs, and the four named standards. Applied the PE standard, approach, lens and shared unit fields. No band DEFAULTS.md was present.
- Verified days 14 to 24, school days 22 to 37, one section and the 3/3/3/1/1 day-kind totals. All six printed columns on all 11 day rows match the CSV word for word, including its short-path and safety notes.
- Traced the baseline on day 16, support withdrawal and conduct on day 22, the check on day 23, and response on day 24. Verified the day 25 handoff, mid-year sampling and short-path practice.
- Checked item ownership, prior instruction, new cases, keys, examples, no-contact spacing, the required surface, wet-weather and bare-room options, private information, and injury adaptations. Reviewed safety guidance as presented in the course sources. The original hazard guides await the named safety read.
- Checked the day 23 arithmetic for 30 students: 8 + 5 + 24 + 3 + 1 + 4 = 45 minutes. Five 35-second turns take 175 seconds of a four-minute group rotation, leaving 65 seconds for transitions or another look.
- Initial unitplan.py diagnostics for s02.md identified writer placeholders, the missing ~SHAPE.S3.8.7 reference, Spanish note and goal map. The final check printed “PASS docs/courses/physical-education-grades-6-to-8/s02.md” and no unit 2 section-file diagnostic. Re-rendering confirmed the three open discrepancies.

Not checked: section plans, days, items.

The read found 11 FIRM. Fixed in the unit plan and re-checked:

1. Fields 8 and 10 and the supports in the merged file now give safety controls, access options and source checks.
2. Field 2 now teaches and withdraws the cues before the end check.
3. Field 5 now gives a complete, timed assessment with answers and evidence for each mark.
4. Field 5 and U3 now pair each teaching day with a fresh exit.
5. Fields 6 and 7 now connect each missed cue to private marking and a day 24 repair.
6. The title and field 3 now identify the unit and its handoffs.
7. Field 4 now gives the actual retrieval prompts and repairs.
8. Field 9 now gives both family-note versions.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-6-to-8:2": {"docs/courses/physical-education-grades-6-to-8/s02.md": "7b70b8cd7cd034bf"}} -->
