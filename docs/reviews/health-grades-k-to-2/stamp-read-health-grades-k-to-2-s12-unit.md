STATUS: FAIL
Line: unit health-grades-k-to-2 12

I read the full unit plan and its rendered facts against the grade 2 frame, scope and sequence, day ledger, progression and health requirements. As found, it was a starter with an accurate five-day list and no teachable sequence or usable assessment. Five hard faults were fixed in the unit plan. The day 59 source condition and two statements inserted by the facts renderer still contradict the course documents. Locations for the starter refer to the original lines.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:46-52 | FIRM | Assessment | The three owned-code rows had no items or keys. Days 57 to 60 had no exits. A teacher could collect no evidence for the check or the next day's teaching. | Fixed in field 5. Added seven unseen, teacher-judged items and four individual exits, each with a look-for and contrasting samples. All check items belong to section 12.1. |
| s12.md:10-22 | FIRM | Skill sequence | The starter provided no model, pair rehearsal or unaided attempt at decision step 4. It also left the objectives and teaching handoffs blank. | Fixed in fields 2 and 3. Grade 1 supplies strengths, habits and the first three decision steps. Day 60 models a reason, gives partners practice and feedback, then turns the card over before the final rehearsal. |
| s12.md:35-37 | FIRM | Retrieval | The three retrieval rows had no prompts or response to a miss. Teaching could not build on the specified grade 1 evidence. | Fixed in field 4. Give one five-minute retrieval on each of days 57, 58 and 60, with the relevant row, a prompt and a retry after a teacher model. |
| s12.md:58-70 | FIRM | Response and timing | There was no way to identify the missing step, form a group or carry out the day 61 response in its last five minutes. | Fixed in fields 6 to 8. Tally the separate snack slip while the class answers the other items. Rehearse the most-missed step at the end and carry other needs to day 68. |
| s12.md:70-80 | FIRM | Health safeguards and family task | The unit offered no day 57 home task, source for its vaccine instruction or teacher procedure for the food and health scenarios. | Fixed in fields 2 and 8 to 10. Use fictional cases and pictured food, give the ordinary home task in English and Spanish with a school-adult option, and identify the health sources by year. |
| s12.md:88, days.csv:60, scope-and-sequence.md:137 | FIRM | Day 59 source condition | The scope keeps a sentence about dental checkups. The ledger conditions it on the HECAT PHW module listing it. Its PreK-2 list names toothbrushing and flossing, while HBO11 covers professional examinations generally. | Open. Keep the scope's sentence as a local example, supported by CDC's dental reference. Remove the unfulfilled HECAT condition from the day 59 note and update the frame candidate to match. |
| s12.md:16-18 in the as-found facts view | FIRM | Indicator ownership | The renderer labels three indicators as first taught here and owned later. Grade 1 unit 6 already owns NHES.S1.2.1, NHES.S1.2.3 and NHES.S7.2.2. | Open. Have the renderer distinguish practice after ownership from preparation before ownership. For these three codes, print “practiced here, owned in grade 1 unit 6.” |
| s12.md:75 in the as-found facts view | FIRM | Assessment minutes | The renderer instructs the teacher to fit the assessment into five minutes. The day 61 note assigns those five minutes to response. | Open. Render “30 minutes total, final 5 minutes for response” for this row. Keep the ledger's existing allocation. |
| frame.md:287 | SOFT | PE handoff date | “Needed by” says week 1. The named snack lesson falls on day 60 in week 4. Both dates precede PE unit 18 in week 13. | Clarify the cell as “Health day 60, week 4, before PE week 13.” |
| s12.md:1 | SOFT | Unit title | The title repeated the unit number where the scope gives its name. | Fixed on the existing header line to read “Unit 12: Staying well.” |

Counts: 8 FIRM, 2 SOFT.

For the layer above: In days.csv day 59 and the frame unit 12 candidate (frame.md:254), use “Dentists give checkups too, one local example on day 59, zero days added.” This preserves scope-and-sequence.md:137. Clarify the PE handoff cell at frame.md:287 as specified above. For the lead who maintains the shared facts renderer, correct the ownership text for the three previously owned codes and the day 61 response-time label. [HECAT 2021, PHW pp. 3-4](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_phw.pdf#page=3) and [CDC, Dental Visits, 2023](https://www.cdc.gov/nchs/hus/topics/dental-visits.htm).

For the layers below: none.

Checked:

- Compared all five day-list rows with days.csv word for word. Confirmed section 12.1, four Understanding days, one Check day, school days 283 to 303, the four skill ids and six NHES ids, assessed days, the six HECAT outcomes, and the self-checks on days 58 and 60.
- Traced the four owned progression rows and their one-hop handoffs. Checked the grade 2 course-level checks, day 68 response, PE timing, privacy protections, language access, bilingual task and teacher sources. This is an ordinary unit. The course has no DEFAULTS.md.
- Matched daily exits and the unaided check against the assessment goals, including separate germ and vaccine prompts. Checked sample answers and the valuing criterion. The snack choice earns credit with any supported option.
- Checked the day 61 budget for 30 parallel responses. Setup 2 + snack item 4 + six items at 3 minutes + collection 1 + response 5 = 30 minutes. The first-slip scan takes 30 × 15 seconds = 7½ minutes within the 18. Detailed marking takes an estimated 60 minutes after class.
- Initial unitplan.py check named s12.md at rendered lines 29 to 32, 35 and 36 for remaining writer prompts (19 more summarized), line 116 for the missing Spanish note, and a separate exit-kind failure for the missing goal map. The last run printed `PASS docs/courses/health-grades-k-to-2/s12.md` and no unit 12 section-file diagnostics.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now provides the day 61 check, all four exits, scoring evidence and accommodations.
2. Fields 2 and 3 now teach the decision skill, remove the card and identify the handoffs.
3. Field 4 now gives the three retrieval prompts and responses to misses.
4. Fields 6 to 8 now connect observed errors to timed responses for a class or one child.
5. Fields 2 and 8 to 10 now provide health safeguards, the bilingual home task and the dated sources.

unitplan.py check: 0 failures on s12.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:health-grades-k-to-2:12": {"docs/courses/health-grades-k-to-2/s12.md": "1cd05f8a2ddddac6"}} -->
