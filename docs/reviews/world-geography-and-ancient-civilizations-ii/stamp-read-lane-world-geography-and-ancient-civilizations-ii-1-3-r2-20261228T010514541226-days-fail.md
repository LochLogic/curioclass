STATUS: FAIL  
Line: days world-geography-and-ancient-civilizations-ii 10

Read day 10 in full against the section plan, all section pieces, the unit plan, applicable course rules, ledger rows and neighboring lessons. The assessment covers all six intended items and follows the Check engine. The required reading exceeds the course ceiling on the full classroom path. Two issues with the previously read assessment packet also need attention from the lead.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d010.md:31,47,68 | FIRM | content | DEFAULTS.md:7, LESSON-DAY.md:21 and u01-3.md:171 limit independent reading to 400 words across the day. Using `lesson.words()`, the response frame has 23 words, its six questions 142 and the packet 235. That totals exactly 400 before the returned slip or silent comparison. The annotated map alone adds 47 words of labels and legend, bringing the full comparison path to 447 even without the slip or key commentary. Reading aloud “as needed” does not exempt everyone. | Make the private slip cue a symbol that students mark without rereading the question or inventory. After collection, have the teacher read the comparison labels and legend aloud to everyone while students silently compare from memory. Keep the explanatory paragraph teacher-only. Specify the same procedure when comparison is deferred. Recount the combined independent reading. |
| d010.md:74–79 | SOFT | handoff | The two private cues are useful, but day 11:38–46 gives the general map and region moves without explicitly directing those students to substitute the cue beside their answer. The returned feedback and repair interval are present, so the students still have a repair opportunity. | Add to day 11’s pair directions that a written classification or rainfall cue beside the returned response replaces the general move for that interval. |

**Counts:** 1 FIRM, 1 SOFT.  
**Day 10:** 1 FIRM, 1 SOFT.

**Data fixes for the lead:** none.

**For the layer above:**

- `packet.md:15`, against `u01-3.md:34` and `s01.md:66`. Item 3 has two descriptive columns and response rows but neither promised terrain inset. Supply separate unmarked terrain insets showing the plain and river and the mountain pass, route and watered plots. Preserve the independent explanation and human-choice requirement. Count any added labels against the reading ceiling.
- `packet.md:15`, against `frame.md:52` and `LESSON-DAY.md:441–443`. X, Y and Z identify their sources, but the student packet lacks the individual rights lines required for social studies sources. Add concise rights information consistent with `sources.csv` rows 20, 25 and 26, distinguishing the original descriptions and attributed observation extracts from the museum record. Retain the accessible description authorized by `u01-3.md:38`.

**Checked / not checked:**

- Both requested `dayshape.py report` commands returned zero days or plans off their engines. `frame.py check` returned zero failures.
- The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. Its read-only day and piece checks subsequently returned no section failures, only notes. Printed pagination was not verified.
- `ENGINES.md:107` exempts Check days from retrieval, `Show:` and a separate exit ticket. The assessment itself supplies the individual evidence. Set-up, independent work and collection agree with `days.csv` and the section plan.
- Classroom timing works on paper. Set-up is 1 + 1 + 3 = 5 minutes. Individual tasks total 5 + 6 + 8 + 7 + 7 + 7 = 40. Share takes 1 + 4 = 5, or 1 + 3 + 1 = 5 when work is owed. Seated distribution and collection permit simultaneous row passing. The shorter schedule retains a full assessment sitting as `scope-and-sequence.md:152` requires. Home totals 45 minutes. Marking is 30 × 6 = 180 minutes, including the priority decision.
- Day 9:53,81, `handbacks.csv:15–17` and day 11:30–58 support the private return, delayed E9 repair, assessment return and fresh transfer. The owed-work route withholds the key.
- No unsafe activity or required personal disclosure found. Classroom pacing and marking estimates have not been tested with students.

**Scored questions and answer access**

| Item | Where taught | Where the answer was sought and result |
|---|---|---|
| s01-E1 | d001.md:39–53, d002.md:45,53 | Checked the stem, A’s word bank, legend, ticks and hidden B. The labels have no answer pointers. The tick separation gives approximately 333 km from the printed scale, within the key range. |
| s01-E2 | d002.md:35–45,55 | Checked the stem, B and its city symbols, grid and scale. The mapped point gives approximately 27.7° N, 85.3° E. The city separation gives about 1,854 km. Both agree with the key. The new sentence remains the student’s work. |
| s01-E3 | d003.md:35–45,51, d004.md:31,37,47 | Checked both profiles, the grid and directions. Conditions are supplied, while population capacity, settlement, work and choice require explanation. Missing insets are reported above. |
| s01-E4 | d003.md:39, d004.md:35–49 | Checked the Edge arrows, totals, stem and profile panel. The supplied observations leave the worldwide connection, causal mechanism and evidence limit for students. |
| s01-E5 | d005.md:37–53, sources-5.md:10–32, d008.md:39,47, d009.md:43 | Checked X–Z, both assessment prompts and the returned E9 slip. The comparison date is supplied without identifying it as the urban peak. Students must reconstruct the broader chronology and explain the historical connections. |
| s01-E6 | d006.md:37–47, d007.md:36–54, d008.md:51 | Checked X–Z, the preceding history prompt and the four-row grid. The layer date and recovery site are evidence for tentative conclusions. Neither establishes manufacture by itself. The table supplies no completed inference. |

**Outside evidence:** Verified the [Harappa elephant seal record](https://www.harappa.com/node/2339), [Kenoyer and Meadow excavation report](https://www.harappa.com/sites/default/files/pdf/Kenoyer-Meadow-2010-HARP.pdf), [museum record for seal 49.40.1](https://www.metmuseum.org/art/collection/search/324062) and [Kenoyer’s Indus Valley study](https://www.harappa.com/sites/default/files/pdf/Kenoyer1991%20Indus%20Valley%20Tradition.pdf). Checked the [Natural Earth physical](https://www.naturalearthdata.com/downloads/10m-physical-vectors/) and [political](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/) dataset listings and measured the packet’s SVG geometry directly. Individual boundary vertices were not independently reconciled to the underlying datasets. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:10": {"courses/world-geography-and-ancient-civilizations-ii/u01-3/d010.md": "0c49fa169ae9ce9a"}} -->
