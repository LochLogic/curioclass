STATUS: PASS
Line: days biology 139-140

I read both day files in full, the section plan and all nine supporting pieces, the unit plan, relevant course rules and CSV records, and the earlier teaching and receiving pages needed to verify assessment coverage and hand-offs. Both days are ready for Claude's final read. The assessment preserves independent transfer, the evidence sequence and the 100-point scoring structure. The response day provides a genuine parallel task and a separate readiness check. Four nonblocking findings remain.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/biology/u09-4/d139.md:56,73 | SOFT | other | The private omission check keeps sealed responses closed. Students can check that their leaves are present and inspect their short answers, but cannot check individual omissions inside sealed responses. The instruction leaves the boundary unclear. | Before sealing each transfer leaf, have students check its four letters. During the final three minutes, check the presence of all five transfer leaves and the four short responses without reopening sealed work. Give the parent the same direction. |
| courses/biology/u09-4/d140.md:37-41 | SOFT | timing | The opening allocates seconds differently from `u09-4.md:150`. The plan gives 15 + 45 + 45 + 150 + 45 = 300 seconds. The day gives 15 + 30 + 45 + 180 + 30 = 300 seconds. Both preserve retrieval, the complete scan and the correction. The day explicitly accounts for movement. | Retain the day's 180-second scan, including movement. Align the section plan's opening breakdown with the day at the next authorized revision. |
| courses/biology/u09-4/d140.md:49-53 | SOFT | one-adult | The application scan takes 30 × 7 = 210 of 240 seconds. That leaves 30 seconds before the first look. Group C does not begin the changed comparison until 120 seconds into the task. The teacher needs a named early feature to check while the later work continues. | Specify that the teacher scans each student's first decision, including the equal-gain judgment for C, beginning after 30 seconds. Include movement in the seven seconds. Have C check both changed differences in the final group-check minute. |
| courses/biology/u09-4/d140.md:69 | SOFT | mechanical | The Share extension asks every student for evidence that could test the correction and a remaining failure condition. This distinct written prompt has no corresponding practice row in `items.csv`, contrary to `LESSON-DAY.md:53-56`. The required assessment and exit items are present. | Add the practice row described below and reference it on line 69. Keep the task in the existing three minutes and retain Share as the first cut. |

**Counts: 0 FIRM, 4 SOFT.**

- Day 139: 0 FIRM, 1 SOFT.
- Day 140: 0 FIRM, 3 SOFT.

**Data fixes for the lead**

Add one row to `data/plans/biology/items.csv` for the optional Share task. Leave unspecified columns empty.

| Column | Value |
|---|---|
| item_id | s09-P140-18 |
| stretch | 9 |
| unit | 9.4 |
| day | 140 |
| check | practice |
| n | 18 |
| judged | teacher |
| stem | What evidence would test your corrected claim? Give one way the claim could still fail. |
| answer | For example, compare native species counts before and after the change at matched sites. A different disturbance at one site could still explain the difference. |
| steps | Needed for has it: Name evidence relevant to the assigned correction and one plausible remaining limitation. Accept any assigned letter. |
| samples | Compare matched sites over the same interval. A storm affecting only one site could change the result. \| Collect more information. |
| skill | bio-evaluate-impact-solutions |

No changes to assessment scores, readiness records or handback allocations.

**For the layer above**

`docs/courses/biology/u09-4.md:150` should use the opening breakdown of 15 seconds to open, 30 to read and close, 45 to jot, 180 to scan and 30 to respond. This preserves five minutes and accounts for the 30 seconds of movement explicitly budgeted on the day. No change to the unit plan, scope or assessment is needed.

**Checked / not checked**

- **Mechanical checks.** Both requested `dayshape.py` reports ran. Neither named section 9.4 or its days. Their 16 shape findings concern earlier units. `frame.py check biology` returned zero failures.
- **Lesson check.** The original command stopped because the read-only sandbox supplied no writable temporary directory. The rerun with browser printing disabled reported zero failures for each target day and three informational notes. The repository-wide command was still processing unrelated files at the last check. Rendered page and slip fit remain unverified.
- **Day 139 engine.** The Check exception in `ENGINES.md:107` applies. No instructional retrieval, teacher demonstration or separate exit is required. The four independent transfer intervals total 7 + 9 + 7 + 7 = 30 minutes. Short responses take 4 + 4 + 4 + 3 = 15. Private checking and collection take 3 + 2 = 5. Total 50. The protected short sitting takes 45 + 2 = 47, exactly as the section plan requires. Home takes 48 minutes.
- **Day 140 engine.** The initial private return and lamp comparison provide retrieval and `Show: jot` with an explicit response to all 30 answers. The day totals 5 + 10 + 15 + 5 + 5 + 10 = 50 minutes. Removing Share leaves 45. Changed cases, Mill and Try again supply 9 + 3 + 1 = 13 minutes of parallel individual work, in addition to original revision. The first-decision scan takes 30 × 10 = 300 seconds. The Share scan takes 30 × 6 = 180 seconds. Readiness takes 240 + 240 + 30 + 60 + 30 = 600 seconds. Home takes 40 minutes.
- **Marking and preparation.** Day 139 preparation takes 4 + 7 + 3 = 14 minutes. Marking takes (300 + 100 + 20 + 60) × 30 ÷ 60 = 240 minutes, split into two 120-minute sessions with an explicit instruction to extend if necessary. Day 140 preparation takes 3 + 4 = 7 minutes. Readiness marking takes 30 × 30 ÷ 60 = 15 minutes. These are planning estimates, not classroom measurements.
- **Reading load.** Using `lesson.words()` with expanded item stems, the River packet front contains 202 words, the reverse 132 and the Short panel 85. Together with the displayed opening directions, day 139 reaches 439 words against the 450-word limit. Day 140 assigns one row per student and reads shared directions and the Mill stem aloud. The assigned practice and readiness text fits the limit. The amount of individually written material a student revisits during revision varies.
- **Assessment and answer exposure.** I checked the following items individually against their teaching and everything released to students at the relevant point.

| Item | Earlier teaching or preparation | Answer exposure checked |
|---|---|---|
| s09-E1 | d125:40-58 and d126:43-61 teach fragmentation, measurable and descriptive conditions, protected needs and binding limits. | Public needs, first prompt and the clean model from d138:49. Fixed thresholds remain covered until definitions close. |
| s09-E2 | d127:51-55, d131:40-58, d132:49-57, d133:49-57 and d135:41-57 teach habitat mechanisms, forecasts, tests, refinement and margins. | Front table, sealed forecast, reverse trial table and clean model. The numerical evidence requires a fresh comparison. |
| s09-E3 | d128:53-61, d130:42-60 and d131:46-50 teach baseline comparisons, attribution limits, directed returns and the distinction between sediment and dissolved material. | Both tables, plant observations and clean model. Students must construct and classify the return. The observations supply evidence without naming its feedback direction. |
| s09-E4 | d126:43-61, d134:41-57 and d135:41-57 teach screening, seven comparison categories, priorities and sacrifice. | Released packet, stated priorities and closed earlier responses. The packet supplies candidates and preferences without an elimination list or justified ranking. |
| s09-E5 | d125:50-52 and d126:35 teach reliable service and testing against demand. | Short panel and retained service data. The doubled-demand decision is new. |
| s09-E6 | d124:53-55, d127:43-55 and d128:59-61 teach richness, invasive pressure and matched controls. | Short panel and retained river evidence. The predator-control comparison is withheld from teaching. |
| s09-E7 | d130:44-60 teaches reinforcing and counteracting returns. | Short panel and plant observations. The diagram and transfer responses are closed. Students must identify the opposing directions themselves. |
| s09-E8 | d126:43-55 and d134:55 teach constraint screening before ranking. | Short panel and access requirement. The contractor's offer requires applying the rule to a new decision. |
| s09-E9 | d126:59-61, d127:35 and d128:57 establish the original Mill matrix, feedback and revision. | The original and revised product are scored once. No in-seat replacement answer is supplied. |
| s09-E10 | d131:56-58, d132:55-57, d133:57 and d135:41-57 establish the dated forecast, test and two refinements. | Version log, Feature tests and Schedule trials. The saved evidence and recovery sequence preserve forecasts before results. |
| s09-E11 | d130:58-60, d131:50 and d133:55 establish the feedback diagram, advice and correction. | Saved diagram, Reach plots, Federal readings and Gate states. No repeated scored performance. |
| s09-E12 | d134:49-57, d135:35-41 and d137:53 establish ranking, advice and evidence-based revision. | Ranked comparison, Community accounts and Schedule trials. The original decision and revision remain available for first scoring. |
| s09-X140 | d140:45-59 provides assigned contrasts, application and fresh individual cases, building on d125:50-52, d124:53-55, d128:61, d130:44 and d126:43. | Repair strips, Changed cases, Mill rows, comparison lines and retries. The five comparison lines appear after closure. The retry cases differ from the Mill decisions. |
| s09-R1 | Grade 7 `u06-4/d144.md:39-57` teaches total use from population and use per person. Biology d127:53-55 connects withdrawals to habitat. | The resident prompt alone is visible. The per-person reminder follows collection. The two findings pass separately to d141:43-53. |

- **Scoring and hand-offs.** The Component grid and class record agree on 4 × 18 + 4 × 2 + 4 × 5 = 100. The report and search feedback remain separate. Day 138's clean model, returned bids and portfolio filing agree with day 139. Day 140 receives all twelve scored items and both literacy papers. The five-minute return and ten-minute readiness response agree with `handbacks.csv:202-203`.
- **Sources and safety.** The real background for worldwide fragmentation is supported by [Barbarossa and colleagues, 2020](https://pubmed.ncbi.nlm.nih.gov/32015125/). The earlier salmon passage and nutrient-food-web mechanism is supported by [NOAA Fisheries, Dam Removals on the Elwha River](https://www.fisheries.noaa.gov/west-coast/science-data/dam-removals-elwha-river). The assessment and response records are explicitly invented. The error hypotheses are marked from memory in the unit and section plans. Neither day requires fieldwork, live organisms, hazardous equipment, community impersonation or personal disclosure.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:biology:139": {"courses/biology/u09-4/d139.md": "01a7a50ecafc56b1"}, "day:biology:140": {"courses/biology/u09-4/d140.md": "b3ece97dc3de2434"}} -->
