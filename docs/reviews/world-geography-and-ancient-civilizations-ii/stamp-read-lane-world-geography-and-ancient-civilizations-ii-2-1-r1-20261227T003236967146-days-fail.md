STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 12-15

I read days 12 through 15 in order, including their teacher, student, home and shortened routes, and traced all 25 practice and exit rows to their materials and handoffs. The ordinary printed lessons provide meaningful retrieval, individual evidence, source-based writing and fresh exits. Two operational faults remain in the day files. The day 13 recording shortfall is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d012.md:14-17,25,57-59 | FIRM | lost | The required day 11 repair explicitly uses the student's assigned transfer panel. Neither the materials nor the print or dependency lines identify it, and materials.csv:31 lists day 11 alone. The private teacher notes cannot supply the student's original detail and decision. This breaks the material requirement for a step that depends on that exact paper. | Add the retained day 11 transfer panel to materials and identify the five possible existing panel files in `leans_on`. During preparation verify that each affected student's assigned panel is in the private folder. Use the retained copy, with a matching replacement if necessary. Add day 12 to the transfer panel's `used_days`. |
| d013.md:44-58,74, d014.md:49-61,75, d015.md:47-57,71 | FIRM | engine | The printer-free direction permits students to copy only the organizer. Day 13 has no organizer containing the two passages, yet every student must draw an action-to-character arrow, annotate the Jewish text and compare two personal texts. Days 14 and 15 similarly require individual passage marks and source-based chart work. This contradicts ENGINES.md:99, which requires each student to hold the source used independently, and u02-1.md:57, which provides for recording board panels. | Replace the repeated printer-free direction with a specific notebook route. Provide the short credited excerpts or summaries in advance on reusable handwritten sheets, or have students record the necessary source clauses and speaker labels during the guided reading. Keep both sources available together for individual comparison. On day 13 explicitly provide both strips and require the arrow on each student's own copy. |
| d012.md:51,65,133, items.csv:126 | SOFT | content | The printed Partners question asks which band uses inherited evidence, the same identification already made and checked in Together. The teacher directions additionally require chronological order and justification of an uncertain endpoint, which the printed question and key omit. The teacher can still deliver the intended task orally. | Revise `s02-P12-4` to ask students to check the band order and explain why one endpoint cannot be dated precisely. Retain the inherited-evidence identification in Together. Update the corresponding answer, samples and wrong-answer row. |
| d012.md:37 | SOFT | other | The modeled attribution ends with the incomplete sentence “Buddhist traditions teach .” It demonstrates a reporting frame without a complete attributed statement. | Use the already introduced appeal and model “In this public message, Ashoka asks people to respect other traditions.” Then distinguish the ruler's message from evidence of individual belief. |
| d012.md:57 | SOFT | timing | Students outside the repair group receive five minutes to underline one date range and check its two endpoints. This is thin independent work for the whole interval, although their subsequent comparison and silent check protect the independent-work floor. | Ask them also to label the evidence behind each band and write why one band has dotted ends. |
| d013.md:38, sources-13.md:13-15 | SOFT | content | The direction to circle speakers is less usable because the two summaries have generic speaker labels. This is the section-piece issue already counted above. | Use the revised speaker labels from the section report. Do not count this again as a separate day finding. |
| d014.md:59, materials.csv:50 | SOFT | handoff | The I repair asks students to circle both speakers from yesterday's accounts. The day 13 strips are retained, but the day 14 preparation does not explicitly bring them out, and the source-sheet row omits day 14. | Include the retained day 13 account sheet in the day 14 repair materials and put it in the affected students' folders before class. Add day 14 to its existing materials row. |

Counts: 2 FIRM, 4 SOFT. The repeated speaker-label observation is counted only in the section report.

- Day 12: 1 FIRM, 3 SOFT.
- Day 13: 1 FIRM, 0 SOFT.
- Day 14: 0 FIRM, 1 SOFT. The printer-free fault continues here.
- Day 15: 0 FIRM, 0 SOFT. The printer-free fault continues here.

Data fixes for the lead:

- `materials.csv:31`, `transfer panel`, change `used_days` from `11` to `11 12`. Append “Retain the assigned panel for the day 12 evidence repair.”
- `materials.csv:50`, `sources-13.md`, change `used_days` from `13 23 25` to `13 14 23 25`.
- `items.csv:126`, `s02-P12-4`, retain the ID and practice part. Suggested stem: “Check the order of your timeline bands. Why should one endpoint stay uncertain?” Suggested answer: “The movement estimate can be placed on the scale. Later reflection belongs within the longer Vedic tradition. The accounts give no exact beginning for that tradition.” Set the look-fors to order and an evidence-based reason for uncertainty. Update both samples and increment the item and day versions.
- `wrongs.csv:175`, `s02-P12-4`, replace the shown response with “The movement estimate proves the exact year the religion began.” Use error A and align the note with the revised look-fors.

For the layer above: Apply the section report's day 13 schedule correction. No unit-plan, frame, progression or days.csv goal change is needed.

Checked / not checked:

- **Engines.** All four days use the assigned `sources` engine. The ordinary printed routes open with visible retrieval and carry `Show: mark the page` with an all-student scan and correction at d012:49-51, d013:46-48, d014:47-49 and d015:45-47. Each ends with an individual exit and a Tomorrow instruction. The printer-free exception is recorded above.
- **Minutes.** Full-day sums are 8 + 11 + 8 + 13 + 5 + 5, 6 + 11 + 7 + 15 + 5 + 6, 6 + 12 + 8 + 14 + 5 + 5 and 6 + 10 + 10 + 14 + 5 + 5. Each totals 50. Short repair schedules total 45. The first and final minutes cover distribution and collection. Fifteen simultaneous pairs at one minute each way require two elapsed minutes. The regular partner check adds three written minutes.
- **Individual work.** Without repairs, the four independent blocks are 13, 15, 14 and 14 minutes. With a five-minute teacher repair and the converted silent check, affected students retain 8 + 5, 10 + 5, 9 + 5 and 9 + 5 individual minutes respectively. These meet the 13-minute floor. The short day 13 recording issue is detailed in the section report.
- **Marking.** Thirty × 20 seconds = 10 minutes on days 12, 14 and 15. Thirty × 30 seconds = 15 minutes on day 13, with a stated reason. Its separate comparison checklist takes another ten minutes during instruction.
- **Reading load.** Using `lesson.words()`, the student frame, all question stems including the exit, current source sheet and evidence card total 378, 349, 252 and 246 words respectively before removing duplicated prompts or teacher-read material. The longer retained-paper routes remain within 400 after the specified read-aloud exclusions. Day 12's longest prior panel adds 79 words, while its read-aloud reproduction notice alone removes 90. Kit 21's teacher-prose allowance applies under `voice.txt:1-4`.
- **Home and safety.** Home schedules total 35, 36, 35 and 35 minutes. The pages provide written alternatives, avoid personal religious and caste disclosures, and do not assign identities or simulate exclusion. No dangerous handling is required.

**Question-by-question evidence check**

| Item | Where taught or retrieved | Where its answer was checked |
|---|---|---|
| X12 | d012:37-43,47-61, sources-12:19-31 | Checked the appeal, research summary, community account, timeline, oral explanation and evidence-12:11. The combined migration and founding argument is reserved. Students must draw the distinction themselves. |
| X13 | d012:39-43, d013:36-50, sources-13:13-31 | Checked the two accounts, vocabulary, board arrows, both strips and evidence-13:11-13. The invented account supplies the situation. Students must identify and connect the four principles and qualify the generalization. Definitions in view are ordinary daily support. |
| X14 | d014:37-51,57-65, sources-14:11-28 | Checked the readings, marriage explanation, class chart and evidence-14:11. The nested example is reserved. Students must apply the two classification levels and explain persistence. |
| X15 | d014:53, d015:35-49,53-61, sources-15:12-27 | Checked the prior chart, law, campaign account, headings and evidence-15:11. The public-well dispute is new. The response must connect legal protection to continuing exclusion and organized action. |
| P12-1 through P12-6 | d001:39-41, d011:58-62, d012:31-65 | Checked the inset, appeal, population evidence, community account and marked timeline. The partner repetition is listed above. |
| P13-1 through P13-5 | d002:39-45, d012:39-61, d013:32-64 | Checked the covered recall, island prompt, two text strips, attribution model and paragraph criteria. Both texts support the keyed comparison. |
| P14-1 through P14-5 | d003:35-37, s02.md:44, d014:31-65 | Checked the rain and farming retrievals, classification text, Ambedkar interpretation and chart. The keyed distinction between textual ideal and historical interpretation is supported. |
| P15-1 through P15-5 | d004:35-53, d014:37-61, d015:31-61 | Checked the land-use prompt, retained chart, law and organizing sources and candidate headings. The legal and campaign claims are supported. |
| Unit item 2, preparation only | d014:37-61, d015:35-57 | Checked the formation, harm, legal change, continuity and resistance components against s02.md:57,70,152 and items.csv:95. The complete assessment combination is withheld. Day 24 itself is outside this read. |

- **Handoffs.** Day 11's returned reflection is documented at d011:62,90 and handbacks.csv:18. Days 13-15 take the preceding exits and provide the matching contrasts. Day 16 explicitly receives E15 at d016:25-31,55-57. Day 17 reopens the timeline. The later planned returns are present in section 2.3.
- **Mechanical checks.** Both day-shape reports and the frame check passed. The nonprinting lesson rerun reported zero scoped failures. The four NOTES about the number 21 refer to the kit header. Rendered print fit was not checked. No facts in this verdict rely on memory, and no files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:12": {"courses/world-geography-and-ancient-civilizations-ii/u02-1/d012.md": "d5757ec937359f61"}, "day:world-geography-and-ancient-civilizations-ii:13": {"courses/world-geography-and-ancient-civilizations-ii/u02-1/d013.md": "d83460b73152fdd8"}, "day:world-geography-and-ancient-civilizations-ii:14": {"courses/world-geography-and-ancient-civilizations-ii/u02-1/d014.md": "b56e617091c85f46"}, "day:world-geography-and-ancient-civilizations-ii:15": {"courses/world-geography-and-ancient-civilizations-ii/u02-1/d015.md": "129f78c4ac96a54e"}} -->
