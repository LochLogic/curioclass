STATUS: FAIL
Line: section math-grade-7 3.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all nine supporting pieces, the unit plan and the relevant course rules and ledger rows. For one teacher and 30 students, the day 36 ratio-table check exceeds its allotted time as written. The measurement rotation also needs a clearer arrangement for students who want to repeat the same measurement.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u03-1.md:160`, `rims.md:12-17` | FIRM | one-adult | The plan says to check every quotient’s direction. Rim trials has four quotient entries per student. Even a glance at each takes 30 × 4 × 3 = 360 seconds, exceeding the entire 300-second ratio block before students calculate or receive feedback. Day 36 actually budgets 120 seconds for calculation, 90 for one fraction per student and 90 for correction and contrast. Both schedules retain this block. | Specify that each student displays one large labeled fraction. Scan all 30 in 90 seconds while students finish their tables. Have students check the direction of their other three entries against the displayed contrast. Keep the final 90 seconds for correction and the ordered-pair contrast. |
| `docs/courses/math-grade-7/u03-1.md:148,160,165`, `opener.md:16` | SOFT | timing | The three initial rotations fit, with ten trios working simultaneously. The repeat allows 120 seconds, but all three students in a trio might select the same lid. That leaves at most 40 seconds of exclusive access apiece, including exchanges. Students can straighten and read transfers after passing the lid, so a collision is manageable. | Tell students who select the same lid to take turns marking the transfer, pass the lid immediately, then straighten and measure independently. Give the other students their written tool explanation and recording work during the turn. |

Counts: 1 FIRM, 1 SOFT.

Data fixes for the lead: none.

For the layer above: none.

For the layers below: Days 36 and 37 need enough independent work for early finishers. Day 37 also needs a ruler for each student assigned the measured radius retry. See the days report.

Checked / not checked:
- Checked the section’s time allocations, rotations, equipment quantities, preparation, marking and repair arrangements against the unit plan, course defaults and relevant CSV rows.
- Checked the supporting sheets and ticket masters in their source files. The board-drawn Quarter paths and generated day 37 ticket have identified sources.
- Checked the course shape with `python -B -X utf8 scripts/dayshape.py shape --course math-grade-7`.
- Mechanical reports, question quality and curricular handoffs were outside this reader’s assignment. No external sources or memory-derived facts were used. Timing estimates are walkthrough estimates, untested in a classroom.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, all nine non-day pieces, the unit plan, the relevant course rules and data rows, and the questions for days 36 and 37. The exit calculations and drawings are correct. One FIRM remains in the fallback measurement activity, where the teacher demonstrates a point that students subsequently have to plot independently.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u03-1.md:160-165` | FIRM | content | The plan requires the teacher to demonstrate the coordinates of (6.2,19.5), even with good data. The fallback record then uses that identical pair for A. On this path, `s03-P36-4` asks students to plot all four readings independently after the teacher has already traced one of them. This breaks `lessons.txt` rule 46. | Keep (6.2,19.5) for the teaching contrast. Change fallback A to (6.6,20.7) cm in the plan, ledger and `d036.md:46`. Keep its T label. The replacement ratio is about 3.136, consistent with the investigation. |
| `docs/courses/math-grade-7/u03-1.md:48-52` | SOFT | key | The unit plan at `s03.md:154` explicitly requires estimating the rate using both pairs. The section prompt asks for both plotted pairs but leaves their joint use in the estimate implicit. The key requires it. | Replace “Make a graph estimating centimeters around per centimeter across” with “Use both pairs to estimate centimeters around per centimeter across. Show your estimate on a graph.” Carry that wording into `ticket-36.md:12` and `s03-X36`. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead:
- `ledger.csv:418`, case “Three fallback rim readings and one repeat”, change `A (6.2,19.5)` to `A (6.6,20.7)` in `note`.
- `items.csv:353`, `s03-X36`, apply the stem clarification above if taking the SOFT. Retain the existing key and update the item version.

For the layer above: none

For the layers below: Day 36 needs instruction on interpreting scatter and the size of a measurement error before independent practice. The fallback correction above also applies to day 36 and is counted only here.

Checked / not checked:
- Read every section piece, including the SVG drawing code, scales, axis labels, measurement outlines and response spaces.
- Checked the section's questions against the unit assessment reservations and the earlier practice cases.
- Verified the mapped sources [How Well Can You Measure?](https://im.kendallhunt.com/MS/teachers/2/3/1/preparation.html), [Exploring Circles](https://im.kendallhunt.com/MS/teachers/2/3/2/preparation.html), [Exploring Circumference](https://im.kendallhunt.com/MS/teachers/2/3/3/preparation.html) and [Applying Circumference](https://im.kendallhunt.com/MS/teachers/2/3/4/preparation.html).
- The unit's predicted errors A, G and I are identified as from memory in `errors.csv`. The mathematical conclusions in this report were independently calculated.
- Mechanical checks, timing and hand-off review were excluded by the assigned reader scope. No rendered pages were opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: pass)

I read the full section plan, all nine non-day pieces, the unit plan, the applicable course rules and the relevant ledger rows. The section preserves the intended progression from measurement to circumference applications. Its opener and record provide distinct follow-up problems, named receiving days and protected minutes for persistent errors. The section is ready for final read on the promises reviewed here. The day-level discrepancies are listed separately below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u03-1.md:66` | SOFT | handoff | The plan specifies more than ten of thirty. The unit plan at `s03.md:103`, opener at `opener.md:18` and both days use more than a third. These agree for thirty students but the fixed count is less clear for another enrollment. | Replace “If more than ten of thirty miss” with “If more than a third of the class miss, counting nearly and not yet together”. |

Counts: 0 FIRM, 1 SOFT

Data fixes for the lead: none

For the layer above: none

For the layers below:

- Day 36 requires four practice points where the section plan specifies three.
- Day 37 collects a numerical result without requiring students to show the promised reversed rule.
- The receiving pages for days 38 and 39 should explicitly carry the persistent-error instructions already printed on the section 3.1 record.

Checked / not checked:

- Checked the section’s daily commitments against `s03.md`, `days.csv`, the item and error records, materials, handbacks and applicable course rules.
- Checked all nine pieces, including the measurement figures, printed scales, exit masters, family note, opener and record.
- Traced H and I from exit 34, A from exit 35, G and I from exit 36 and A from exit 37 through their first and subsequent repair arrangements.
- Both verbose day-shape reports found zero engine departures. The section-only lesson check found zero piece failures.
- The full lesson check stopped because the sandbox had no usable temporary directory. The read-only section check ran without print rendering, and `frame.py check math-grade-7` returned zero failures.
- Limited this read to promises, mechanical checks and apparent safety conflicts. Independent timing and question-quality judgments belong to the other readers. No outside source verification was required for this assignment. The section identifies its predicted errors as coming from memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:3.1": {"courses/math-grade-7/u03-1/family.md": "b915ef493f77c69b", "courses/math-grade-7/u03-1/opener.md": "fd6e848f676ff20c", "courses/math-grade-7/u03-1/record.md": "19297d87367d2ebc", "courses/math-grade-7/u03-1/rims.md": "059ba4e3113628f3", "courses/math-grade-7/u03-1/spans.md": "0b5168988b71ef8e", "courses/math-grade-7/u03-1/squares.md": "1d32cdbb428c1687", "courses/math-grade-7/u03-1/ticket-34.md": "489e3c7bd5db8880", "courses/math-grade-7/u03-1/ticket-35.md": "f1eb68a34db9b30e", "courses/math-grade-7/u03-1/ticket-36.md": "0d9227df451cc666", "docs/courses/math-grade-7/u03-1.md": "8fc372ea075c6ac6"}} -->
