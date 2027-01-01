STATUS: FAIL
Line: section biology 10.3

## Reader: clock (its own verdict: fail)

I read the section plan, all six supporting pieces, the unit plan and the relevant course rules and ledger entries. I walked the full, shortened and combined schedules for one adult and 30 students at ten stations. Two FIRM findings concern the preparation of the digital trials and the time allowed to inspect revisions. The combined lesson totals 50 minutes and retains both exits, but its feasibility remains conditional on the specified rehearsal.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u10-3.md:75,122,233; courses/biology/u10-3/d150.md:25,53 | FIRM | timing | Day 150 requires two prepared, linked spreadsheet tabs with selected formulas left blank. The section supplies paper inputs and teacher checks, but no prepared spreadsheet or timed construction procedure. Earlier saved files do not contain the new urban and auction scenarios. Preparation already uses 240 seconds for stations, 180 for opening files and 120 for staging, totaling all 540 seconds. This leaves zero seconds to construct and distribute the required new linked tables. The missing preparation also affects the subsequent retests. | Supply a reusable local workbook master containing both prepared tabs, resettable scenarios and private student copies, preserving the two formulas students must construct. Add a timed initial preparation and distribution step, separate from opening the existing files. Update the preparation allowance and materials record to match the tested procedure. |
| docs/courses/biology/u10-3.md:206; courses/biology/u10-3/d153.md:55 | FIRM | one-adult | The teacher must inspect ten open comparisons and their corresponding index entries in seconds 270 to 360. The index records the revision, result and reason, alongside the saved location. Reading even one written comparison and one written index entry costs at least 10 × (5 + 5) = 100 seconds, exceeding the 90 available before movement. This repeats three times, including on the 45-minute path. | Use seconds 210 to 360 for the ten inspections, allowing 15 seconds each including movement. Have editors present their first completed comparison and its index entry by second 210 while continuing the remaining revisions. Keep seconds 120 to 210 for the paper checks and the final minute for saves and switching. |
| docs/courses/biology/u10-3.md:88,110-111,146-147; docs/courses/biology/u10-2.md:23 | SOFT | timing | The preceding section assigns ten Mortality revision cues on each of days 149 to 151. Those take another 10 × 20 = 200 seconds each evening. The work is charged to day 148's overall marking allowance, but a teacher following these three days sees only 10, 20 and 20 minutes. Actual evening loads are 13 minutes 20 seconds, 23 minutes 20 seconds and 23 minutes 20 seconds. | State the carried marking load on each receiving day and in the section plan. Distinguish the day 148 allocation from the evening on which each batch is written so the ten minutes are counted once. |
| courses/biology/u10-3/opener.md:25; courses/biology/u10-3/key-trials.md:31-37; data/plans/biology/materials.csv:214-237 | SOFT | other | Trial checks and Loss checks exist and are referenced by the day files, so their absence from the materials ledger does not prevent teaching. The combined day also uses the Portfolio index without listing day 152 in its individual materials row. These gaps make preparation harder to verify. | Register the two reusable teacher masters, add the combined index use and name the masters in the relevant materials headers. Specify the second blank half sheet in the combined preparation list. |

Counts: 2 FIRM, 2 SOFT.

Data fixes for the lead:

- `materials.csv`, `Offline station`, add to `note` the supplied local workbook master, its prepared Urban and Auction tabs, private copies and resettable trial rows once supplied.
- `materials.csv`, add `Trial checks,149,149 150 151 152 153 155,teacher file,room,"Reusable covered master. Release only the current check after commitment. Retain private repair prompts for day 155.",no`.
- `materials.csv`, add `Loss checks,146,146 147 148 149,teacher file,room,"Reusable covered master. Retain the day 149 dock charge retry.",no`.
- `materials.csv`, `Portfolio index`, change `used_days` to `144 145 148 150 151 152 153` and add `Day 152 only on the combined calendar.` to `note`.
- `materials.csv`, `Ocean folder`, add `One blank half sheet per student each day, two on combined day 152.` to `note`.

For the layer above: none. The unit's equipment minimum and protected revision requirements can stand.

For the layers below: Days 149 to 151 need the independent-work and opening corrections in the days report. Day 153 needs the inspection correction above. Carry the workbook preparation fix into day 150 and subsequent uses.

Checked / not checked:

- Checked the 50-minute schedules, 45-minute cuts, combined 50-minute calendar, home alternatives, ten-trio rotations, repair substitutions, marking and physical materials.
- Checked the day 155 receiving slots against the relevant paper tasks. Each six-minute turn can retain four minutes of its original work and two minutes of the specified return or retry.
- The course specifies five meetings per week. There is no separate once-a-week path.
- The combined calendar requires a local rehearsal. No device rehearsal or classroom trial was performed.
- Timing estimates use the brief's rates and stated classroom assumptions. No outside factual research or memory-derived factual claims were needed for this assigned read.
- Mechanical gates, question validity and general hand-off completeness were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all six supporting pieces, the unit plan and the relevant curriculum and ledger rows. I solved the questions against the student materials and checked the answers against the keys. Two FIRM findings prevent a pass. The Dock table permits a materially different mortality calculation, and the day 152 check asks students to display a number already identified for them.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u10-3/dock.md:15` | FIRM | key | “Seven strikes and one gear death per exposed soaking trip” permits both losses to be charged per exposed trip. The section plan at `u10-3.md:127` fixes seven strike losses for the entire season. With seven exposed trips, the printed wording permits 86 − 7 × 8 = 30 survivors. The key requires 86 − 7 − 7 = 72. This changes which packages qualify, including the answer to `s10-P150-4`. | Replace the sentence with “Each season, seven whales die in strikes. Each exposed soaking trip causes one additional gear death. These losses involve different whales.” Keep the zero floor and existing numerical keys. |
| `docs/courses/biology/u10-3.md:183` | FIRM | key | The plan checks one survey count per student. `dock.md:40` explicitly identifies 76 as the survey count, and `d152.md:53` asks for that number in large digits. A student can copy the entire checked response without distinguishing either computed result from the observation. This breaks lessons.txt rules 1 and 4. | Retain the three labeled records. Ask students to show which plan's predicted survival is closer to the survey and give the numerical gap. Scan the plan and gap. Retrieval is two below the survey, while booking is seven below. Update the day and item together. |
| `courses/biology/u10-3/key-trials.md:27` | SOFT | key | The fleet checks, the interpretation of the later traffic comparison and the independent build answers share one paragraph. Releasing that paragraph for day 151 would reveal part of the day 152 argument. The opening release instruction limits this risk. | Give the 17-boat and 26-boat checks, Build grid answers and day 152 traffic interpretation separate labeled blocks. Release the traffic interpretation after the surge argument. |

**Counts:** 2 FIRM, 1 SOFT.

**Data fixes for the lead:** In `items.csv`, append to the `s10-P152-2` stem “Which plan's predicted survival is closer to the survey, and by how many whales?” Add the two differences and the choice to `answer` and the meeting sample. Add the closer plan and gap to `steps` and the corresponding `wrongs.csv` note. Preserve the existing forecast and source distinction.

**For the layer above:** None. The unit plan permits both corrections.

**For the layers below:** Apply the revised survey check at `d152.md:49-53` and in its home version. The Dock table correction applies throughout days 149–153. Separate day findings follow.

**Checked / not checked:**

- Checked the numerical rules and results for both urban trajectories, dock yields, auction packages, fleet sizes, practice and surge orders, the 36-ton retest and both independent build rows. The numerical keys agree under the section plan's fixed seasonal strike rule.
- Verified source rows B10-4 and B10-5 against NOAA Fisheries' [North Atlantic Right Whale](https://www.fisheries.noaa.gov/species/north-atlantic-right-whale) and [Developing Viable On-Demand Gear Systems](https://www.fisheries.noaa.gov/new-england-mid-atlantic/marine-mammal-protection/developing-viable-demand-gear-systems). The feeding and retrieval descriptions are supported.
- The modeled rates, thresholds and survey counts are invented practice records, as identified in the plan and source map. The error hypotheses are marked from memory in the unit plan.
- No supplied drawing or item figure required visual verification. Mechanical checks, timing and handoffs are outside this reader's assignment.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: pass)

I read the complete section plan, all six pieces, the unit plan, the relevant course rules and ledger rows, and the neighboring handoffs. The section provides the five exits, two planned discussion questions, practice records, portfolio revisions and distinct repair routes. Its day 155 promises are explicit. The receiving pages lose two of those promises, reported below. The section itself passes this contributor read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u10-3.md:17,221` | SOFT | handoff | The plan describes section 10.2 and earlier biology work as planned only. The preceding section now has written pages, including the specific F repair promised at `u10-2/d148.md:98`. | Replace the outdated status descriptions with the actual incoming records and their day numbers. Retain the fallback instructions for missing work. |
| `courses/biology/u10-3/opener.md:17` | SOFT | handoff | “Return all five written cues” can be read as five cues altogether. The five returns at `d152.md:35-37` contain six cues because the day 151 exit and Fleet retests share one insert. | Write “Return five portfolio cues and the day 151 exit cue in five inserts. Put both day 151 cues together.” |
| `courses/biology/u10-3/log.md:11-27` | SOFT | content | “Copy one block per trial” includes an earnings field, but the auction trials supply costs without an earnings rule. The pay rule at `dock.md:19` belongs to Docks. | Tell students to complete only fields supported by the current trial and mark unavailable measures “not supplied.” Keep the auction cost and access fields. |

Counts: 0 FIRM, 3 SOFT

Data fixes for the lead: none.

For the layer above: `docs/courses/biology/frame.md:132` requires an evidence-based relationship between fishing effort and species persistence. `s10.md:126` supplies the five practice thresholds without identifying evidence for the relationship, and `u10-3.md:55` explicitly identifies the thresholds as invented. Add the evidence supporting the relationship to unit field 5 and its source to field 10 and `sources.csv`. Distinguish that evidence from the invented numerical thresholds. The current unit 10 source rows at `sources.csv:96-101` do not supply that connection.

For the layers below: Restore the day 149 extra-schedule survival check and the home feedback instructions. Carry the separate E153 repair and combined-calendar E152 return into day 155. See the days report.

Checked / not checked:

- Checked the section’s promises against the unit plan, days.csv, all six pieces, the five day pages and the relevant neighboring pages.
- Checked the planned questions, exit wording, supporting records, error contrasts, short-day cuts, portfolio sequence and combined calendar.
- Both day-shape reports finished with no finding naming this section or its days.
- The full lesson check stopped because the sandbox had no usable temporary directory. `frame.py check biology` reported zero failures. The scoped lesson check with browser printing disabled reported zero failures across the five days and six pieces.
- External source verification, independent question solving, detailed timing and rendered print checks were outside this handoff read. No finding rests on personal memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:10.3": {"courses/biology/u10-3/build.md": "10dbcf4439d50f48", "courses/biology/u10-3/dock.md": "7c73c46d3759a871", "courses/biology/u10-3/key-trials.md": "c5b472ecb776c483", "courses/biology/u10-3/log.md": "272f304254790d89", "courses/biology/u10-3/opener.md": "5b0fd3d784bc1615", "courses/biology/u10-3/urban.md": "74564ce1b6deda60", "docs/courses/biology/u10-3.md": "25db8cd679e41274"}} -->
