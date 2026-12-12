STATUS: PASS
Line: unit statistics 04

I read the entire s04.md starter with plan_facts, the frame, scope, days.csv, stat-probability-rules and its Geometry handoffs, the elective outcome, named S-CP codes and shared guidance. It failed as found. The day list was intact, but the starter denied the scheduled readiness check and left the teaching and assessment plan unwritten. I grouped the linked placeholders by the missing work, supplied that work in s04.md and checked the resulting plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:34-39 | FIRM | readiness | Retrieval only contradicts the last ten minutes of day 46, including both named Geometry rows. | Give four keyed items for 4.1 on day 46 and route addition to day 50 and conditional probability, multiplication and independence to day 51. |
| s04.md:45 | FIRM | retrieval | Day 49 has no task or earlier-model repair for geo-sample-spaces-events. | Add a ten-minute unscored spinner task with an outcome list, reminder and retry. |
| s04.md:49-57 | FIRM | evidence | Neither outcome has a solvable item or key. All probability work defaults to 4.2 despite the teaching in 4.1. | Give 4.1 the wheel, studio and route problems and 4.2 the two counting problems. Supply keys, error links, look-fors, paired samples and a single timed allocation. |
| s04.md:57-59 | FIRM | goal map | All seven teaching days lack an exit and practice map. | Add a separate production task and distinct practice for each goal on days 49 to 55. |
| s04.md:9-30 | FIRM | progression | No planned bridge links simulation, models, probability rules and counting to the final compound problems. | Complete fields 1 to 3 with the two named sections, owned verbs, limits, birthday investigation, representation sequence, fluency, language goals, handoffs and 170-minute count. |
| s04.md:63-71 | FIRM | response | With no errors, repairs or marking plan, the promised day 57 regrouping and retry cannot run as written. | Link A through J to individual moves, time marking separately and give each code a 19-minute response round. |
| s04.md:75-85 | FIRM | implementation | The placeholder fields leave out the frame's required paper route, kit returns and privacy controls. | Supply the four instrument uses, kit times, printed alternatives, fictional dates, nonhuman crosses, family guidance and sources. |

Counts: 7 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Nine verbatim day rows. Six understanding, one application, check and response. Correct section spans, codes and skills. Day 46's note explicitly names both rows despite the generated “not named by id” labels. The elective file supplies CUR-ST.8. Used the frame's Statistics sources in place of the generic generated base-text heading.
- Readiness takes 1 + 4 × 2 + 1 = 10 minutes. Keys are 3/5, 1/3, 1/10 and dependent (0.30 versus 0.20). Earlier-course minutes are 10 + 10 + 150. Checked both spinner sets, the hand simulation, 23-person match probability 0.507297 and 5,474/7,324 ≈ 0.747406.
- Wheel hits 1, 2, 3 and 8 under the sample mapping. Studio results are 3/8, overlapping and dependent, and 1/2. Routes give 0.40 and 0.36. Direct enumeration gives 60/504 ordered flags and 42/165 unordered selections. Checked all four judgment pairs and independent practice before assessment.
- For 15 pairs, days 49 and 55 each allow five minutes to return kits. Day 56 takes 5 + 8 + 10 + 7 + 12 + 5 + 3 = 50. Marking takes 30 × 3 = 90 minutes outside class. Day 57 takes 5 + 38 + 4 + 3 = 50. Checked support, privacy, adult choice and returns on days 58, 65, 79, 90, 137 and 149.
- Initially unitplan.py reported TODO(writer) at s04.md:11,12,34,35,36 and 21 more lines in the expanded view, FAIL docs/courses/statistics/s04.md (6), and FAIL exit-kind for the missing field 5 goal map. Rechecks printed PASS docs/courses/statistics/s04.md. No section-file lines appeared.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:
1. Field 4 now places readiness on day 46 with grouped repairs.
2. Field 4 now separates day 49 retrieval from readiness.
3. Field 5 now has a complete keyed sitting with owners and supports.
4. Field 5 now maps seven exits to distinct practices.
5. Fields 1 to 3 now connect the models, tasks and handoffs.
6. Fields 6 and 7 now route each error and time both retries.
7. Fields 8 to 10 now give materials, paper access, privacy, family guidance and source limits.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.
<!-- read-hashes {"unit:statistics:4": {"docs/courses/statistics/s04.md": "ea605f6bace8f971"}} -->
