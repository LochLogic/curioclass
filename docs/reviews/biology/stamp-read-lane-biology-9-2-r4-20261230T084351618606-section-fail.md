STATUS: FAIL
Line: section biology 9.2

## Reader: clock (its own verdict: pass)

I read the complete section plan, all seven non-day pieces, the unit plan and the applicable course rules and data. I checked the section's timing and materials for one adult and 30 students, with particular attention to day 128. The section's planned minutes can work. Two recordkeeping details need clarification. The day page introduces a separate timing fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/plans/biology/handbacks.csv:196,220 | SOFT | timing | Both rows route the same checked River maps from day 127 to day 128. One assigns three minutes and the other one. The section plan at `u09-2.md:96` provides one minute for inspection and two for comparison. Counting the rows separately gives 4 + 5 = 9 minutes in an eight-minute Together block. The prose supports counting the inspection inside the three minutes. | Retain one three-minute row covering one minute of inspection followed by two minutes of comparison. Remove the redundant one-minute row. |
| data/plans/biology/materials.csv:179 | SOFT | other | The River kit lists the board and covers but omits the marker named on `d128.md:13`. The teacher needs it for the two point clouds, residual sketches and question board. The day supplies it, so the activity remains possible. | Add one board marker per room to the River kit note. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead:

- `handbacks.csv`, retain `127,128,River maps,Together,3` with the note “Return checked pressure maps and inspect both mechanisms for one minute. Compare habitat and sediment evidence for two minutes.” Remove the duplicate `127,128,River maps,Together,1` row.
- `materials.csv`, River kit, made day 124, add “one board marker” to the note. Keep the existing quantities and use days.

For the layer above: none

For the layers below: Day 128's Launch does not reserve enough time to read every student's written explanation. The days report gives the arithmetic and repair.

Checked / not checked:

- Checked the five planned days' block totals, repair allocations, equipment sharing, written feedback and shortened schedules. Each planned day totals 50 minutes and drops five minutes of Share or Partners.
- Checked the section's seven pieces and the earlier river records needed on day 128. The paper route requires no fieldwork, construction or hazardous materials.
- Checked the planned marking arithmetic. Thirty slips at 20 seconds take ten minutes. Thirty additional written cues at 30 seconds account for the extra 15 minutes on days 130 and 132.
- Ran `dayshape.py shape --course biology`. Mechanical reports, question quality, source verification and the full hand-off audit were outside this reader's narrowed assignment. No outside sources or memory-derived factual claims were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, all seven non-day pieces, the unit plan and the relevant course records. The question review found two FIRM faults affecting the independence of Day 128 practice. The supplied measurements agree with the unit plan, and the federal and ocean research excerpts are supported by their cited sources. The canal exit remains a fresh application.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u09-2/plots.md:19` | FIRM | key | The direction “Leave year 2 unsampled” supplies the answer to the gap question in `s09-P128-7` A. `items.csv:904` explicitly requires identifying the unsampled year and its uncertainty. This breaks `lessons.txt:43,52`, which prohibit a direction naming an answer. | Replace the direction with “Copy each axis larger. Plot only the observations in the table.” Retain the four year labels and the three observation rows so students must identify the gap themselves. |
| `docs/courses/biology/u09-2.md:97` | FIRM | key | The lake group receives teacher guidance comparing the actual year 0 and year 1 fish measurements in `s09-P128-9` before independently dating both first changes in `s09-P128-7` A. The guided comparison establishes the required first adult change and unchanged richness over that interval. The same four points are used again. This breaks `lessons.txt:49` on independent work following a guided case. | Give the lake group a separate invented comparison, such as a pond with 31 adults and four species at its first visit, then 45 adults and four species at its second. Ask students to explain the different changes. Reserve the five-series reach record for their independent fish interpretation. Update the section plan, Day 128 classroom and home directions, and `s09-P128-9` together. |

Counts: 2 FIRM, 0 SOFT

Data fixes for the lead:

- `data/plans/biology/items.csv:937`, `s09-P128-9`. Replace the stem with “Invented for practice. A pond has 31 returning adults and four native species at the first visit, then 45 adults and four native species at the second. Compare the changes. How could they differ?” Replace the answer and positive sample with “Adults increased by 14 while richness stayed at four. More adults can belong to species already present.” Replace the negative sample with “Fourteen extra adults mean fourteen extra species. (error B)” Retain the existing required reasoning.
- `data/plans/biology/wrongs.csv:1002`, `s09-P128-9`. Change `shown` to “Fourteen extra adults mean fourteen extra species.” Retain error B.
- `data/plans/biology/ledger.csv:1356`. Add the separate invented pond comparison to the Day 128 case entry.

For the layer above: none.

For the layers below: Day 128 repeats the confirmed federal finding as an independent question. See the days report. The two section findings above also require corresponding changes on Day 128 and are counted only here.

Checked / not checked:

- Checked all section pieces, including the plotted axes, concentration units, observation years, blank response fields and supplied trial tables. The invented reach agrees with `s09.md:93–94`.
- Verified source rows B9-3, B9-4, B9-5 and B9-11 against [NOAA Fisheries' Elwha account](https://www.fisheries.noaa.gov/west-coast/science-data/dam-removals-elwha-river), [USGS shoreline evidence](https://www.usgs.gov/media/images/evolution-shoreline-around-elwha-river-mouth), [EPA recycling evidence](https://www.epa.gov/recycle/recycling-basics-and-benefits) and [USGS turbidity guidance](https://www.usgs.gov/water-science-school/science/turbidity-and-water).
- Verified the ocean summary against B9-8, B9-16 and B9-17, [Iron fertilization](https://www.whoi.edu/ocean-learning-hub/ocean-topics/climate-weather/ocean-based-climate-solutions/iron-fertilization/), [Twilight Zone EXplorer](https://cafethorium.whoi.edu/projects/tzex-2/) and [Mission to the Ocean Twilight Zone](https://www.whoi.edu/oceanus/feature/mission-to-the-ocean-s-twilight-zone/).
- Read the Lower Elwha Klallam Tribe's [restoration overview](https://www.elwha.org/departments/natural-resources/river-restoration/) and [government account](https://www.elwha.org/departments/tribal-government/).
- Error hypotheses B and C are identified as from memory in the course records. No factual finding rests on memory.
- Ran the read-only biology shape lookup. Mechanical reports, timing and handoffs were assigned to the other readers. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all seven non-day pieces, the unit plan, relevant course rules and ledger rows, and the neighboring pages needed to trace handoffs. Two FIRM discrepancies remain. The pressure-map return has conflicting allocations, and the advance preparation promised for enlarged tables has no receiving instruction. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/biology/handbacks.csv:196,220` | FIRM | handoff | Both rows return the same River maps from day 127 to day 128 in Together. One assigns three minutes and the other one. `u09-2.md:96` and `d128.md:51` allocate one minute to inspecting the checked maps and two separate minutes to comparing federal evidence. The ledger allocates four minutes to the map handback alone. | Remove row 196. Retain row 220 with its one-minute allocation. Keep the separate two-minute source comparison on the plan and day. |
| `docs/courses/biology/s09.md:176`; `courses/biology/u09-2/opener.md:23-29` | FIRM | lost | The unit requires enlarged tables prepared the day before. Neither the section's preparation instructions nor day 127's Tomorrow at `d127.md:103` arranges this for the incoming Reach plots table. Day 128's instruction to enlarge axes during Together at `d128.md:53` does not prepare the accessible table in advance. | Add an advance preparation instruction to the opener and day 127's Tomorrow. Prepare a reusable enlarged Reach plots table with all five measures, units and sampled years before day 128. Include the covered, readable master in day 128's staging instructions. |
| `docs/courses/biology/u09-2.md:1` | SOFT | other | The section title is “What do the tests actually show?” while `s09.md:8` and `opener.md:9` call it “What do tests reveal?” The section number remains unambiguous. | Use “What do tests reveal?” on the section plan too. |

Counts: 2 FIRM, 1 SOFT.

Data fixes for the lead: Remove the `127,128,River maps,Together,3` row at `handbacks.csv:196`. Retain the existing `127,128,River maps,Together,1` row at line 220.

For the layer above: None. The unit's advance preparation requirement can be met without changing the unit.

For the layers below: Day 127 needs the advance preparation instruction identified above. Day 128 also needs the independent verdict and home handoff corrections in the days report.

Checked / not checked:

- Checked all five section exit records, their error letters, designated repair days and second opportunities. The section routes B, C, D and E to distinct tasks.
- Checked the original matrix, pressure maps, Reach plots, feedback diagram, dated forecast, failed trials and written advice against their receiving instructions and materials records.
- Verified the day 133 and 139 handoffs against `u09-3.md:97-100` and `u09-4.md:82,110,127`. Their day files are not yet available for verification.
- Both requested dayshape reports completed with no finding naming section 9.2 or day 128.
- The full repository lesson check did not finish in the sandbox. The read-only course-specific equivalent reported zero failures for all seven section pieces. `frame.py check biology` reported zero failures. Browser print checks were disabled.
- This was the promises read. Independent scientific source verification, blind question solving and classroom timing trials were outside its assigned scope. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:9.2": {"courses/biology/u09-2/gate.md": "f3cba5b937c942f5", "courses/biology/u09-2/log.md": "4513ed48c328556b", "courses/biology/u09-2/opener.md": "3748f510340523df", "courses/biology/u09-2/plots.md": "3d321397647279b1", "courses/biology/u09-2/readings.md": "782da08151f3a03d", "courses/biology/u09-2/routes.md": "5c113b4e4076d24d", "courses/biology/u09-2/tests.md": "e3a5ba86db89870c", "docs/courses/biology/u09-2.md": "ed72fbbc4d0d5edb"}} -->
