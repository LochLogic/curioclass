STATUS: PASS
Line: unit computer-science-grade-2 1

Read docs/courses/computer-science-grade-2/s01.md in full, with its facts from plan_facts.py. I judged it against the frame's unit 1 row, its seams, models, safety and sensitivity lines, and the mid-year check row. I also read the scope's unit 1 section and course-level checks, days.csv days 1 to 6 (and 11, 12 where they name unit 1), the progression rows g2-io-parts, g2-benefits-harms and g2-online-consequences with their assumes and hands_on, the computer science APPROACH, the lens, UNIT-PLAN and the three CSTA statements. The plan agrees with the layers above:
- Day span, kinds and codes per day match.
- The day list matches days.csv word for word (checked by script).
- The retrieval rows match the `retrieves` column.
- The spoken E2-SYS-HW-11 part on days 3 and 4 (15 children at about 24 seconds each, about 6 minutes) matches the frame and days.csv.
- The day 5 sitting fits: 2 + 10 + 15 + 3 = 30 minutes. Day 6 also fits: 3 + 5 + 10 + 8 + 4 = 30.
- The four device versions, the technical-staff line, the safety and sensitivity controls and the "If a student tells you something" steps are all present.
- Every item key traces correctly.

Verdict as found: PASS, 0 FIRM. The SOFTs below are item-quality and completeness notes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:55 | SOFT | item cue / one ask | The E2-SYS-SE-12 item asks three questions. Its "How might someone else see it later?" also hands the child the idea that error G tests. | Ask once: "What could happen next to this post, and to whom?" Keep the look-fors. |
| s01.md:51 | SOFT | item cue | The item text names each part ("A camera captures...") beside the picture. If that text is read aloud, the name-matching is given away. | Add: "Read the actions aloud without naming the part." |
| s01.md:53 | SOFT | item security | All 15 children on a day get the same unseen action card, and later children may overhear earlier answers. | Rotate two or three action cards each day. |
| s01.md:47 | SOFT | time | The 10-minute paper part holds three tasks (match and mark three parts, build the print path, and draw a benefit, a harm and a remedy). That is tight for drawing at grade 2. | Offer picture choices to circle on the chart item. |
| s01.md:90 | SOFT | APPROACH field 8 | The tool line has no link to the course's TOOL-ASKS.md, because the file does not exist yet. The frame's $4 unit cost is not stated. | Add "TOOL-ASKS.md: not yet written" and "About $4 printing (frame)". |
| s01.md:3 | SOFT | header | The UNIT-PLAN line "A plan, not a lesson: nothing here is built or tried with children" is missing. Section 10 covers it in part. | Add the line. |
| s01.md:28 | SOFT | completeness | "Comes back" leaves out the day 8 and day 9 retrievals of unit 1 rows (days.csv). | Add "Days 8 and 9 retrieve a part card and a pretend-page card." |

Counts: 0 FIRM, 7 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Header, day span, kinds, sections and the day list against days.csv (script comparison: all six rows identical)
- Codes and skills per day, assessed days, the retrieval rows and the readiness line ("Retrieval only", as the frame and scope set)
- The frame's unit 1 row: anchor, out-of-scope limits, the touchscreen rule, practices (IC3, IC5, ESR1, ESR2), dispositions, the tool and what Curio Class writes, and the sensitivity notes
- Mid-year check sampling of unit 1 (E2-SYS-HW-11, E2-SYS-SE-12, with E2-SYS-IM-13 carried)
- The anchor carried, withdrawn and first built alone; three unplugged days counted
- Every item:
  - Each is one goal and a new case.
  - Keys and miss letters are traced: print path mouse, box, printer; error letters A to H.
  - Teacher-judged items have look-fors and two samples.
- Time arithmetic:
  - Day 5: 2 + 10 + 15 + 3 = 30.
  - Day 6: 3 + 5 + 10 + 8 + 4 = 30.
  - Days 3 and 4: 15 children at 24 seconds is 6 minutes.
  - Day 2: 3 + 12 + 4, with 11 minutes left.
- Device rules: four ways, no microphone, no account, offline. Safety: two hands, cords, batteries, low volume.
- Sources: links carry no tracking parameters, and the rights notes are stated. Also checked: US spelling, no em dashes, no product names.
- unitplan.py check

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:computer-science-grade-2:1": {"docs/courses/computer-science-grade-2/s01.md": "f85aec19966a1198"}} -->
