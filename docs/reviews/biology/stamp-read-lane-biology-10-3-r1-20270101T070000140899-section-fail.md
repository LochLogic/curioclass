STATUS: FAIL
Line: section biology 10.3

## Reader: clock (its own verdict: fail)

I read the section plan, all six pieces, the unit plan, the applicable course rules and data rows, and the five teaching days. I walked the schedules for one adult, 30 students and ten devices, including the shortened lessons and the combined day 152 and 153 option. Two timing faults prevent a pass. The day 149 cut removes time that the return needs, and the day 152 guided check requires more time than the plan provides.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u10-3.md:89,95-101 | FIRM | timing | The first cut is the extra marsh example in Warm-up. The entire Warm-up lasts five minutes and includes the E148 return, retrieval and F repair. The marsh task takes just 60 seconds on d149.md:35. Cutting it leaves 49 minutes. Cutting all five minutes loses the return and repair, including the minute reserved in handbacks.csv:232. | Change `drop_first` to `Together: extra schedule`. Cut the five-minute second Together block. Keep the first forecasts and finish labeling during paper prediction, as d149.md:61,92 already directs. |
| docs/courses/biology/u10-3.md:181 | FIRM | one-adult | Three guided minutes must accommodate both runs and checking each student's supplied catch and survivors for both plans. Even treating each plan's pair as a single mark costs 30 × 2 × 3 = 180 seconds. The runs and correction still need time. The day page allows 60 seconds for the runs and 30 for correction, leaving just 90 for checking. The 45-minute and combined paths retain this block. | Have everyone record both numerical pairs and the separate survey. Use one large mark per student identifying which survival figure belongs to the survey. Allow 60 seconds for the runs, 90 to scan 30 marks and 30 to correct headings. Have students check both numerical pairs against the revealed master and retain the individual numerical check during On your own. Change d152.md:51 with the plan. |
| docs/courses/biology/u10-3.md:209 | SOFT | timing | The combined schedule fits exactly on paper. It takes 5 + 6 + 7 + 22 + 2 + 3 + 3 + 2 = 50 minutes. The three private turns each use 120 + 240 + 60 = 420 seconds. The rehearsal instruction covers a trio, but the teacher must also handle ten stations, check work and exchange the two exits. The combination has no spare minutes. | Extend the rehearsal instruction to include the teacher's circuit, the two ticket reveals and collection, closing the class model and the final save check. State that the combined version requires a full 50-minute meeting. Retain separate days if that rehearsal fails. |
| docs/courses/biology/u10-3.md:74,209 | SOFT | timing | The ordinary opening allowance is three minutes for local files. The combined day requires the surge files and three flagged entries for each student. That is 120 openings or selected locations in 180 seconds, averaging 1.5 seconds each before moving between stations. Prepositioning could make this possible, but the plan does not say how. | Prepare one numbered local workspace per student containing the four already positioned views. Include preparation of those workspaces in the rehearsal and record the additional preparation minutes if they cannot be restored together. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead: none

For the layer above: none. The 50-minute combination in the scope and sequence is conditional on preserving the work. The section already directs the teacher to retain both days when the timed rehearsal fails.

For the layers below: Correct the day 152 guided check above. The days report also identifies the day 151 double-box scan, the day 152 overlapping repair, the day 153 two-value scan and final checks, and the exit transitions.

Checked / not checked:

- Read the complete section and unit plans, opener, Dock table, Urban plans, Build grid, Change log and Trial checks. Checked relevant earlier pieces and the course data rows against the required equipment and paper.
- Checked full and shortened schedules, device rotations, repair branches, returns, preparation, marking, paper fallback and combined-day arithmetic.
- Confirmed the course shape with `python -X utf8 scripts/dayshape.py shape --course biology`. The other mechanical checks belong to the other readers under the narrowed brief.
- No separate once-a-week schedule is specified. No additional physical safety fault found in this desk-based simulation section.
- This was a paper timing review. Device loading, editing speed and classroom movement were not field-tested. No outside source or memory-based factual claim was needed for these timing findings.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all six section pieces, the unit plan, the relevant course rules and data rows, and the five days for evidence of what students encounter before answering. The section has two FIRM question faults. The independent calculation on day 152 repeats the guided calculation, and the final reconciliation question asks less than its scoring criteria require. The numerical trial results themselves check out.

| file:line | FIRM or SOFT | kind (engine, content, key, timing, one-adult, handoff, safety, ladder, mechanical, lost, other) | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u10-3.md:181-182 | FIRM | key | Together runs both surge plans and checks their outputs. On your own then requires students to reproduce and verify that same comparison. `d152.md:51,55,73` explicitly leaves both completed rows visible. Students can copy the numerical work required by `s10-P152-3`. This breaks lessons.txt point 46. The independent argument remains genuine work. | Guide a separate 30-metric-ton order with the same fleet. Booking gives 10 trips, 24 credits and 69 survivors. Retrieval gives 10 trips, 28 credits and 74 survivors. Both retain two other species. Reserve the 48-metric-ton runs and separate survey for independent prediction, calculation, checking and argument. Update the guided item, display and home sequence together. |
| docs/courses/biology/u10-3.md:49-51 | FIRM | key | E153 asks how to reconcile a discrepancy between six and three deaths. It supplies no actual prediction or recommendation to qualify. `items.csv:1008` requires recomputation and qualification for credit. A student could correctly explain how to identify the supported assumption and correct the inconsistent record without answering the additional, unstated questions. This breaks lessons.txt points 41 and 57. The problem also occurs in the unit plan at `s10.md:104`. | Retain both numbers and ask, “How would you decide which assumption to use, correct the disagreement and check what the revised results allow you to claim about people and species under the limits?” Keep the evidence, rerun and qualification requirements. Align the unit and section wording with the item. |
| docs/courses/biology/u10-3.md:37-39 | SOFT | key | E151 names unspecified targets. The expected comparison concerns survival and human supply. A student can reasonably refer to the original targets collectively without naming both. | Add “The targets cover human supply and species survival” to the scenario, or explicitly accept a reference to all original targets when the proposed comparison preserves them. |
| docs/courses/biology/u10-3.md:133,156 | SOFT | content | “Holding each plan's costs fixed” can be read as holding total expenses fixed. The correct examples change booking expense from 26 to 30 and retrieval expense from 30 to 36 as trips increase. | Say “Keep each plan's fixed fee and cost per trip unchanged. Recalculate total expense for each fleet.” |
| courses/biology/u10-3/log.md:11,21 | SOFT | content | The reusable log requests earnings for every trial. The one-credit earnings rate belongs to the Docks panel. The auction and surge panels supply expenses without an earnings rule. The argument key does not require calculated earnings. | Label the field “Earnings, if a pay rule is supplied” and allow “unknown” for auction comparisons. |

Counts: 2 FIRM, 3 SOFT

Data fixes for the lead:

- `items.csv`, `s10-P152-2`: replace the guided surge task with the separate 30-metric-ton comparison above. Update `stem`, `answer`, `steps` and `samples` to check the guided pairs.
- `items.csv`, `s10-P152-3`: explicitly request the independent 48-metric-ton prediction and runs before the argument. Preserve the existing argument requirements and numerical answers.
- `items.csv`, `s10-X153`: replace the final question with the expanded wording above. Preserve its supported-value alternatives and existing reasoning requirements.
- Synchronize `wrongs.csv` explanations with any revised required responses. Preserve the existing item IDs.

For the layer above:

- `docs/courses/biology/s10.md:104` needs the same E153 prompt expansion. Its supplied answer already calls for the broader performance.
- `docs/courses/biology/frame.md:132` requires an evidence-based relationship between fishing effort and species persistence. `s10.md:126` and `u10-3.md:55` use five invented thresholds. The supplied biology source rows contain no empirical basis for those thresholds. Supply a documented effort-persistence relationship and reconcile the practice parameters with it, or have the owner resolve the frame requirement. The section correctly identifies the present thresholds as invented. I have not treated them as unsupported claims about actual species.

For the layers below:

- Day 149 gives away parts of two practice answers.
- Day 150 reuses an earlier repair answer and supplies the designs students are asked to propose.
- Day 151 tells checkers their answer and restricts one repair key beyond its question.
- Day 152 repeats the guided calculation described above.
- Day 153 reuses previously retained numerical results.

Checked / not checked:

- Read the complete section plan, opener, Dock table, Urban plans, Build grid, Change log and Trial checks.
- Independently calculated the dock, development, auction, fleet, surge and two-row build results. The published arithmetic agrees.
- Verified source row B10-4 against NOAA Fisheries’ [North Atlantic Right Whale](https://www.fisheries.noaa.gov/species/north-atlantic-right-whale), including its feeding account.
- Verified B10-5 against NOAA Fisheries’ [Developing Viable On-Demand Gear Systems](https://www.fisheries.noaa.gov/new-england-mid-atlantic/marine-mammal-protection/developing-viable-demand-gear-systems). The description of stored lines and remaining retrieval exposure is appropriately qualified.
- The practice scenarios are original hypothetical records. Error hypotheses are marked from memory in the planning materials. No external factual finding above rests on memory.
- No supplied illustration or drawing code accompanies these questions. I inspected the table layouts, labels and student-facing text.
- Mechanical checks, timing and handoff audits were excluded by the assigned reader division.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all six pieces, the unit plan, the relevant course rules and ledger rows, and the receiving pages for the promised work. The ordinary sequence preserves the main simulation evidence and portfolio revisions. The short schedule, combined calendar and final repair arrangements have unresolved contradictions. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u10-3.md:209`; `d152.md:88-98`; `d153.md:89` | FIRM | handoff | The combined calendar preserves both exits but loses E152's return and repair. `u10-3.md:201` promises the return and B contrast in day 153's Warm-up. `handbacks.csv:235` assigns that return one minute there. On the combined schedule E152 happens after the only Warm-up, and the next meeting is the assessment, which expressly withholds feedback (`d154.md:30`). Neither day page supplies a replacement route. | Write the combined schedule into the receiving day 152 page, including the three revisions, consensus and both exits. Give E152 a separate, timed post-assessment return, B contrast and continuing-miss retry on the shortened calendar. Record that exception in the handback ledger and receiving page. Preserve the ordinary day 153 route. |
| `u10-3.md:61-65`; `u10-4.md:68,123-125`; `d155.md:35,45-58` | FIRM | handoff | E153's F contrast is promised on day 155. The receiving page gives E153 one minute to read and mark an assumption, then assigns one repair according to the assessment priority. A learner with F on E153 and a different weakest assessment component cannot take both assigned contrasts. The later coaching slot expressly concerns yesterday's work. There is no independent second place for a continuing E153 miss in that case. | Reserve a distinct contact-versus-label comparison for E153 and a fresh responsive-rule retry for continuing misses. Name their minutes on day 155, specify which existing work they replace, and preserve the separate assessment-priority repair. Update the receiving section plan, Repair cards and handback record together. |
| `u10-3.md:89,95-98`; `d149.md:11,53-55,92` | FIRM | lost | The plan says to drop an extra marsh example from Warm-up. Its only marsh example is the required feedback retrieval, and the same five minutes hold E148's return and F repair. The day instead removes the five-minute extra schedule comparison. These directions lead to different short lessons. | Change the plan's `drop_first` to `Together: extra schedule`. Name the optional fixed-catch schedule comparison in line 98 and retain the first forecasts, marsh retrieval, return and F repair. Put unfinished diagram labeling in the paper prediction turn as the day already does. |
| `u10-3.md:17,209,217` | SOFT | other | The plan describes section 10.2 and earlier retrieval lessons as planned only, although their day files exist. It also says day 153's tool cell is blank, although `days.csv:154` names the instrument. The fallback directions remain usable. | Remove the obsolete availability statements. Retain the fallback records and the requirement to use personal local files. |
| `s10.md:100-104`; `u10-3.md:25,31,37,49`; `items.csv:1004-1008` | SOFT | content | Four exit stems differ verbally from the unit plan while retaining the same situations and intended work. The most consequential difference is E150's “town grows” in place of the explicit population increase. The section and item rows agree with each other. | Restore the unit plan's explicit population wording in E150. Synchronize the other three stems with the unit wording when next edited, retaining their existing ids and checks. |

**Counts: 3 FIRM, 2 SOFT.**

**Data fixes for the lead:** Preserve the ordinary `handbacks.csv` rows 235 and 236. Add the shortened-calendar E152 return and repair exception, and distinguish E153's repair and retry from the assessment-priority route in the day 155 record. In `items.csv`, restore the unit-plan wording for `s10-X149`, `s10-X150`, `s10-X151` and `s10-X153` alongside the section edits.

**For the layer above:** `frame.md:132` requires an evidence-based relationship between fishing effort and persistence for the urban comparison. `s10.md:126` supplies an invented practice run, and `u10-3.md:55` explicitly identifies all five thresholds as invented. The relevant source rows provide no basis for that relationship. Supply a documented relationship in unit field 5 with its source and limitations, then derive the classroom simplification transparently. If only a hypothetical relationship is intended, the lead needs to resolve that requirement at the frame level. Keep the present thresholds labeled as assumptions until resolved.

**For the layers below:** Restore the missing student frames, home materials and feedback routes, day 149's retrieval check, day 151's saved evidence and day 152's continuing E repair. Carry the combined-calendar and day 155 arrangements onto their receiving pages. Details follow in the days report.

**Checked / not checked:**

- Checked section fields, planned questions, contrasts, parts, records, dates, retained evidence, exclusions, ordinary and shortened paths, and connections to sections 10.2 and 10.4.
- Both verbose dayshape reports completed without a finding naming section 10.3 or its days. The Biology frame check reported zero failures.
- The full filtered lesson check stopped because the sandbox had no writable temporary directory. The scoped read-only lesson check with rendering disabled reported zero failures for the five days and six pieces.
- Checked the source assignments against the supplied [feeding account](https://www.fisheries.noaa.gov/species/north-atlantic-right-whale) and [gear account](https://www.fisheries.noaa.gov/new-england-mid-atlantic/marine-mammal-protection/developing-viable-demand-gear-systems) references in the repository. Independent outside fact verification was outside this handoff read. The error hypotheses are marked from memory in the plans. No finding relies on my recollection.
- Did not conduct the separate timing or blind question read, render pages, test equipment or change files.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:10.3": {"courses/biology/u10-3/build.md": "10dbcf4439d50f48", "courses/biology/u10-3/dock.md": "25920948cb090688", "courses/biology/u10-3/key-trials.md": "f3d1778fe6884e24", "courses/biology/u10-3/log.md": "272f304254790d89", "courses/biology/u10-3/opener.md": "bf52f4fa213008b4", "courses/biology/u10-3/urban.md": "74564ce1b6deda60", "docs/courses/biology/u10-3.md": "b3ea6a71ff19a903"}} -->
