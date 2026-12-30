STATUS: FAIL
Line: days biology 133-138

## Reader: clock (its own verdict: fail)

I read days 133 through 138 in full and in order, including the home and shortened routes, and matched their actions to the actual prompts, supporting pages, materials and hand-back rows. The regular schedules preserve their exits and repairs when shortened. Day 136 overallocates the teacher's time to checking separate written entries before the fixed search deadline. The combined-day faults are counted in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/biology/u09-3/d136.md:48; courses/biology/u09-3/trace.md:15-19 | FIRM | timing | The five-minute decision interval requires checking a specific passage detail and a usefulness reason for every student after the first reason has been written. These are separate written entries in the trace. At five seconds per written entry, 30 × 2 × 5 = 300 seconds. That consumes all five minutes before allowing the first student to read and write, teacher movement or locating missing passages. Even 45 seconds for the first response makes 345 seconds. The preceding two minutes are assigned to setup and searches, and the following minute must copy keys and seal traces by minute 20. Dropping Share does not change this deadline. | Follow the section plan at line 173. Have each student write one compact reason that incorporates the passage detail. Allow 90 seconds for the first decision, 180 seconds for a row-order check of that single integrated reason at six seconds per student including movement, and 30 seconds for missing locations and final checks. Students complete and check their other decisions during the circuit. Retain the separate closing minute for copying keys and sealing. |
| courses/biology/u09-3/d134.md:49; courses/biology/u09-3/trials.md:20-22 | SOFT | other | The teacher asks students to mark the time strip. Neither the Schedule trials page nor the materials list supplies one. The delivery evidence is present in prose, so the comparison remains possible on the listed notebook paper. | Replace the time-strip direction with “On notebook paper make two columns, delivery time and daily amount. Mark each schedule against both.” Use the same paper for the subsequent discussion. |
| courses/biology/u09-3/d134.md:35 | SOFT | timing | Minute five asks the teacher to check equal flows and each student's response to the individual cue. A second check of ten short written responses takes at least 10 × 5 = 50 seconds, leaving ten seconds for movement and feedback. Individually rereading two separate entries would take 100 seconds. A class check can fit, but the page does not specify the division. | Use the minute for a displayed equal-flow comparison and simultaneous self-check against the returned cue. During the preceding three-minute coaching interval, inspect the affected students' revised comparison. |
| courses/biology/u09-3/d138.md:13,55,71; data/plans/biology/materials.csv:185,190,195,209 | SOFT | other | Students have 60 seconds to file the report, trace and four portfolio entries. That is ten seconds per product even before separating the clean model. The Mill matrix, Feedback diagram and Ranked comparison are retained elsewhere, but their materials rows omit day 138, and the day does not name them individually. The combined packet also leaves the earlier products implicit. The work can fit if the entries are already together. | Name the four entries in the materials and filing directions. Before class, stage the Mill matrix, Feedback diagram, Version log and Ranked comparison in order in each numbered folder. During the filing minute students add the report and sealed trace, check the six products and keep the clean model separate. Apply the same staging on the combined route. |

Counts: 1 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 133 | 0 | 0 |
| 134 | 0 | 2 |
| 135 | 0 | 0 |
| 136 | 1 | 0 |
| 137 | 0 | 0 |
| 138 | 0 | 1 |
| **Total** | **1** | **3** |

Data fixes for the lead:

- `materials.csv`, Mill matrix, change `used_days` to `126 127 128 137 138 139`.
- `materials.csv`, Feedback diagram, change `used_days` to `130 131 133 137 138 139`.
- `materials.csv`, Ranked comparison, change `used_days` to `134 135 137 138 139`.
- `materials.csv`, Combined packet, add to `note` that the four portfolio entries are staged together for filing.
- `days.csv`, day 138, add `Mill matrix, Feedback diagram, Ranked comparison` to `supplies`. Day 137 already names the Combined packet.

For the layer above: none.

Checked / not checked:

- Walked each classroom block with one adult and 30 students, including the fewer-misses and many-misses branches, materials distribution, teacher groups, independent tasks and early-finish options.
- Verified the 90-second single-mark scans, the day 135 three-minute paired-arrow scan, the 15 simultaneous partner exchanges and the ordinary and combined collection intervals.
- All six home schedules total 40 minutes. The classroom schedules total 50 minutes each and 45 minutes after the stated deletion. These totals alone do not resolve the internal timing findings.
- Checked the paper, board and shared-display paths against the available pieces and relevant CSV rows. No unsafe activity was found.
- Mechanical checks, question validity, answer exposure and general hand-off review were outside this reader's assignment. No classroom trial or rendered-page inspection was performed.
- All calculations use the supplied schedules and the brief's timing assumptions. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 133 through 138 in order and solved all 40 practice rows and six exit rows, including the separate correction, combined-day retry, home prompts and earlier material available to students. I found five additional FIRM faults. The E137 mismatch is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/biology/items.csv:939`, `d133.md:35,108` | FIRM | key | `s09-P133-1` asks which limit failed twice and requests evidence from both trials. “Nine kilograms was promised. Both 18 and 21 exceed the 14-kilogram limit” answers that question completely. The required steps also demand comparison of both drainage times. The student can lose credit for omitting an unasked comparison. This breaks `lessons.txt` rules 41 and 57. | End the prompt with “Compare both litter masses and both drainage times with their limits. Which limit failed twice?” Keep the current key. |
| `data/plans/biology/items.csv:945`, `d133.md:49,61,86` | FIRM | key | `s09-P133-7` requires students to distinguish an alternative explanation from adding a control. The key requires varying only the alternative. Holding the release schedule fixed and comparing otherwise matched runs with and without the added control also isolates the control’s effect. It is a valid response under the question and the fair-test rule at `d133.md:41`, but the required steps exclude it. | Accept either matched comparison. Require students to identify the alternative, vary one factor, hold the other fixed and explain what the comparison would distinguish. Accept a suitable comparison covering both factors separately. |
| `courses/biology/u09-3/d135.md:71,76-78,112` | FIRM | content | On the home route, `s09-P135-4` asks for a forecast for each new control before the final trial appears. The classroom names shorter release pulses and an extra capture cycle at line 47. The home route omits that introduction and covers the row containing both names at `trials.md:18`. The child cannot identify the proposed changes from the material available before answering. | At the beginning of the home Compare step say “The next design uses shorter release pulses and an extra capture cycle.” Keep the measurements, cost and note covered until both forecasts are recorded. |
| `courses/biology/u09-3/d135.md:76-77`, `data/plans/biology/items.csv:954` | FIRM | key | The home question asks where the same pollutant went. Its expected answer is less water holding the same load. The preceding `s09-P135-3` stem has already supplied both facts in the same case. A student can repeat the premise without understanding concentration. This breaks `lessons.txt` rules 1 and 29. | Replace the home question with “Why could the reading in milligrams per liter change even if the incoming load stayed fixed?” Expect the student to explain that the same mass in less water gives more pollutant per liter. |
| `data/plans/biology/items.csv:973`, `d138.md:41-45,76-77` | FIRM | content | The credited paraphrase in `s09-P138-3` says the shop reported discarded parts. The shop note at `courses/biology/u09-2/routes.md:13` reports worn parts. It does not establish disposal. The separate new order at line 19 mentions discarded fittings, but it is a different record. The model answer adds an unsupported claim in the very exercise testing accurate paraphrase. | Replace the sample paraphrase with “According to the repair shop, additional visits consume fuel and leave parts worn.” Keep the exact-quotation alternative. In the day 137 model, use part wear as the starting idea instead of assuming disposal. |
| `courses/biology/u09-3/d134.md:55-57,116`, `data/plans/biology/items.csv:950` | SOFT | key | `s09-P134-5` requires all three sources in its scoring steps. The student prompt says “with sources.” The comparison sheet and classroom directions support attribution, but the number of required accounts is easier to miss at home. | Change “with sources” to “using all three Community accounts within their limits.” |
| `courses/biology/u09-3/d137.md:53`, `data/plans/biology/items.csv:969` | SOFT | key | The report checklist at `report.md:19` asks for explicit Keep labels. The sample calls them first and second selections. Its access claim also lacks a separate passage reference, although the sample supplies references for sediment movement and food-web effects. The selection identities remain understandable. | Label the two selected citations “Keep S2” and “Keep F2.” Identify the additional access evidence as a supplement with its own citation, or make the access statement explicitly the writer’s inference from the cited evidence. |
| `courses/biology/u09-3/d138.md:35,110`, `data/plans/biology/items.csv:971` | SOFT | key | `s09-P138-1` assumes the returned slip contains a causal claim needing revision. A student who already qualified the comparison may have no such claim. The teacher provides an alternative at line 35, but the printed prompt does not. | Begin “Revise or defend the causal limit on your returned slip. Identify a possible difference between the reaches before treatment.” |

Counts: 5 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 133 | 2 | 0 |
| 134 | 0 | 1 |
| 135 | 2 | 0 |
| 136 | 0 | 0 |
| 137 | 0 | 1 |
| 138 | 1 | 1 |

Data fixes for the lead:

- `items.csv:939`, `s09-P133-1`, amend `stem` to request both mass and time comparisons.
- `items.csv:945`, `s09-P133-7`, replace `steps` with “Needed for has it: Identify an alternative explanation and describe a matched comparison varying either the alternative or the added control while holding the other fixed. Accept separate comparisons of both.” Synchronize `wrongs.csv:1010`, `note`.
- `items.csv:973`, `s09-P138-3`, replace the unsupported disposal claim in both `answer` and the passing portion of `samples`.
- For the SOFT clarifications, revise `items.csv:950`, `stem`, `items.csv:969`, `answer` and the passing portion of `samples`, and `items.csv:971`, `stem`, as specified above.
- The day 135 home fixes belong in the day page. Its existing forecast item can remain.

For the layer above: The E137 prompt and required performance mismatch is reported at its origin in the section report. No additional change to the unit plan is required by the day findings.

Checked / not checked:

- Checked every question in sequence against the information disclosed before it, including home directions, the combined route, returned records, source headings, quotations, blank forms and previous teaching.
- Checked the numerical comparisons for both starting designs, both ordinary schedules, the low-flow refinements, outlet trials, retreat rates, species mixtures, bid correction and starting-count retry. The numerical results in the keys agree with the supplied records.
- Traced earlier instruction for selection, reproductive isolation, measurement intervals, relevance, feedback, fair comparisons, constraints and attribution. Checked the earlier river schematic and plot code. None of the 46 item rows calls for a separate generated figure.
- Verified the source-dependent claims against the linked accounts in the section report. The fictional forecasts and possible mechanisms are hypotheses. The stated misconception examples rest on the plan writer’s memory.
- Mechanical checks, timing and general handoffs were outside this reader's assignment. No unsafe question found. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 133 through 138 in order, including their teacher, student, home and alternate-calendar instructions. I traced the incoming work from days 130-132 and the outgoing assessment materials through the section 9.4 plan and opener. All 46 item references resolve. The principal day-level discrepancy concerns where the ranked recommendation is written, collected and returned.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d134.md:55-57 | FIRM | handoff | `u09-3.md:124` requires students to write their ranked recommendation in the Version log. The day instead collects the Ranked comparison and explicitly leaves the log in the folder. `log.md:29-31` supplies no ranking field. A teacher following the two instructions handles different records, and the day 137 revision must preserve the original recommendation and its advice. | Make the Ranked comparison a numbered, detachable page of the Version log. Say to collect that page alone, return it with its cue on day 135 and refile it with the log for day 137 revision and day 139 scoring. Use the same direction at home. |
| d133.md:73,77 | SOFT | handoff | The home route expects a marked outlet slip. Day 132's home ending at `u09-2/d132.md:81-82` explicitly supplies written advice on the prediction and test, but gives no instruction to mark the outlet slip. The original record still allows correction. | Tell the adult to check the saved outlet slip against the day 132 key and write one cue before starting the return activity if the slip is unmarked. |
| d134.md:49 | SOFT | lost | Students are told to mark a time strip. Neither the materials and preparation lines nor Schedule trials supplies that strip. The timing and daily-supply comparison can still run from the supplied notes. | Replace the unexplained strip with two labeled notebook entries, scheduled delivery and daily minimum, and have students mark each against the trial notes. |
| d138.md:53-55,71 | SOFT | handoff | The filing instruction specifies four revised portfolio entries but does not identify them. The home list similarly says only “portfolio.” The receiving plan at `u09-4.md:82` identifies all four, so the destination can be recovered. | Name the revised Mill matrix, Version log, Feedback diagram and Ranked comparison in the filing checklist. Keep the report and sealed trace alongside them and the Clean diagram separate. |

Counts: 1 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 133 | 0 | 1 |
| 134 | 1 | 1 |
| 135 | 0 | 0 |
| 136 | 0 | 0 |
| 137 | 0 | 0 |
| 138 | 0 | 1 |

Data fixes for the lead: `materials.csv:195`, Ranked comparison, retain its existing `made_day`, `used_days` and scoring fields. Amend the note to identify it as the detachable numbered Version log page collected on day 134, returned with advice on day 135, revised on day 137 and scored on day 139. The persistent B and combined-feedback data fixes are counted in the section report.

For the layer above: none.

Checked / not checked:

- All six days agree with the section plan on part order, part minutes, `Show:` wording and `drop_first`. The shorter routes preserve the scheduled returns and exits.
- Verified the day 132 outlet and test returns, five-minute diagram revision, two-minute log feedback, ranking feedback and revision, sealed search trace, draft feedback, separate bid correction and clean-model transfer.
- Verified the ordinary and combined E137 and E138 correction instructions against `handbacks.csv:217-218`. The combined route retains both exits.
- All six exit stems agree with their section-plan questions after accounting for the practice label and named source directions. The class and home routes reference the same exit IDs.
- The print-disabled filtered lesson check reported zero failures for these six day files. Its notes about 21 concern the kit number. The day 139 handoff note remains open because `d139.md` was absent at the time of reading. The receiving plan and opener specify collection and transfer restrictions.
- No unsafe handoff identified. Printed page fit, independent key judgments and detailed classroom timing were not checked in this assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:biology:133": {"courses/biology/u09-3/d133.md": "b77f93a4ba0ad35e"}, "day:biology:134": {"courses/biology/u09-3/d134.md": "2c7dafe6c9949f17"}, "day:biology:135": {"courses/biology/u09-3/d135.md": "32c9dade112cb3f3"}, "day:biology:136": {"courses/biology/u09-3/d136.md": "2e25cceefc9e5bbe"}, "day:biology:137": {"courses/biology/u09-3/d137.md": "d813bfa7bd430ebb"}, "day:biology:138": {"courses/biology/u09-3/d138.md": "31d27c9e3b364ab5"}} -->
