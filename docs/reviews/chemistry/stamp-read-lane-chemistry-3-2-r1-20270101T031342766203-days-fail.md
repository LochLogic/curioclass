STATUS: FAIL
Line: days chemistry 34-37

## Reader: clock (its own verdict: fail)

I read days 34–37 in full and in order, including the teacher and student pages, the shorter versions, paper alternatives and one-child home versions. The printed part totals are 50 minutes per classroom day and 40 minutes per home day. The classroom Launch instructions repeatedly underestimate the time for one teacher to inspect 30 individual responses. The short versions retain that problem. The section-level findings above are counted only where they originate.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u03-2/d034.md:44–50`, `d035.md:43–47`, `d036.md:41–45`, `d037.md:44–48` | FIRM | one-adult | The brief allows three seconds for a glance at one mark. Thirty marks therefore require at least 90 seconds, even without reading reasons. Day 34 requires 30 seconds predicting + 90 scanning + 30 resetting + 120 fitting = **270 seconds in 240**. Days 35 and 37 each require 30 + 90 + 120 = **240 seconds in 180**, before a reset. Day 36 overlaps the scan with fitting, but the teacher must also check everyone's gear before release. Even allowing just one three-second glance per student for the complete gear check, 90 + 90 = **180 teacher seconds in 120**. Students can dress while the teacher reads, but the teacher cannot perform both individual inspections simultaneously. Dropping Share changes none of these sums. | Give each Launch an explicit sequence with 90 seconds for individual marks and a separate 90-second final gear inspection. Have students dress in parallel with the response scan and correction, with materials withheld until checked. On day 34 use 30 seconds predicting, 90 scanning, 30 correcting and 90 inspecting, beginning fitting early enough to retain 120 student seconds. On days 35 and 37 reserve the same four minutes by moving one minute of setup or explanation into an existing work interval, and adjust the day 37 agreed cup time if needed. On day 36 transfer the dry cup-mapping minute into Launch and allow the prediction scan to begin after students mark their grids in Warm-up. Preserve all three reaction rounds, the covered comparison and cleanup. Reprint the resulting complete schedules, including the short routes. |
| `courses/chemistry/u03-2/d036.md:37–39,61–63,94–96` | SOFT | timing | The page honestly requires 50 minutes when the grain repair is needed. The available 45-minute total is 3 + 2 + 22 + 10 + 8 = 45 only without Share. Adding the 300-second repair gives 50. The page supplies no 45-minute practical route for that branch. This is a limitation of the offered short version, which explicitly reserves the longer period. | State that the 45-minute version applies only when no grain repair is due. Supply a timed alternative for a fixed 45-minute meeting using the revised opening and a split analysis route under `scope-and-sequence.md:265`. Preserve all safety and cleanup minutes. |
| `courses/chemistry/u03-2/d037.md:52–56` | SOFT | timing | The first five investigation minutes consist of 60 seconds to place six trays and make all boundary marks, 225 seconds for ruler turns and 15 seconds to switch. That is exactly 300 seconds. The first minute averages ten seconds per tray including travel, leaving the last table only whatever time remains to sight and mark its boundary. Delays also threaten the agreed cup-reading window. The route is expressly rehearsed and can fall back to records. | Require the rehearsal to include placement of the sixth tray and a complete independent sighting at that table. Set a placement cutoff that leaves a measured marking interval before ruler turns. Use supplied outlines when that cutoff cannot be met. |
| `courses/chemistry/u03-2/d037.md:15–16,62–66,72–74` | SOFT | one-adult | Thirty accounts are collected apart from the raw observations, which students still need for the exit. The directions also say to attach separate class results. `materials.csv:113` provides one room copy of the station table. The ten-minute drafting interval contains no reproduction or distribution step for 30 copies. A reference to selected class results would fit, but the intended paper handling is unclear. | Have students cite the station and trial numbers of the class results they use and attach their existing dated personal copies. Keep the room table with the teacher and the original observations with students through the exit. If complete class tables must accompany each account, supply 30 prepared copies and count them in preparation and printing. |

**Counts:** 1 FIRM, 3 SOFT. The recurring Launch fault is counted once at its first occurrence.

| Day | FIRM originating here | SOFT | Also affected by |
|---|---:|---:|---|
| 34 | 1 | 0 | Section cleanup and repair timing |
| 35 | 0 | 0 | Recurring Launch fault, section cleanup and paper-route timing |
| 36 | 0 | 1 | Recurring Launch fault, section cleanup and repair timing |
| 37 | 0 | 2 | Recurring Launch fault, section cleanup, ruler rotation and repair timing |

**Data fixes for the lead:** If the proposed Launch reallocations are adopted, change `days.csv` `opens_min` for day 35 from `3` to `4`, day 36 from `2` to `3` and day 37 from `3` to `4`. Day 34 remains `4`. Preserve the existing goals, assessment items and practical requirements. Use the section report's handback and equipment changes once.

**For the layer above:** The section plan must accommodate the corrected Launch timings in its day blocks at `u03-2.md:89–90,114–115,139–140,165–166`. Coordinate the covered-cup reading time between days 36 and 37 if the opening changes. The existing five-minute repair requirement and the classroom cleanup routine need the changes listed in the section report.

**Checked / not checked:**
- Traced every classroom block, including simultaneous student actions, teacher inspections, individual turns, paper collection, the smaller-group and widespread-miss branches, and the previously assigned dated retries.
- Checked the four 45-minute routes, including day 36's stated 50-minute exception, and the four 40-minute home routes. The course meets five times weekly. No separate once-a-week route was specified.
- Checked paper substitutions, current-frame display, available originals, preparation and marking. The ordinary notebook sort is 30 × 20 seconds = ten minutes. Day 37 adds 30 × 60 seconds = thirty minutes.
- Ran `python -B -X utf8 scripts/dayshape.py shape --course chemistry` to establish the block and engine timing. The mechanical reports and lesson check were left to the other readers as instructed.
- This was a read-only timing and supervision audit. No classroom timings were observed, no stock-specific safety determination was made, and no outside fact was supplied from memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 34 through 37 in full and in order, solved the eighteen identified practice and exit items, and checked the additional oral, station, repair and home questions against the available records and teaching. I compared the answers with `items.csv` and `wrongs.csv`, including the later scoring requirements for the comparison account. The most consequential faults are an already answered comparison on day 36, an improvement credited despite being part of the original procedure, and missing instruction on the home route.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d036.md:39-45`, `courses/chemistry/u03-1/grid.md:26-27` | FIRM | content | `s03-P36-2` asks students to mark a pair revealing a liquid effect on their approved comparison grid. Day 33, lines 53-55, already had everyone link the matching rock pair on that grid. The three printed choices leave exactly one such pair. The old mark is retained under the grid's instructions, line 46. A student can present the existing answer as the new prediction. This breaks `lessons.txt`, points 1 and 61. | Keep the approved grid closed during the prediction. Display a fresh, unmarked set of cup comparisons with a matched quartz pair and distractors varying rock or exposure. Have everyone select the pair and give one condition held constant. Reopen the original grid afterward. |
| `data/plans/chemistry/items.csv:303`, `d035.md:53-55`, `d037.md:66` | FIRM | key | The successful `s03-P37` sample proposes fixing the settling time to reduce scatter. The actual procedure already requires a 30-second wait after the pour, and the backup requires the same interval. The sample identifies no failure to follow it. Section plan line 23 and the R1 key require an improvement addressing a real limit. Repeating an existing control without identifying a failure cannot earn that point. The same sample appears in `s03-E1`. | Replace the improvement in both samples with a specific change addressing an exhibited limitation. For example, describe uncertainty about the position of the farthest grain, then propose a fixed transparent centimeter grid beneath each catch end and an independent second reading before clearing, explaining the time, cost and spill implications. |
| `d037.md:80-91`, `d037.md:48,56`, `panel-37.md:13` | FIRM | ladder | The home route asks the child to draw separate changes and then explain floating ice. The classroom explicitly teaches open packing and the same-mass density relationship. Neither teaching step is in the home block or student page. The earlier grade 6 ice lesson teaches ordering, and grade 7 teaches density. Neither establishes the more open arrangement on freezing. The home route therefore requires the new mechanism without teaching it. | In the home comparison step, have the adult show the molecular inset, explain unchanged molecules, hydrogen bonding, greater occupied space and lower density for the same mass, then put the model away before a fresh independent drawing. Keep floating ice out of the example. |
| `d036.md:81-92`, `d036.md:71`, `panel-36.md:13` | FIRM | ladder | The home route goes from recording observations to the cave question without the classroom explanation of carbon dioxide in soil water, weak carbonic acid and repeated limestone removal. The student page explains vinegar and carbonate only. The earlier home work raises possible rock changes but does not teach that natural acid mechanism. The `s03-X36` key requires a bounded cave explanation. | Include a brief adult explanation during Record connecting dissolved carbon dioxide, weak carbonic acid and limestone removal. State that the classroom liquid differs from groundwater. Leave the unexpected chip and its follow-up for the exit. |
| `data/plans/chemistry/items.csv:338`, `d036.md:69` | FIRM | key | `s03-P36-3` asks which observation still matters without bubbles. “The chip's surface became rougher at 30 seconds” answers that question correctly. The mandatory key also requires the separate inference that a quiet surface cannot rule out dissolved material. The question never asks what can be ruled out. This breaks `lessons.txt`, points 41 and 57. | Add “What can a quiet surface fail to tell you about material entering the water?” Retain both look-fors and accept a change or an unchanged surface recorded at the selected interval. |
| `data/plans/chemistry/items.csv:298`, `panel-35.md:13` | FIRM | key | The `s03-X35` mandatory steps require both ranges. A student can correctly establish the bounded result by comparing the three paired differences of 4 g each, or the means of 9 g and 5 g, and explaining complete deposition in the trap. Neither the question nor unit U3 line 169 requires ranges specifically. The mandatory wording can reject a complete correct answer. | Require quantitative evidence from both conditions supporting a bounded comparison. Explicitly accept paired differences, ranges, means or equivalent comparisons using the repeated results. Keep the deposition inference and evidence limit. |
| `data/plans/chemistry/items.csv:331`, `d034.md:48` | FIRM | key | `s03-P34-2` asks for a viewpoint. Its mandatory key requires eye level, a fixed base and a side reference. The day asks students to mark a base during the subsequent scan. An eye-level sightline at the same liquid boundary correctly answers the printed viewpoint question without supplying the additional reference marks. | Ask students to mark the viewing position and the fixed references needed to recover it. Provide the outline before the mark and check the viewpoint and references together. |
| `data/plans/chemistry/items.csv:333`, `d035.md:39-41` | SOFT | key | `s03-P35-1` asks what the observer can report personally. Its key says the outline “gives no volume loss,” which can be read as a claim that no volume was lost. The intended limitation is that volume loss cannot be determined. The observer attribution is also clearer in the subsequent sort than in the question. | Use “The visible boundary retreated. The outline alone cannot establish the amount of volume lost. Attribute any measured distance to the partner.” Ask separately who made the distance reading. |
| `data/plans/chemistry/items.csv:332`, `d034.md:68` | SOFT | key | The successful `s03-P34-3` sample gives a procedure for recording width but supplies neither a starting reading nor an explicit viewing position, both requested in the stem. | Give a complete illustrative response, such as “Bottle A measured 55 mm wide at the 40 mm band. I looked straight across at band height. An angled view could shift the apparent edge.” Accept actual student readings and other suitable dimensions. |
| `data/plans/chemistry/items.csv:341`, `d037.md:48` | SOFT | key | `s03-P37-2` asks for a recoverable reference mark. The key adds the same viewing direction, which is a good measurement condition but is not explicitly requested by the stem. | Ask students to mark the reference and show the direction from which they will read it. Accept either the original base for height or the original band for width. |

Counts: 7 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 34 | 1 | 1 |
| 35 | 1 | 1 |
| 36 | 3 | 0 |
| 37 | 2 | 1 |
| **Total** | **7** | **3** |

The section-origin drawing and source findings are counted only in the section report.

Data fixes for the lead:

- `items.csv:331`, `s03-P34-2`, stem “Mark where you would look to find the same liquid edge twice. Show the fixed references that would help you repeat the view.”
- `items.csv:332`, `s03-P34-3`, replace the successful sample as specified above. Make the mandatory steps require a recorded starting value with units, a repeatable view and a plausible reading problem.
- `items.csv:333`, `s03-P35-1`, clarify the volume inference and observer attribution as specified above.
- `items.csv:298`, `s03-X35`, steps “Needed for has it: Use quantitative evidence from both sets of repeated results to support a bounded transport claim. Accept paired differences, ranges, means or equivalent comparisons. | Explain the consequence for settling in the trap.”
- `items.csv:337`, `s03-P36-2`, use fresh choices. For example, give A, quartz in water for 45 seconds, B, carbonate in vinegar for 45 seconds, C, quartz in vinegar for 45 seconds, and D, carbonate in water for 30 seconds. Specify equal liquid volumes and matched chip sizes. Ask which pair isolates liquid and why. Key A and C, with rock, size, volume and interval matched. Update the answer, steps and samples.
- `items.csv:338`, `s03-P36-3`, append the inference question given in the finding. Keep both existing scientific requirements.
- `items.csv:341`, `s03-P37-2`, stem “Mark a reference you can recover from your liquid outline and show the direction from which you will read it.”
- `items.csv:303,305`, `s03-P37` and `s03-E1`, replace the settling-time improvement in both successful samples with an improvement addressing a documented limitation.
- No changes to the error-letter assignments in `wrongs.csv`.

For the layer above:

- `docs/courses/chemistry/s03.md:62`, the complete R1 calibration sample also proposes fixed settling time. Section plan line 115 and day 35 line 54 already fix that time. Replace this improvement with the same evidence-based change used in the two item samples, or explicitly establish a failed timing control in the illustrative record before proposing its repair.
- The section-origin source and independent drawing changes are listed in the section report.

Checked / not checked:

- Checked all eighteen identified items, including their mandatory steps, samples, wrong answers, prior instruction and accessible answers. Also checked the additional station decisions, repair prompts, partner comparisons and home questions.
- Verified the day 35 backup readings as 7/8, 11/6 and 9/7 cm for drier/wetter beds. The reversal and overlapping ranges are real. The exit uses separate mass data and supports a different inference.
- Verified the twelve open-cup observations, separate covered-cup starts, 1,440-minute supplied interval, salt and quartz results, and all six bottle comparisons.
- Checked the retained day 33 grid, earlier instruction on measurement and investigation accounts, and the relevant earlier-grade density, ice and solubility lessons. Checked the home-view generation rules in `scripts/lesson.py:2539-2605`.
- Verified the scientific references linked in the section report. The [USGS infiltration explanation](https://www.usgs.gov/water-science-school/science/infiltration-and-water-cycle) also supports the possibility of greater runoff from initially wetter soil under appropriate conditions. The day 35 prediction remains a hypothesis.
- No scientific finding rests solely on memory. The forecast student errors are the curriculum writers' memory-based examples.
- Mechanical checks, timing and handoff audits were left to the assigned readers. No files were changed or generated.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 34 through 37 in full and in order, including the home, other-room and shorter versions. I traced incoming promises from day 33 and outgoing work through days 38 to 41. The days preserve all four exit IDs, the practical sequence and the main account feedback schedule. They lose several promised instructions on the actual teaching and home pages. The three investigation-order faults are counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d034.md:78-88`, `d035.md:78-89`, `d036.md:81-92`, `d037.md:80-91` | FIRM | lost | The home routes refer to records, panels and an account without identifying the sheets the family must obtain. I checked the generated home text in memory. Each print instruction names only the student page and one exit ticket. `panel-34.md:15-22` supplies the two frames and `panel-37.md:15-19` supplies the unfinished drawing that the generic ticket lacks. Day 37 also omits the actual Comparison account prompt. The day 35 and 36 student pages do not supply the full measured procedures that the home bullets assume. This breaks `LESSON-DAY.md:248-255` and the section's two-room promise at `u03-2.md:185`. | In each home Swap line name the matching Four station records and Independent panel by number, the retained Comparison grid, Washable strips or equivalent recording paper, and the notebook. Name Comparison account and the retained originals on day 37. Give the adult the approved measured procedure and safety limits for each practical route or explicitly use supplied records when those directions are unavailable. Keep the panel concealed until the exit. |
| `d034.md:98-102`, `d035.md:99-103` | FIRM | handoff | `s03.md:116,121-122` requires day-before inspection and rehearsal, preparation of the matched soil portions before day 35, and confirmation of carbonate composition and smooth edges before day 36. Day 34 carries the allergy inquiry but omits the soil preparation. Day 35 carries the grain repair but omits the chip verification. The receiving pages first describe those jobs under Before class. | Put the measured soil preparation, moisture record, covering and rehearsal in day 34 Tomorrow. Put the carbonate verification, smooth-edge inspection and dispensing rehearsal in day 35 Tomorrow. Identify these as the advance portions of the receiving days' existing preparation allocations. Require records if the checks fail. |
| `d034.md:56,68` | FIRM | lost | `s03.md:120` requires both water level and bottle width. The station gives each student a choice of level **or** width, with no direction assigning both measurements across the table. The independent task then requires everyone to copy both. A table following the directions can finish with five widths and no level, or the reverse. | Assign at least one direct level reading and one direct width reading at each table before the remaining turns. Share both with observer labels. Have everyone distinguish their personal measurement from the other reading when transferring to the dated outline. |
| `d034.md:40-42,62,68,92` | FIRM | handoff | `d033.md:102`, `u03-1/opener.md:37` and `handbacks.csv:85` promise matching containers and starting amounts across airflows, or independent fresh starts. The day explicitly checks starting amount alone. On the short path `grid.md:6` reserves the first two copying minutes for the secondary airflow check and moves the fixed-reference check to viewpoint work. The day still assigns those first two minutes to the fixed reference and mentions only remaining controls when Share is cut. A student owing fresh starts can miss the promised check. | Check matching containers as well as starting water. At 45 minutes use the first two copying minutes for the cued airflow control or fresh starts. Check the fixed reference in the later viewpoint interval. Carry exactly that instruction into the home Plan step. |
| `d034.md:96`, `d035.md:97`, `d036.md:100`, `d037.md:99` | FIRM | lost | `u03-2.md:181` promises rehearsal of “I saw __ during __. I cannot tell __.” Neither the four days nor any supporting piece supplies that frame. The supports paragraphs also list strips, contrasts, captions and exit prompts for reading aloud but omit the promised safety directions. | Supply the frame on the reusable Station contrasts sheet and in the opener. Rehearse it during the first observation-to-inference transfer and reuse it on subsequent days. Direct the adult to read the safety instructions aloud before each equipment release. |
| `d034.md:92`, `d035.md:93`, `d036.md:96`, `d037.md:95` | FIRM | lost | `u03-2.md:181` promises an extension comparing two improvements under one supply limit. `s03.md:210` also specifies critiquing an uncontrolled comparison. The extensions compare band placements, measurement omissions, intervals or variability, with no actual task that combines the promised improvement choice and constraint. | Make one extension explicit, for example on day 35. Give an otherwise matched comparison that changes both slope and moisture. Have students reject the confound and compare two corrective designs using the same trays, soil allowance and class period. Name the extension in the section plan and day. |
| `d037.md:62-66,74,123` | FIRM | handoff | `u03-2.md:169` requires each student to use the original observations at E37. `materials.csv:105` says the personal originals attach to the account. The teacher directs students to attach dated copies, collect drafts separately from raw observations, close all earlier notebook pages and cover the folder. The earlier days record the observations in that notebook and reset the strips. No direction establishes an accessible separate raw record before the account is collected. | Keep the dated personal observations on identified loose notebook sheets from day 34 onward, with conclusions separate. On day 37 collect the draft and plan first, leave those original observation sheets available for E37, then attach them to the account after the exit. Update the student direction and material note to give that sequence. |
| `d037.md:66,105` and `u03-3/d040.md:32-34` | FIRM | handoff | The account is revised and sealed on `d039.md:58,72`, then returned for five minutes of selection on day 40. `handbacks.csv:92-94` records the day 38 feedback, the separate basin selection and the subsequent score return, but has no day 39 to 40 account selection row. The verified Comparison grid is explicitly retained with the account at `grid.md:50` and required as the plan on day 40, while `materials.csv:111` ends its use on day 37. | Add the account selection handback and extend the grid's use record through selection. Name the retained Comparison grid in the day 40 materials and identify it as the plan in the investigation packet. Keep the grid itself unscored. |
| `d035.md:68` and `items.csv:335` | SOFT | other | The section and unit give the short question “Which changed condition could explain this?” The item adds the six bed readings and the requirement to use spread. It preserves the intended reasoning, but the printed copies differ. | Use the complete `s03-P35-3` wording in the section's talk-and-writing line so the teacher sees both requirements together. |

Counts: 8 FIRM, 1 SOFT. Repeated patterns are counted on their first affected day.

| Day | FIRM | SOFT |
|---|---:|---:|
| 34 | 6 | 0 |
| 35 | 0 | 1 |
| 36 | 0 | 0 |
| 37 | 2 | 0 |
| **Total** | **8** | **1** |

Data fixes for the lead:

- `handbacks.csv` add `39,40,comparison account s03-P37,On your own: investigation selection,5,,Return the sealed revised comparison account with its verified plan and dated observations. Select unchanged and collect before the basin packet.`
- `materials.csv:111`, `comparison grid`, change `used_days` from `33 34 35 36 37` to `33 34 35 36 37 38 39 40`. Retain `scored=no`. Name the attached grid in the later materials lists.
- `materials.csv:105`, `dated station observations`, retain `scored=yes 40`. Change the note to require loose dated originals available separately through E37, attached to the account after the exit, with feedback before day 38 and revision on day 39.
- Apply the `s03-X35` handback change specified in the section report.

For the layer above: Correct the section's investigation order, common repair routing, missing M comparison and conflicting station jobs as specified in the section report. No change to the unit's required evidence or scoring criteria is needed.

Checked / not checked:

- Compared all 24 timed parts, four Launch checks, four exit panels, the account prompt, practice-item references and `drop_first` instructions against the section and unit. All four exit stems and the account stem matched their printed pieces exactly.
- Confirmed the day 33 grid's `teacher_note` is included on all four teacher pages. Credited the incoming approval routine and the dated B, E and C notebook cues supplied by section 3.1.
- Traced N and P to day 35, G to day 36, H and O to day 37, and F and H to day 38. Checked the later day 38 revisit, day 39 revision and day 41 letter-specific repairs and parallel cases. The routing defects are counted above and in the section report.
- Confirmed the day 36 covered-cup handoff to day 37, day 38's three-minute account feedback reading, day 39's revision, day 40's five-minute selection and day 41's feedback return.
- Both shape reports flagged days 34 through 36, counted in the section report. Day 37 passed the shape check.
- The normal lesson check could not use a temporary directory. The filtered nonprinting rerun and scoped nonprinting check reported zero failures for these four days and their pieces. The frame check passed. Printed fit remains unchecked.
- No files changed. Independent timing, question solving and outside-source verification were left to the assigned readers. No finding depends on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:chemistry:34": {"courses/chemistry/u03-2/d034.md": "4b9193b59ccc571a"}, "day:chemistry:35": {"courses/chemistry/u03-2/d035.md": "7e7ad835f7b9726c"}, "day:chemistry:36": {"courses/chemistry/u03-2/d036.md": "50005aeeee7abb60"}, "day:chemistry:37": {"courses/chemistry/u03-2/d037.md": "aaeaf96eea3e5633"}} -->
