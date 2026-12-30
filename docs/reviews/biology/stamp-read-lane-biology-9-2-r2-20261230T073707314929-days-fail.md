STATUS: FAIL  
Line: days biology 128-132

I read all five days in order, including their home versions, student pages, practice and exit fields, supporting pieces, repair routes and portfolio commitments. The days follow the prescribed engines, and their formal minutes add up. Each exit presents a fresh situation. Two longest reading paths exceed the course allowance, and the day 131 exit key requires more evidence than the printed question clearly requests. The recurring repair problem is counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/biology/u09-2/d128.md:77–87 | FIRM | content | The longest home reading path exceeds `DEFAULTS.md:7` and `LESSON-DAY.md:21`. Using `lesson.words`, the student frame, home practice stems including the lake retry, and exit total 294 words. Reach plots adds 58, Resources 25, Fish populations 44, the River mouth measurements 32, the optional matched-slope record 20 and the Mill matrix route description 24. Total 497, or 47 over 450. This counts only selected lines from the earlier pieces. The home instructions do not explicitly assign those passages to an adult to read aloud. | In Return and Lines, have the adult read the matched-slope record and Resources aloud. In Read, have the adult read the River mouth measurement paragraph aloud. Keep the fisheries passage for independent reading. That removes 77 words from this path, leaving 420. Include the reading inside the existing five- and eight-minute parts. |
| courses/biology/u09-2/d130.md:76–85 | FIRM | content | The home path also exceeds the combined reading cap. The student frame, home practice stems and ticket total 274 words. Gate states adds 98, the food-web selection through its gloss adds 66, and the Reach plots data panel adds 26. Total 464 before any River mouth text. The classroom version explicitly reads the food-web selection aloud at line 42. The home version does not. This breaks `LESSON-DAY.md:21` and `DEFAULTS.md:7`. | In the six-minute home Trace part, have the adult read the food-web selection and gloss aloud while the student follows the feeding links. Read the gate rule aloud in Gate. Keep the new survey concealed until Alone. The food-web change alone reduces the counted subtotal to 398. |
| data/plans/biology/items.csv:848; courses/biology/u09-2/d131.md:64–66 | FIRM | key | `s09-X131` asks for “the limiting margin.” Its required scoring steps demand the cost margin and conditional species margins. A student can correctly reject removal, calculate 58 credits, and identify the limiting species margin as zero if one species returns, yet fail the required scoring steps for omitting the separate seven-credit calculation. The quantities have different units and cannot themselves be ranked numerically. This violates kit lessons 41 and 57. The goal in days.csv:132 is “Design a river solution and predict its performance against ranked criteria.” The corresponding plan line at `u09-2.md:41–43` intends both margins. | Preserve the full scoring demand. Replace the final sentence with “Defend one forecast against ranked requirements. Show the cost margin and how the species margin changes if one or both species return.” Use that same wording in the section exit and generated ticket. Keep the service veto and both calculations in the key. |
| courses/biology/u09-2/d128.md:57,77 | SOFT | handoff | The fallback directs students to River mouth for the route underlying their Mill matrix revision. River mouth shows the Elwha dams. The mill case instead concerns a local diversion, seasonal breeding reach, mill and walk, as specified in `u09-1/matrix.md:11` and `d126.md:25`. The matrix itself contains enough information to reconstruct the correct route. | Restore the lower channel, diversion, breeding reach, mill and walk from the Mill matrix description. Keep the federal schematic for the measured-evidence comparison only. Make the same change at home. |
| courses/biology/u09-2/d129.md:42–52 | SOFT | ladder | P129-3 asks students to interpret a surface bloom before the explanation of “bloom” at line 52. The surrounding discussion makes the meaning reasonably inferable, but `frame.md:16` asks for words before their use. | Move the existing one-sentence definition to line 42 immediately before P129-3. Keep the ocean research summary covered. |
| courses/biology/u09-2/d130.md:48–54 | SOFT | engine | The many-misses response directs the teacher to trace closure back to the high reading on every round. That is helpful at 120 and 92, but the initial open state at 96 and reopening at 70 need different explanations. | During the existing 30 seconds, demonstrate the applicable rule for that round. At 96 retain open, at 120 close, at 92 retain closed, and at 70 reopen. |
| courses/biology/u09-2/d131.md:56–58 | SOFT | timing | The persistent-error group spends three of the first five minutes on the fresh roots chain, leaving two minutes for the design sketch and operating sequence. The remaining six plus four minutes preserve the prediction work, but the sketch will be tight if students must also reconstruct the log. | Have everyone copy the inlet, passage and outlet framework during the existing three-minute Together drawing. The returning group then adds only its feature and operating arrows in the two remaining sketch minutes. |
| courses/biology/u09-2/d132.md:55–57 | SOFT | engine | The direction gives everyone 15 minutes alone while also assigning the creek group three guided minutes. The group still has 12 independent minutes, sufficient for the investigation floor, but the literal directions conflict. | Say that the group checks its first threshold with the teacher for three minutes and completes its remaining entries independently during the next three. Keep the five-minute prediction comparison and four-minute priority decision. |
| courses/biology/u09-2/d128.md:67–69; d129.md:64–66; d130.md:66–68; d131.md:64–66; d132.md:63–65 | SOFT | other | The exits are withheld until their own turns, but the pages do not consistently name the earlier displays and papers to close, as kit lesson 71 requests. I found no worked answer to the same exit question on those materials. | Immediately before each reveal, close folders and notebooks and cover the earlier displays. Keep only the new exit prompt and blank numbered half sheet available. Count the common wording improvement here once. |

Counts: 3 FIRM, 6 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 128 | 1 | 2 |
| 129 | 0 | 1 |
| 130 | 1 | 1 |
| 131 | 1 | 1 |
| 132 | 0 | 1 |
| **Total** | **3** | **6** |

Data fixes for the lead:

- `data/plans/biology/items.csv:848`, `s09-X131`, `stem` — replace the final sentence as specified above. Retain `steps`, the conditional scoring expectations, the item ID and the existing handback requirement.
- No numerical corrections to the plotted series, gate records or feature tests.

For the layer above: `docs/courses/biology/s09.md:115` carries the same ambiguous final sentence as E131. Make the corresponding clarification there so the printed question explicitly requests both the cost margin and conditional species margins. Preserve the intended assessment demand.

Checked / not checked:

- **Mechanical checks.** `dayshape.py shape --course biology` confirmed 50-minute blocks, investigation as the default and explicit for the modeled explain day. Both verbose reports returned zero findings in scope. The full `lesson.py check` stopped with `FileNotFoundError: No usable temporary directory found`. The rendering-disabled `lesson_course.py biology 128 132` returned zero failures for five days and seven pieces. `frame.py check biology` returned zero failures. The course checker’s notes about kit number 21, the later design threshold and unwritten receiving days are informational.
- **Timing.** The following totals include the exit. The short path removes only the five-minute exchange. All 15 partner pairs work simultaneously.

| Day | Classroom minutes in order | Short | Home | Individual block | Teacher marking |
|---|---|---:|---:|---:|---:|
| 128 | 7 + 8 + 8 + 15 + 5 + 7 = 50 | 45 | 39 | 15 | 10 |
| 129 | 7 + 9 + 8 + 14 + 5 + 7 = 50 | 45 | 39 | 14 | 10 |
| 130 | 7 + 5 + 11 + 15 + 5 + 7 = 50 | 45 | 39 | 15 | 25 |
| 131 | 7 + 8 + 8 + 15 + 5 + 7 = 50 | 45 | 39 | 15 | 10 |
| 132 | 7 + 8 + 8 + 15 + 5 + 7 = 50 | 45 | 40 | 15 | 25 |

- **One adult.** Each retrieval scan uses 30 seconds to commit plus 30 × 3 seconds to inspect, totaling two minutes following the five-minute return. Day 128's scatter check uses 30 + 60 + 90 + 60 = 240 seconds. Days 129 and 131 allow 30 × 2 = 60 seconds for their marked-feature scans. Day 130's guided gate uses 60 + 4 × (5 + 15 + 90 + 30) + 40 = 660 seconds, exactly 11 minutes. Day 132's Launch uses 30 + 120 + 270 + 60 = 480 seconds, exactly eight minutes. No serial student turns are required.
- **Independent work.** The five scheduled blocks total 74 minutes out of 250, exceeding the 50-minute run floor. The explicit day provides a 15-minute block against its 13-minute floor. Its three-minute small group works on the same diagram's uncertain link. The day 131 separate retry leaves 12 minutes for the main forecast. The shortened versions retain the groups, checks and exits.
- **Marking.** Thirty slips at 20 seconds each take ten minutes. On days 130 and 132, 30 additional records at 30 seconds each add 15 minutes. Both heavy days identify the work to mark closely, the remainder to spot-check, the evening and the 25-minute total.
- **Reading.** `lesson.words` gives the classroom student frame, practice stems and ticket subtotals of 301, 259, 283, 279 and 254 words respectively. The two failures above arise when adding the separately required material on the longest home paths. I excluded text explicitly read aloud on the classroom paths.
- **Safety and access.** The work uses paper records and covered displays. There is no live stream work, biological handling, chemical intervention, construction, compulsory public performance or required family disclosure. Ocean fertilization remains a reading topic.

**Engine and handoff evidence**

| Day | Retrieval and every-student check | Independent work and exit handoff |
|---|---|---|
| 128 | Lines 35–37 retrieve kinds versus totals and a competing explanation. Lines 41–45 inspect every scatter judgment and repair the gaps. | Lines 57–61 revise the matrix and plot the records, with the lake group. Lines 69,99 send the canal evidence to day 129:34. |
| 129 | Lines 34–36 retrieve attribution and recovery. Lines 42–46 inspect the uncertain carbon arrow and distinguish uptake from storage. | Lines 56–58 assign separate audits with the canal group. Lines 66,95 send the boatyard evidence to day 130:36. |
| 130 | Lines 36–38 retrieve carbon return and feedback. Lines 42–54 model from the class record and inspect four gate decisions from every student. | Lines 58–60 assign the new survey and both loops with the boatyard group. Lines 68,97 send tickets and written diagram advice to day 131:34,50. |
| 131 | Lines 34–36 retrieve closure and controlled prediction. Lines 40–46 inspect the chosen concentration and respond to confusion about settling. | Lines 56–58 preserve the folded prediction and give persistent loop misses a fresh chain. Lines 66,95 send the creek decision to day 132:35. |
| 132 | Lines 35–37 retrieve constraint screening and time limits. Lines 41–45 inspect all 90 threshold arrows and specify both correction paths. | Lines 55–57 compare the chosen test with the saved prediction. Lines 65,94 send slips and logs to the planned day 133 Warm-up and Launch. |

**Exit-by-exit teaching and disclosure check**

| Exit | Where the required reasoning was taught | Where I looked for the answer and what I found |
|---|---|---|
| E128 | `d128.md:35–37,47,51–61`, P128-2, P128-4 and P128-7. The earlier matched slopes in `u09-1/contrasts.md:87` provide a comparison case. | Checked the student page, River mouth, River contrasts, Reach plots, Federal readings and the spoken model. None gives the equal gains of 12 in the two canals or the screen recommendation. The evidence supports limited attribution. |
| E129 | `d129.md:40–52,56–58`, P129-3 through P129-6. These teach waste pathways, carbon uptake, possible return, monitoring and ranking. | Checked Resources, Maintenance routes, the displayed shop order, the carbon explanation and the student page. The boatyard and deliberate sinking case is fresh. The uncertainty in the stem supplies evidence students must weigh. It does not supply their ranking. |
| E130 | `d130.md:38,42–54,58–60` and `d128.md:59–61` teach loop signs, persistence, delay, timed evidence and attribution limits. | Checked Federal readings, Reach plots, Gate states, the teacher's feeding model, the reed retrieval and the student page. Neither nesting return is classified in advance. Stirring counters the sediment fall and plant trapping reinforces it. |
| E131 | `u09-1/d126.md:43,59–61` teaches screening and priority. `d131.md:40–46,56–58,91` teaches margins, conditional forecasts and fixed requirements. | Checked the tank example, Version log, Reach plots, existing matrix and teacher directions. None reveals the bypass decision. The bypass costs 58, leaving seven credits below the ceiling. One return meets the species requirement and two give a surplus of one. The scoring mismatch is recorded above. |
| E132 | `d132.md:35,41–57`, P132-1 and P132-3 through P132-5 teach threshold direction, equality, trial evidence and retention of failures. | Checked Version log, Feature tests, Reach plots, the delivery repair, the arrow pairs and the student page. The outlet case is fresh. Both litter readings fail the 15-kilogram ceiling and both drainage readings pass. |

- **Receiving pages.** The day 127 Tomorrow line and matrix advice are received on day 128. The section 9.3 plan at `u09-3.md:97–100` provides the storm-outlet repair, written advice and five-minute diagram revision. Days 133 and 139 were not yet written, so their actual delivery remains unverified.
- **Limits of this read.** No rendered paper fit, observed classroom pacing, blind full-unit key read or live instrument test was completed. External source verification is recorded in the section report. No file was changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:biology:128": {"courses/biology/u09-2/d128.md": "9a014ecaab130fae"}, "day:biology:129": {"courses/biology/u09-2/d129.md": "d7ff00c2f438345f"}, "day:biology:130": {"courses/biology/u09-2/d130.md": "4540882da0cd664f"}, "day:biology:131": {"courses/biology/u09-2/d131.md": "ac9343d6f3983477"}, "day:biology:132": {"courses/biology/u09-2/d132.md": "1e111857be719a10"}} -->
