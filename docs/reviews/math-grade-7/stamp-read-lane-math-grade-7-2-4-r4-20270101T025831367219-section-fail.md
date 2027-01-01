STATUS: FAIL
Line: section math-grade-7 2.4

## Reader: clock (its own verdict: fail)

I read the complete section plan, all ten supporting pieces, the unit plan, the relevant course rules and data rows, and days 26 through 29. The section needs one timing repair before the final read. Day 27 removes the task that would occupy early finishers during a two-group rotation. The other repair schedules can fit with one adult and 30 students.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-4.md:131`, `opener.md:24-26`, `d027.md:59` | FIRM | one-adult | On day 27's 50- and 45-minute rotation routes, both groups finish their essential plotting by minute 10. Minutes 11 to 15 are reserved for verification, but the redraw is expressly omitted. The printed copy graph already contains the ray. Checking the two completed points against the rule, allowing 45 seconds each, and checking the horizontal interval for another 30 seconds occupies 120 of 300 seconds. That leaves 180 seconds without further named work for a finished student. The instruction to check both graphs also assumes the omitted redraw exists. | Keep the essential five-minute plot in each rotation. Restore `s02-P27-11` for minutes 11 to 15 on the 50- and 45-minute routes. Allow three minutes to redraw with whole-centimeter intervals and two to verify the two marks against the original. Display the prompt and let the teacher inspect flagged work during the redraw. Keep the existing 40-minute synthesis route. |
| `u02-4.md:58-60`, `opener.md:22-28` | SOFT | one-adult | The instruction to inspect persistent misses during the next plot is awkward for the second rotation group. Its scheduled plot precedes its repair. On the 40-minute route, synthesis starts immediately after that repair. | Reserve 30 seconds inside the independently written synthesis for the teacher to inspect up to ten flagged features at three seconds each. Have those students leave the corrected graph visible until inspected. |
| `u02-4.md:79,202-204`, `materials.csv:39,52-55` | SOFT | other | The papers exist, but the materials register omits some actual use dates. The combined opening uses both earlier tickets on day 26, and Graph 29 is returned on day 30. The combined route also produces the saved pairs on day 24. | Update the use dates and combined-calendar note as listed below. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead:

- `materials.csv`, `Tank ticket` — set `used_days` to `24 25 26`, noting that day 26 is the combined-calendar return.
- `materials.csv`, `Site and cart ticket` — set `used_days` to `24 25 26`.
- `materials.csv`, `Graph 29` — set `used_days` to `29 30`.
- `materials.csv`, `labeled pairs` — set `made_day` to `24`, `used_days` to `24 25 26`, and specify that the pairs are saved on day 24 only on the combined calendar, otherwise on day 25.
- `materials.csv`, `graph exit cards` — include day 30 in `used_days` for the final intact return.

For the layer above: none.

For the layers below: The repeated warm-up scan overrun on days 26 through 29 is reported below. Apply the day 27 rotation correction above to the day page as well.

Checked / not checked:

- Checked both rotation sizes, single and widespread misses, the split day 26 repair, and the combined-calendar tank and robot routes.
- Checked the classroom and home schedules, supplied graph masters, earlier tickets, saved pairs, individual supplies, collection, preparation and marking allowances.
- The combined day 27 allocation fits its 50 minutes. The additional marking allowance is 30 minutes for the two sets together.
- Timing estimates are desk calculations. No classroom trial or physical printing was performed.
- Mechanical gates, question quality, key accuracy and the general handoff review belong to the other readers under the narrowed brief. No outside source or memory-derived finding was needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all ten non-day pieces, the unit plan and the relevant course and ledger rows. I checked the questions against their teaching, independently solved the mathematical cases and inspected the drawings in the SVG code. Two FIRM findings remain. The combined calendar asks for an explanation of steepness without teaching that connection, and the day 29 independent explanation reuses the wire case already worked together.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-4.md:204, opener.md:42-47, robots.md:55 | FIRM | ladder | On the 150-day calendar, s02-P27-12 requires students to explain why the steeper ray shows greater speed. The preceding instructions cover axes, guides, distances and speeds. Nothing explains steepness. Its first teaching is d028.md:51, which this calendar omits. Ledger row 332 also places its introduction on day 28. The scope and sequence, line 156, explicitly retains the steepness connection. | During the initial axes instruction, demonstrate on a separate pair of small rays that steepness compares vertical rise over equal horizontal movement on matching scales. Connect that rise to distance per unit time. Leave the identification and explanation of R and S to students. Add this instruction to the section plan, opener and d027.md:91. |
| u02-4.md:176-178, axes.md:14-18 | FIRM | content | Teach establishes the 12 g/cm table including 5 cm and 60 g. Together exchanges the headings and starts the graphs. Independent s02-P29-6 then supplies those same two ordered pairs and asks students to explain the unchanged piece and identify the horizontal quantities. Students already have the completed correspondence and headings. The new 7 cm point in s02-P29-5 does not make this separate explanation a new case. This breaks lessons.txt:60, independent work uses a new case. | Keep the guided wire. Give independent work a second wire weighing 10 g/cm, with fresh grids. Ask students to plot the 7 cm piece, explain the 4 cm piece in both directions and give both unit outputs. Check (7,70), (70,7), (4,40), (40,4), 10 g/cm and 1/10 cm/g. Use 5 g per horizontal interval for the optional redraw. Carry the change through the opener, day, home route and keys. |

Counts: 2 FIRM, 0 SOFT.

Data fixes for the lead:

- `ledger.csv`, steepness row 332. Add its introduction on day 27 when day 28 is folded in.
- `ledger.csv`, wire case row 344. Distinguish guided wire at 12 g/cm, independent wire at 10 g/cm and partner wire at 6 g/cm.
- `items.csv`, s02-P29-5. Introduce the separate 10 g/cm wire and require both rays from zero. Change the answer to (7,70) and (70,7), compute `7*10|70/10`, value `70|7`.
- `items.csv`, s02-P29-6. Ask for the two coordinates and interpretation of a 4 cm piece of the independent wire, both horizontal quantities and both unit outputs. Change compute to `4*10|40/10|40/4|F(4;40)` and value to `40|4|10|1/10`. Name centimeters across first and grams across second in the answer.
- `items.csv`, s02-P29-12. Change the spacing to 5 grams per interval and the marked point to (70,7). Compute `70/5`, value `14`.
- `wrongs.csv`, s02-P29-5 and s02-P29-6. Replace the unchanged-order error with (7,70) on both rays and the unreversed rate with 10 centimeters per gram. Increment affected item versions.

For the layer above:

- Keep the prescribed day 29 exit in `s02.md:198`. Flag the earlier worked contrast in `courses/math-grade-7/u02-2/d022.md:35,53,90` for the lead. It gives exactly 8 liters per minute and 1/8 minute per liter, including the reverse rate reserved for s02-X29. This conflicts with `UNIT-PLAN.md:98-106` and the reservation in ledger row 345. Change that earlier contrast to 32 liters per minute and 1/32 minute per liter in both routes. The earlier page is outside this read, so this is not an additional FIRM against section 2.4.

For the layers below:

- Day 26 reveals a valid positive-input check before the repair group attempts it.
- Day 27 supplies the reason sought in its curve retry.
- Carry the two section-level fixes into days 27 and 29 without counting them again.

Checked / not checked:

- Checked the question-bearing pieces, including both Robot paths versions, the separate repair panels, all four exit graphs, the copy graph and the reversed-axis grids. The plotted positions, scales and labeled numerical pairs agree with their mathematical cases.
- Checked the original cases against `ledger.csv`, `items.csv`, `wrongs.csv`, `parts.csv`, `materials.csv`, `sources.csv` and `source-map.csv`.
- Verified the four source narratives against [lesson 10](https://im.kendallhunt.com/MS/teachers/2/2/10/preparation.html), [lesson 11](https://im.kendallhunt.com/MS/teachers/2/2/11/preparation.html), [lesson 12](https://im.kendallhunt.com/MS/teachers/2/2/12/preparation.html) and [lesson 13](https://im.kendallhunt.com/MS/teachers/2/2/13/preparation.html). They support the mathematical progression. The numerical practice cases are locally invented.
- The curve misconception and omitted-label misconception are identified as memory-derived in the plans. Their mathematical corrections were independently verified.
- Timing, mechanical checks and general handoffs were outside this reader's assignment. No rendered builds were opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan, all ten non-day pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining handoffs. The four exit tasks, graph cases, error letters and combined-calendar comparison are present. Three promises remain unresolved. The section needs a reliable second place for persistent errors, consistent material-use records and a reconciliation of the instructional allocations inherited from the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-4.md:58-65, opener.md:22-28 | FIRM | handoff | The plan promises to check persistent misses during the next plot. The opener explicitly prohibits another retry. In the two-group rotation, the second group plots during minutes 1–5 and repairs during minutes 6–10. On the 40-minute route, that group then moves directly to synthesis. There is no subsequent plot available for the promised check on days 27–29. The Graph 29 handoff also ends with the first check. This breaks lessons.txt:40, which requires a named second opportunity with minutes. | Reserve a specific follow-up during the next available independent task for each persistent error, including students who plotted before their repair. Specify the day, minutes, student action and teacher check for D, E, G, H and B and the unequal-time comparison. Keep one fresh retry per student per day. Carry the instructions into the receiving pages and handback notes. |
| materials.csv:39,52-55, u02-4.md:79,202 | FIRM | handoff | Graph 29 lists only day 29 in `used_days`, although its own note promises return and repair on day 30. Tank ticket and Site and cart ticket omit their day 26 use. The labeled pairs are made on day 24 on the combined calendar, although their row starts on day 25. The handwritten graph cards likewise promise intact return but stop at day 29. These records disagree with the physical materials teachers must retain and retrieve. | Correct the rows listed below. Name the returned materials explicitly in the receiving headers, including Graph 29 on day 30 and both earlier tickets on day 26. |
| s02.md:231-234, u02-4.md:104-109,128-133,152-156,175-180 | FIRM | lost | The standard route redistributes named instructional work without preserving all the unit plan's allocations. For example, day 26 promises 15 minutes comparing origin, offset and curve and 10 connecting equations to zero. The section assigns at most 5 + 5 minutes to those trace tests and three explicitly to the zero connection. The saved-pair comparison and partner discussion address discrete versus continuous values. Day 29 promises 15 minutes comparing the same point in both directions, but assigns eight explicitly, then uses Partners for two different unit points on another wire. The tasks exist, but the allocations a teacher would follow differ. | Reconcile the four standard routes against the unit rows. On day 26 integrate the origin and equation tests into the plotted-pair and partner work, stating the minutes serving each purpose. On day 29 include an explicit comparison of the same physical point in the partner work and identify the remaining comparison minutes during plotting. Likewise identify the full rate-explanation allocations on days 27 and 28. Preserve retrieval, repairs, the earlier-unit checks and exits. |
| u02-3.md:17, u02-4.md:107-108 | SOFT | handoff | Section 2.3 places the saved-pair comparison in day 26's Partners part. Section 2.4 moves the entire comparison to independent minutes 6–10. Both plots and the explanation survive, including on the short route, so the mathematical handoff is kept. | Update section 2.3's forward reference to independent minutes 6–10, matching its opener and the receiving plan. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead:

- `materials.csv:39`, Graph 29, change `used_days` from `29` to `29 30`.
- `materials.csv:52`, Tank ticket, change `used_days` from `24` to `24 25 26`. Identify day 26 as the combined-calendar return.
- `materials.csv:53`, Site and cart ticket, change `used_days` from `24 25` to `24 25 26`.
- `materials.csv:54`, labeled pairs, change `made_day` to `24` and `used_days` to `24 25 26`. State that day 24 creation applies only on the combined calendar.
- `materials.csv:55`, graph exit cards, change `used_days` to `26 27 28 29 30` for intact returns.
- `handbacks.csv:88-91`, append the persistent-error follow-up day, part and minutes once allocated. Keep the existing first-retry cases and minutes.

For the layer above: none. The unit goals and mathematical cases are achievable. The allocation discrepancy belongs to the section plan.

For the layers below: The receiving day 30 does not deliver the complete Graph 29 repair. Day 26 also needs a clearer home handoff and an explicit dependency on the combined-calendar retry page. See the days report.

Checked / not checked:

- Read all ten pieces, including the graph scales, plotted marks, blank panels, common-axes version of Robot paths and the split repair sheet.
- Traced all 52 section item rows, four exit shapes, the reserved assessment collections, error routes, prior notebook work, returns, calendar alternatives and `drop_first` instructions.
- Both verbose day-shape reports returned zero engine failures. The structural frame check returned zero failures.
- The full filtered lesson check stopped because the sandbox had no usable temporary directory. The course-specific check with printing disabled reported zero failures for all four days and ten pieces. Printed page fit remains unchecked.
- This was the assigned promise and handoff read. Independent timing and blind key reviews were left to the other readers. No outside factual claims or memory-derived evidence were needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:2.4": {"courses/math-grade-7/u02-4/axes.md": "611400b4c0f55450", "courses/math-grade-7/u02-4/graph-26.md": "b293eb3018c0a670", "courses/math-grade-7/u02-4/graph-27.md": "c5da7a34ad483cff", "courses/math-grade-7/u02-4/graph-28.md": "37025b80b4db913f", "courses/math-grade-7/u02-4/graph-29.md": "9417f042c2928fe8", "courses/math-grade-7/u02-4/opener.md": "5ba4c18a6cd113dd", "courses/math-grade-7/u02-4/robots.md": "0df5a6f186ca1360", "courses/math-grade-7/u02-4/split.md": "1f28e3ec45ac24e2", "courses/math-grade-7/u02-4/starts.md": "77bf5697e26ab5b5", "courses/math-grade-7/u02-4/wire.md": "da0efd5392e124c5", "docs/courses/math-grade-7/u02-4.md": "d32c557fc29b220c"}} -->
