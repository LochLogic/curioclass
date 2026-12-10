STATUS: FAIL
Line: unit english-language-development-grades-3-to-5 16

I read the entire Unit 16 plan and its generated facts against the course frame, scope and sequence, day rows, progression and ELD requirements. The starter had the right 16-day schedule but lacked the instruction, prompts and keys a teacher would need. Those gaps are fixed. The facts rendered alongside the revised plan still assign three standards to the wrong unit. The contributor read remains FAIL.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s16.md with plan_facts.py, current rendered lines 16, 17 and 85 | FIRM | Standards ownership | Fields 2 and 5 say Unit 16 owns both SC Argue modes and owes an assessment for SI Narrate. The frame's Unit 16 row lists no owned standards. Grade 5 Unit 19 owns both science modes. Grade 4 Unit 12 owns the recount. | Make the facts generator use the frame's unit ownership, the grade progression and the day 291 retrieval. Render the two science codes as carried and sampled here, and SI Narrate as review. Suppress the spurious missing-assessment line. |
| s16.md:45, 46, 53 and 57, as found | FIRM | End-of-unit assessment | Three item cells and the scoring guidance were blank. There was no new plant record to interpret, argue from or write about. | Supply three independent comparisons on a new hooked-fruit record, with a prompt, key, error mapping, accommodations, look-fors and a meeting and nonmeeting response per item at every entry point. |
| s16.md:11, 18 and 22, as found | FIRM | Teaching sequence and handoff | The opening, progression from model to independent work, scaffold withdrawals and incoming and outgoing handoffs were placeholders. The first week assumed a structure-test result the class might not yet have. | Provide a structure/function model and test record on 287, trace both host tasks, name the withdrawal days at all levels, and identify the prior habitat claim, recount and later plant-matter argument. |
| s16.md:36, as found | FIRM | Retrieval | Day 288 had no prompt or remedy. Field 4 omitted the day 291 SI retrieval placed by the scope. | Supply the two day 288 records, prompts and repair inside ten minutes, then retrieve the ordered recount through use on 291. |
| s16.md:59, as found | FIRM | Daily evidence | No teaching day had a planned exit against which to check its goal. | Match all 13 teaching-day verbs to an exit and a different practice task. Give a fresh pupil prompt, look-for and two teacher anchors for each exit. |
| s16.md:65 and 73, as found | FIRM | Error register and response | The blank error register and timing fields gave the teacher no way to hear all 30 claims, mark the separate writing, or organize the prescribed Respond day. | Map errors A to D to repairs. Allocate 15 individual talks on each check day, time the separate marking, and fit up to four repair groups and an individual retry on day 302. |
| s16.md:77, 81 and 85, as found | FIRM | Required materials, access and family communication | The print materials, access directions, bilingual family note and source records were missing. A teacher had no identified copy of the host record or accessible route through it. | Identify both host records and original fallback texts, add the paper and access routes, give the English and Spanish notes, and name the sources and sensitivity work still needed. |

Counts: 7 FIRM, 0 SOFT.

For the layer above: Correct the rendered ownership as specified in the first finding. The scope already defines the grade 4 science codes as carried even when a day lists the bare id. An explicit “None” in the frame's Owned standards cell means an empty set. The day 291 recount is retrieval. The day rows and frame need no new assessment. Add the day 287 timing note below when its owner next updates the ledger.

For the layers below: none.

Late leans

- (c) g4-sc-argue leans on science:s4-structures-function in week 26, before the host skill in week 27. Add to the day 287 notes: “Just in time: name the model bill as the structure and reaching food as its function. Read the unit's narrow-groove test record if the class has no results yet.” Field 2 now supplies the complete record.

Checked:

- Compared all 16 printed day rows word for word with days.csv. Confirmed section 16.1, all five kind counts, band and school-day conventions, skills, codes, assessed days, retrievals and unscored carry to the grade 4 year-end check.
- Checked the named ELD codes, both modes, the one-hop handoffs, the three entry points, changing audience, home-language and disability access, constraints on senses and light, and the frame's rule for moving up an entry point. No course DEFAULTS.md was present.
- Solved the three new comparisons and checked the samples. Both check days total 30 minutes. Two 18-minute listening blocks allow 30 turns of 72 seconds, including marking and transitions. The two sets of 30 paper responses each get 15 minutes of separate marking. The Respond day totals 2 + 20 + 6 + 2 = 30 minutes.
- Checked the invented assessment case against the teaching cases and the named course sources. The cold read did not inspect other courses' pupil materials or the host classroom's records. The plan identifies the actual record copies and credits as sources to check.
- Initial unitplan.py output named s16.md at rendered lines 11, 28, 29, 30, 31 and 34 (19 more placeholder lines summarized), line 130 (Spanish note missing), and field 5 (goal map missing). The final run printed PASS for s16.md and no u16 section-file lines.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now supplies the pupil record, three section-owned items, timing, keys, accommodations and 18 calibrated sample responses.
2. The header and fields 2 and 3 now identify the hosts, teach the language before independent use, withdraw the frames on schedule and trace the handoffs.
3. Field 4 supplies both scheduled retrievals and models how to recover from a miss.
4. Field 5 maps days 287 to 299 and supplies individual exit evidence for each.
5. Fields 6 and 7 connect the observed language errors to timed marking and reteaching.
6. Fields 8 to 10 supply print and access directions, bilingual family communication and source records.

unitplan.py check: 0 failures on s16.md. Result after fixes: FAIL. The generated ownership finding remains.
<!-- read-hashes {"unit:english-language-development-grades-3-to-5:16": {"docs/courses/english-language-development-grades-3-to-5/s16.md": "9a04931abfdc94b9"}} -->
