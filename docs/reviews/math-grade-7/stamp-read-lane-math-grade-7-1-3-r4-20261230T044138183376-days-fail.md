STATUS: FAIL
Line: days math-grade-7 7-9

## Reader: clock (its own verdict: fail)

Read days 7 through 9 in order, the section plan and all four section pieces, the unit plan, applicable course rules and supporting data. Walked the 50-minute classroom, 45-minute classroom and 40-minute home paths, including repairs, retries, paper handling and marking. One repeated timing fault prevents a pass. The opening scans exceed their available time on all three days. The remaining findings concern tight classroom routines and materials records.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d007.md:35-39,87` · `d008.md:36-40,88` · `d009.md:36-38,88` | FIRM | timing | All three openings allow 75 seconds to scan 30 results, or 2.5 seconds each. The brief allows three seconds for one glance. Each scan therefore needs 90 seconds. With the common repair, the full opening takes 60 + 30 + 30 + 90 + 15 + 90 + 15 = 330 seconds against 300. On the short path, retrieval takes 60 + 30 + 90 + 15 = 195 seconds against 180. The opening of Together takes 30 + 90 + 15 = 135 seconds against 120. Both paths run 30 seconds over when the class needs the repair. Even without the repair, the short retrieval block overruns by 15 seconds. | Keep the first minute for folders and feedback. Use its first 30 seconds to open folders and locate cues, then model the common correction for 30 seconds while students follow their cues. Give 30 seconds to begin retrieval, 90 to scan the first result, 15 for feedback, 90 to scan the second and 15 for feedback. Total 300 seconds. On the short path end retrieval immediately after the first scan at 180 seconds. Start Together with 15 seconds of feedback, the 90-second second scan and 15 seconds of feedback. Retain both checks and the existing independent repair and retry. |
| `d007.md:45` · `d008.md:46` | SOFT | one-adult | The three groups of ten occupy 3 × 90 = 270 seconds. Even granting each group its entire 90-second showing turn, each student has another 180 seconds to fill. Day 7 gives two length checks and a count of eight squares. Day 8 gives corner checks and two reverse calculations. Fast finishers can exhaust these checks before their turn or before feedback. Both pages allow further verification, so a two-minute idle interval is not established for every workable arrangement. | On day 7 have early finishers diagram the eight squares on grid paper, label one square's ground coverage and reconcile the two area calculations in their notebooks. On day 8 have them record both reverse equations and mark the four checked corners, then explain how the chosen scale fits the available space. Use the same work on the short path. |
| `d009.md:42-46,124-126` | SOFT | timing | The three-minute scan has exactly 30 × 2 × 3 = 180 seconds for the arrow and prediction. The student page directs the arrow onto the reverse and supplies the prediction line on the front. A single visible mark for each can fit. Reading a written prediction at five seconds each instead would require 30 × (3 + 5) = 240 seconds, before handling the page. | During the initial attempt, have students put the arrow and a single large G or S together on their scrap for the scan. Define G as grows and S as shrinks. Keep the written prediction on the student page for the subsequent comparison. |
| `d007.md:18-19` · `d008.md:19-20,44` · `d009.md:19-20` · `materials.csv:2,10-12,18,45` | SOFT | other | The materials rows covering these days identify the measuring kit, three special sheets and handwritten alternative. They omit several ordinary supplies named by the days, including the notebooks and showing paper used during the scans, and the room's private record. Day 8 also uses a strip and paper corner without identifying their source. The listed scrap and blank paper can supply both, so the activity can run. | Add the grouped materials rows below and their corresponding names to the headers. On day 8 say to use the edge of a scrap as the strip and a square corner of the same scrap for checking angles. Keep the measuring kit and existing special-sheet rows. |

**Counts:** 1 FIRM, 3 SOFT, counting each repeated pattern once.

| Day | FIRM affecting the day | SOFT affecting the day |
|---|---:|---:|
| 7 | 1 | 2 |
| 8 | 1 | 2 |
| 9 | 1 | 2 |

**Data fixes for the lead:** Add these rows to `data/plans/math-grade-7/materials.csv` and name the corresponding grouped supplies in the three day headers.

```csv
section 1.3 desk supplies,7,7 8 9,folder,student,"Pencil, notebook, scrap for showing answers and translucent tracing scrap. Grid paper on days 7 and 8 only. Blank drawing paper on days 8 and 9. Use a scrap edge and square corner on day 8.",no
section 1.3 class supplies,7,7 8 9,classroom,room,"Board, existing unit 1 private record and the current teacher key.",no
section 1.3 printed practice and tickets,7,7 8 9,folder,student,"One student page and one numbered exit per day. Return the previous ticket privately at opening. Back practice with the park map on day 7 and workshop plan on day 9. On day 8 keep the ticket and drawing square on one uncut folded sheet.",no
```

**For the layer above:** In `docs/courses/math-grade-7/u01-3.md:67,102,125`, retain 20 seconds per slip and `mark_min: 10` for day 7. Give days 8 and 9 40 seconds per slip and `mark_min: 20` each. The day pages require measurement and separate judgments of the drawing and explanation. Their stated 30 × 40 = 1,200 seconds is consistent with their actual marking directions. The section's blanket ten-minute allowance understates that workload by ten minutes on each drawing day.

**Checked / not checked:**

- Checked all classroom blocks for 30 students and one teacher, including the common-miss and smaller-group branches, minute-six retries, individual rechecks, simultaneous partner turns, filing, distribution and collection.
- Checked the 45-minute cuts and the three 40-minute home paths. No once-a-week path is specified for this course.
- Checked the paper and no-printer alternatives, the supplied map, drawing square, workshop outline, measuring kit and private record against their source files and relevant materials rows. The no-printer preparation is separately stated as 210 minutes per day, plus 60 minutes for day 8's squares.
- Checked the stated ruler handling and desk safety. No unsafe action found.
- Ran the course shape lookup. Mechanical reports, question validity, keys and cross-page promise adjudication were left to the other readers as directed.
- No outside source or memory-based factual claim was needed for this timing read. Physical classroom pacing and actual printed copies were not tested.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 7 through 9, the section plan and all four section pieces, the unit plan, the relevant course rules and data rows, and earlier unit questions and teaching examples. I independently solved all 23 item rows, including retries and extensions, and checked the home questions. All numerical answers are correct. One FIRM stands on day 7 because a scoring requirement excludes a mathematically correct answer that the question permits. All three exit tickets use fresh cases and have prior teaching support.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/math-grade-7/items.csv:55` (`s01-P7-4`), `d007.md:127-131` | FIRM | key | Part (a) asks for the steady travel rate. The key explicitly requires meters per minute for “has it.” The student frame specifies each minute but leaves the distance unit open, as does `park-map.md:20`. A student who gives 2,200 cm per minute and correctly explains both table rows has answered the entire printed question correctly. The key excludes that answer. This breaks `lessons.txt:56,63`, which limits required evidence to what the question asks. | Change part (a) to “Find the steady travel rate in meters per minute for the marked 15-minute trip.” Keep part (b) and the existing key. |
| `data/plans/math-grade-7/items.csv:190` (`s01-P7-7`), `park-map.md:20` | SOFT | key | The last sample says “The map gives the minutes.” The map sheet actually prints the 15-minute trip. The response is incomplete, but its literal claim is true. It does not demonstrate the intended confusion between a map scale and a travel rate. | Replace the last sample with “The scale of 30 meters per centimeter tells us the trip takes 30 minutes.” |
| `d007.md:63`, `data/plans/math-grade-7/items.csv:190` | SOFT | content | Partners must explain why a shortcut loses distance. The item asks only about the minutes and the two rates. Neither its answer nor its samples cover the shortcut explanation required by `u01-3.md:89`. The map supplies enough information to answer orally. | Add “Why would a straight shortcut from the gate to the finish change the distance?” to the discussion item. Include the explanation that the straight segment is shorter than the three legs around the bends. |
| `data/plans/math-grade-7/items.csv:56` (`s01-P8-3`), `d008.md:124-130` | SOFT | content | The reading-room prompt gives two dimensions without stating the room is rectangular. The key requires right angles. The paper-corner directions provide a strong clue, and the intended shape is conventional, but the student prompt could specify it directly. | Change “the 42 by 35 m reading room” to “the rectangular reading room measuring 42 by 35 m.” |
| `data/plans/math-grade-7/items.csv:58` (`s01-P9-4`), `d009.md:136-140` | SOFT | key | “Compare actual areas” permits a correct qualitative explanation that both drawings represent the same workshop. The key supplies only the numerical result. The teacher's area-model instructions and the student answer frame suggest a calculation is intended. | Ask “Calculate the actual area from each workshop outline. Compare your results and explain why they agree.” Add the two products and the unchanged workshop to the answer. |
| `d009.md:24,122-126` | SOFT | content | “Does the notch grow too?” suggests that the outside spans grow before students predict the direction of change in `s01-P9-5`. The title stops short of stating the answer directly. | Retitle the day “What happens to the notch when the scale changes?” |

**Counts: 1 FIRM, 5 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 7 | 1 | 2 |
| 8 | 0 | 1 |
| 9 | 0 | 2 |

**Data fixes for the lead**

In `data/plans/math-grade-7/items.csv`, retain the existing item IDs.

- `s01-P7-4`, row 55, required. Set `stem` to “Invented for practice. (a) Find the steady travel rate in meters per minute for the marked 15-minute trip. (b) Mark the multiplier on two table rows. Explain why it works for every leg.” Raise `version` from 2 to 3.
- `s01-P7-7`, row 190, suggested. Append the shortcut question above to `stem`. Append “The straight shortcut is shorter because it connects the endpoints without following the bends.” to `answer` and the first sample. Add the shortcut explanation to `steps` if it is judged. Replace the final sample as specified above. Set `version` to 2.
- `s01-P8-3`, row 56, suggested. Set `stem` to “Invented for practice. Draw the rectangular reading room measuring 42 by 35 m at 7 and 14 meters per centimeter.” Set `version` to 2.
- `s01-P9-4`, row 58, suggested. Use the revised question above, retaining the invented-practice label. Set `answer` to “24.75 × 144 = 3,564 m² and 44 × 81 = 3,564 m². The drawings represent the same workshop.” Set `version` to 2.

Raise the corresponding day versions when revising items.

**For the layer above:** none

**Checked / not checked**

- Checked all 23 item rows in student-use order, including the 22 with numerical computations, against the student pages, teacher instructions, home paths, wrong-answer rows, earlier practice and available supports.
- Checked the SVG geometry and labels. The park path measures 2, 4 and 5 cm. The drawing boundary measures 10 cm on each side. The workshop spans measure 6 and 4.5 cm with a 1.5 cm square removed. None prints the requested numerical solution.
- Checked `s01-X7` against `d006.md:43-49` and `d007.md:51-57`. The route is 220 m, and six minutes would cover 240 m. The earlier practice supplies the method without supplying this answer.
- Checked `s01-X8` against `d008.md:44-58`. The 6 m per cm scale gives a 3 by 5 cm rectangle. The other scale requires 9 by 15 cm. The blank drawing square gives neither result.
- Checked `s01-X9` against `d008.md:56-58` and `d009.md:42-58`. Both methods give 2.8 by 1.2 cm. The workshop enlargement teaches the methods without supplying the stage reduction.
- Verified source rows 7A, 8A and 9A against [Scale Drawings and Maps](https://im.kendallhunt.com/MS/teachers/2/1/8/preparation.html), [Creating Scale Drawings](https://im.kendallhunt.com/MS/teachers/2/1/9/preparation.html) and [Changing Scales in Scale Drawings](https://im.kendallhunt.com/MS/teachers/2/1/10/preparation.html). The numerical contexts are identified as invented. The error register identifies single-side and unit confusions as coming from memory. No finding relies on an outside fact recalled from memory.
- Ran the course shape command. Mechanical reports, timing and hand-off judgments were left to the other readers as assigned. Physical print dimensions were not measured. No unsafe question or drawing was found.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 7 through 9 in full against the section plan, its four pieces, the unit plan, the relevant course rules and CSV rows, and the handoffs from day 6 and into day 10. The three exit prompts match the section plan, and all five recorded handbacks reach their named days and parts. Three FIRM findings remain concerning a missing question, conflicting marking commitments and the second opportunity to repair a reversed scale factor.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d007.md:63,135; items.csv:190 | FIRM | lost | u01-3.md:89 promises an explanation of why a straight shortcut changes the answer. The teacher asks for it, but `s01-P7-7` asks only about the source of the minutes and the difference between the rates. Its answer and look-fors omit the shortcut. The student page supplies only that row. This breaks LESSON-DAY.md:54-56 and lessons.txt:8. | Add “Why would going straight from the gate to the finish change the distance?” to `s01-P7-7`. Add the explanation that the shortcut bypasses the bends and is shorter than the marked route to its answer, look-fors and meeting sample. Retain both existing questions. |
| d008.md:8-9,100; d009.md:8-9,98 | FIRM | handoff | u01-3.md:67,102,125 promises 10 minutes of marking on each day, at 20 seconds per slip. Both pages require 20 minutes at 40 seconds per slip before the next opening. For 30 students the two commitments are 600 seconds and 1,200 seconds respectively. A teacher planning the returns from the section plan loses 10 minutes each evening. | Retain the day pages' explicit measurement and explanation checks. Have the lead reconcile the section plan to 20 minutes on days 8 and 9, retaining 10 minutes on day 7. Keep the next-opening returns. |
| d009.md:100; d010.md:35-37,49-53 | FIRM | handoff | `wrongs.csv:18` identifies E9's F as multiplying the old drawing by 3 instead of applying the reduction. The next opening restores the arrow and the first five independent minutes provide guided help. A student still reversing the factor after that help has no named second attempt at changing a drawing scale. `s01-P10-4` compares two already completed drawings' actual lengths. Both products can be correct without the student choosing a drawing multiplier. This leaves the second try required by lessons.txt:26 unprovided. | On day 9 name a day 10 retry for persistent F. On day 10 reserve independent minute 6 for one fresh old-to-new drawing-length conversion, replacing a duplicate conversion check for those students. Give it an item row, an answer and a named recheck during independent work. Retain the five-minute workshop comparison. |
| d008.md:20,126,130; ledger.csv:210 | SOFT | other | The ledger calls the reading-room case “School reading room on two sheets.” Both drawings go on the same blank student-page back. The actual instructions are usable, but the sheet count differs. | Change the ledger case description to “School reading room at two scales on one sheet.” |
| d007.md:18-19; d009.md:19-20 | SOFT | other | The print directions call the pieces “park map” and “workshop plan.” Their printed titles are *From the gate* and *Workshop boundary*. The home and no-printer directions use the titles correctly. The paths resolve, so the sheets can still be identified. | Use *From the gate* and *Workshop boundary* in the classroom print directions, retaining the material names where the ledger requires them. |

**Counts: 3 FIRM, 2 SOFT.** Repeated findings counted once, on their first affected day.

| Day | FIRM | SOFT |
|---|---:|---:|
| 7 | 1 | 1 |
| 8 | 1 | 1 |
| 9 | 1 | 0 |

**Data fixes for the lead:**

- `items.csv:190`, `s01-P7-7`. Append the shortcut question and corresponding answer, required feature and meeting sample above. Raise its version and the day version.
- `items.csv`, add `s01-P10-6`, day 10, section 1.4, practice, independent retry, `7.G.A.1`. Suggested stem: “Invented for practice. A 6 cm drawing length represents 7 meters per centimeter. Redraw that length at 14 meters per centimeter. Which factor changes the old drawing length to the new one?” Use a fresh combination after checking the unit reserve. Key the new length and factor separately. The suggested combination gives 3 cm and 1/2 but overlaps day 8's worked comparison, so replace it before use. A suitable alternative is 5 cm at 17 meters per centimeter changing to 34 meters per centimeter, giving 2.5 cm and 1/2.
- `ledger.csv:210`, change `entry` to `School reading room at two scales on one sheet` through the ledger script.
- No changes needed to the existing `handbacks.csv` rows.

**For the layer above:** In `u01-3.md:67`, retain 20 seconds per ticket on day 7 and specify 40 seconds per ticket on days 8 and 9. Change `mark_min` at lines 102 and 125 to 20. The day pages name the additional measuring and explanation checks. In `u01-4.md:92`, include the persistent-F retry within the existing independent allocation so that the receiving plan and day agree.

**Checked / not checked:**

- Read the section plan, opener, all three accompanying sheets, all three days, the full unit plan, relevant frame and scope lines, defaults, engine and lesson rules, and relevant ledger rows.
- Traced E6 errors C, E and H into day 7, E7 errors E and F into day 8, E8 error D into day 9 and E9 error F into day 10. Verified the individual retry placements on days 7 through 9.
- Verified the five-minute handbacks in `handbacks.csv:7-10,70`, including the attached drawing square and both saved workshop outlines. Checked the home, alternative-room and 45-minute routes.
- All 23 day-item references resolve. All three exit stems match the section plan after the practice label. All three planned discussion questions appear in their corresponding item rows.
- Both verbose `dayshape.py` reports found zero affected days or plans off their engine. `frame.py check math-grade-7` returned zero failures.
- Filtered `lesson.py check` reported zero failures on all seven section files. Its three notes concern kit number 21, which matches the headers. The repository-wide command exited 1 outside the filtered results. Print rendering was disabled to preserve read-only operation.
- Independent timing feasibility, blind question solving and outside-source verification were outside this reader's assigned scope. No finding rests on memory.

**Fixed and re-checked: none** (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:math-grade-7:7": {"courses/math-grade-7/u01-3/d007.md": "14726d789c81b00d"}, "day:math-grade-7:8": {"courses/math-grade-7/u01-3/d008.md": "c011d0682b2949ca"}, "day:math-grade-7:9": {"courses/math-grade-7/u01-3/d009.md": "487d98ade0ab0bd5"}} -->
