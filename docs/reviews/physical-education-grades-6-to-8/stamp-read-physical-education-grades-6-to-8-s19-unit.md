STATUS: PASS
Line: unit physical-education-grades-6-to-8 19

I read s19.md in full with plan_facts.py, the frame, scope and sequence, all 12 day rows, the two progression rows and their handoffs, the eight named indicator entries and the shared PE and unit guidance. As found, FAIL. The file was a starter with 26 writer placeholders. The day list matched, but the single section had no runnable instruction, safety layout or assessment. Locations below refer to the original file.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s19.md:79 | FIRM | Safety | The stock equipment note alone leaves the runner, swing, throw and retrieval paths unresolved. | Separate the runner and receiver, restrict swings to cleared circles, use one-way throws and collect on signal. Supply wet, low-equipment, medical and room alternatives. |
| s19.md:10-17,91 | FIRM | Skill sequence | No watched introduction, withdrawal or merged section practice precedes the assessed game. | Model attack on 244 and defense on 245, change gaps in practice and remove cues on 250. Add U3 to U11 before the day list. |
| s19.md:46-61 | FIRM | Assessment | Blank items and missing goal map cannot establish either explanation or the skill and conduct marks. | Give 19.1 the seven tasks with examples, carry 250 and 252, observe the hit on 253 and assess two new pictures on 254. Map all nine teaching exits. |
| s19.md:31-37 | FIRM | Retrieval | The readiness warning overlooks catching in units 8 and 11. No retrieval prompt or baseline procedure exists. | Follow frame lines 106 to 108 and 252. Retrieve all six rows and watch rotation on 245. |
| s19.md:67-75 | FIRM | Response | Day 255 has no method to turn marks into new practice. | Link each error to one repair and allocate eight minutes for repairs and sixteen for a changed inning. |
| s19.md:5 | FIRM | Calendar | The header gives about two meetings weekly on the full path. Scope line 21 specifies three. | State three weekly sessions and keep grade 8 school days 78 to 99. |
| s19.md:1-5 | SOFT | Title | The header repeats Unit 19 in place of the topic. | Use Striking and fielding in the corrected header. |

Counts: 6 FIRM, 1 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Section 19.1 spans 244 to 255. All 12 printed rows match days.csv exactly. Counts are 2 understanding, 3 fluency, 4 application, 2 check and 1 respond. The short path keeps seven days. The year-end check revisits the hit and diagram.
- The generated readiness table still counts only the grade 6 row. Field 4 explains why the frame and scope require retrieval. No new readiness day or upstream edit.
- Baseline takes 2 + 6 x 1 = 8 minutes. Day 250 uses 10 + 6 x 2 + 3 = 25 focus minutes. Days 252 and 253 allow 6 x (5 x 40 seconds + 40 seconds) = 24 minutes for 30 students. Day 254 uses 5 + 5 + 20 + 3 + 5 + 3 + 4 = 45 minutes. These are planning estimates.
- Reviewed movement and knowledge separately, cue marks, picture cases, new exits, access, bilingual note, weather and contact rules. Checked Nova Scotia Physical Education Safety Guidelines (2021), pp. 211 to 212, for lead-up games. The pre-release safety and sensitivity reads remain separate.
- Initial unitplan.py check reported s19.md writer placeholders at rendered lines 31 to 34 and 37 plus 21 more, missing Spanish at 133 and missing goal map. Final output was PASS docs/courses/physical-education-grades-6-to-8/s19.md. No u19 section-file lines.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:
1. Field 8 and U5 to U9 set safe space, game rules and access.
2. Fields 2 and 3 and the merged section supply teaching, handoffs, practice and cue withdrawal. Fields 9 and 10 supply the family note and sources.
3. Field 5 and U3 specify the checks, samples, exits and goal map.
4. Field 4 places retrieval and baseline on 245.
5. Fields 6 and 7 and U4 connect marks to day 255.
6. The header now matches the full calendar and unit title.

unitplan.py check: 0 failures on s19.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-6-to-8:19": {"docs/courses/physical-education-grades-6-to-8/s19.md": "8d533a61fb15e565"}} -->
