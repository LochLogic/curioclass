STATUS: PASS
Line: unit physical-education-grades-6-to-8 10

I read s10.md in full, including its rendered facts, against the grade 7 frame and scope, the 12 day rows, the three owned progression rows and their handoffs, the four named indicator entries and the PE and unit planning guidance. As found, the unit failed. The day list was intact, but the file was a starter with 25 unfinished lines. It could neither teach the sequence nor assess it. Locations below refer to the original file. The contributor recheck passed after the repairs.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:1-5 | FIRM | Calendar | The header calls the unit “Unit 10” twice and gives about two meetings a week. The regular schedule in the frame and scope has three. | Restore “Train smart” and three sessions per week. Keep days 121 to 132, school days 39 to 56 and section 10.1. |
| s10.md:10-22 | FIRM | Skill sequence | No teacher model, watched first try, cue withdrawal or path from a solo try to a changed station precedes the checks. | Model the lap and FITT on 121, effort on 122 and drills on 123. Vary the tasks on 124 to 127. Withdraw the card before practice on 128, or 127 on the short path. Name the handoffs and later checks. |
| s10.md:35-36 | FIRM | Retrieval | Both prompts and responses to missing prerequisites are blank. | Retrieve fitness parts, stretch types and pulse on 122 and drill technique on 123, with a cue and retry for each. Keep day 132 free of readiness work. |
| s10.md:40-45,55-57 | FIRM | Observation | The skill and conduct rows give no assessable performance or way to compare the baseline and check. | Repeat the day 122 steady breath watch on 130. Carry the changed station and separate privacy observation from 129. Close conduct once on 131. Give look-fors, examples and an accessible response. |
| s10.md:47-54,57 | FIRM | Knowledge | The three owned indicators have no knowledge items, keys or evidence of transfer. | Use separate plan prompts on a new cycling case, two tennis drill pairings, three private pace ratings and an explanation about a familiar hill. Key each independently with a meet and a miss. |
| s10.md:59 | FIRM | Daily evidence | No teaching day has a goal map entry or an exit. Practice before the check cannot be traced, including on the reduced path. | Map all nine teaching days to distinct practice and exit tasks. Give the prompts, examples and kept practice in the single-section plan. |
| s10.md:65-73 | FIRM | Response | There is no route from a missed cue to the practice required on 132 and no marking allocation. | Link errors A through K to repairs, separate observation and after-class marking, and use four moving rounds on 132 with an independent retry. |
| s10.md:77-87 | FIRM | Safety and access | The activity list omits operating controls for 30 movers, heat, injury, limited space and private records. Required family and source fields are blank. | Specify a checked one-way route, indoor and seated versions, water and heat steps, individual restrictions and private records. Carry the same privacy rule into both family summaries and identify the guidance and sensitivity work. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Independently compared all six day-list cells on each of 12 rows with days.csv. All matched word for word. The kinds total 3 + 3 + 3 + 2 + 1. Only 130 and 131 carry end assessments.
- Checked the four grade 6 retrievals, math rate connection, teacher-led first tries, card withdrawal, 64-session omissions, 125 fold into 127, mid-year sampling on 145 and 146 and later returns.
- Checked safety, skill and conduct marks, private ratings, alternate responses, original cases, component keys, samples and error routing. Checked the federal youth talk-test and heat guidance linked in field 10.
- Day 122 uses 3 × 30 seconds for retrieval, 30 seconds to model and 6 × 60 seconds for five students at a time, totaling 8 minutes. Days 129 and 130 fit 6 × 4 minutes of rotation within 4 + 6 + 5 + 24 + 3 + 3 = 45 minutes.
- Day 131 fits 6 × 3.5 = 21 minutes in a 23-minute focus. The half sheet takes 6 × 20 + 2 × 35 + 45 + 65 = 300 seconds including reading and checking. Marking 30 sheets at 90 seconds takes 45 minutes outside class. Day 132 has 4 × 6 minutes of response practice within its 45 minutes.
- The first unitplan.py check flagged the writer placeholders, missing Spanish note and absent goal map. The final line was `PASS docs/courses/physical-education-grades-6-to-8/s10.md`. No u10-*.md lines appeared.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:
1. Corrected the name and weekly schedule in the header, leaving the day list intact.
2. Completed the fitness sequence, cues and handoffs in fields 2 and 3.
3. Filled the retrieval prompts and repairs in field 4.
4. Set the matched baseline and pace watch and the carried station and privacy marks in field 5.
5. Wrote and timed the independent knowledge tasks and keys in field 5.
6. Linked the goal map to the exits and daily work in the merged 10.1 fields of s10.md.
7. Connected the error register to teacher marking and day 132 in fields 6 and 7.
8. Added space, safety, supports, family summaries and sources in fields 8 to 10.

unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:10": {"docs/courses/physical-education-grades-6-to-8/s10.md": "ea82ec6f0d207705"}} -->
