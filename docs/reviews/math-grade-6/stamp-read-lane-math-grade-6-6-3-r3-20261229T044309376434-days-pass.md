STATUS: PASS
Line: days math-grade-6 104-107

I read days 104, 105, 106 and 107 in order, including teacher, student, home and shortened paths, their referenced items and pieces, and the incoming and planned outgoing handoffs. All four days teach their stated goals and contain substantive retrieval, an individual guided response with a teacher move, independent work and an exit for every student. I found no incorrect exit key, missing prerequisite for an exit, or answer students could copy to the same exit question. Two timing clarifications would make the repair routes more dependable.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-6/u06-3/d106.md:51-53,82` | SOFT | engine | For the five-minute repair group, 18 − 5 = 13 minutes remain. Four plus four plus four gives twelve minutes of explicit independent mathematics. The remaining minute compares work with revealed answers. If spent marking, that gives 12/50 = 24%, one percentage point below the 25% share. Kit lesson 19 excludes marking, and `ENGINES.md:81,155-156` treats this small share deviation as SOFT. The 43-minute path retains the same allocation. | Use the comparison minute to have students independently expand their collected expression back into its original terms and identify the property. Reveal the results after that written verification. Keep the five-minute repair and all three practice items. |
| `courses/math-grade-6/u06-3/d107.md:51-53,82` | SOFT | engine | The repair group has 18 − 5 = 13 minutes. The two main questions have 6 + 5 = 11 minutes. The last two minutes can be genuine independent verification, but the direction to compare with a supplied answer also permits simple marking. That interpretation leaves 11/50 = 22%, within the five-point SOFT range in `ENGINES.md:81`. The 43-minute path has the same ambiguity. | Specify that students independently multiply their chosen factor through both terms and write the two restored areas for P107-7 during the final two minutes. Show `8(2v + 5)` and the other accepted forms afterward. |

Counts: 0 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 104 | 0 | 0 |
| 105 | 0 | 0 |
| 106 | 0 | 1 |
| 107 | 0 | 1 |
| **Total** | **0** | **2** |

Data fixes for the lead: none.

For the layer above: The section's individual correction allowance and the unit's conflicting home-minute allocation are recorded in the section report. No additional change is needed above these days.

Checked / not checked:

- **Mechanical checks.** Both verbose day-shape reports found zero off-engine days or plans. The normal lesson check stopped because the sandbox had no usable temporary directory. The no-print rerun reported zero failures on all four day files, and the scoped `lesson_course.py math-grade-6 104 107` check returned zero failures across the days and pieces. `frame.py check math-grade-6` returned zero failures. Physical page counts and ticket fit remain unverified.
- **Engine and minutes.** Each day uses the explicit engine in the prescribed order. Full class time is 5 + 10 + 5 + 18 + 7 + 5 = 50 minutes. The shorter routes give 5 + 10 + 5 + 20 + 5 = 45 and 5 + 10 + 5 + 18 + 5 = 43. All home blocks total 40. The shortened classroom routes preserve the returns, repairs, guided attempts and exits.
- **One adult.** Days 104 and 105 budget 30 + 75 + 45 + 75 + 75 = 300 seconds for diagnostic feedback. Thirty five-second readings occupy the simultaneous 150-second partner interval. Days 104, 106 and 107 budget 30 + 150 + 25 + 25 + 50 + 20 = 300 seconds for Together. Day 105's initial scan takes 30 × 2 = 60 seconds. All four exit scans take 60 seconds within the five-minute independent response. Fifteen simultaneous pairs require two speaking minutes, leaving five for preparation, writing and checking.
- **Independent work.** Day 104 gives the repair group 5 + 1 + 4 + 5 + 3 = 18 minutes, with thirteen minutes alone. Day 105 gives 5 + 1 + 5 + 4 + 3 = 18, also with thirteen alone. The students outside the teacher groups have named drawing, correction or additional mathematics. Days 106 and 107 have the verification qualifications above.
- **Marking.** Thirty slips at twenty seconds each take ten minutes. Adding one collection minute gives eleven. Days 104 and 105 add three minutes for thirty five-second diagnostic entries and filing, giving fourteen. The additional individual-cue allowance is addressed once in the section report.
- **Reading load.** The student pages contain 262, 282, 128 and 160 words respectively, including question stems. I used `lesson.words()` to check the assigned routes with the relevant feedback lines, supplementary sheets, returned questions and exits. The specified student reading stays below 400 words when students use only their assigned lines. Teacher prose counts are 744, 743, 710 and 733. Home counts are 153, 132, 109 and 127.
- **Safety and access.** The activities use paper, writing implements, folders and drawings. No student has to disclose private financial or family information. The access alternatives preserve the mathematics.

**Exit and check audit**

| Item | Where taught | Answer exposure and judgment |
|---|---|---|
| E104(a), `items.csv:964` | `d101.md:45` develops repeated copies of a variable sum. `d104.md:43-47` connects partial products, distribution and equivalence for all inputs. | Checked the opening returns, Feedback sheet, worked contrasts, area model, P104-1 through P104-14, home directions and ticket. None supplies the property argument for this particular pair. Distribution gives `5a + 30`. |
| E104(b), `items.csv:964` | `d104.md:47,59` defines equivalence and uses a matching trial followed by a disagreement. | The given match at one is the premise. Students must supply another input, both values and the consequence. The practice pair is different. At zero the results are 10 and 1. The key accepts other valid counterexamples. |
| E105, `items.csv:965` | `d105.md:43-51,59` connects the whole rectangle to its regions, addresses a zero width and practices independently labeling partial areas. | Checked Feedback sheet, Worked contrasts, Area records, the student page and the instructional examples. The supplied partition uses different dimensions. The exit requires a new drawing and explanation. `3r + 33` is correct, and the zero case is optional in the key. |
| E106, `items.csv:966` | `d104.md:45,51`, `d105.md:51,59` and `d106.md:41-53` establish distribution, commutativity, associativity, reverse distribution and collection with an implied coefficient. | Checked the returned rectangle, Worked contrasts, P106-1 through P106-10 and home examples. Expansion and collection are practiced separately. No preceding example supplies this complete chain. `11x + 18` is correct, with alternative valid sequences accepted. |
| E107, `items.csv:967` | `d107.md:41-47,51-53` develops division by a common side, recovery of missing widths, factoring and multiplication back to both areas. | Checked both Shared sides drawings, the contrasts, all nine practice items and the home version. Neither drawing supplies the exit's areas or common side. The required widths are `3r` and `4`, giving `7(3r + 4)`. |

**Handoffs**

- Days 102 and 103 send the held percent exit and diagnostic comments to `d104.md:35-39,55-57`. The delivery agrees with `handbacks.csv:115-116`.
- Day 105 reopens the expression comments, including M4b error I, and gives E104 its separate repair in `d105.md:35-39,55-57`. This agrees with `handbacks.csv:117-118`.
- Days 106 and 107 return the preceding exits, distinguish the named errors and provide the widespread and smaller-group routes in `d106.md:35-37,51` and `d107.md:35-37,51`.
- `d107.md:90` sends E107 to day 108. `u06-4.md:41-45,73-76` and `handbacks.csv:121` reserve its common-side repair and protect the powers retrieval. The day 108 and day 117 lesson files are unwritten, so the receiving pages could not be checked. The corresponding mechanical notes do not establish a lost handoff.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:104": {"courses/math-grade-6/u06-3/d104.md": "820013c922c39bdd"}, "day:math-grade-6:105": {"courses/math-grade-6/u06-3/d105.md": "3d2146c2a75ca155"}, "day:math-grade-6:106": {"courses/math-grade-6/u06-3/d106.md": "a8a16f010ae7e766"}, "day:math-grade-6:107": {"courses/math-grade-6/u06-3/d107.md": "aa9915aa38e77ed1"}} -->
