STATUS: PASS
Line: unit physical-education-grades-6-to-8 12

The cold read of s12.md with its rendered facts, frame, scope and sequence, days.csv, progression handoffs, five indicators and shared PE guidance found a starter with 26 writer placeholders. The read as found was FAIL. The span and all 14 day rows were correct, but the starter lacked the instruction, safety controls and evidence needed to teach and check those goals. The eight findings below use original file lines and group related placeholders. All were fixed and the merged plan passed the contributor recheck.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:78,86-88 | FIRM | Striking safety | The supply and source fields are blank. The repeated equipment note leaves no procedure for safe spacing, retrieval, doubles, reduced space or injury. | Mark buffers and stop lines, keep supports outside runoffs, stop before fetching, split doubles across paired courts and specify weather, equipment and medical alternatives with safety sources. |
| s12.md:46,53-54,58 | FIRM | Motor evidence | Serve and stroke rows are placeholders. The teacher cannot check five serves or a three-stroke rally alone and against a partner. | Use items 1 to 4 for each serve form to named zones on 159 and 160. Carry 5 to 8 from 155 and 157 by length and side. Give the guide, contrasting samples and access options. |
| s12.md:55-58 | FIRM | Strategy and conduct | Neither matching three strategies to situations nor using one in play has a task or key. Field 2 also lacks the conduct review tag. | Mark ~SHAPE.S3.8.9 as Unit 11 review. Use 9 for three distinct pairs on 160 and 10 for one observed restart on 158 closed on 160. |
| s12.md:1,10-17 | FIRM | Skill sequence | The title repeats the number and no teaching replaces the prompts. Games and assessment have no watched first attempts or withdrawal point. | Restore the frame title, question and grade outcomes. Model on 148 to 151, change practice conditions, then withdraw cards before stations on 155. |
| s12.md:21-22,35-37 | FIRM | Entry and handoff | Three empty prompt cells include day 147, which the scope reserves for midyear response. No baseline procedure or repair connects prior tries to the check. | Explain the 147 note, retrieve Unit 7 and Unit 6 on 149, revisit the hard moment on 151, give on-the-spot repairs and watch toss and step on 149. Name the later uses. |
| s12.md:60 | FIRM | Teaching evidence | No goal map or daily transfer evidence covers the eleven teaching days in the single section. | Pair each day with a different practice and exit case, supply E148 to E158 with observable answers, and connect each to its day in the merged plan. |
| s12.md:66-74 | FIRM | Time and response | The error register and allocation have no usable entries. The teacher has no way to observe 30 students, sort marks or run the required response. | Map A to I to repairs, distribute stroke and conduct watches, time the two rotations, separate sheet marking and use day 161 once for cue groups. |
| s12.md:82 | FIRM | Family access | The required English and Spanish field contains only a writer prompt. | Supply both summaries with the weekly minutes, short breaks and a home movement option. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:
- The original checker listed s12.md writer prompts, missing ~SHAPE.S3.8.9, missing Spanish and a missing goal map. After fixes it printed PASS docs/courses/physical-education-grades-6-to-8/s12.md. No u12-*.md lines appeared.
- Section 12.1 spans 148 to 161. All 14 day-list rows matched days.csv word for word before and after. Band school days 241 to 265 give grade 7 days 81 to 105. Counts are 4 understanding, 4 fluency, 3 application, 2 check and 1 respond.
- The 147 note explains prior use. Its retrieves cell is empty. The 149 opening takes 2 + 6 x 1 = 8 minutes. The reduced schedule drops 152, 153, 154 and 156, opening 155 with ten minutes of serve stations.
- The progression rows and one-hop links support the four forms, both lengths and both sides, three strategies with one used, and the later Unit 17 retrieval. The year-end sample is serves on 190 and strategies on 191. The review of conduct stays with Unit 11.
- The days.csv goal on 159 calls for hand serves "underhand and overhand, into the court to a named zone in the rotation" and 160 calls for "tool serves, underhand and overhand, to a named zone, each marked apart". Frame row 12 requires "forehand and backhand strokes with a short and a long tool, each marked apart" and "name three strategies and when to use each". All remain in section 12.1. The five serves per form are the plan's application of g7-serves.
- Each rolling watch uses 6 x (5 x 26 + 20) seconds = 15 minutes inside focus. Each check allows 6 x (10 x 20 + 25) seconds = 22.5 of 23 minutes. Gear, instant activity, warm-up, rotation, cool-down and closure total 4 + 5 + 5 + 23 + 3 + 5 = 45. Day 160 uses closure for knowledge. The 35-minute version allows 6 x 210 seconds = 21 minutes with balls staged and adjacent courts alternating. These are planning estimates, untested in class.
- Checked the named indicators, exit cases, cue keys, access, disclosure and reset guidance, indoor and low-equipment paths, and the frame's Nova Scotia guide for court spacing and supervision. The separate safety and sensitivity reads remain prepublication work.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:
1. Fields 8 and 10 and U5 and U9 now specify the safety controls, sources and alternatives.
2. Field 5 now contains separate serve and stroke tasks, marks and examples.
3. Fields 2 and 5 now distinguish conduct review, strategy use and knowledge.
4. The title and field 2 now carry the frame question, watched sequence and withdrawal.
5. Fields 3 and 4 now place the handoffs, retrieval prompts, repairs and baseline.
6. Field 5 and the merged U fields now map the eleven teaching days to transfer evidence.
7. Fields 6 and 7 now allocate marks, time and response by cue.
8. Field 9 now gives both family summaries.
unitplan.py check: 0 failures on s12.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-6-to-8:12": {"docs/courses/physical-education-grades-6-to-8/s12.md": "ffaf650a05e9ea82"}} -->
