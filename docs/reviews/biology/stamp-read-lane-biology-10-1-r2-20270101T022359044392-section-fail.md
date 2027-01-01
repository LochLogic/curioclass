STATUS: FAIL  
Line: section biology 10.1

I read the complete section plan, all twelve non-day pieces, the five day pages in order, the unit plan, the relevant course rules and data rows, and the adjacent hand-offs. The resource calculations and the two observational records are sound. The section needs correction before Claude's final read. The principal faults concern the release to independent work on day 141, the printed procedure required on day 143, and the missing accounting for that day's independent digital check.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u10-1.md:95-97, courses/biology/u10-1/readiness.md:19 | FIRM | engine | In the few-misses branch, students begin their personal models for ten minutes while the teacher coaches the readiness group. The first `Show:` is in the following Together part. This breaks I2 in ENGINES.md:53. The Warm-up scan checks population decline, but that part has no qualifying `Show:`. The unit requires the other students to develop models during this repair, so simply postponing their work loses the unit's arrangement. | Start Teach with a `Show: jot` on a first model link, using the existing trip and catch question. Have everyone mark the direction of the link, scan all 30 marks and correct omissions before releasing the model group. Budget 15 seconds to mark, 30 seconds to scan and 15 seconds to correct within the first five-minute comparison. Keep the subsequent Together check. Make the same change in readiness.md and d141.md. |
| docs/courses/biology/u10-1.md:23,135,142-152,223 | FIRM | content | The plan promises a printed practice grid but then specifies no new print, a board procedure and notebook grids. The day 143 row of days.csv and s10.md:194 explicitly require a printed step table before digital entry. The frame at line 132 and scope and sequence at line 143 preserve that paper path. materials.csv:218 supplies only a covered board display. There is no identified printed table to stage. | Provide a reusable printed Quota grid at every trio station, with the procedure and the three uncompleted rows visible before entry. List its source, quantity and storage in materials.csv and the day header. Keep individual hand checks in notebooks. Account for the initial copies in the unit's print budget or identify an existing reusable printed set. Preserve the separate blank exit tabs. |
| docs/courses/biology/u10-1.md:139,145-147 | FIRM | lost | The day 143 instrument line lists only 24 minutes of practice with feedback. E143 separately requires every student to perform an unaided digital construction. UNIT-PLAN.md:115-118 requires the part, job and minutes for each use. The second use is absent from the instrument allocation. | Keep the 24-minute practice line and add the second use, `blank formula tabs, check unaided, 3 minutes including reading and switches`. Keep the existing 30 + 3 × 50 = 180 seconds. No additional lesson minutes are needed. |
| docs/courses/biology/u10-1.md:71,211 | SOFT | other | The plan calls earlier sections planned only, including 9.4. The current checkout contains the relevant earlier day pages. For example, d140.md:101 explicitly gives the readiness hand-off, and d061.md:42 teaches changing one input. The fallback supports remain useful. | Replace the stale status claims with the actual earlier day references. Keep the instructions for rebuilding missing records. |
| docs/courses/biology/u10-1.md:192, data/plans/biology/hard-to-see.csv:145 | SOFT | content | The day 145 plan identifies the distinction between catch and effort limits as its hard-to-see idea. The corresponding data row identifies the effect of changing trip price without changing trip count. Both ideas occur in the work, but the designated focus differs. | Use the price-versus-trip-count wording from the existing data row in the plan. Retain the catch-versus-effort comparison in the lesson. |
| docs/courses/biology/u10-1.md:223, courses/biology/u10-1/cod.md:22-24 | SOFT | other | The plan directs the writer to use unit field 10 credits. The completed extract uses two different official reports, correctly identified in sources.csv. Their figures are supported, but a teacher following the unit's reference alone will find a different publication and table numbering. | Identify B10-1 and B10-2 explicitly as the sources of the displayed values in section field 11. Keep both actual credits and the license link on the extract. |
| docs/courses/biology/u10-1.md:17,207 | SOFT | handoff | The earlier resource evidence is described as going to item 2. That is the corresponding transfer performance in the unit plan, but the actual independently scored portfolio row is s10-E5. A teacher could confuse the two records. | Name `s10-E5, resource portfolio associated with item 2` wherever the section identifies the retained day 144 and 145 evidence. Preserve the separate transfer score. |

Counts: 3 FIRM, 4 SOFT

Data fixes for the lead:

- In `data/plans/biology/materials.csv`, row `Quota grid`, change `per` from `room` to `group`, `kept_in` to `offline station`, and `note` to `One reusable printed step table per trio. Keep Next comparison covered until day 144. Each student makes an individual hand record before entry.` Retain days 143, 144 and 145.
- In the day 143 `days.csv` supplies cell, identify the printed Quota grid as the reusable station copy. Preserve the existing goal, standards, note and digital evidence requirement.
- If these are newly produced copies, reconcile the initial print count and cost with the section and unit allocation before declaring `new_print: 0`.

For the layer above:

- `s10.md:170` allows 60 printed sides and `u10-1.md:223` reserves all 60 for day 154. If the required reusable step tables do not already exist, allocate ten additional initial sides for the ten trios or identify ten sides legitimately available within the existing allowance. Ten additional sides at the stated rate cost $0.30. Retain the requirement for actual computational construction.

For the layers below:

- Day 141 must implement the earlier every-student check.
- Day 143 must stage the printed procedure and supply the missing home formula instruction.
- Day 144 must open its explanation with the class quota results.
- The day 145 to 146 hand-off must carry the promised second richness attempt into the receiving lesson.

Checked / not checked:

- Read the specified kit, section and unit fields, course defaults, relevant frame and scope lines, engine rules, lesson-day rules, and AGENTS.md read criteria. Checked the applicable days, items, wrongs, parts, errors, materials, handbacks, source, ledger and hard-to-see rows.
- Both verbose `dayshape.py` reports completed with no finding for section 10.1 or days 141-145. They reported 17 other biology days and 17 other plan blocks off their engines. `frame.py check biology` returned zero failures.
- `lesson.py check` stopped because the sandbox had no usable temporary directory. Direct non-rendering day and piece checks returned no FAIL for the five days or twelve pieces. Printed side counts and rendered writing space remain unverified.
- Verified the catch totals and spawning-stock history against [Fisheries and Oceans Canada, Science Advisory Report 2025/043, Table 2 and stock trends](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/41302710.pdf). Verified both autumn survey indices against [Fisheries and Oceans Canada, Science Response 2017/034, page 4](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/40626271.pdf). The extract correctly distinguishes the reported catch series from the survey index.
- Verified the 2017 and 2019 cause counts, the separate unexamined category, the undercount warning and the serious-injury definition against [NOAA Fisheries' annual right whale mortality table](https://www.fisheries.noaa.gov/national/marine-life-distress/2017-2026-north-atlantic-right-whale-unusual-mortality-event).
- The unit's original publications link did not open. The [official research document 2025/048](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/41302813.pdf) identifies Table 1 as landings and Figure 19 as offshore survey indices. The actual student extract's numerical sources were checked separately above.
- Checked the invented dock, quota, renewal, fleet, closure and richness examples by calculation. The Resource checks answers agree. Error hypotheses are marked from memory in the supplied plan. No external factual finding in this report rests on memory.
- The simulation tool remains spec only. I did not test a working classroom spreadsheet, device switching, printed layouts or a live class.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:10.1": {"courses/biology/u10-1/causes.md": "cf285ae7ba1b2b5c", "courses/biology/u10-1/cod.md": "659e91cd0a7ba17d", "courses/biology/u10-1/family.md": "9c86087279d0b3bc", "courses/biology/u10-1/fleet.md": "4fd6e2a1df103997", "courses/biology/u10-1/index.md": "8fc5f8b1a278e115", "courses/biology/u10-1/key-resource.md": "315cbac22cfb1700", "courses/biology/u10-1/map.md": "444d7faccb074dfb", "courses/biology/u10-1/opener.md": "42e59e5a4e46a8d2", "courses/biology/u10-1/quota.md": "883811df6beb388d", "courses/biology/u10-1/readiness.md": "496c67941a23a85a", "courses/biology/u10-1/record.md": "96410d4200371a3e", "courses/biology/u10-1/strips.md": "6c840e24cf5d3a7e", "docs/courses/biology/u10-1.md": "140469dd1d0b7bb4"}} -->
