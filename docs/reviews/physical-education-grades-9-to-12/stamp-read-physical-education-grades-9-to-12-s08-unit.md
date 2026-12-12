STATUS: PASS
Line: unit physical-education-grades-9-to-12 08

I read s08.md in full with plan_facts.py, the PE guidance, course defaults, frame, scope and sequence, day rows, named indicators and progression links. As found, the starter failed. Its day list matched, but 35 writer placeholders left eight required parts unusable. The findings use original file lines. All eight were fixed in s08.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:10-17 | FIRM | Skill sequence | No taught or observed cue connects day 92 to the check. | Model tall posture, watch solo tries, change pace and space, practice with a partner, withdraw the card on day 103 and observe the same cue in the session. |
| s08.md:21-22 | FIRM | Handoffs | The plan never places the incoming cues or the required later uses. | Carry day 91's missed cue, distinguish recent and older skills and place the choice, case, log and elective returns by day. |
| s08.md:30-44 | FIRM | Readiness | The day 91 slot has no items or keys and day 93 has no retrieval task to run. | Give five minutes each to recovery and tool judgment, repair both within ten moving minutes and retrieve zones, principles and health steps on day 93. |
| s08.md:48-71 | FIRM | Assessment | Both check tables are empty of tasks, evidence and keys. Neither the product nor the group swap can be scored. | Assign the two rotations and seven items to 8.1, add cases, samples, look-fors, revision dates, private marking and a single conduct mark. |
| s08.md:73 | FIRM | Goal map | All twelve teaching days lack mapped exit evidence. | Pair each goal with a fresh exit of the matching kind and different practice. |
| s08.md:79-88 | FIRM | Response | No error has a repair and the day 106 allocation is missing. | Route errors A through I from teacher marks, separate marking time and reserve the last ten minutes for Unit 9. |
| s08.md:92,100-102 | FIRM | Safety and access | No usable room fallback, training safeguards, adaptations or sources for health claims. | Provide standing and seated versions, equipment and weather checks, medical and privacy limits, a hand tally and named sources and pending safety checks. |
| s08.md:96 | FIRM | Family note | Neither language required by PE field 9 is present. | Supply English and Spanish summaries with a home movement break and private log. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: none

For the layers below: none

Checked:
- All 15 printed rows match days.csv exactly. Section 8.1 has 4 understanding, 2 fluency, 6 application, 2 check and 1 respond day. No separate supply, safety or tool columns exist. I checked the notes.
- Checked the four skills, one-hop links, five owned indicators, carried conduct, readiness codes, health and SEL links, short paths and course checks. The rotation note describes both days. Day 105 reverses day 104 as its goal requires.
- Day 92 fits six groups times three minutes. Each check uses 4 + 2 + 5 + 18 + 15 + 1 = 45 minutes. Three groups of five take 3 × 5 = 15 minutes while the other 15 use 2 + 2 + 2 + 5 + 4 = 15. Both groups get 23 common moderate minutes. The short version gives writers 18 of 35. Day 106 uses 35 + 10 = 45.
- Checked recovery signs against [the National Library of Medicine](https://medlineplus.gov/ency/patientinstructions/000807.htm) and possible activity benefits against [CDC guidance](https://www.cdc.gov/physical-activity-basics/benefits/index.html). Specialist safety and sensitivity reads remain pending.
- Initial unitplan.py check reported s08.md:32-35,38 plus 30 more writer lines, s08.md:145 missing Spanish and a missing goal map. Final output was PASS docs/courses/physical-education-grades-9-to-12/s08.md. No u08 section lines appeared.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:
1. Lines 6-17 give the question, modeled cue, practice, withdrawal and limits.
2. Lines 19-23 give the seams and returns.
3. Lines 25-43 give both keyed readiness items, repairs and retrieval.
4. Lines 45-85 give the assessment schedule, evidence, item guide and access.
5. Lines 87-102 map days 92 through 103.
6. Lines 104-126 link marking, errors, response and next readiness.
7. Lines 128-134 and 144-148 give safe versions, equipment, sources and outstanding checks.
8. Lines 136-142 give the bilingual family summary and adult choice.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-9-to-12:8": {"docs/courses/physical-education-grades-9-to-12/s08.md": "f2856521dc3196b4"}} -->
