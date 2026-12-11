STATUS: FAIL
Line: unit english-language-development-grades-6-to-8 6

Unit 6, How we know the past, was read in full alongside its rendered facts, the frame and scope, all 15 day rows, the relevant ELD progression and standards, and the unit-planning guidance. The day list was accurate. The starter lacked the instruction, assessments and response plan needed to teach the unit. Seven faults were fixed in the plan. One remains in the rendered facts: the ownership list still assigns Unit 2's discussion skill to Unit 6. Line references below are to the file as found unless marked “rendered.”

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:21 (rendered before edits, now 19) | FIRM | Skill ownership | Field 2 lists g6-si-argue as owned. The frame at lines 269 and 273 places it in Unit 2 and calls it review in Unit 6. Day 108 explicitly retrieves it. | Read the ELD frame's Year column correctly when deriving skill owners. Show g6-ss-argue as owned and g6-si-argue as reused from Unit 2. Open. |
| s06.md:38, 45, 47 | FIRM | Assessment | Students had no source text, prompt or key for the interpretive, talk or writing tasks. The teacher had no look-fors or samples. | Supply three unseen cases with section 6.1 as owner, one prompt per case, and a meeting and a nonmeeting answer at each entry point for every item. |
| s06.md:26 | FIRM | Retrieval | Field 4 says there is no retrieval. The ledger places three rows on day 102 and an SI return on day 108. | Use the first ten minutes of day 102 for the earlier sources and chart. Restore the reason-weighing turn on day 108 and specify a response to a miss. |
| s06.md:1, 10, 16, 21 | FIRM | Language progression | The placeholder title and empty teaching and handoff fields give no route from reading the two accounts to orally defending an interpretation and writing a two-source claim. | Use the frame title, connect each mode to the host, teach attribution and contrast, name the three entry points and withdrawal days, and place the earlier and later uses. |
| s06.md:49 | FIRM | Daily evidence | The single placeholder omits all 12 teaching-day exits. There is no way to tell what independent evidence each day should produce. | Map days 101 to 112 to their goal, exit kind, fresh exit shape and different practice shape. |
| s06.md:55, 63 | FIRM | Response and timing | The register and allocation are blank. The teacher has no way to schedule 30 individual turns, mark the work or act on the recorded errors. | Budget concurrent work and interviews on both check days. Connect three distinct errors to repairs and timetable the groups on day 115. |
| s06.md:47, 71, 76 | FIRM | Access and sensitivity | The plan omits the check accommodations, home-language and family supports, and the historical treatment of contributions from faith traditions specified for this unit. | Supply accommodations and bilingual notes, preserve the same evidence demand, and specify neutral treatment of beliefs, private text swaps and prompts that require no personal account. |
| s06.md:67, 75 | FIRM | Materials and source record | Neither the host selections nor a usable paper packet is identified. A teacher cannot locate the research model or distinguish invented assessment evidence from historical records. | Identify the host unit and selection for each use, label original cases, credit the Language Dive, list the print materials, and mark the underlying host pages and rights as sources to check. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: Lead tooling change. In scripts/unit_skeleton.py, unit_table() handles the additional Year column only for arts. Recognize the same header in the ELD frame and normalize the column before frame_skill_units() reads Skills. Then regenerate the Unit 6 facts and re-read the ownership line. The frame, scope, progression and day rows already agree.

For the layers below: none.

Late leans

None in Unit 6 in the reference-year pack. The early-humans host is retrieved. The research host runs alongside this unit.

Checked:

- Section 6.1, days 101 to 115, kinds 4/2/6/2/1, retrieval days 102 and 108, assessment days 113 and 114 and response day 115. All 15 day-list rows matched the six printed CSV fields word for word.
- Both SS Argue modes and SI Argue against the three named standards descriptions, the grade 5 and grade 7 handoffs, the Unit 2 claim chart, and the interpretive return at the grade 6 year-end check.
- Model, shared claim and independent argument, with role-circle talk before writing, a visitor label, self-check, and supports withdrawn on days 106 and 112. Checked bilingual family wording, home-language use, accommodations and host sensitivity controls against the ELD guidance. There is no course DEFAULTS.md.
- Three teacher-judged assessment items have nine pairs of samples. New case titles and distinctive wording returned no matches in the permitted course plan, day-ledger and item-ledger search before insertion. Exact host excerpt titles and rights remain marked as sources to check.
- Each check day allows 15 interviews × 2 minutes = 30 minutes. Day 114 has a 35-minute writing block, leaving 33 minutes for an interviewed writer. Marking the paper responses takes 60 minutes after each sitting. Day 115 allows 4 + 32 + 9 = 45 minutes.
- Initial unitplan.py check named s06.md rendered lines 26, 27, 28, 29 and 32 for writer placeholders, line 33 for 15 more, and line 116 for the missing Spanish note. It separately reported the missing goal map. The final check printed PASS for s06.md. Neither run reported a Unit 6 section-file failure.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now contains three source cards, prompts, keys, error links and entry-point samples.
2. Field 4 now gives the two scheduled retrievals with prompts and repairs.
3. The header and fields 2 and 3 now name the unit, build its language tasks and place its handoffs.
4. Field 5 now maps the exits for all 12 teaching days.
5. Fields 6 and 7 now link the paper record to error groups and budget the two sittings, marking and response.
6. Fields 2, 5 and 8 to 10 now carry the access, family and sensitivity provisions.
7. Fields 2, 8 and 10 now identify the host packet, the practice and check texts, and their sources.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL. The generated skill ownership fault remains.

<!-- read-hashes {"unit:english-language-development-grades-6-to-8:6": {"docs/courses/english-language-development-grades-6-to-8/s06.md": "8aed98391c21e8b7"}} -->
