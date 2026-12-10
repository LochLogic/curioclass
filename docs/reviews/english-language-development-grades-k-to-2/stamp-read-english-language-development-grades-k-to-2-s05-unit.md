STATUS: FAIL
Line: unit english-language-development-grades-k-to-2 5

I read s05.md in full with its rendered facts, the governing frame and scope, the 22 day rows, and the kindergarten progression rows and their grade 1 handoffs. As found, the starter had the calendar and day list, but a teacher had no retrieval prompts, assessment items, or plan for withdrawing language support. Seven hard faults were repaired in s05.md. One remains in the governing ledger: the copied schedule assigns the day 129 vote-language self-check to Social Studies Inform and omits SI Argue from the vote practice on two more days. The table gives the original line numbers for findings in the starter.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv:130, 131, 133 (s05.md:107, 108, 110 as found) | FIRM | Day-to-skill alignment | Day 129 asks what “because” does in a vote turn and how the child's own turn measures up. Its only skill and code describe informing about social studies content. Days 130 and 132 also explicitly require a vote turn and omit its skill and code. | Recode day 129 to kindergarten SI Argue. Add SI Argue alongside SS Inform on days 130 and 132, then refresh the copied rows. Exact cells below. |
| s05.md:39–56 | FIRM | End-of-unit assessment | Both check days contained placeholders. There was no heard text, picture key, talk or writing prompt, or way to judge a child's response at any entry point. | Supply a two-clue listening choice, an independent helper page, a helper description, and a reasoned vote. Give the second group fresh scenes, with look-fors, meeting and missing samples, and accommodations. |
| s05.md:1, 11–18 | FIRM | Language sequence | “Unit 5: Unit 5” omitted the frame title. Blank fields left no route from the host content to an independent description and vote or withdrawal by entry point. | Name Helpers and work. Model the helper text and vote turn, change audience, teach comparisons and replies, and date the removal of each entry point's support. |
| s05.md:22–35 | FIRM | Handoff and retrieval | The handoff and all three retrieval prompts and responses to a miss were blank. Naming earlier rows gave no way to find out what children could use. | Connect the Unit 4 and grade 1 seams. Elicit a class job on day 114, a topic-and-facts map on day 115, and a reasoned preference on day 120. Give a model and retry for each miss. |
| s05.md:58 | FIRM | Daily evidence | No goal map or exit evidence existed for any of the 19 teaching days. | Provide one goal verb, exit kind, fresh exit and distinct practice for every day from 114 through 132, with keys or contrasting samples. |
| s05.md:64–72 | FIRM | Diagnosis and response | The lone blank error row and blank response allocation gave no basis for marking the checks or grouping 30 children for reteaching. | Tie observed answers to possible reasons and repairs. Budget each check sitting, paper marking and the four-group maximum on respond day 135. |
| s05.md:76, 84–86 | FIRM | Materials, access and sensitivity | The plan depended on unnamed, unwritten texts and offered no paper materials, accessible response path, or guidance on the work-related sensitivity flagged in the frame. | Supply the model and listening text, specify the uncaptioned scenes, name the sources and rights basis, and give access options and a sensitivity read focused on family employment assumptions. |
| s05.md:80 | FIRM | Family communication | Field 9 contained only a writer prompt. The frame and ELD approach require the language goal, frame and home activity in English and Spanish. | Give both versions using an optional picture or story and a reason in the family's chosen language. |
| s05.md:7 | SOFT | Section length | The starter requested a possible break in the single 22-day section. The present section can run as scheduled. | For the lead, consider retaining 5.1 for days 114 to 123, “Describe helpers and try a reason,” and starting a second section on day 124, “Build a claim chart and vote,” through day 135. Current item ownership remains 5.1. |
| days.csv:123 | SOFT | Host timing | Work and trade opens in week 25, but the reference calendar first places the specific goods-and-services skill in week 27. Knowing the two category names in advance would give some children an advantage on day 122. | Add the short day 122 introduction below to the ledger note. The unit plan supplies it. |

Counts: 8 FIRM, 2 SOFT.

For the layer above:

- In data/plans/english-language-development-grades-k-to-2/days.csv, day 129, replace the skills cell with `k-si-argue` and the codes cell with `~WIDA.ELD-SI.K-3.Argue`. On days 130 and 132 append `k-si-argue` to skills and `~WIDA.ELD-SI.K-3.Argue` to codes. Preserve all three goals and the existing SS entries on the two mixed days. Refresh the three day-list rows after the ledger change. This is the outstanding FIRM.
- Two advisory changes: consider the day 124 section break above. Append to day 122's note: “Just in time: show bread a baker made and a crossing helper at work. Name the bread as a good and helping someone cross as a service before the first sort.”

For the layers below: none.

Checked:

- The frame's “Helpers and work” row, seams, models, safeguards and year-end check; the scope's Unit 5 section, shorter path and course checks; the two kindergarten skill rows, three one-hop successors, and all three named standards in the local WIDA words file. The course has no DEFAULTS.md. The ELD rubric, lens, approach and shared unit fields supplied the context.
- All 22 schedule rows compared word for word with the CSV after the edits. Section 5.1 owns all items. Checks are days 133 and 134, response is day 135, and no readiness check is scheduled. The record carries unscored into days 136 and 137. The year-end response is day 138.
- The frame requires children to “hear a description of a helper not studied and pick the picture; describe a new helper to the teacher; give a vote turn with a reason.” The day 133 note also assigns “the heard part and the drawing or writing task” to the whole class. Field 5 now tests each separately. The day 134 group gets new oral scenes. All three entry points have conditions for an independent response.
- Both check sittings fit 30 minutes. Day 133 uses 5 + 3 + 20 + 2. Day 134 uses 3 + 20 + 5 + 2. Each 20-minute block accommodates 15 one-minute conferences plus 5 minutes of flexibility. Paper marking takes 30 minutes outside the sittings. Day 135 uses 3 + (4 × 6) + 3 minutes.
- The initial unitplan.py check reported TODO(writer) at rendered lines 11, 28, 29, 30, 31 and 34, with “22 more TODO(writer) lines,” a missing Spanish note at rendered line 120, and a missing Goal map. The final check printed PASS for s05.md and no Unit 5 section-file findings.

**Late leans**

- `k-ss-inform` to `social-studies:ssk-goods-services-money`: (c), add the just-in-time teach above. The overlapping host window allows the unit to open with previously taught class jobs. Day 122 teaches the language from two concrete cases before children sort on their own.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 5, lines 39 to 68: wrote and keyed the four assessment items, with entry-point samples, fresh second-day scenes and access options.
2. Fields 1 and 2, lines 1 to 17: restored the unit title and supplied the host-language sequence, entry points and withdrawal days.
3. Fields 3 and 4, lines 19 to 37: identified handoffs and returns and supplied the three retrieval tasks and repairs.
4. Field 5, lines 70 to 92: mapped all 19 teaching days to exit and practice shapes.
5. Fields 6 and 7, lines 94 to 108: supplied the diagnostic register, marking time, 30-child schedules and reteaching groups.
6. Fields 8 and 10, lines 110 to 114 and 122 to 126: specified the print materials, accessible participation, source basis and sensitivity work.
7. Field 9, lines 116 to 120: supplied the English and Spanish family note.

unitplan.py check: 0 failures on s05.md. Result after fixes: FAIL. The remaining FIRM requires the days.csv corrections above.
<!-- read-hashes {"unit:english-language-development-grades-k-to-2:5": {"docs/courses/english-language-development-grades-k-to-2/s05.md": "d42830017899e0d7"}} -->
