STATUS: FAIL
Line: section biology 9.2

## Reader: clock (its own verdict: fail)

I read the complete section plan, all seven supporting pieces, the unit plan and the relevant course rules and data. I traced the work for one teacher and 30 students, including the shorter lessons, paper alternatives, repairs, preparation and marking. The four gate decisions on day 130 cannot fit the time assigned to the instrument. The section needs a timing revision before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u09-2.md:135,141; courses/biology/u09-2/gate.md:15-20; d130.md:48-54 | FIRM | one-adult | The controller has five minutes for four successive decisions. Every student must show each position before the next reading. Four rounds × 30 students × 3 seconds per mark = 360 seconds. Four decisions × 15 seconds add 60 seconds. That is 420 seconds against 300, before uncovering readings, correcting errors or updating the board. Even the day's two-second estimate consumes all 300 seconds. The teacher also has to trace closure during the scan. The short path retains all four rounds. | Change day 130 to Teach 5 minutes and Together 11 minutes. Give one minute to the operating rule, then four rounds of 5 seconds to reveal, 15 to decide, 90 to scan and 30 to correct or recheck the affected ten. Use the remaining 40 seconds for the board question and transition. Students trace the reason for their position during each scan. Keep all four readings, the 15 independent minutes and the seven-minute exit. Change the instrument allocation to ten minutes and mirror the schedule on d130. |
| docs/courses/biology/u09-2.md:70; data/plans/biology/materials.csv:179-180 | SOFT | other | The five day headers require a board marker. Neither the River kit nor River board entry explicitly stocks one. The board path relies on writing, covering and updating the shared records. | Add one board marker to the River kit note, alongside the board and covers. |

Counts: 1 FIRM, 1 SOFT.

Data fixes for the lead:
- `days.csv`, day 130, change `opens_min` from `8` to `5` for the revised Teach allocation.
- `materials.csv`, River kit, change the note to `Pencils, folders, notebook leaves, half slips, board, one board marker, covers and private class record. Stage numbered returns.`

For the layer above: none.

For the layers below: The days report identifies the repeated warm-up overrun and day 132's three-arrow scan. Day 130 must also implement the controller correction counted here.

Checked / not checked:
- Checked all five 50-minute schedules, their 45-minute alternatives, the common paper and projector paths, and the one-child arrangements.
- Checked the four Gate states readings against the actual sequence, the carried materials and the available class record.
- Checked the investigation and explicit timing requirements using `python -B -X utf8 scripts/dayshape.py shape --course biology`.
- No once-a-week arrangement appears in the biology frame or these pages. The shorter-calendar fold-in for this unit concerns days 137 and 138.
- Mechanical checks, question quality and content-source verification were assigned to the other readers. No external source or memory-derived claim was needed for this timing review. The estimates are planning arithmetic, not classroom observations.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, all seven section pieces, the unit plan, the applicable course rules and the supporting data rows. I checked the questions against the evidence students receive, including the plotted axes, the successive gate readings and the concealed trials. Three FIRM findings stand. The carbon account needs an additional source, the reed question supplies its own return arrow, and the independent feedback task repeats both modeled loops. The section needs another contributor read after repair.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/biology/u09-2/routes.md:23-27, data/plans/biology/sources.csv:81 | FIRM | content | The ocean paragraph attributes the possible return of carbon near the surface to B9-8. The cited [iron fertilization account](https://www.whoi.edu/ocean-learning-hub/ocean-topics/climate-weather/ocean-based-climate-solutions/iron-fertilization/) supports uptake, uncertain export to depth and nutrient redistribution. It does not describe the return pathway through respiration and mixing used in P129-6 and P130-1. This breaks lessons.txt 13. The mechanism itself is defensible. | Add the [ocean carbon research account](https://website.whoi.edu/cpr-beams/potential-solutions/) as a second source. Its discussion of sinking organic material explicitly describes respiration before deep storage and possible return to the surface. Attribute the summary to both accounts. Say that organisms can consume sinking material and return carbon to dissolved forms before it reaches deep water. |
| docs/courses/biology/u09-2.md:139, data/plans/biology/items.csv:914 | FIRM | key | The planned retrieval supplies both directions of the reed loop, then asks for the return direction. P130-2 says “Trapped silt favors new reeds.” Its entire required answer is the favorable effect of silt on reeds. A student can copy that sentence into the arrow without deciding whether the effect returns. This breaks lessons.txt 1 and 55. | Give the initial trapping relationship and an observation instead. “Sheltered reeds trap silt. New reed shoots survive better on the deposits than on bare ground. Starting with fewer reeds, draw what could happen next and decide whether the original decrease grows or shrinks.” Require less trapping, fewer surviving shoots and reinforcement of the decrease. Update the planned scan accordingly. |
| docs/courses/biology/u09-2.md:140-142, courses/biology/u09-2/gate.md:22 | FIRM | ladder | The teacher traces the salmon feeding and delayed-survival loop, then demonstrates the controller with the same trigger levels students put into P130-5. The independent task asks students to reproduce both modeled loops on the same reach. Its additional evidence judgment and recovery test are genuine work, but both required loop answers are already available. This breaks lessons.txt 46 and the independent-case rule in this brief. | Preserve the two teaching models. Give P130-5 an additional concealed scenario on the same map. For example, prey remain depressed through the next survey despite falling sediment, and the gate was closed before a reading of 85 mg/L. Ask students to revise both pathways, show which response is delayed or interrupted, determine the gate state and explain how its action affects the disturbance. Retain the timed habitat judgment, uncertainty and recovery criterion. Add the fresh conditions to Gate states and the section plan. |
| courses/biology/u09-2/readings.md:17,23 | SOFT | content | Both fisheries selections say “undated.” The [agency page](https://www.fisheries.noaa.gov/west-coast/science-data/dam-removals-elwha-river) displays a last update of June 20, 2025. The selected sentences and the food-web explanation agree with the source. | Give the displayed update date, labeled “last updated,” on both selections and in the source record. Keep the distinction between an update date and an original publication date. |

Counts: 3 FIRM, 1 SOFT

**Data fixes for the lead:**

- `sources.csv` B9-3, set `date` to `last updated 2025-06-20` and add that qualification to `citation`.
- Add `sources.csv` B9-16, `kind=reference`, `title=Potential Solutions`, `author=Woods Hole Oceanographic Institution`, `url=https://website.whoi.edu/cpr-beams/potential-solutions/`, `rights=paraphrase only. No reproduction.`, `difficulty=teacher reading`, `why=Respiration of sinking organic material and possible carbon return to surface waters`, `days=129 130`, `use=background`, `status=checked: 2026-12-30`. Cite its explanation of whether removing carbon from surface waters is sufficient to reduce atmospheric carbon dioxide.
- Change `items.csv` s09-P130-2 and s09-P130-5 stems, answers, steps and samples as specified above. Match `wrongs.csv` rows 979 and 982 to the revised decisions. Preserve error D for an open chain mistaken for a closed loop.
- Add the new independent feeding and controller conditions to the `ledger.csv` day 130 case record. Mark them invented for practice.

**For the layer above:** none. Unit plan lines 93-94 allow the additional independent conditions while retaining the specified teaching records and controller.

**For the layers below:** Carry the revised reed and feedback questions into day 130, including the home route. The days report lists the separate question faults.

**Checked / not checked:**

- Checked the five section exit specifications against unit plan lines 112-116, the corresponding item rows and all teaching records.
- Checked the [fisheries account](https://www.fisheries.noaa.gov/west-coast/science-data/dam-removals-elwha-river), [recycling account](https://www.epa.gov/recycle/recycling-basics-and-benefits), [iron fertilization account](https://www.whoi.edu/ocean-learning-hub/ocean-topics/climate-weather/ocean-based-climate-solutions/iron-fertilization/) and [carbon-cycle account](https://science.nasa.gov/earth/earth-observatory/the-carbon-cycle/).
- The direct USGS shoreline and turbidity pages were inaccessible through the web tool. The [USGS coastal study](https://www.usgs.gov/centers/pcmsc/news/elwha-river-new-study-examines-effects-dam-removals-coastal-ecosystems) corroborates the shoreline period and sediment quantity. The [USGS turbidity calibration study](https://www.usgs.gov/publications/effects-suspended-sediment-concentration-and-grain-size-three-optical-turbidity) supports the measurement distinction in its indexed abstract.
- Checked the drawing and table code. The year spacing, gate-state sequence and trial figures are consistent. No unsafe activity found.
- The plan identifies its expected-error examples as from memory. No factual finding here depends on an unverified recollection.
- Ran the course shape lookup. Mechanical reports, timing and handoff audits were assigned to the other readers.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all seven pieces, the unit plan, the relevant course rules and ledger rows, and the adjacent handoffs. Three FIRM findings prevent a pass. The section loses part of the promised precision retrieval, separates evidence that students were supposed to evaluate independently, and assigns two persistent-error groups work that does not retry their original misconception.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u09-2.md:93,167 | FIRM | handoff | `lessons.txt:26` requires a second try for a student who misses the repair. Day 128 gives the persistent lake group three minutes aligning years and units, although error B concerns individuals versus species (`d127.md:103`, `wrongs.csv:905`). Day 131 gives the persistent loop group three minutes following downstream consequences, although error D concerns whether an effect returns to an earlier variable (`wrongs.csv:908`). Neither assigned task requires resolving that misconception. | Keep both existing three-minute slots. On day 128 have the group compare the adult and species changes between years 0 and 1 and explain the difference. On day 131 have the group trace a fresh proposed chain, identify whether it returns and identify the missing connection if it does not. Carry both changes into the corresponding day pages and practice rows. |
| u09-2.md:91 | FIRM | lost | `s09.md:56` explicitly requires students to identify the less precise prediction **and explain why**, with a distance sketch for a miss. `items.csv:900` asks only which prediction is less precise. `d128.md:41-45` checks a choice and reserves the sketch for many misses. The conditional bridge in `frame.md:160`, fitting a line by eye if Algebra I is later, is also absent. | Keep the four-minute retrieval. Require a choice and a reason tied to scatter. Give the distance sketch to either size group when needed. For the later-math path, supply the point clouds first, fit the lines by eye and compare spread without residual calculations. Update the plan, item and day together. |
| u09-2.md:92-93 | FIRM | lost | `s09.md:18,93` promises independent evaluation of the fish-recovery claim against texts and records. The teacher confirms the federal finding in Together, then `items.csv:904` requires only the invented plots, timing, rival cause and missing comparison. A student can complete the entire independent verdict without distinguishing the author's actual finding from the invented recommendation. | In the independent verdict require one statement identifying what the federal account establishes and one judgment of what the invented record supports. Keep the existing timing, rival-cause and control requirements. Carry the distinction into the practice key, day page and home directions. |
| u09-2.md:23,29 | SOFT | other | The canal and boatyard stems differ verbally from `s09.md:112-113`. The section and `items.csv:845-846` agree on the facts and required decisions. I found no change that would make a teacher administer a different task. | Use the unit plan's wording consistently in the section and item rows when these are next edited. Preserve the invented-record label. |
| u09-2.md:68-70,206 | SOFT | handoff | `s09.md:176` calls for enlarged tables to be prepared the day before. The section promises large axes and the opener permits large type, but neither assigns advance preparation of the reusable enlarged panels. | Add an opener direction to prepare the enlarged plots, controller, log and trial panels before their first use, retaining the covers and original units. |

Counts: 3 FIRM, 2 SOFT.

Data fixes for the lead:

- `items.csv:900`, `s09-P128-3`, append “Explain why using the spread of the points.” Keep the existing answer and require the reason in `steps`.
- `items.csv:904`, `s09-P128-7`, add the independent federal-text distinction to `stem`, `answer`, `steps` and the passing sample. Mirror it in `wrongs.csv:969` and retain all existing plot requirements.
- Add a keyed practice row and corresponding wrong-answer row for each persistent retry, using new IDs `s09-P128-9` and `s09-P131-7`, with errors B and D respectively. Reference them in the existing small-group minutes.

For the layer above: none.

For the layers below: Restore the checked pressure-map return, the promised monitoring fallback, the planned fish-timing question and the missing student sentence frames. Carry the three section findings into the affected days without counting them again.

Checked / not checked:

- Read the complete plan, opener, Gate states, Version log, Reach plots, Federal readings, Maintenance routes and Feature tests. Compared the teaching records, limits, costs, reveal order, retained work and exit references against the unit and data.
- Checked section 9.1's outgoing papers and sections 9.3 and 9.4's planned revision and scoring arrangements. Days 133 and 139 are unwritten, so actual receipt remains unverified.
- Both verbose day-shape reports returned no finding naming this section or its five days. `frame.py check biology` returned zero failures.
- The normal lesson check stopped because the sandbox had no writable temporary directory. The read-only course-range check with browser printing disabled returned zero failures across all five days and seven pieces. Printed fit was not checked.
- This was the assigned promises and mechanical read. I did not independently audit external scientific claims, solve the assessment or perform the separate minute-by-minute feasibility read. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:9.2": {"courses/biology/u09-2/gate.md": "507efd9e872bd9c0", "courses/biology/u09-2/log.md": "4513ed48c328556b", "courses/biology/u09-2/opener.md": "3748f510340523df", "courses/biology/u09-2/plots.md": "3d321397647279b1", "courses/biology/u09-2/readings.md": "782da08151f3a03d", "courses/biology/u09-2/routes.md": "8f0b52846c21f3b7", "courses/biology/u09-2/tests.md": "e3a5ba86db89870c", "docs/courses/biology/u09-2.md": "f3625f23100fcf07"}} -->
