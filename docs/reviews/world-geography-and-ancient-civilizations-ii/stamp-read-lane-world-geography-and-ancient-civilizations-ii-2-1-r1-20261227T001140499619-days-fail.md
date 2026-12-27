STATUS: FAIL  
Line: days world-geography-and-ancient-civilizations-ii 12-15

I read days 12-15 in order, including their teacher, student, home and shortened paths, all twenty practice rows, four exit rows, associated wrong answers and handbacks. I also checked the adjoining handoffs on days 11 and 16. The four days teach the central content and collect individual exits. The day-specific faults are a missing planned discussion and contradictory promises about when repairs occur. The shared engine, timing, source and retrieval faults are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d012.md:47-63` | FIRM | lost | Section field 7 (`u02-1.md:154`) explicitly plans “Which evidence could survive without a written account?” Neither the day's instruction nor its five practice rows asks it. P12-4 asks which band uses inherited evidence. That does not ask students to distinguish surviving physical evidence from a written account. | Add the planned question to the day 12 source discussion and give it a practice row. Accept human remains or settlement evidence with an explanation of how it could survive without a written account. Use the existing Together discussion time. |
| `d013.md:96` | FIRM | handoff | Tomorrow promises to repair I, S and T before studying caste. Day 14 begins teaching caste at `d014.md:37` and performs those repairs at lines 53-55. `handbacks.csv:21` and the unit's line 213 place the repair in On your own. The promised order and actual order contradict each other. | Change Tomorrow to say the three contrasts occur during the first five minutes of day 14's independent block, before students complete their own caste charts. Preserve the existing receiving slot and all three contrasts. |
| `d015.md:93` | FIRM | handoff | Tomorrow promises the C repair before studying Buddhist teachings. Day 16 retrieves the distinction at line 31 but teaches the Four Noble Truths at lines 37-43 before rebuilding both rows at lines 55-57. The five-minute repair is correctly routed to On your own by `handbacks.csv:25`. | Promise the opening retrieval and the five-minute chart repair during day 16's independent block, before the independent discourse response. Keep the receiving day's full repair. |
| `d012.md:14-17,25,57` | SOFT | handoff | The evidence repair needs each student's assigned day 11 transfer panel. Day 11 explicitly leaves it with the student, so the repair is possible, but day 12 lists only private notes and `materials.csv:31` records use on day 11 alone. | List the retained day 11 transfer panel in day 12's materials and tell the teacher to have students retrieve their assigned panel from the folder. Extend the material's used days to 11 and 12. |
| `d012.md:37` | SOFT | content | The model ends with the incomplete sentence “Buddhist traditions teach .” The teacher must supply the example during the very attribution repair the page is meant to model. | Use the opening appeal as the complete example. Contrast “Everyone must agree” with “In this public appeal, Ashoka asks people to respect other traditions.” Identify the modern summarizer separately. |
| `d012.md:55` | SOFT | one-adult | Students outside the repair group have five minutes to underline two dates and check the ends against their timeline. The work is named, but there is little to sustain a student who has already placed both dates correctly. | Have students verify the number of century intervals, label the source of each band and write why one endpoint remains uncertain. Keep all work personal and use the existing timeline. |
| `d013.md:58,88` | SOFT | timing | The shortened path has five supervised minutes for fifteen remaining paragraphs. At 15 × 20 seconds = 300 seconds, every second is committed. The subsequent revision is explicitly separate, which prevents a definite double booking. | Start with papers open in desk order. Specify that any delayed check takes place before that student's separately supervised revision. If the revised short schedule retains the silent check, complete the second fifteen there. |
| `d014.md:45-49,57` | SOFT | content | The teacher asks students to classify the readings by ideal or practice, although Source A describes both a textual ideal and local membership. A student can reasonably identify both. The existing practice key accepts a matching ideal but gives little direction for this mixed case. | Tell students to identify the particular claim they are classifying. Accept a separately supported local-practice entry from A as well as its textual ideal. |
| `d015.md:43,55` | SOFT | content | The earlier chart has columns for ideal or practice, persistence and time. The Law row can be misread as evidence that legal protection was practiced everywhere. The teacher warns against this, but the table gives no explicit place to record the distinction. | Direct students to enter “legal rule” in the second column for Law and “documented action” for Organizing. Put the possible persistence of exclusion in the next column with its evidence limit. |

**Counts:** 3 FIRM, 6 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 12 | 1 | 3 |
| 13 | 1 | 1 |
| 14 | 0 | 1 |
| 15 | 1 | 1 |

**Data fixes for the lead:**

- Add `s02-P12-6` to `items.csv`, stretch 2, unit 2.1, day 12, practice 6, Together, teacher-judged, `MA.7.T1b.2b`, part `traditions`, skill `ss7-hinduism-caste`. Stem “Which evidence could survive without a written account? Explain how.” Accept surviving physical remains with a supported distinction from written testimony. Include a matching sample and a nonmeeting sample. Add a `wrongs.csv` row for “Only a written teaching can tell us anything about the past,” using `x` for this unscored response.
- Include `s02-P12-6` in the retained-practice list in `handbacks.csv:20`. Update the day version.
- `materials.csv:31`, transfer panel, change `used_days` from `11` to `11 12`. Retain the existing folder arrangement.
- Keep the existing five-minute `own` routes in `handbacks.csv:21,25`. The timing promises in the day prose need correction.

**For the layer above:** The section report identifies the shared short-path, individual-check order, reserved synthesis, day 13 retrieval and day 15 source-caption corrections. No change to the unit's goals or standards is needed.

**Checked / not checked:**

- **Mechanical checks.** Both day-shape reports and the frame check passed. The full filtered lesson check stopped at the sandbox's temporary-directory restriction. `lesson_course.py` with browser printing disabled reported zero failures in all four days and their pieces. Its four notes concern the kit number 21. Printed sides and slip fit remain unverified.
- **Engine and minutes.** The ordered full-day allocations are 8+11+8+13+5+5, 6+11+7+15+5+6, 6+12+8+14+5+5 and 6+10+10+14+5+5. Each totals 50. Fifteen simultaneous pairs need two elapsed minutes for one minute each way. Distribution and collection have one minute each. The full repair paths restore 13, 15, 14 and 14 individual minutes through silent checking. The shortened paths lose that replacement, as counted above.
- **Individual checks.** All four days contain a permitted mark-the-page showing, an all-student scan and a corrective teacher move at `d012:49-51`, `d013:46-48`, `d014:47-49` and `d015:45-47`. The issue is their placement after paired work. All four Warm-ups elicit written retrieval, and every exit is answered individually.
- **Marking and home.** Thirty slips at twenty seconds take ten minutes on days 12, 14 and 15. Day 13 allows thirty seconds each, fifteen minutes, with a stated reason. Home totals are 35, 36, 35 and 35 minutes. Kit 21's teacher-prose ceiling supersedes the older default under `voice.txt:1-4`.
- **Reading load.** Using `lesson.words()`, the student frame, all current-day stems, source sheet and evidence card total 382, 340, 252 and 241 words respectively, counting even duplicated prompts and read-aloud material. Day 15's retained chart adds 33 words. Day 12's longest prior panel adds 79 words, offset by the 90-word credit and notice explicitly read aloud. No demonstrated 400-word overrun.
- **Safety and access.** No role-play of exclusion, assignment of caste, disclosure of family beliefs or unsafe physical task. The rotated inset and its north-left key agree. The home routes preserve an independent exit. No classroom trial or visual-quality judgment.

**Exit and check trace**

| Item | Where the required knowledge was taught | Where I looked for the answer and what I found |
|---|---|---|
| `s02-X12` | `d012.md:37-43,47-59` and `sources-12.md:19-25` teach attribution, migration, ancestry, related speech and development within Vedic traditions. | Checked the title, worked timeline, all three summaries, practice stems, teacher talk and `evidence-12.md:11-13`. The practice synthesis breaches the section's reserve, counted above. The full explanation rejecting a single founding invasion is not printed for copying. |
| `s02-X13` | `d013.md:36-48` and `sources-13.md:13-29` teach sacred texts, divine diversity, dharma, karma, rebirth, liberation and attribution. | Checked the definitions, arrow model, both strips, conduct comparison, partner check and `evidence-13.md:11-13`. The invented account supplies evidence to interpret. Students must supply the concept names and connect them to the account. No complete same-question answer is given. |
| `s02-X14` | `d014.md:37-49,57` and `sources-14.md:11-17` teach varna, jati, inheritance, marriage boundaries and uneven development. | Checked both readings, the chart, the teacher's mechanism model, partner check and `evidence-14.md:11`. The new nested example requires applying both levels of classification. The worked mechanism is a permissible daily model. |
| `s02-X15` | `d014.md:49`, `d015.md:35-47,55` and `sources-15.md:12-20` teach discrimination, legal abolition, continuing barriers and organized resistance. | Checked the prior chart, legal and campaign summaries, headings, teacher explanation and `evidence-15.md:11-13`. The well dispute is withheld until the ticket. The student must connect the legal protection to the particular denial and challenge. |
| `s02-E2`, section-owned assessment preparation | `d014.md:37-49,57` and `d015.md:35-47,55` supply the classification, formation, harm, legal change, persistence and resistance components. | Checked the practice sheets, record, unit item, item ledger and section reserve. The assessment's complete four-category list and combined packet are absent from these teaching pages. The actual day 24 delivery was not read. |

The exit judgments above use the supplied text and verified sources listed in the section report. No additional factual conclusion rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:12": {"courses/world-geography-and-ancient-civilizations-ii/u02-1/d012.md": "8f12950c2ab7884a"}, "day:world-geography-and-ancient-civilizations-ii:13": {"courses/world-geography-and-ancient-civilizations-ii/u02-1/d013.md": "dd890fe5bffeade1"}, "day:world-geography-and-ancient-civilizations-ii:14": {"courses/world-geography-and-ancient-civilizations-ii/u02-1/d014.md": "863c4028a6be1799"}, "day:world-geography-and-ancient-civilizations-ii:15": {"courses/world-geography-and-ancient-civilizations-ii/u02-1/d015.md": "42cd05ca3ba96212"}} -->
