STATUS: FAIL
Line: days math-grade-7 1-3

## Reader: clock (its own verdict: fail)

I read days 1 through 3 in order, the section plan and all nine supporting pieces, the unit plan, applicable course rules and ledger rows. I walked the full and shortened schedules for one teacher and 30 students, including preparation, repairs, independent work, collection and marking. The printed totals work, but all three days underestimate the time needed to inspect student responses. The same overruns remain on the 45-minute paths. The days need a timing fix before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| 1. `d001.md:58-60,81` · `d002.md:38,42-44,92` · `d003.md:36-42,92` | FIRM | timing | **The individual scans cost more than their assigned minutes.** The brief allows three seconds for one mark. **Day 1:** 300 seconds for E1 + 180 for R1 + 300 for R2 + 60 for filing and collection + 30 × 3 for the center check = 930 seconds against 900. **Day 2:** matching takes 60 seconds for setup + 60 for division + 30 × 3 for the forward multiplier + 120 for the concluding check = 330 against 300, even with the reciprocal question inside the conclusion. The warm-up also prices 30 glances at 60 seconds instead of 90, although its other minutes can absorb that difference. **Day 3:** the arrow and area are separate answers. Opening folders takes 60 seconds, writing takes 90, inspecting 30 × 2 × 3 takes 180 and correction takes 60. That is 390 against 300. The short versions retain all three overruns. These are one recurring timing fault. | **Day 1:** keep the response and filing minutes. Sort up to 20 sheets in minute 15 and finish the remaining center checks during the existing after-class readiness read. **Day 2:** allow 90 seconds for the warm-up scan. In matching use 45 seconds for setup, 45 for the forward calculation, 90 for the scan while students work backward and 120 for the question, equations and correction. **Day 3:** use 60 seconds for folders, 30 to write the arrow, 90 to scan arrows while students write the area, 90 to scan areas while they sketch rows and check direction, and 30 for the common correction. Keep those splits on both paths. |
| 2. `d001.md:7,19-20,30,64` | SOFT | one-adult | The no-copy route supplies one angle per student but leaves the production of the individual park grids unclear. Thirty students need six outlines apiece to turn, mark and trace. Drawing all 180 rectangles individually would require 720 edge strokes, already more than the 600-second preparation allowance at one second per stroke, before angles, folders or tools. A reusable transfer method could fit. | Specify one checked master of the six loops and the readiness angle, with separate panels. Use six five-part transfer sets per panel, or provide existing reusable loop grids. Name the supplies and give the preparation split, including the checked angle for each student. |
| 3. `d002.md:8,30,74-76` · `d003.md:8,74-76` | SOFT | timing | Both no-printer routes spend the entire preparation allowance before explicitly accounting for the last-copy checks and panel separation. Day 2 uses 120 + 180 + 240 + 360 = 900 seconds. Day 3 uses 300 + 240 + 360 = 900. Six bottom-copy checks alone cost at least 18 seconds if separate. The work can fit if those actions are included in the transfer minutes. | Make each 60-second set allowance explicitly include tracing, checking the bottom copy and separating all five panels. Include placing the panels in folders in the existing setup allowance. Test the six-set preparation before publishing the estimate. |
| 4. `measuring-kit.md:7,13` · `readiness.md:16` · `paired-paths.md:14` · `distance-tests.md:18` · `d003.md:62,92` | SOFT | timing | The paper protractor has a 70 mm radius. The supplied rays are 50, 32 and 31 mm long respectively. An opaque paper instrument laid over those rays can hide their ends. The tracing scrap makes measurement possible, but the pages leave that handling step implicit. Day 3 is particularly tight with 120 seconds to measure two openings, trace, double both arms and overlay, including on the short path. | Specify a translucent instrument or put the angle tracing over the paper protractor. Demonstrate the placement during day 2's alignment practice. On day 3 reserve the first minute for the two readings and the second for extending and overlaying the tracing. Preserve the independent alignment decision on day 1. |
| 5. `d001.md:19-20` · `d002.md:19-20` · `d003.md:19-20,30,36,46` · `materials.csv:2-6,16,18` | SOFT | other | The materials ledger covers the principal figure sheets, kit and readiness page but does not account for all the papers students and the teacher handle. In particular, day 3 requires the returned E2 slip and a paper corner. The header omits the returned slip, and the paper-corners row ends on day 2. The existing exit, folders and scrap make the steps possible. | Name the returned E2 slip and the saved square paper corner in day 3's materials. Record the missing supplies, response sheets and teacher papers in the materials ledger. Keep the corner in the folder after day 2. |

**Counts: 1 FIRM, 4 SOFT.** Repeated findings are counted once overall.

| Day | FIRM affecting the day | SOFT affecting the day |
|---|---:|---:|
| 1 | 1 | 3 |
| 2 | 1 | 3 |
| 3 | 1 | 3 |

**Data fixes for the lead:**

In `data/plans/math-grade-7/materials.csv`, change `paper corners.used_days` from `2` to `2 3`. Append `Save one square corner for day 3.` to its note.

Add the following rows for the materials already in use, in the existing column order.

```csv
material,made_day,used_days,kept_in,per,note,scored
pencil,1,1 2 3,folder,student,Writing and drawing.,no
notebook,1,1 2 3,folder,student,Practice and reversed tables.,no
scrap paper,1,1 2 3,folder,student,Large responses and independent angle work.,no
grid paper,1,1 2 3,folder,student,Independent drawing and paper alternatives.,no
tracing scrap,1,1 2 3,folder,student,Translucent paper for tracing and overlays.,no
student page,1,1,folder,student,Day 1 backed with park loops.,no
day 2 student page,2,2,folder,student,Back with paired paths.,no
day 3 student page,3,3,folder,student,Back with distance tests.,no
folded response sheet,1,1 2,folder,student,Day 1 exit with readiness on reverse. Return privately.,no
day 2 slip,2,2 3,folder,student,Return privately for the day 3 opening.,no
day 3 folded ticket,3,3 4,folder,student,Copy grid on reverse. Return privately on day 4.,no
private record,1,1 2 3,teacher file,room,One class record for exit features and errors.,no
teacher key,1,1 2 3,teacher file,room,Keep the current day's key private.,no
family note,1,1,teacher file,room,One bilingual master for sharing.,no
```

The timing correction itself needs no change to the daily totals in `days.csv` or the repair allocations in `handbacks.csv`.

**For the layer above:**

- `docs/courses/math-grade-7/u01-1.md:97` and `s01.md:47` should permit an initial readiness sort during collection and completion of the sort during the after-class read. A complete alignment and reasoning sort would require at least 30 × (3 + 5) = 240 seconds, before collection, against the two minutes available. Preserve all eight minutes of independent readiness responses.

**Checked / not checked:**

- Checked all 50-minute classroom schedules and all 45-minute alternatives, including folder opening, simultaneous partner turns, filing, distribution and collection.
- Checked the home schedules. Day 1 provides 40 minutes plus the separately scheduled ten-minute readiness check. Days 2 and 3 provide 35 minutes each. The frame specifies five meetings a week. There is no once-a-week route.
- Checked the small-group, whole-class, single-gap and combined-gap repair paths. Day 2's final refresher scan fits exactly at 30 seconds to produce the first result plus 30 × 3 seconds to inspect it. The other students have named tracing, measurement or partition work.
- Checked marking arithmetic. Day 1 allows 30 × 20 seconds plus 30 × 14 seconds = 17 minutes. Days 2 and 3 each allow 30 × 20 seconds = 10 minutes. Absentee supervision remains additional to those marking totals.
- Checked the paper sources and measuring diagrams against the named supplies. No unsafe classroom step found. Preparation and student working speeds were estimated from the written actions, without a classroom trial.
- Ran `python -B -X utf8 scripts/dayshape.py shape --course math-grade-7` for the course's timing requirements. Mechanical gate reports, question quality, keys and cross-page promises were outside this reader's assigned scope.
- No outside factual claim or memory-derived evidence was needed for this timing read. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read all three days, their section plan and nine supporting pieces, the unit plan, the relevant course rules and data rows. I solved all 24 item rows and checked the additional spoken, partner and home questions against the student materials, teaching sequence and keys. Three FIRM findings remain. Day 2 can penalize a mathematically correct extension of the reversed table. Day 3 supplies part of a scored answer and gives the parent an incorrect description of the drawing. The days need a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d002.md:140-142`, `items.csv:65`, `wrongs.csv:27` | FIRM | key | **s01-P2-4.** The student has just been told to reverse the table in the notebook. The next question says “Extend the same table” without identifying which column receives 14 and 16. Extending the reversed table from its first column gives 14 × 2/3 = 9⅓ and 16 × 2/3 = 10⅔ cm. The wrong-answer row explicitly classifies that valid reading as error F. This breaks `lessons.txt:56`, which requires the key to accept other true answers. | Specify the original column in the stem. Keep the forward products and the reciprocal explanation. Retain error F for students who use the reverse factor after the direction is explicit. |
| `d003.md:62,96,145-147`, `items.csv:78` | FIRM | key | **s01-P3-6.** The first scored requirement is to name the unchanged angle. The question itself calls both angles right angles and says the stretch passes the corner test. The printed frame supplies “The corners agree” again. A student can copy the entire angle finding without examining the drawing. The length reasoning still requires work, but the angle finding breaks `lessons.txt:46,49`. | Ask students to compare the first and third outlines and determine what the corner and length tests show. Replace both copies of the frame with “My measurements show ___.” Reserve the planned question about agreeing right angles for discussion after students write. |
| `d003.md:86-87`, `distance-tests.md:18` | FIRM | content | **Home follow-up to s01-P3-6.** The parent is told to expect a change in width. The original rectangle is 20 mm wide and 12 mm high. The stretch is 20 mm wide and 24 mm high. The width stays fixed. A child accurately describing the figure contradicts the supplied answer. | Replace the expectation with “The height doubles from 3 to 6 units. The width stays 5 units. Both corners stay square because the sides still meet at right angles.” |
| `d001.md:50,133`, `items.csv:75` | SOFT | content | **s01-P1-7.** “Change just one span and show why the new loop fails” leaves the correspondence implicit after a lesson that explicitly allows rotation. For example, changing 5 by 20 to 5 by 1¼ produces a rotated copy of the original at factor 1¼. The intended comparison is clear if the marked spans retain their original correspondence. | Say “Keep the short side at 5 units. Change the longer side to another whole number greater than 5. Show why the new loop fails.” |
| `d002.md:44,128`, `items.csv:76` | SOFT | key | **s01-P2-5.** The question asks generally what changes. The key requires two observations. A student who says that the multiplier becomes its reciprocal has given a true answer without explicitly naming the exchange of starting and ending lengths. | Ask “What happens to the starting and ending lengths when you read back across a row? What happens to the multiplier?” |
| `d002.md:70`, `items.csv:5` | SOFT | key | **s01-X2.** The side lists appear in exactly the matching order. A student can pair entries by position. The factors still require independent work, and the stem does not explicitly state the matches, so this is a weakness in the evidence rather than a direct answer leak. | Present the copy sides in the order EF = 22.5, FD = 30 and DE = 17.5 centimeters. Preserve the triangle names, lengths and both factor questions. Coordinate this wording with the plan above. |
| `items.csv:4-6`, `record.md:10,14` | SOFT | key | **s01-X1 through s01-X3.** The numerical answers are correct, but the separate marking criteria are incomplete. X1 does not explicitly require writing 8 in its first criterion. X2 gives acceptance instructions without explicitly listing the three required matches. X3 begins with “Use the copy grid. Accept rotation.” The record awards marks by feature, and `scripts/lesson.py:2698-2700,3773-3780,3811-3815` prints these instructions as separate look-fors. A teacher must reconstruct the criteria from the model answers. | Keep two marks per exit and make each mark describe observable mathematical evidence. Use the replacement `steps` cells below. Count this shared weakness once, beginning on day 1. |

**Counts: 3 FIRM, 4 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 0 | 2 |
| 2 | 1 | 2 |
| 3 | 2 | 0 |
| **Total** | **3** | **4** |

**Data fixes for the lead**

In `data/plans/math-grade-7/items.csv`, retain the item IDs and raise the versions of changed rows and their days.

| Item | Cell | Replacement |
|---|---|---|
| s01-P2-4 | `stem` | Invented for practice. Add 14 cm and 16 cm to the Original column of the first table. Find the matching copy lengths. Explain why the two arrows undo each other. |
| s01-P3-6 | `stem` | Invented for practice. Compare the first and third outlines on Distances and turns. Is the third a scaled copy of the first? Explain using one angle and both length ratios. |
| s01-P1-7 | `stem` | Invented for practice. Draw the 1 by 4 loop at factor 5. Mark both spans. Keep the short side at 5 units. Change the longer side to another whole number greater than 5. Show why the new loop fails. |
| s01-P2-5 | `stem` | Invented for practice. What happens to the starting and ending lengths when you read back across a row? What happens to the multiplier? |
| s01-X2 | `stem` | Invented for practice. Triangle ABC has side lengths AB = 7, BC = 9 and CA = 12 centimeters. Its scaled copy DEF has EF = 22.5, FD = 30 and DE = 17.5 centimeters. Make a table that matches each side of ABC with its side of DEF. Then write the number you multiply by to go from ABC to DEF and the number that takes you back. |
| s01-X1 | `steps` | Needed for has it: Identify 9 as wrong and replace it with 8. \| Explain that the same factor of 2 applies to all three lengths. No separate angle statement needed. |
| s01-X2 | `steps` | Needed for has it: Match AB with DE, BC with EF and CA with FD in a table. Accept reversed endpoint order. \| Give 2.5 forward and 0.4 backward, or equivalent factors. |
| s01-X3 | `steps` | Needed for has it: Draw a rectangle on the grid labeled 6 by 21 units with one 90° angle. Accept rotation. \| Explain that adding 3 gives 5 by 10 with right angles but unequal length factors. Accept equivalent comparisons. |

The three exit `steps` replacements retain the existing two-feature structure. No changes to the computed values, wrong-answer rows or source rows are needed.

**For the layer above**

- `u01-1.md:149` places the right-angle conclusion in the planned day 3 question. Keep that question for the discussion after s01-P3-6. Use the neutral comparison prompt above for the written evidence. Keep the existing requirement for one preserved angle and two unequal ratios.
- If the SOFT improvement to X2 is adopted, reorder the supplied copy lengths identically in `u01-1.md:39` and `s01.md:162`. The mathematical task and key remain unchanged.

**Checked / not checked**

- Checked all 19 practice items, three exits and two readiness items, including the alternate refresher groups, early-finisher work, partner explanations, home prompts and family activity.
- **Day 1.** X1 draws on `d001.md:40-54`. The open zigzag and its correction are absent from the park examples. R1 and R2 are deliberately unmarked grade 4 diagnostics under `s01.md:40-47`. Giving 90° in R1 does not supply the required explanation. The printed R2 opening measures 65° from the leftward ray.
- **Day 2.** X2 draws on `d002.md:42-44,60-66`. All three side quotients are 2.5 and their reciprocals are 0.4. The independent 40° opening differs from the guided 70° opening. The degree-only group closes its notebook before the quarter-turn task.
- **Day 3.** X3 draws on `d003.md:46-62`. The correct rectangle is 6 by 21 with a 90° angle. Addition gives 5 by 10, with unequal factors 5/2 and 10/7. The earlier 3 by 7 warm-up also produces 21, but it does not supply the answer to the same rectangle question.
- Inspected the SVG code for every drawing. Verified the loop dimensions, paired path lengths, 65°, 70°, 40°, 80° and 160° openings, both measurement grids, all 181 protractor positions and the ruler's millimeter spacing. The exit grid is 29 by 22 squares and accommodates either orientation. No drawing labels an independent measurement answer.
- Checked the teaching claims against source rows 1A through 3B and the linked preparation narratives for [What Are Scaled Copies?](https://im.kendallhunt.com/MS/teachers/2/1/1/preparation.html), [Corresponding Parts and Scale Factors](https://im.kendallhunt.com/MS/teachers/2/1/2/preparation.html), [Making Scaled Copies](https://im.kendallhunt.com/MS/teachers/2/1/3/preparation.html) and [Scaled Relationships](https://im.kendallhunt.com/MS/teachers/2/1/4/preparation.html). The reciprocal and family-area claims agree with [The Size of the Scale Factor](https://im.kendallhunt.com/MS/teachers/2/1/5/preparation.html) and [Scaling and Area](https://im.kendallhunt.com/MS/teachers/2/1/6/preparation.html).
- The numerical cases are labeled invented and supported by the course ledger. The unit register identifies the anticipated stretch and opposite-zero misconceptions as **from memory**. Their mathematical examples were independently verified. No finding depends on an unverified recollection.
- No unsafe student question or required personal disclosure found.
- Ran `python -X utf8 scripts/dayshape.py shape --course math-grade-7`. Left mechanical gates, timing, engine compliance and hand-offs to the other readers as directed. Inspected drawing code without rendering or printing. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read days 1 to 3 in full against the section plan, all nine supporting pieces, the unit plan, the relevant course rules and CSV records, and the receiving day 4 page. All 24 question IDs are present, and all five recorded handbacks reach their intended day. The pages are not ready for the final read. The main faults are missing work promised by the section plan, discrepancies between the planned and delivered schedules, and incomplete instructions for rooms without printing.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d001.md:64, d002.md:74-76, d003.md:74-76 | FIRM | lost | `u01-1.md:51,73` promises each student the complete prompts on paper. The no-printer instructions supply drawings, angle panels and grids, but never supply the written questions, readiness prompts or exit prompts. Day 1 also requires students to mark their own loops at lines 46-50. A displayed master alone cannot fulfill those promises. | Name a reusable set of 30 handwritten prompt sheets and separate exit masters in the no-printer materials and preparation instructions. Include individual loop grids and the two readiness prompts on day 1. Specify how each student receives the questions and records the exit privately, with the day 3 grid attached. Account for making the reusable sets before first use. |
| d002.md:36-38, u01-2/d004.md:35-37 | FIRM | handoff | `s01.md:109` and `u01-1.md:55` trigger a common repair when more than a third miss the exit. Both receiving pages instead require more than a third to miss **one feature**. Twelve of 30 students can miss an exit across different features without any feature reaching eleven misses. The promised whole-class repair then disappears. Day 3 already uses the correct trigger at line 36. | Count students missing the exit across all features. If more than a third missed, teach the most common repair during retrieval. Keep individual cues for other errors and the first five independent minutes for the second need. Apply the same wording at both receiving openings. |
| d001.md:36,81 | FIRM | lost | `u01-1.md:92` promises that everyone shows both a missing entry and a phrase, with four minutes of ratio-table work when rebuilding is needed. The teacher scans only the number. The table is introduced in the final 90 seconds, reduced to one minute on the short path. | Display the incomplete ratio table as folders open. Use it for the remaining four minutes of the regular opening. Have students hold up the number and then the completed phrase, with a named check of each. Keep the phrase check on the short path. |
| d001.md:46,50,54 | FIRM | lost | `u01-1.md:94,96` promises three minutes starting the sort in pairs, comparison of two written methods and a conclusion about why one matching **length** is insufficient. The three minutes instead go entirely to marking an edge and tracing a corner. The concluding statement addresses one matching **turn**. These are distinct tests of a proposed copy. | Use the turned-edge work to begin a paired classification, recording a preliminary decision and its evidence. After independent work, compare the written grouping and multiplication methods. Explicitly use the unchanged 11-square span of the stretch to explain why one matching length cannot settle the question. Retain the turn observation. |
| d002.md:40-56,92, d003.md:50-60,92 | FIRM | engine | The section plan and pages prescribe different sequences and allocations. `u01-1.md:117-119` places ten minutes of Teach on angles before five minutes of Together on matching. Day 2 reverses those activities and calls both Together. `u01-1.md:142-143` gives day 3 five minutes Together and twenty alone. The page gives six and nineteen. The CSV agrees with the pages, leaving two conflicting instructions for teachers. | Resolve the conflicting plan records as specified under “For the layer above.” Keep the day 2 board check before students separate for the refresher. Preserve the day 3 ten-minute comparison by documenting its six guided and four independent minutes, followed by ten measurement and five synthesis minutes alone. |
| d001.md:8-9,89, d002.md:7-8, d003.md:7-8 | FIRM | other | `u01-1.md:85,108,132` gives ten minutes of marking on day 1 and eight minutes of preparation on days 2 and 3. The actual pages explicitly require seventeen, fifteen and fifteen respectively. Day 1 needs 30 × 20 seconds for exits plus 30 × 14 seconds for readiness, totaling 17 minutes. The no-printer preparation totals 2 + 3 + 4 + 6 = 15 minutes on day 2 and 5 + 4 + 6 = 15 on day 3. These figures change what the teacher must arrange. | Keep the honest figures and reasons on the day pages. Reconcile the corresponding section-plan fields, distinguishing ordinary preparation from no-printer preparation. Include any additional first-use preparation needed for the paper prompts. |
| d003.md:48,60,66,92 | FIRM | lost | `days.csv:4` explicitly puts midpoint tracings in students' hands. The page has students mark and join midpoints on the drawing, then save a traced right angle. The other tracing is of the 80-degree opening. No step makes the midpoint tracing that the record promises. | During the measurement block have students trace both marked midpoint pairs and their connecting segments on translucent scrap, label the original and copy, and use those tracings in the distance comparison. File them with the distance tests on both paths. |
| d003.md:76,86-87 | FIRM | content | The home answer expects a change in width for the stretch. The supplied third outline in `distance-tests.md:18` measures 20 by 24 mm against the original 20 by 12 mm, width first as day 3 line 76 specifies. The width stays fixed. `items.csv:78` also identifies the unequal ratios as 6/3 and 5/5. A parent following the expectation could reject the correct description of this drawing. | Replace the expectation with “The height doubles from 3 to 6 units, the width stays 5 units, and the corners stay square. The length factors are 2 and 1.” |
| d003.md:92 | FIRM | lost | `scope-and-sequence.md:148` preserves five minutes of synthesis on a 45-minute meeting. The short path explicitly reduces the comparison and writing to four minutes and drops Partners entirely. Its allocation is 5 + 10 + 6 + 4 + 10 + 4 + 1 + 5 = 45. The missing synthesis minute has no receiving slot. | Restore five minutes for the opening comparison and written explanation. Save one minute in the drawing demonstration by supplying the original arm layout on the grid while students still construct the copy, mark both pairs of midpoints and perform both measurements. Keep the repair, filing and five-minute exit intact. |
| d001.md:60,89 | SOFT | handoff | `u01-1.md:97` names a quick readiness sort by alignment and turn reasoning. The in-class sort checks vertex placement only. The later full reading recovers both kinds of evidence before day 2, so the grouping decision still has its evidence. | Describe the immediate sort as a provisional center-placement sort and explicitly complete the two-criterion grouping during the seven-minute reading. Reconcile the plan's description with that sequence. |
| d002.md:50,52,80, d003.md:52,76,80 | SOFT | other | The printed titles are *Match the bends* and *Distances and turns*. `items.csv:43,46` calls them *Paired paths* and *Distance tests*. The file identities are recoverable, but a parent or substitute encounters two names for each sheet. | Use the printed titles in both question stems and the materials and print descriptions. Keep the existing file names and material IDs. |
| d002.md:56,100 | SOFT | handoff | The independent quarter-turn retry has a visible result, but Tomorrow does not say what to do if a degree-only student still cannot justify the quarter. Day 3 rechecks measurement alignment and right angles, providing another opportunity but no explicit direction for this unlettered conceptual miss. | Record a persistent degree-meaning miss privately and use the day 3 right-angle measurement to reconnect the quarter-turn to 360 divided by four. Keep this distinct from the opposite-zero repair. |

**Counts:** 9 FIRM, 3 SOFT. Repeated patterns are counted once on their first affected day.

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 4 | 1 |
| 2 | 2 | 2 |
| 3 | 3 | 0 |

**Data fixes for the lead:**

- `items.csv:43`, `s01-P2-2`, change the stem's sheet name from “Paired paths” to “Match the bends.”
- `items.csv:46`, `s01-P3-4`, change the stem's sheet name from “Distance tests” to “Distances and turns.”
- Retain both item IDs and update their versions with the corresponding day versions under `LESSON-DAY.md:320-321`.
- No changes needed to the five existing handback destinations, their minutes, or the material `used_days` entries.

**For the layer above:**

- Reconcile `u01-1.md:117-118` with `days.csv:3` and `handbacks.csv:13-14`. The CSV specifies Together for five and ten minutes and routes both readiness records to Together on angles. The section plan instead specifies Teach on angles first. The five-minute matching block first allows the board check before students separate for readiness work.
- Reconcile `u01-1.md:142-143` with `days.csv:4`. The latter specifies Together 6 and On your own 19. Preserve the unit's ten-minute operation comparison as 6 + 4 and document where the fifth small-group minute falls.
- Revise `u01-1.md:85,108,132` to disclose the full marking and preparation commitments established by the day instructions. Day 1 needs 17 minutes including readiness. Days 2 and 3 currently need up to 15 minutes without printing, before any additional preparation for complete paper prompts.
- Clarify `u01-1.md:97` so the immediate readiness sort and subsequent full reading have distinct purposes. Keep both readiness measures available before groups are assigned.

**Checked / not checked:**

- Read the complete unit and section plans, all three days and nine supporting pieces, the applicable course rules, and the relevant CSV rows. Checked day 4's receiving instructions and the next section's repair commitments. This is the course opener, with no preceding grade 7 day.
- Traced all 24 question IDs, the three exits, both readiness items, the A, B, D, F and G repair routes, the saved papers, family note, home versions and shortened paths. The day 3 ticket and saved distance work reach day 4.
- Both verbose `dayshape.py` reports returned zero days or plans off their engines. The earlier-unit practice notice is informational.
- The standard `lesson.py check` could not create temporary print files in the sandbox. The non-rendering rerun reported zero failures for all three days and nine pieces. Its day 1 NOTE concerns the kit number 21. `frame.py check math-grade-7` returned zero failures. Printed fit was not verified.
- The independent timing and blind-question reviews belong to the other readers. No unsafe procedure was identified in this handoff read.
- No outside research was needed for the assigned promise checks. The unit register identifies the stretch and opposite-zero examples as memory-derived. No finding relies on an independently recalled outside fact.
- No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-7:1": {"courses/math-grade-7/u01-1/d001.md": "bf04cdffc164d68f"}, "day:math-grade-7:2": {"courses/math-grade-7/u01-1/d002.md": "78c2e27b0ff57d76"}, "day:math-grade-7:3": {"courses/math-grade-7/u01-1/d003.md": "da59d89ae8280616"}} -->
