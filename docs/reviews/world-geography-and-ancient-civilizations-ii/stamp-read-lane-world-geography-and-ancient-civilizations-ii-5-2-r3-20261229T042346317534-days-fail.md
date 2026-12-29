STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 55-58

I read days 55 through 58 in order, including their complete teacher, student and home pages, all 37 practice rows and six exit rows, associated wrong answers, source materials, incoming promises and receiving instructions. All four days substantively run their assigned engines. The independent-work floors hold on the stated full and short paths. One practice key requires an unstated element. The separate section-source fault is counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d056.md:50,110, items.csv:496 | FIRM | key | P56-5 asks whose conduct the duties guide and how their scope differs. A student could correctly answer “The Hindu account describes a person's duty. The Egyptian example singles out the king's ritual responsibilities.” The required look-for additionally demands consequences. That answer fully addresses the printed question but would be marked incomplete under the required key. This breaks lessons.txt rules 41 and 57. The days.csv:57 goal includes Hinduism judged through comparison, and s05.md:55 explicitly retains both dharma and karma. | Preserve the key's content. Change the stem to “Whose conduct does each duty guide? How does the Hindu account connect conduct with consequences? Explain how the duties differ in scope.” Use the revised stem everywhere through the same item ID. |
| d055.md:31, ledger.csv:915 | SOFT | content | The ledger calls the invented case an agreed sale under a new ruler. P55-1 describes the same governor appointing and dismissing an officer across the sale. It supplies no change of ruler. The actual question and key correctly test continuity of control. | Correct the ledger case description to “A governor appoints and dismisses an officer across a cloth sale.” Retain P55-1 unchanged. |
| d055.md:43-51 | SOFT | engine | Together requires marking the Egypt and China rows, but the day explicitly tells students to unfold the sheet only when On your own starts. The earlier print instruction leaves the bands folded behind the readiness questions. Notebook boards are available, and the teacher can model the rows, so the check remains possible. | State at the start of Together that students unfold the four blank rows and use their paper boards to show the requested row and position. Keep the shaded work for On your own. |
| d056.md:32, items.csv:492 | SOFT | handoff | The branch for students who overclaim contact from dates directs the teacher to P56-1, which asks about date placement and an unread sign. The teacher names the limit of dates, but the printed task never makes those students apply that distinction directly. They do have a scheduled repair. | Add “Do the dates establish that the two communities exchanged ideas?” to P56-1. Add the corresponding limit to the answer and look-fors. Keep the existing five minutes. |
| d057.md:46,108, items.csv:509 | SOFT | key | P57-6 asks generally how compulsory projects affected workers. Its key specifically requires deaths during wall construction. The card supplies that evidence, and the unit requires the human cost, but the question could leave a student thinking an explanation of compelled labor alone is sufficient. | Ask “What work did rulers force people to do, and what further harm does the wall account record?” Retain the comparison and order-limit questions. Keep the distinction between wall deaths and road construction. |
| d058.md:89, handbacks.csv:100,108 | SOFT | handoff | Tomorrow correctly sends the result to day 59. The receiving instructions disagree about where the second two minutes occur. Row 100 says Together, while row 108 says Partners. The day 59 short path drops Partners. There is a receiving slot, but its final two minutes are ambiguous. | Make the five-minute return explicit as three minutes in Warm-up and two in Together. Put the distinction into the existing two draft corrections. Keep Partners for the optional second pass. Update the receiving row and day 59 instructions together. |

Counts: 1 FIRM, 5 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 55 | 0 | 2 |
| 56 | 1 | 1 |
| 57 | 0 | 1 |
| 58 | 0 | 1 |
| **Total** | **1** | **5** |

**Data fixes for the lead**

- `items.csv:496`, `s05-P56-5`. Set `stem` to the exact revised question above. Retain `steps`, `answer` and `samples`. Increment `version` from 2 to 3 and advance the affected day version.
- `ledger.csv:915`, day 55, `kind=case`. Replace `entry` with “A governor appoints and dismisses an officer across a cloth sale.” Use the ledger correction command.
- `items.csv:492`, `s05-P56-1`. Append the contact question above. Add “The dates alone cannot establish exchange” to the answer, meeting sample and look-fors. Increment the version.
- `items.csv:509`, `s05-P57-6`. Replace the middle question with the wording above. Retain the keyed distinction and increment the version.
- `handbacks.csv:108`, `from_day=58`, `to_day=59`, `what=Remaining distinction`. Set `where` to `Together`, retain `minutes=2` and `error=E`, and specify that writers distinguish a condition from a choice while applying the two draft cues. This must share the actual two-minute activity with rows 106-107 through the same student action. Do not add another two minutes to that part.

**For the layer above**

- The section-source correction and the discrepancies between the unit dossier and `parts.csv` are recorded in the section report.
- The receiving plan `u05-3.md:113-115` and day `d059.md:32-44,75` need the same day 58 return arrangement. The ordinary route currently gives 3 + 2 = 5 minutes through Warm-up and Partners. Dropping Partners leaves only 3 of those 5 minutes if row 108 controls. The existing Together passage should explicitly finish the distinction during revision so the 45-minute lesson retains it.

**Checked / not checked**

- Both verbose `dayshape.py` reports passed. `frame.py check` returned zero failures. The standard filtered `lesson.py check` encountered the sandbox temporary-directory error. The printing-disabled `lesson_course.py` check reported zero failures on all four days and nine pieces. Its number-use notes are informational. The repository-wide printing-disabled retry had not finished at reporting time.
- Teacher prose counts are 747, 718, 725 and 726 against 750. At-home counts are 91, 118, 92 and 89 against 170 words. Home durations are 38, 40, 40 and 35 minutes.
- I checked independent reading with `lesson.words()` across the sheets and tickets. Day 55 has 166 words on its current sheet and exit before the returned Harbor material. Day 56 has about 310 after excluding the stipulated oral readings. Day 57 has about 300 on the same basis. Day 58 has about 127 including the reused map labels before counting the returned slip. The additional returned evidence and assigned excerpts remain within 400 words on the stated oral-reading paths.
- No unsafe movement, cutting by students, compulsory religious participation, identity disclosure or personal financial disclosure is required. The day 56 and 57 care notes address discrimination and forced labor. The supplied paper alternatives support the stated activities.
- I did not render final print output, independently blind-solve every practice key or test the lessons with students. Timing judgments below use the printed allocations and arithmetic. Classroom reading, writing and marking speeds remain untested.

**Engine and timing audit**

| Day | Retrieval and every-student check | Minutes, one adult and independent work |
|---|---|---|
| 55 | Warm-up retrieves control, royal authority, chronology and traits at lines 31-33. Boards at lines 43-47 have a scan and a response to both widespread and individual misses. | 9 + 10 + 6 + 15 + 5 + 5 = 50. Warm-up uses 300 + 120 + 120 = 540 seconds, including 30 × 4 seconds to scan. Teach has two five-minute responses. Two Together calls use 2 × (60 + 30 × 2) = 240 seconds, leaving 120 for modeling and correction. Coaching gives 15 + 3 − 5 = 13 minutes alone and two concurrent partner turns. The short route drops five partner minutes and retains 15 alone. |
| 56 | The date and unread-sign retrieval is at line 32. The source-author and limit check at lines 42-46 includes the teacher's response. | 5 + 5 + 5 + 25 + 5 + 5 = 50. Warm-up scanning costs 30 × 3 = 90 seconds. Together uses 65 + 120 + 90 + 25 = 300 seconds. Regular drafting uses 6 × 175 + 180 + 240 + 30 = 1,500 seconds. Returning writers use 300 + 6 × 135 + 165 + 195 + 30 = 1,500, leaving 19.5 individual minutes before collection. The teacher's 30 × 6 = 180 seconds of checks occur during writing. Dropping Partners saves five minutes. |
| 57 | The canal retrieval and returned-purpose repair are at line 32. The sign and attributed-account checks at lines 36-42 have teacher scans and differentiated responses. | 5 + 10 + 25 + 5 + 5 = 50. Together uses 30 + 90 + 4 × 120 = 600 seconds, including the 30 × 4-second attribution scan. Regular drafting uses 6 × 175 + 420 + 30 = 1,500 seconds. The retry route uses 300 + 6 × 150 + 270 + 30 = 1,500, again leaving 19.5 individual minutes before collection. The teacher checks links for 180 seconds while writers work. Partners uses 120 + 15 + 165 = 300 seconds, removable on the short path. |
| 58 | The previous contrast and ridge retrieval are at lines 31-33. The contact-evidence check at lines 43-47 includes a scan and teacher response. | 8 + 9 + 8 + 15 + 5 + 5 = 50. Warm-up uses 300 + 60 + 90 = 450 seconds, leaving 30 for passing the new sheet. Together uses 120 seconds for locating evidence and 30 × 4 = 120 for the scan, leaving 240 for reading, locating and correction. Coaching gives 15 + 3 − 5 = 13 minutes alone. The short route retains 15 alone. |

All four exits have five minutes for distribution, independent response and return. Partners speak concurrently in fifteen pairs. None requires one adult to hear all thirty explanations individually. The teacher preparation budgets total 8, 9, 9 and 8 minutes respectively. Each day ends with an individual exit and a named Tomorrow action.

**Exit-by-exit teaching and answer exposure**

| Item | Where the required thinking was taught | Where I looked for the answer and the result |
|---|---|---|
| `s05-X55` | d055.md:33-51 teaches equal intervals, BCE order, beginnings and gaps. d005.md:53 and d008.md:47-51 teach the separate evidence needed to support exchange. d052.md:54,86 distinguishes a dated object from what it can establish. | Checked d055.md:29-61, sources-55.md:11-53, the returned Harbor scenes and evidence-55.md:11-19. The new starts are supplied as evidence. Students must identify the earlier start and limit the contact claim. No same-question answer is available. |
| `s05-X56a` | d053.md:38-40 teaches patronage and religious building. d056.md:36-38 models comparing purposes across periods. sources-56.md:32-36,40,46 provides different practice examples of religious responsibilities and sponsorship. | Checked the canal model, complete India dossier, partner prompt, returned Beginnings slip and evidence-56.md:11-21. Sanchi architecture appears earlier, but the royal burial comparison and its conclusion are fresh. Students must connect sponsorship, purposes and periods. |
| `s05-X56b` | d056.md:42-46 and P56-3 teach the limit of reconstructing intentions from a location. d056.md:52 distinguishes geographical placement from evidence of journeys. | Checked the physical map, reference strip, partner question and Sponsors locator. Earlier practice supplies the general inference rule. It does not give the completed explanation of these two building purposes. |
| `s05-X57a` | d056.md:36-38 teaches the common comparison criterion. d057.md:46-48 and sources-57.md:45,51 provide material-use comparisons. d028.md:43-45 and sources-28.md:21 teach airborne deposits and sediment settling from water. | Checked both China panels, the returned Sponsors evidence, the partner task and evidence-57.md:13-27. The practice mentions vessels without supplying the exit's ritual comparison. The flood and dust observations require identifying the two transport processes. No completed comparison is printed. |
| `s05-X57b` | d053.md:38 distinguishes the patron and viewers whose beliefs remain unknown. d056.md:38 models identifying absent voices. d057.md:42 practices attributing a particular account. | Checked the China teaching and reference panels, teacher model, returned slip and Remains. The evidence names leaders and priests. Students must infer whose beliefs those records leave open. |
| `s05-X58` | d003.md:37,45 and d028.md:35 teach rainfall's effects on planting and crops. d058.md:37-51 teaches physical variation, cultural choice and alternatives. Line 85 reviews irrigation. | Checked the returned Remains slip, ridge and town examples, saved map, day 54 accounts, day 58 source sheet and evidence-58.md:11. The invented valleys provide the observations. Students must explain both the constraint and the remaining choice. No completed answer is supplied. |

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:55": {"courses/world-geography-and-ancient-civilizations-ii/u05-2/d055.md": "3c58b37502c09d13"}, "day:world-geography-and-ancient-civilizations-ii:56": {"courses/world-geography-and-ancient-civilizations-ii/u05-2/d056.md": "c8f29538f88494cf"}, "day:world-geography-and-ancient-civilizations-ii:57": {"courses/world-geography-and-ancient-civilizations-ii/u05-2/d057.md": "cc6ec0543cce177c"}, "day:world-geography-and-ancient-civilizations-ii:58": {"courses/world-geography-and-ancient-civilizations-ii/u05-2/d058.md": "7b9508e5ee725e2b"}} -->
