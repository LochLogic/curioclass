STATUS: PASS
Line: unit physical-education-grades-9-to-12 18

I read s18.md in full with its rendered facts, the PE guidance, grade 11 frame and scope requirements, days.csv, the progression and linked rows, and the three named indicator lines. As found, the file was a starter with 22 writer placeholders. It failed the contributor read. Its ten day rows matched, but a teacher could neither run the unit nor assess it. The findings below use original file lines. All seven were repaired and rechecked in the same file.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s18.md:68,76-78 | FIRM | Safety and access | No runnable space, weather, injury, privacy or equipment controls accompany the station list. | Specify a clear one-way walking loop, individual indoor spots, stop signals, medical and rest options, partner boundaries, water and weather rules, privacy, sources and sensitivity tasks. |
| s18.md:10-17 | FIRM | Skill sequence | No taught or observed cue links the first trial to the check. | Model an even beat on 228, watch two eights per student, vary the routine, remove cards on 233 and rewatch on 236. |
| s18.md:44-46 | FIRM | Ownership | The rows assign S4 ownership to this elective and treat several S3 uses as owners. | Keep the day codes verbatim and identify grade 10 unit 12 for S4 and grade 9 unit 2 for S3. Sample all three in 18.1. |
| s18.md:39-48 | FIRM | Assessment | No tasks, keys or criteria elicit the movement, two written reasons or observed encouragement. | Supply two performances and two short reasons for a new setting, plus the day 233 conduct record, with separate look-fors, samples and access routes. |
| s18.md:50,80 | FIRM | Teaching and evidence | No goal map or merged section sequence shows how the eight teaching days prepare students for the check. | Map 228 to 235 to distinct practice and exit tasks and add the single section's U3 to U11 fields with prompts, answers and timed routines. |
| s18.md:21-22,35 | FIRM | Retrieval and handoff | Neither retrieval has a prompt or repair. The card and unscored year-end transfer have no route. | Retrieve both earlier plans on 229 and retry missed links. Carry the record unscored on 238 and 239, save the card on 240 and retrieve it on 256. |
| s18.md:56-64 | FIRM | Response | No way to turn observed errors into day 237 groups or fit the marking and response. | Map A to E to cue repairs, rotate six groups on 236, budget marking separately and use three ten-minute practice rounds on 237. |

Counts: 7 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Course days 228 to 237, section 18.1, local school days 136 to 154, weeks 28 to 31, all ten day rows compared verbatim with CSV. Only 232 drops on the 64-session path. Retrieval only on 229.
- g11-health-interests, g10-choose-active-apply, g12-goals-interests, unit 16's program, goal cycle and calm steps. The automatic plan_facts.py ownership gloss still infers owners from unmarked uses. Field 2 explicitly resolves this against frame lines 31 to 36 and 330 and the progression. No upper-layer text needs changing.
- Day 236 goal from days.csv and original field 5 line 39 agree on “the matched activity's main cue (skill task); a short written reason for each choice (knowledge task)”. Frame line 330 adds encouragement. The new items preserve all three demands.
- Thirty students on 236 use 6 × 5 = 30 minutes with writing concurrent, plus 4 equipment, 3 instant, 4 warm-up, 2 cool-down and 2 closure = 45. Five moving rounds less two minutes allow 23 moderate minutes. Short check uses 2 + 3 + 6 × 4.5 + 2 + 1 = 35. Day 237 alone holds unit response.
- PE access, health language, activity source, privacy, family note, no equipment and wet weather. No named sport, cultural dance, water activity or resistance task. Outdoor safety guides remain for the safety read.
- Initial unitplan.py check on s18.md reported TODO(writer) at rendered lines 27 to 30 and 33, 17 more at 34, missing Spanish at 109, FAIL (7) and FAIL exit-kind for the missing goal map. Final output was PASS docs/courses/physical-education-grades-9-to-12/s18.md. No u18 section lines.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:
1. Fields 8 to 10 and U9 to U11 now specify safety, access, bilingual communication and sources.
2. Field 2 and U6 connect watched first practice to independent performance.
3. Fields 2 and 5 distinguish carried indicators from ownership.
4. Field 5 supplies the check, samples and scoring guidance.
5. The goal map and U3 to U11 cover teaching, transfer and timing.
6. Fields 3 and 4 route the retrieval and subsequent uses.
7. Fields 6 and 7 link errors to marking and response.
unitplan.py check: 0 failures on s18.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-9-to-12:18": {"docs/courses/physical-education-grades-9-to-12/s18.md": "6a5385a3f2922a8d"}} -->
