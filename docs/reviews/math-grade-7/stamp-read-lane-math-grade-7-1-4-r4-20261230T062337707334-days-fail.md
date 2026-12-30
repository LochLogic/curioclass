STATUS: FAIL
Line: days math-grade-7 10-12

## Reader: clock (its own verdict: fail)

I read all three days, the section plan and its pieces, the unit plan, the relevant course rules and the supporting records. I walked the full, shortened, home and no-printer paths for one adult and 30 students. The classroom schedules total 50 and 45 minutes as intended. Five FIRM findings remain inside those totals. They concern independent work that runs out, a missing reflection paper and the time allocated to reading change records.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d011.md:17,29,35,41–45 | FIRM | one-adult | On the full path, the teacher collects the retrieval scrap, both assessment sheets and the numbered scratch paper. Folders are out of sight. That leaves 30 students with zero listed writing surfaces for the 300-second private reflection. Neither the materials line nor materials.csv supplies a reflection sheet. | Prepare one blank reflection slip per student inside the closed folder. After collecting the assessment, allow 30 seconds to retrieve folders, 240 seconds to write and 30 seconds to file the note. Keep folders closed until collection is complete. Omit this distribution on the short path. |
| d012.md:59–63,167–171 | FIRM | timing | Both classroom paths give 90 seconds to write, 180 to read and 30 to file. The teacher must read two distinct written responses, the change and its numerical evidence. At five seconds per written response, 90 + 30 × 2 × 5 + 30 = 420 seconds, exceeding the 300 available by 120. Students have only two underlines during the proposed 180-second scan. Even allowing 30 seconds per underline leaves 120 seconds without work. | Keep the five-minute block. Give 90 seconds to write, 120 to annotate how each solution verifies the change, 60 to revise the record and 30 to file it beside the original. Read both lines after class without rescoring, allowing 30 × 10 seconds = five additional minutes. Increase `mark_min` to 15 and name both marking jobs in Tomorrow. |
| d012.md:45–51,121–141 | FIRM | one-adult | The teacher models for the largest group while the others independently rebuild one supplied comparison for five minutes, then check it for three. The F branch already prints both calculations. Even allowing 30 seconds to read, 60 to mark both arrows, 60 to reverse them and 90 to check both reversals uses 240 of 480 seconds. That leaves 240 seconds before the separate two-minute comparison with returned work. The I branch has the same problem with one conversion and its inverse. The shortened path retains these student directions. This breaks lessons.txt 25 and 59. | Give the independent direction group a second worked comparison with different numbers. Require a labeled forward and reverse table for each, a prediction before checking and a written explanation of which arrow changes the quantity. Supply the check values. Keep the final two minutes for comparing the student's own work. Give the shortened path the same independent sequence while the teacher handles cards. |
| d012.md:53–57,145–161 | FIRM | timing | The retry separates five minutes per solution from five minutes per verification. In the coverage branch, the first solution asks only for doubling a seven-square strip and finding its area. Allowing 30 seconds to read, 60 for the two new dimensions, 30 for the product and 30 for labels uses 150 of 300 seconds. A student using the permitted calculation route has 150 seconds without another task. The second product has the same structure. Making and counting arrays is expressly reserved for verification. Both classroom paths retain this split. | Let each student proceed directly from solving a case to its verification, then to the next case. Within the same 20 minutes require both original and enlarged arrays, labeled dimensions, a counted area and an explanation of the area multiplier for each coverage case. Give early finishers a reverse check of both original dimensions. Keep the teacher's review scan and the final answer display. |
| d010.md:53–57,88,135–139 | FIRM | timing | On the short path a student who attended the five-minute group but no longer needs the retry must skip the second sort. Minutes 6–18 leave 780 seconds for two matches, their reasons, the chart and meter verification. Even allowing 60 seconds for the chart, 180 per match with its written reason, and all 240 seconds explicitly reserved for verification uses 660 seconds. At least 120 seconds remain without named work. The extra-time task is outside this path. | Make the second sort optional for returning students once their first set and any assigned retry are complete. Direct early finishers to its unmatched-label explanation and reverse-length calculations, with the minute 19 key. Replace the unconditional student instruction to skip the set with the same conditional direction. |
| d010.md:35–37,88 | SOFT | timing | The full opening uses 60 + 30 + 90 + 15 + 90 + 15 = 300 seconds. The short opening and its carried corrections likewise use every allocated second. A common reversal model fits only if it happens inside the folder-and-cue minute. The wording places it after that instruction. | State that students open folders for 30 seconds and follow their cues for 30 seconds while the teacher models the common arrow if needed. Use the same split on both paths. |
| d012.md:55 | SOFT | one-adult | The review scan occupies 30 × 9 = 270 of 300 seconds. With ten missed responses, only 30 seconds remain for movement and pointing, three seconds per student. This is possible with visible scraps and a single pointing cue, but leaves little margin. | Have students place the three results together at the desk edge. Scan them in seating order and point to the missed row during the same visit. Reserve the final 30 seconds for remaining redirects. |
| d010.md:18–19, d011.md:17–19, d012.md:17–19 | SOFT | other | The daily headers and existing source pages supply the ordinary classroom materials, but materials.csv lacks a corresponding unit 1 entry for the general writing supplies, printed exit slips and private record. The individual assessment, workshop and repair records do exist. This is one recurring inventory omission. | Add the three shared materials rows below. Keep the reflection slip separately identified because its absence prevents the full day 11 lesson from running. |

**Counts:** 5 FIRM, 3 SOFT.

- Day 10: 1 FIRM, 2 SOFT, including the shared inventory finding.
- Day 11: 1 FIRM, 0 additional SOFT.
- Day 12: 3 FIRM, 1 additional SOFT.

**Data fixes for the lead:**

Add these rows to `data/plans/math-grade-7/materials.csv` in its existing column order.

```csv
reflection slip,11,11,closed folder,student,One blank slip for private reflection after all assessment papers and scratch work are collected. Omit on the shortened path.,no
section 1.4 writing supplies,10,10 11 12,folder,student,Pencil and blank paper. Use notebook and ordinary folder on days 10 and 12. Keep notes and folders away during day 11 assessment.,no
section 1.4 printed exits,10,10 12,private folder,student,One half sheet per student on each exit day. Keep the day 12 reverse blank for drawing. Return day 10 work on day 12.,no
scale drawings private record,1,10 11 12,teacher folder,room,Use the existing unit 1 record for 30 students. Preserve individual assessment components and record the change without rescoring.,no
```

Add the new direction comparison and its answer to `items.csv` when implementing the day 12 repair fix. Preserve the existing assessment items and exit prompts.

**For the layer above:** In `docs/courses/math-grade-7/u01-4.md:126,135–137`, change day 12 `mark_min` from 10 to 15 if adopting the after-class reading fix. Describe the additional five minutes for reading change records. Allow students to verify each retry immediately after solving it within the existing 20 minutes. The unit's response allocation in `s01.md:118,199` can remain unchanged.

**Checked / not checked:**

- Checked full 50-minute, shortened 45-minute and home 40-minute paths for all three days. No once-a-week path applies.
- Checked common and individual repairs, the conditional day 10 retry, day 12 repair choices, teacher scans, simultaneous partner turns, collection, returns and marking.
- Checked the named source pages, measuring tools, workshop outlines, angle panels, repair master, private record and relevant materials and handback rows. No unsafe action found.
- Checked the stated no-printer preparation allowances of 210 minutes on day 10 and 270 minutes on day 12.
- Ran the read-only course shape command. Mechanical reports, independent question solving and cross-page promise review were left to the other readers as instructed.
- Timing estimates are a desk walkthrough using the brief's timing assumptions. No classroom trial, rendered-page inspection, external sources or memory-derived evidence were used.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read all three days, the section plan and pieces, the unit plan, the relevant course rules and data rows, and the earlier teaching and retained materials needed to check the questions. I solved all 30 item rows and checked the additional spoken, partner and home tasks. Day 10 repeats workshop answers students already hold. Day 11’s three assessment questions have sound keys and require independent work. Day 12 has two minor prompt issues and a discrepancy in the section plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-7/u01-4/d010.md:59,90,141` and `data/plans/math-grade-7/items.csv:60,201` | FIRM | content | `s01-P10-4(a)` asks students to compare actual workshop lengths they already calculated and marked. `s01-P10-9` repeats both the paper-area comparison and the actual-area explanation. Day 9, lines 48, 56, 58, 60, 66 and 134, establishes and retains the 72 m lengths, 24.75 and 44 cm² areas, factor 16/9 and common 3,564 m² result. Day 10 returns those very drawings and notebooks. A student can copy these answers without understanding the calculation. This breaks `AGENTS.md:114-116` and `lessons.txt:37,43-44`. The 1-to-900 decision in part (b) is genuinely new. | Keep the saved outlines and the new slip decision. Make yesterday’s equal lengths a given, then have students mark and compare a new midpoint on each long edge. For the extension, introduce a third scale of 6 m per centimeter and compare its drawing area with both saved areas. Update the teacher checks and item rows as specified below. |
| `data/plans/math-grade-7/items.csv:40` and `courses/math-grade-7/u01-4/d012.md:113-117` | SOFT | key | `s01-P12-3` asks for “both reverse products” but names only 10 and 5. Its key requires reversing the second pair from question 1. A rectangle-area question intervenes. The necessary numbers are available, but the connection is implicit. | Write “Use the completed ratio in question 1. Which multiplier takes 10 back to 5? Show how it takes both entries back to the original pair.” |
| `data/plans/math-grade-7/items.csv:62` and `courses/math-grade-7/u01-4/d012.md:55,75,152` | SOFT | content | `s01-P12-5` directs students to “Repair choices.” The printed master is titled “Check one change,” and the classroom student actually receives an unlabeled opening inside a folded card. The teacher and home directions identify the intended opening, so the measurement remains possible. | Write “Measure the opening you were given. Extend both arms without changing their directions. Measure the opening again.” Keep the existing tolerance. |

**Counts: 1 FIRM, 2 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 10 | 1 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 2 |

**Data fixes for the lead:**

- `items.csv`, `s01-P10-4`, version 3. Replace part (a) with “The two workshop drawings represent the same 72-meter long edge. Mark the midpoint of that edge on each drawing. How far is each midpoint from the left end on paper and in the workshop?” Retain part (b). Key the midpoint distances as 3 cm and 4 cm, each representing 36 m. Retain the 8 cm drawing decision and the 54 m counterexample. Set `compute` to `6/2|8/2|3*12|4*9|8*9|6*9` and `value` to `3|4|36|36|72|54`.
- `items.csv`, `s01-P10-9`, version 2. Replace the stem after the practice label with “A third workshop drawing uses 6 meters per centimeter. Find its full spans and the side of its missing square. Compare its paper area with both saved drawings. Explain why all three represent the same floor area.” Key 12 by 9 cm, a 3 cm notch, 99 cm², four times the first drawing’s area and 9/4 times the second’s. All recover 3,564 m². Set `compute` to `72/6|54/6|18/6|12*9-3*3|99/F(99;4)|99/44|99*36` and `value` to `12|9|3|99|4|9/4|3564`.
- `items.csv`, `s01-P12-3`, version 4, and `s01-P12-5`, version 2. Use the replacement stems above, retaining the practice labels and existing numerical keys.
- Update the day versions and the corresponding workshop case in the ledger through its prescribed script. Preserve the existing item IDs.

**For the layer above:**

`docs/courses/math-grade-7/u01-4.md:140` specifies a five-square strip doubled to 20 square units. The same five-square case was already solved in `items.csv:82`, `s01-P6-7`. The current day 12 question, `items.csv:63`, correctly uses seven squares, and `ledger.csv:224` and `d012.md:57` correctly give 28 square units. Change the section plan’s coverage retry to “Double the sides of a seven-square strip. Show 28 square units in two rows of fourteen.” Make the corresponding change in `repair-choices.md:18`. The actual day 12 directions use only the opening from that master, so students do not receive the conflicting coverage prompt.

**Checked / not checked:**

- Checked every warm-up, guided question, independent case, conditional retry, partner explanation, extension, exit and home variant against its key and available answers.
- Checked `s01-X10` against `d003.md:46`, `d007.md:39` and `d010.md:41-57`. The shelter conversion and equivalent millimeter forms are fresh. The key accepts equivalent pairs.
- Checked `s01-E1` against `d002.md:38` and `d006.md:43-49`, `s01-E2` against `d005.md:43-59` and `d006.md:59-67`, and `s01-E3` against `d008.md:44-58` and `d009.md:52-56`. The assessment’s two sheets, title, retrieval questions and permitted measurement aids supply no worked answers. The numerical results and component scoring agree.
- Checked `s01-X12` against `d008.md:44-58` and the day 12 repair models. The new plaza requires a 7 by 5 cm rectangle, diagnosis and two scale checks. The key allows rotation and measurement variation.
- Read the drawing code. The retry opening measures 55.00002°, and the earlier openings measure approximately 70°, 40°, 80° and 160°. The workshop spans and notch agree with the supplied measurements. No retry angle is labeled with its answer.
- Verified the angle construction and adjacent-angle reasoning in grade 4 `d136.md:52-56` and `d139.md:52-55,65`, alongside grade 7 `d002.md:50-54` and `d003.md:60-64`.
- Verified the scale reasoning against source rows 10A and 10B, [Scales without Units](https://im.kendallhunt.com/MS/teachers/2/1/11/preparation.html) and [Units in Scale Drawings](https://im.kendallhunt.com/MS/teachers/2/1/12/preparation.html). The metric relationships also agree with [NIST’s length conversion table](https://www.nist.gov/pml/owm/si-units-length). The invented cases were checked by calculation. The unit register identifies errors D, E, G, H and I as originating from memory. No finding depends on an unverified recollection.
- Ran the course shape reference. Mechanical gates, timing and handoff judgments were excluded by the assigned questions-only scope. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 10–12 in order against the section plan, all three section pieces, the unit plan, the relevant course rules and CSV rows, and the adjoining days’ hand-offs. The assessment components, ordinary paper returns and four repair groups are substantially aligned. Three FIRM findings remain. The coverage retry requires a decision on the section plan because its original numbers repeat an earlier retry.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d010.md:35–37` | FIRM | handoff | `s01.md:109` and `u01-4.md:47` require a common repair when more than a third miss the exit. Day 10 instead tests whether more than a third missed one feature. With six reversal misses and six other misses among 30 students, 12 students missed the exit but neither feature triggers the common repair. `handbacks.csv:10` reserves the opening for that repair. | Count students in nearly and not yet together, once each. When that count exceeds a third, embed the most common repair throughout the five-minute retrieval. Keep individual cues and the existing independent group and retry for remaining needs. |
| `d010.md:29–35`, `d011.md:29–35` | FIRM | handoff | `d009.md:102` promises five supervised minutes for a missed day 9 exit before opening feedback. `d010.md:98` promises the corresponding sitting for day 10, and `u01-4.md:71` explicitly places it before the assessment. Neither receiving page provides the sitting. The same omission occurs between `d012.md:97` and `d013.md:30–36`. The day 11 assessment makeup is separately covered. | Add a Before class instruction on each receiving day to give absent students five supervised minutes for the preceding exit, collect it privately and withhold feedback until completion. On day 11 keep the completed ticket with the other day 10 slips until day 12. Carry the same instruction onto day 13 for the plaza exit. |
| `d012.md:57,155–157`, `items.csv:63`, `ledger.csv:224` | FIRM | content | `u01-4.md:140` and `repair-choices.md:18` specify doubling a five-square strip to obtain 20 square units in two rows of ten. The day, keyed item and ledger instead double seven squares to obtain 28. A teacher following the plan would check a different result. Restoring five silently would also repeat `s01-P6-7` at `items.csv:82`, already assigned in `d006.md:55,137`. | Refer the conflicting case upward. Retain the fresh seven-square case and its correct key pending the lead’s decision. Obtain the corresponding section-plan and piece correction described below, then check all copies together. |
| `d010.md:63` | SOFT | lost | `u01-4.md:93` asks each partner to trade an explanation of the workshop drawings. The day asks each to point to an edge. The preceding independent question does obtain the explanation, so the mathematical evidence survives. | Have each partner explain how the two labeled edges recover the same actual length while pointing to them. |
| `items.csv:62`, `d012.md:19,29,55,75` | SOFT | handoff | `s01-P12-5` tells students to measure the opening on “Repair choices.” The printed piece is titled “Check one change,” and the classroom student receives its opening on a folded card. The teacher and home instructions identify the correct opening, but the student-facing reference differs. | Change the stem to “Measure the supplied opening before and after extending both arms.” Keep the existing figure and tolerance. |
| `materials.csv:4–5,47`, `d012.md:17,127–129` | SOFT | handoff | The original paired paths and distance tests rows end their `used_days` at days 2 and 4 respectively. Day 12 retrieves their angle panels. Row 47 explicitly supplies that return, so the work has a usable route, but the original inventory does not show how long to retain the panels. | Add day 12 to both original materials rows and identify the saved angle panels in their notes. Retain the separate day 12 preparation row for the folded cards. |

**Counts: 3 FIRM, 3 SOFT.** Repeated findings counted once where first identified.

- Day 10: 2 FIRM, 1 SOFT.
- Day 11: 0 additional FIRM, 0 SOFT. Shares the missed-exit hand-off finding.
- Day 12: 1 FIRM, 2 SOFT. Its outgoing absence instruction shares the hand-off pattern.

**Data fixes for the lead:**

- `items.csv`, `s01-P12-5`: replace the stem with “Invented for practice. Measure the supplied opening before and after extending both arms.” Preserve the answer and computation. Increment the item version.
- `materials.csv`, `paired paths`: change `used_days` from `2` to `2 12`. Append “Retain the first opening for day 12.”
- `materials.csv`, `distance tests`: change `used_days` from `3 4` to `3 4 12`. Append “Retain both angle openings for day 12.”
- Preserve `s01-P12-6`, `s01-P12-9` and `ledger.csv:224` pending the coverage-case ruling.

**For the layer above:**

- `u01-4.md:140` and `repair-choices.md:18`: authorize replacing the five-square strip with a seven-square strip and the expected 20 square units with 28 square units in two rows of fourteen. The earlier `s01-P6-7` already doubles a 1 by 5 rectangle to 2 by 10. The seven-square case preserves the intended skill and avoids repeating that retry.
- `frame.md:171`: reconcile the merged day 10 allocation with `scope-and-sequence.md:57`, `days.csv:11` and `source-map.csv:12–13`. The frame lists 5 + 15 + 15 + 5 + 5 = 45 minutes and assigns the first activity to redrawing. The settled daily allocation is 5 retrieval, 15 matching-unit reasoning, 15 equivalent-scale sorting, 10 synthesis and 5 exit, totaling 50. The day implements the settled allocation.

**Checked / not checked:**

- Traced the section and unit promises, materials, question references, return slots, repair letters, independent retries, shortened paths and home versions.
- Confirmed the day 9 workshop return, day 10 reversal retry, day 11 component scoring, day 12 private returns and day 13 plaza repair. The five day 12 opening minutes correspond to one minute for the day 10 exit, three assessment-item minutes and one retrieval-scrap minute.
- Both requested `dayshape.py` reports returned zero engine faults. The course shape was checked.
- The full filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check math-grade-7` returned zero failures. The targeted `lesson_course.py math-grade-7 10 12` check with Chrome disabled returned zero failures across all three days and their pieces. Printed side counts and slip fit remain unverified.
- Independent timing feasibility and blind question solving were outside this assigned read. No external source or memory-derived claim was needed for these findings.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:math-grade-7:10": {"courses/math-grade-7/u01-4/d010.md": "b4df11baef665af9"}, "day:math-grade-7:11": {"courses/math-grade-7/u01-4/d011.md": "bf67692bc875b01b"}, "day:math-grade-7:12": {"courses/math-grade-7/u01-4/d012.md": "afbc5c1b27e70aec"}} -->
