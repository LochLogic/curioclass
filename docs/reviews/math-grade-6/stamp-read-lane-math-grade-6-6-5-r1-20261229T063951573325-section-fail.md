STATUS: FAIL
Line: section math-grade-6 6.5

## Reader: clock (its own verdict: fail)

Read the complete section plan and all seven pieces against the unit plan, course timing rules, relevant ledger rows and lesson requirements. The scheduled parts total 50 minutes. Two problems prevent a pass for one adult with 30 students. Day 112 leaves substantial partner time without work, and the marking allocation cannot cover the required evidence and feedback.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-5.md:49,69 | FIRM | timing | Day 112 gives Partners 420 seconds. Fifteen simultaneous pairs take 120 seconds for the two speaking turns. Allow another 60 seconds to draw arrows, 60 to record and compare them, and 30 for transitions. That accounts for 270 seconds, leaving 150 seconds without named student work. The teacher checking arrows does not occupy the other pairs. | Keep the seven minutes. Give two minutes for the speaking turns, two to reconstruct and annotate the two different covered rows, two to exchange and verify the arrows against both rows, and one to record why the input stays the same. Carry this sequence into d112.md:58. |
| u06-5.md:49,57,80,103 and opener.md:14 | FIRM | one-adult | The ten-minute marking budget allows exactly 20 seconds per child. E113 requires reading an equation, table, graph and written explanation. Even treating each entire representation as one written answer costs 4 × 5 × 30 = 600 seconds, leaving nothing for sorting or written corrections. Ten corrections at five seconds each bring that to 650 seconds. E114 requires two tables, two sets of plotted points and a comparison, already 5 × 5 × 30 = 750 seconds before feedback. E112 also has little margin for checking headings, equation and rows and writing corrections. This breaks the marking rule in AGENTS.md:146-149. | Budget 15 minutes for E112 and 20 minutes each for E113 and E114. Include sorting, written cues and recording in those totals. Name the representations and explanation to inspect closely. Finish E112 and E113 before their next openings. Spread E114 marking over days 114 and 115 before its day 117 return. Update the three `mark_min` values and matching Tomorrow instructions. |
| opener.md:12 | SOFT | timing | The blanket two-second scan allowance gives 60 seconds for 30 students. The brief requires at least 90 seconds even for one mark. The actual block overruns are counted in the days report. | Replace the blanket rate with three seconds per single large mark and at least five per written response. Specify which response the teacher sees and what students do during each scan. |

Counts: 2 FIRM, 1 SOFT.

Data fixes for the lead: none at section level. The marking values are in the plan and day headers.

For the layer above: Resolve the home timing conflict in s06.md:265. Its prescribed 5 + 10 + 20 + 10 + 5 = 50 minutes exceeds DEFAULTS.md:8 and LESSON-DAY.md:257, which allow 30 to 40 minutes. Replace the unit's home allocation with five opening, ten model, five guided, fifteen independent including synthesis, and five exit minutes. All three home pages already follow that 40-minute allocation.

For the layers below: Carry the partner and marking fixes into the named days. See the days report for the scan budgets, independent work, duplex printing and returned materials.

Checked / not checked:
- Checked the full plan, opener, practice sheets, grids, contrasts, applicable unit record and relevant CSV rows.
- Checked the 50-minute schedule, repair allocations, seating, paper handling, partner concurrency and marking.
- Confirmed the course shape using `python -X utf8 scripts/dayshape.py shape --course math-grade-6`. No once-a-week route or compressed-year fold applies to these days.
- No unsafe activity found. Mechanical reports, question quality, keys and general alignment were outside this reader's assignment. No outside research was required. Timing estimates are desk estimates, not classroom observations.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all seven non-day pieces, the unit plan and the relevant course and data records. The three exit tickets have correct mathematical answers and require new work. The section has four FIRM findings concerning answers available before an attempt or repeated cases. One further practice task allows students to bypass the intended graph reading.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-5.md:66-69`, `rate.md:14-21` | FIRM | content | **P112-6 and P112-9.** Teach displays both entries that Together subsequently covers, 16 dollars and one hour, and identifies the direction from hours to dollars. Partners asks for that same direction again. Students can reproduce all three answers from the demonstration. This breaks `lessons.txt:37,41`. | Keep the demonstrated table. For Together, introduce previously unseen rows with five hours and 56 dollars, leaving the corresponding entries blank from the outset. The answers are 40 dollars and seven hours. For Partners, give a new invented case in which the number of six-seat tables is chosen and the number of seats is calculated. Cover the table count and ask for the direction. Update the home directions and keys accordingly. |
| `u06-5.md:66-68`, `rate.md:25` | FIRM | content | **P112-7.** The student must independently derive `b = 3a`, but the sheet prints that exact equation. Keeping it face down until the first attempt does not satisfy `lessons.txt:46`. Two of the three requested rows, `(8,24)` and `(12,36)`, were also just generated and plotted in Teach. This breaks the independent-case rule at `lessons.txt:43`. | Keep the required grade 5 retrieval unchanged. Give independent work two fresh lists beginning at zero and increasing by five and twenty. Ask students to derive the rule and complete rows for inputs 10, 15 and 20. Print no equation on the sheet. Key `b = 4a` and outputs 40, 60 and 80. |
| `u06-5.md:90,129` | FIRM | content | **P113-5 in the section plan.** Field 8 already gives four seconds and twenty meters. Together asks for the distance at four seconds for that same cart. The actual day and `items.csv:1194` avoid this by asking about eleven seconds in Warm-up. The section plan still prescribes the giveaway, contrary to `lessons.txt:41`. | Change field 8 to “At ten meters every two seconds, eleven seconds give fifty-five meters.” Retain the day and its existing P113-1 row. |
| `u06-5.md:130`, `items.csv:1038,1202` | FIRM | content | **P114-1.** The requested quarter of 92 was already worked in this unit. Both keyed routes for P97-1 explicitly use 23 as 25% of 92. `d097.md:35` directs the teacher to show a method. This is the exact intermediate calculation now requested as the entire warm-up, contrary to `lessons.txt:44`, which specifically covers previously solved warm-up numbers. | Use 25% of 164, giving 41. Change the section plan, day confirmation, item and wrong-answer rows, and ledger entry together. |
| `u06-5.md:91`, `cart.md:16-20` | SOFT | content | **P113-7.** The plan calls the coordinates unprinted, but `(8,40)` and `(6,42)` are among the four pairs printed immediately above the plots and sorted in P113-6. Students can identify the time and select a previously sorted pair without reading the vertical scale. The plots do not directly label the correct choices, so this is a weaker check rather than a proven complete giveaway. | Keep the marked points. Change the sorting list to `(5,25)`, `(5,35)`, `(9,45)` and `(9,63)`. Update P113-6 and its key so the plotted coordinates must be recovered separately. |

Counts: 4 FIRM, 1 SOFT

**Data fixes for the lead:**

- `items.csv`, `s06-P112-6`: replace the covered entries with five hours and 56 dollars. Key 40 dollars, seven hours and input `h`. Set `compute` to `8*5|56/8` and `value` to `40|7`.
- `items.csv`, `s06-P112-9`: use the six-seat-table case. Accept an arrow from number of tables to number of seats despite the covered input. Change its `wrongs.csv` example to “Seats become independent.”
- `items.csv`, `s06-P112-7`: supply the fresh list increments and requested inputs in the stem. Update `answer`, `steps` and `samples` for `b = 4a`, with `compute` `4*10|4*15|4*20` and `value` `40|60|80`. Change its `wrongs.csv` example to `a = 4b`.
- `ledger.csv:1234`: distinguish the retrieved three-times pattern from the new four-times independent pattern and the six-more comparison.
- `items.csv`, `s06-P114-1`: replace 92 with 164, set `compute` to `164/4`, `value` to `41`, and update the answer, steps and samples. In `wrongs.csv:1227`, use `4,100`, `25*164`, `4100`, retaining error T. Change `ledger.csv:1217` to “Retrieve one quarter of 164.”
- If the SOFT fix is adopted, update `s06-P113-6` to the four replacement pairs, with products `5*5|5*9|7*5|7*9` and values `25|45|35|63`. Change `wrongs.csv:1224` to “Both rows with input five go together.”
- Retain item IDs and raise changed item versions.

**For the layer above:** none. The unit plan requires the original day 112 retrieval, which can remain intact while independent practice changes.

**For the layers below:** Revise the affected day 112 teacher and home directions, day 114 warm-up confirmation and corresponding practice references alongside the section fixes. Separate day-level key and home-prompt findings appear below.

**Checked / not checked:**

- Checked section questions against `s06.md:44,64,108-110,192,209-211,244-246`, the selected course rules, days and associated CSV records.
- Read all eight SVG drawings in source. The marked points occupy the intended intersections. Grid 113 has 22 horizontal and 32 vertical intervals. Grid 114 has 22 horizontal and 20 vertical intervals. Neither exit grid labels an answer.
- Verified source rows 112A, 113A and 114A against [Two Related Quantities, Part 1](https://im.kendallhunt.com/MS/teachers/1/6/16/preparation.html), [Two Related Quantities, Part 2](https://im.kendallhunt.com/MS/teachers/1/6/17/preparation.html) and [More Relationships](https://im.kendallhunt.com/MS/teachers/1/6/18/preparation.html). The day 114 replacement of nonlinear cases is explicit in `source-map.csv:104`.
- Checked the conditional science observation against the science unit 2 day 19 plan. No actual class measurement was available to verify. The fallback is explicitly invented.
- The error predictions P, Q, R and V are marked “From memory” in `errors.csv`. Mathematical answers were checked by calculation.
- Mechanical checks, timing, engine compliance and handoffs were left to the other readers under the narrowed brief. No unsafe question was found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all seven supporting pieces, the unit plan, the applicable course rules and ledger rows, and the adjacent hand-offs. The three exit goals and their item rows agree. The section is not ready for final read. The coordinate repair lacks its promised marked point, the independent practice sheet loses a planned representation, and the materials ledger omits later uses of returned grids.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-6/u06-5/contrasts.md:14` | FIRM | handoff | The Q contrast tells students to trace a marked point. There is no graph or marked point anywhere in the piece. `u06-5.md:40` promises a horizontal-then-vertical trace, and `d114.md:50` directs the teacher to this example and refers to a first row that the piece also lacks. Students working independently from the displayed contrast have neither representation. | Add a labeled time-distance grid with `(3,18)` marked and a matching row showing 3 seconds and 18 meters. Show the incorrect reversal alongside the correct reading. The corresponding example in `u06-6/repair-q.md:12-18` supplies a suitable grid. |
| `courses/math-grade-6/u06-5/records.md:25-31` | FIRM | lost | `u06-5.md:114` promises a rebuilt table labeled `y = 6x` and a separate table with inputs 4, 5, 6 and outputs 12, 13, 14. The sheet supplies the latter as a list of ordered pairs and goes directly to plotting. Neither the sheet nor `items.csv:1207` requires labeling the rebuilt table with its equation. `d114.md:52` does not restore either instruction. A student can complete the printed directions without making the planned table-to-equation connection in the first record or using a table for the second. | Give the middle plot a blank input-output table and an equation line. Replace the ordered-pair list at line 29 with the three-row table from the plan. Retain the blank grid, the next-point task and the comparison of starts. Require the equation label in `s06-P114-6`. |
| `data/plans/math-grade-6/materials.csv:216,218` | FIRM | handoff | Grid 113 lists only day 113, although `d113.md:91` promises its return and `d114.md:34` requires students to mark it. Grid 114 lists only day 114, although `d114.md:89` retains it and `d117.md:17,38,54` requires it for feedback and correction. These are recorded student work used again on named days. | Set the two `used_days` cells to `113 114` and `114 117` respectively. Name the returned grids explicitly in the receiving materials headers. Preserve their original work and distinguish them from new copies. |
| `data/plans/math-grade-6/materials.csv:214-218` | SOFT | other | The note on each of these five materials instructs the teacher to give only the assigned letter for repair and retry. None of these sheets has lettered variants. The instruction belongs to the day 117 repair and retry sheets. | Replace the repeated note with each sheet's actual use, including the practice-side and exit-side pairings and the two grid return dates. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead:

- `materials.csv:216`, Grid 113, change `used_days` from `113` to `113 114`.
- `materials.csv:218`, Grid 114, change `used_days` from `114` to `114 117`.
- `materials.csv:214-218`, remove the instruction about assigned letters. Identify Rate table as day 112 practice, Cart grids and Two records as the practice faces, and Grid 113 and Grid 114 as the retained exit faces.
- `items.csv:1207`, `s06-P114-6`, replace the stem with “Read the middle plot as a table. Which multiplier fits all three rows? Label your table with its equation.” Retain the existing correct rows and equation in the answer and required steps. Raise the item and day versions.

For the layer above:

- `docs/courses/math-grade-6/s06.md:265` allocates 5 + 10 + 20 + 10 + 5 = 50 minutes at home. `DEFAULTS.md:8` and `LESSON-DAY.md:257-260` require 30 to 40 minutes on teaching days. Replace the ordinary home allocation with five opening minutes, ten modeling minutes, five guided minutes, fifteen independent minutes including an explanation to the adult, and five exit minutes. Preserve the separate assessment and revision provisions. The three written home lessons already total 40 minutes.

For the layers below:

- Restore the classroom talk questions and the printed dependence frame.
- Reconcile the day 113 cart Warm-up with field 8.
- Supply the missing practice information on the home and no-copy paths.
- Correct the location of the day 113 graph repair and make the persistent-error hand-off operational. See the days report.

Checked / not checked:

- Checked all section fields, the seven pieces, all three day blocks, the unit plan, applicable frame and scope lines, course defaults, day-engine rules, item and error rows, handbacks, material uses, source mappings and relevant ledger entries.
- Checked the incoming day 111 critique, withdrawal of supplied tables and axes on day 115, both assessment sittings, and the day 117 return, repair and retry materials.
- Both verbose `dayshape.py` reports found zero engine faults. The first `lesson.py check` stopped because the sandbox supplied no writable temporary directory. The rerun with printing disabled exited 1 overall but reported zero failures for all seven section pieces and all three days. `frame.py check math-grade-6` reported zero failures.
- Printed pagination was not checked. The narrowed assignment did not include an independent timing or question-quality read. No outside source was needed for these internal comparisons. The error predictions are identified as from memory in the unit register.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.5": {"courses/math-grade-6/u06-5/cart.md": "7ec97850c018bee5", "courses/math-grade-6/u06-5/contrasts.md": "2496dc051f2b9adc", "courses/math-grade-6/u06-5/grid-113.md": "1c31b7404c4d3836", "courses/math-grade-6/u06-5/grid-114.md": "8d6d96c10112242e", "courses/math-grade-6/u06-5/opener.md": "d8e6862be3b61de8", "courses/math-grade-6/u06-5/rate.md": "5f6c7ae0d1658ff1", "courses/math-grade-6/u06-5/records.md": "b9380b92a7f74451", "docs/courses/math-grade-6/u06-5.md": "0ef7ea7c419bf5df"}} -->
