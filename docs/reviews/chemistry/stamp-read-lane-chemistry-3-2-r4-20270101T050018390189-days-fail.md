STATUS: FAIL
Line: days chemistry 34-37

## Reader: clock (its own verdict: fail)

I read days 34 through 37 in order and walked their full, shortened, practical, supplied-record and home schedules with the associated materials. All four ordinary classroom schedules total 50 minutes, and the stated home schedules total 40. The private correction branch on three days exceeds its allocation. The shared-record fault on days 36 and 37 is counted once in the section report where it originates.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d034.md:50`, `d035.md:47`, `d037.md:48` | FIRM | one-adult | Each Launch allows ten seconds to correct privately when the miss is smaller than the whole-class threshold. Ten students can miss without exceeding one third. Even one three-second individual look or cue costs **10 × 3 = 30 seconds**, before movement or explanation. Day 34 already uses 30 + 90 + 10 + 20 + 90 = 240 seconds. Days 35 and 37 add another 60 seconds for station checks. The smaller-group branch therefore needs at least **260 seconds in 240** or **320 in 300**. Dropping Share does not free any Launch seconds. | Use the ten seconds to display and say one common correction without identifying students. Have everyone adjust the relevant mark. During the existing role rehearsal, students check their own marks against the displayed reference. Keep the separate 90-second equipment inspection and withhold equipment for unresolved safety concerns. Use the same correction routine on the paper path. |
| `d035.md:29,51–58` | SOFT | one-adult | Only the teacher handles waste. Each drainage minute therefore gives one adult 60 ÷ 12 = **five seconds per tray**, or ten seconds per paired station, including travel. Three rounds require 36 tray clearings. This might work with prepared drainage arrangements, but the rehearsal does not explicitly test that operation. | Include one complete six-station drainage and clearing pass in the advance rehearsal. Specify the paired drainage arrangement, who signals readiness and what students record while the teacher clears trays. Use supplied records if the pass exceeds 60 seconds. |
| `d036.md:25,53–57,61` | SOFT | timing | The dispensing and reset rehearsals have explicit limits, but the switch after a late reset needs a clearer stopping point. Three rounds use 3 × 180 = 540 seconds. The explanation and covered comparison use another 300, and cleanup uses 420. That fills all **1,260 seconds**. Completing a late reset and then replaying its supplied round would overrun. | At the reset deadline stop the practical sequence. Secure unfinished equipment under the room procedure. Display only the missing observations during the remaining scheduled round time, or carry the missing row into the existing dry transfer period. Leave collection owed. Keep the covered comparison and cleanup intact. |
| `d037.md:26,52–54` | SOFT | timing | The first minute covers moving six frozen trays and having every student mark the boundary. At ten seconds per tray, the final group receives its bottle at second 60. The next 225 seconds of ruler turns and 15-second change already use all remaining time before the earliest cup target. | Include the last group's boundary mark in the placement rehearsal. Require placement of all six trays within 45 seconds, leaving at least 15 seconds for the final group to mark its outline. Use the supplied bottle records if the route fails. Preserve the agreed cup reading time. |

**Counts:** 1 FIRM, 3 SOFT. The repeated private correction fault is counted once, at its first occurrence.

| Day | FIRM | SOFT |
|---|---:|---:|
| 34 | 1 | 0 |
| 35 | 0 | 1 |
| 36 | 0 | 1 |
| 37 | 0 | 1 |

Days 35 and 37 share day 34's FIRM. Days 36 and 37 also depend on the FIRM recorded in the section report.

**Data fixes for the lead:** none beyond the section report's Station table row. The proposed Launch correction keeps the existing `opens_min` values.

**For the layer above:** none beyond the section findings. Day 36 explicitly reserves 50 minutes for widespread error G, so its 45-minute route applies only when that five-minute whole-class repair is unnecessary.

**Checked / not checked:**

- Checked all timed parts and transitions at 30 students. The ordinary totals are 7 + 4 + 16 + 10 + 5 + 8, 5 + 5 + 17 + 10 + 5 + 8, 3 + 3 + 21 + 10 + 5 + 8, and 5 + 5 + 12 + 15 + 5 + 8 minutes respectively.
- Checked the 45-minute cuts, including day 34's relocated airflow check, day 36's eight-minute widespread-miss opening, and day 37's unchanged cup targets. Checked the four 40-minute home routes and their paper alternatives.
- Checked the work available to students outside conferences, dated repair cues, role changes, cleanup turns, exit collection, preparation and marking. The stated exit sort is 30 × 20 seconds = 10 minutes. Day 37 adds 30 × 60 seconds = 30 minutes for account feedback.
- Checked the named pieces against the materials and handback rows. The timed physical operations remain untested. Mechanical checks and independent question and handoff judgments were outside this reader's assignment. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I solved and compared all 20 section item rows, including the four exits, the comparison account, the conditional repairs and the paper substitute. I also checked the oral questions, independent work, partner prompts and home versions against the material available at each point. Four practice items have demonstrable discrepancies between what students are asked to provide and what the teacher checks or the required key supplies. The daily exits use distinct situations, with the section-level wording findings recorded above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u03-2/d034.md:66`, `data/plans/chemistry/items.csv:332` | FIRM | key | **Day 34, s03-P34-3.** The student must document a starting value, viewpoint and possible reading problem. The purported successful sample gives no actual starting value and does not specify the viewpoint used. It describes how one might record a width and what an angled view could do. The identical `steps` cell supplies an example instead of complete look-fors. This breaks `lessons.txt:71,82`. | Require one measured or identified supplied dimension with its value, unit, fixed reference, viewing position and plausible reading problem. A valid sample is “On supplied bottle A, the width was 55 mm at the band 40 mm above the base. I looked straight across at band height. An angled view could shift the apparent edge.” Accept a correctly documented level instead. |
| `courses/chemistry/u03-2/d035.md:41`, `courses/chemistry/u03-2/insets.md:18`, `data/plans/chemistry/items.csv:333` | FIRM | key | **Day 35, s03-P35-1.** The question asks what the student can personally report from seeing the edge alone. “I saw the edge move inward” answers it correctly. The required key also demands attribution of the partner's reading and a conclusion about volume. The inset has only Source and Step blanks. Neither asks for the volume limit. This breaks `lessons.txt:73,82`. | Ask “What change did you see yourself? Whose measurement would you cite for distance, and what was the ruler's step? Can the outline alone tell you how much water was lost? Explain.” Give the inset an observation and a limit space alongside Source and Step, or direct the student to answer those parts in the notebook. |
| `courses/chemistry/u03-2/d035.md:47`, `data/plans/chemistry/items.csv:334` | FIRM | key | **Day 35, s03-P35-2.** The teacher scans the response specifically for equal slopes. The prompt supplies “at equal slope” and never asks the student to mark the slope decision. A student can repeat the exact condition being checked without choosing a control. Conversely, a student who gives the requested prediction and reason can omit the mark the teacher expects. The successful sample also gives possibilities without actually choosing a bed. This breaks `lessons.txt:66,71,73`. | Ask “Which bed might move grains farther? Give one reason. Sketch how you would set the two bed slopes to test your prediction fairly.” Check the student's slope choice and accept either defensible prediction. Supply a complete example in the key, including a chosen bed, a tentative reason and matching slopes. |
| `courses/chemistry/u03-2/d037.md:48`, `data/plans/chemistry/items.csv:341` | FIRM | key | **Day 37, s03-P37-2.** “Mark a reference you can recover from your liquid outline” asks for one reference. The required key adds the same viewing direction. A student who marks the original width band has answered the question fully and is also doing exactly what the teacher's scan requests, yet the required key can reject that answer for missing the viewing direction. This breaks `lessons.txt:73,82`. | Change the prompt to “Mark a reference you can recover from your liquid outline. Show the direction from which you will look again.” Check both marks. Accept the original base for height or the original band for width, with a consistent view. |
| `courses/chemistry/u03-2/d034.md:87` | SOFT | key | **Day 34, home airflow question.** The adult asks what should match but expects independent fresh starts as well. Matching a condition and starting another trial are separate decisions. The classroom item explicitly asks both. | Ask “What should match across airflows? How will you make each trial independent?” Accept one relevant matched condition and fresh portions. |
| `courses/chemistry/u03-2/d035.md:47`, `data/plans/chemistry/items.csv:334`, `data/plans/chemistry/sources.csv:61-78` | SOFT | content | **Day 35, prediction evidence.** The two suggested reasons are plausible hypotheses. The section's cited water-cycle source supports runoff and transport, but its row does not establish both the moisture-dependent grain cohesion and infiltration explanations in the key. The key appropriately avoids promising an outcome. | Add background references for the two possible mechanisms. [Water bridges between sand grains](https://askdruniverse.wsu.edu/2018/07/25/sandcastles/) supports the cohesion hypothesis. [Infiltration and the Water Cycle](https://www.usgs.gov/water-science-school/science/infiltration-and-water-cycle) supports reduced infiltration when soil is already saturated. Keep both conditional and accept other defensible reasons. |
| `courses/chemistry/u03-2/d036.md:41`, `courses/chemistry/u03-2/insets.md:20`, `data/plans/chemistry/items.csv:339` | SOFT | key | **Day 36, s03-P36-4.** The strip already sorts the events under Breakdown, Movement and Settling. The question asks students to distinguish two moments, while the key expects the scientific process names. The labels do not give those scientific names away, but the intended response is unnecessarily ambiguous. | Ask “Name the Earth process when the grain breaks loose and the process when the loose grain travels. Explain the difference.” Keep the separate settling mark for the repair. |
| `courses/chemistry/u03-2/d037.md:42,87`, `data/plans/chemistry/items.csv:340` | SOFT | key | **Day 37, s03-P37-1.** The classroom key explains the missing earlier amount and elapsed time. The home question explicitly expects just “no.” Both elicit the rate limitation, but the home version provides weaker evidence of why. | Ask “Can this single view establish a rate? What information is missing?” Accept a description of the needed change in amount over elapsed time. |
| `courses/chemistry/u03-2/d037.md:66`, `courses/chemistry/u03-2/account.md:13-22`, `data/plans/chemistry/items.csv:303` | SOFT | key | **Day 37, s03-P37.** The successful account sample describes its six bed readings in the first person. A student following the classroom rotation at `d035.md:51-55` normally contributes only a subset personally. The key correctly requires traceable contributions, but the sample could reinforce error N if treated as the classroom example. | Identify the route and the sources in the successful sample. For example, “I read the first dry result of 7 cm. Our other initialed dry results were 9 and 8 cm. The three shared wet results were 6, 5 and 6 cm.” Retain the required personal contribution and repeated evidence. |

Counts: 4 FIRM, 5 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 34 | 1 | 1 |
| 35 | 2 | 1 |
| 36 | 0 | 1 |
| 37 | 1 | 2 |

Data fixes for the lead:

- `items.csv`, `s03-P34-3` — replace `answer`, `steps` and the successful entry in `samples`. Use the complete example above and list the required evidence independently of that example.
- `items.csv`, `s03-P35-1` — replace `stem` with the three-part question above. Include the centimeter step in `answer`, `steps` and the successful sample. Preserve the attribution and volume-limit requirements.
- `items.csv`, `s03-P35-2` — replace `stem`, `answer`, `steps` and the successful sample. Require a prediction, a plausible conditional reason and an independently chosen matching slope. Preserve error M.
- `items.csv`, `s03-P37-2` — replace `stem` with the two-sentence question above. Keep both elements in the key.
- Suggested SOFT changes to `items.csv` concern `s03-P36-4.stem`, `s03-P37-1.stem` and `s03-P37.samples`.
- Suggested background additions to `sources.csv` are `C3S25`, Washington State University, “How does sand stick together?”, and `C3S26`, USGS, “Infiltration and the Water Cycle.” Use the linked pages above, day `35`, use `background`, rights `paraphrase only`, with the conditional mechanisms specified in the finding.

For the layer above: none beyond the section-report corrections. The daily findings can be resolved without reducing the unit's investigation or assessment requirements.

Checked / not checked:

- **Day 34.** Checked the airflow comparison against `d019.md:47-51` and `d033.md:53-55`, the viewpoint against `d033.md:53` and `d034.md:50-58`, and the recording task against `d034.md:54-66`. The exit introduces an independent volume reading and wall distortion. The earlier equal-volume cups teach the distinction without supplying the entire exit response.
- **Day 35.** Checked the retreating edge against `d020.md:51-59` and `d022.md:35-43`, the control choice against `d033.md:53-61`, and the six-result interpretation against `d035.md:51-64`. The paper results overlap and reverse once. The exit's complete capture and mass comparison are new. Its dry and wetter totals are 27 g and 15 g respectively. The trap consequence requires applying the complete-capture condition.
- **Day 36.** Checked the independent starts against `d019.md:47` and `d021.md:55-59`, the grain repair against `d035.md:64`, and the control choices against `d033.md:53-55`. Only A and C isolate liquid at a common interval. Only pair two isolates stirring in the repair. The quiet-surface question draws on `d032.md:51`, `d033.md:37` and the earlier dissolving instruction in `science-grade-7/u01-2/d008.md:52,119`. The suspect-label exception is absent from the earlier verified-chip cases.
- **Day 37.** Checked the observation limit against `d020.md:53-59` and `d024.md:44-57`, alignment against `d034.md:50-66`, and the independent particle drawing against `d037.md:56-64`. The teaching drawing contains six intact molecules in each state. The independent drawing requires eight. The exit adds buoyancy, chemical selectivity and the bottle's evidentiary limit. The retained raw observations do not contain a completed paired explanation.
- Checked earlier measurement and airflow references [Measurement Uncertainty, Accuracy, and Precision](https://openstax.org/books/chemistry-2e/pages/1-5-measurement-uncertainty-accuracy-and-precision) and [Does Wind Speed Affect the Evaporation Rate of Water?](https://van.physics.illinois.edu/ask/listing/1471). The whole-step recording convention is the course's stated classroom protocol.
- Checked student-facing text, teacher explanations, parent-only expected answers, earlier retained materials, conditional practice, home prompts, station records and drawing code. No additional same-question answer exposure was established.
- No mechanical or timing checks ran under this reader assignment. No rendered pages or classroom trials were inspected. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 34 to 37 in order, compared their parts and referenced items with the section and unit plans, and followed the day 33 decisions, dated notebook cues, practical records, exits and investigation account into section 3.3. The four exit panels match their item stems, including the home exits. The ordinary return sequence is present. Four promises remain unfulfilled on the day pages.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d037.md:15-18,54,78-89` | FIRM | handoff | `u03-2.md:59,168` promises matching supplied evidence when a real reading fails, including six frozen outlines paired with their originals. `station-37.md:15-47` supplies only the later readings. A class that collected real baselines on days 34 and 36 and first switches to paper on day 37 has no listed supplied starting records for those bottles or cups. Its actual samples cannot serve as the originals for the invented results. The home route has the same gap. | Retain or reissue Four station records 34 and 36 with Four station records 37. Add them to day 37 materials, piece references and home Swap. On a late switch, pair supplied A to F widths with their supplied originals and use the supplied noon cup starts. Keep the actual failed readings separate and collection owed. |
| `d037.md:40-42,62` | FIRM | handoff | `d036.md:108` hands forward single-run certainty, error O. `u03-2.md:39` and `s03.md:100` require a small-group conference when the miss is below the whole-class threshold. Day 37 includes O in the opening choices but limits its independent conference to controls or particles. Students missing only O receive no named teacher conference on that branch. | Include insufficient repeats among the independent minutes 1 and 2 conference choices. Have that group identify independent starts in its actual rows and state what one run cannot establish. Use the existing priority rule to select the group. |
| `d035.md:62-64` | FIRM | lost | `u03-2.md:118` promises that everyone compares variation for ten minutes. The day gives five minutes to transfer and comparison, then five exclusively to cycle extension, with the final two also carrying the dated grain cue. The latter tasks contain no instruction to use the observed variation. | Make the cycle extension evidence-based throughout the second five minutes. Have students annotate the movement and settling arrows with their observed ranges, overlap or reversals and any unreadable result. Preserve the final two-minute grain retry for those assigned it. |
| `d037.md:56,64`, `insets.md:39-54` | FIRM | lost | `ledger.csv:534` explicitly promises charged-particle labels because the earlier chemistry work was only planned. The day names dispersed salt ions, but the supplied inset has only unlabeled water circles and a general instruction to track material. The hydrogen and oxygen cue concerns neighboring water molecules. The explicit salt-ion labels arrive on `d038.md:41`, after the promised day 37 explanation. | Add a separate labeled dissolved-salt detail to Station contrasts, identifying positive sodium and negative chloride ions. Refer to it during the existing reaction and dissolution contrast and hide it before independent work. Keep the eight-molecule drawing separate. |
| `d035.md:80-88` | SOFT | handoff | The home route asks about the retreating edge but omits Station contrasts from Swap, unlike the other three home days. The spoken question can still run without the sheet. | Add Station contrasts to Swap and identify its puddle row in Recall. |
| `d036.md:15,69` | SOFT | other | The print instruction calls for displaying Station contrasts. The persistent M retry asks students to box quartz on that piece. `materials.csv:119` supplies a student copy, but the day does not tell the teacher to bring it out for that task. | Say to use the retained individual Station contrasts sheet for the stirring retry, or have students copy the selected pair and box the fixed material on notebook paper. |

Counts: 4 FIRM, 2 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 34 | 0 | 0 |
| 35 | 1 | 1 |
| 36 | 0 | 1 |
| 37 | 3 | 0 |

Data fixes for the lead:

- `materials.csv:115`, `four station records 34`, set `used_days` to `34 37`.
- `materials.csv:118`, `four station records 36`, set `used_days` to `36 37`.
- `days.csv:38`, day 37, add `four station records 34, four station records 36` to `supplies`.
- `handbacks.csv:88`, retain day 37 and the five-minute Warm-up. Add to the note that the priority O repair distinguishes a fresh repeat from proof of consistency and that smaller groups confer in independent minutes 1 and 2.

For the layer above: The practical allocations and investigation-packet ledger conflict are counted once in the section report. No additional change requested.

Checked / not checked:

- Checked the four application days, all 21 section item rows, printed panels, account, practice references, error letters, home and paper alternatives, shorter paths and `drop_first`.
- Traced the day 33 masters and dated B, E and C drawing cues. The class pages retain those cues in the named independent intervals. The day 36 widespread G branch explicitly preserves 50 minutes.
- Traced notebook returns, account feedback, day 39 revision, day 40 unchanged selection and day 41 response. The later response materials provide further contrasts for persistent errors.
- Both day-shape reports were clear for these days. The focused read-only lesson check returned zero failures. Browser print checks could not run in the sandbox. The chemistry frame check passed.
- No independent question solve, rendered-image review or full one-adult timing audit. No findings rest on memory or outside sources.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:chemistry:34": {"courses/chemistry/u03-2/d034.md": "1d0e58be58dfcd78"}, "day:chemistry:35": {"courses/chemistry/u03-2/d035.md": "4bff0baffde44405"}, "day:chemistry:36": {"courses/chemistry/u03-2/d036.md": "1410648107f4b78c"}, "day:chemistry:37": {"courses/chemistry/u03-2/d037.md": "2d81fd3a0021b971"}} -->
