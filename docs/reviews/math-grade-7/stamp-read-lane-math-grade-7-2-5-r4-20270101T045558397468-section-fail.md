STATUS: FAIL
Line: section math-grade-7 2.5

## Reader: clock (its own verdict: fail)

I read the complete section plan, all nine non-day pieces, the unit plan, relevant course rules and ledger rows, and the day 31 schedule. The section needs one timing correction before final read. Students who have already mastered the ribbon work have too little assigned practice during the five-minute repair period.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-7/u02-5.md:124,192,278 | FIRM | one-adult | On day 31, students without a repair have five minutes to add four sixes and four eights and compare the results with the already completed row. Allow 30 seconds to set up, 30 seconds per sum and 30 seconds per comparison. That is 30 + 60 + 60 = 150 seconds, leaving 150 of 300 seconds without work. Starting the two plots early under line 124 moves the gap into the following plotting period. The 40-minute route and home route retain the same five-minute assignment. This breaks lessons.txt rules 25 and 59. | Keep the five-minute repair intact. Give students without a repair two minutes for the sums and checks, then three minutes to find and verify different running times with equal totals using the existing s02-P31-8. Put the task before the plotting signal on the day and home pages. Keep s02-P31-3 for the following plotting period. |

Counts: 1 FIRM, 0 SOFT

Data fixes for the lead: Change the `practice` cell of `items.csv` row `s02-P31-8` from `Extension` to `On your own` if adopting the proposed fix. Retain its existing stem, answer and computation.

For the layer above: none

For the layers below: Correct the day 31 warm-up timing and the provision for a scribe during the equation scan. Clarify the single-screen repair procedure and the preparation of reusable response sheets. See the days report.

Checked / not checked:
- Read the section plan, opener, Bands and travel, School cleaning plans, all three graph sheets, Linked representations, Private feedback and Evidence retry.
- Checked day 31's full and shortened allocations, repair branches, preparation, marking and paper requirements against the unit plan and relevant CSV rows.
- The course runs five meetings weekly. No separate once-a-week route applies.
- Ran the informational `dayshape.py shape` command. Mechanical gates and question-quality review were excluded by the assigned reader split.
- Timing estimates are desk estimates for 30 students, not observed classroom measurements. No outside sources or prior review findings were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all nine supporting pieces, the unit plan and the relevant course records. The water comparison and exit mathematics are sound. One independent practice task repeats the guided example with its answers already available.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u02-5.md:191-192` | FIRM | content | Together establishes the four-minute totals of 24 and 32 liters. Students without ribbon repair then spend their first five independent minutes comparing those same flows by repeated addition against the completed row. The quantities, duration and answers are unchanged. This breaks `lessons.txt:60`, rule 46, requiring a new independent case. The repetition carries into `d031.md:55,92`. | Keep the guided four-minute row. Give students without repair a seven-minute comparison by repeated addition, followed by verification with both equations. Expect 42 and 56 liters, a difference of 14 liters. Retain the ten-minute predictions for everyone. Change the classroom and home directions together. |

Counts: 1 FIRM, 0 SOFT

Data fixes for the lead: Add `s02-P31-12` to `items.csv` as Day 31 practice, On your own, `7.RP.A.2c`, `m7-proportional-equations`. Stem “Invented for practice. Compare both plans after seven minutes by repeated addition. Check each total with its equation. How much less water does one plan use?” Answer “P uses 42 liters and Q uses 56 liters. P uses 14 fewer liters.” Compute `6*7|8*7|56-42`, value `42|56|14`. Add a corresponding `wrongs.csv` row with shown “24 and 32 liters”, error `x`, note “Reuses the four-minute totals instead of evaluating at seven minutes.”

For the layer above: none

For the layers below: Apply the repeated-practice correction to `d031.md:55,92` and its student page. The separate partner-question finding appears in the days report.

Checked / not checked:
- Checked the reserved exit against `s02.md:200`, the section key, the supplied records and the SVG drawing code.
- Verified `sources.csv:28` and `source-map.csv:29` against [Using Water Efficiently, lesson preparation](https://im.kendallhunt.com/MS/teachers/2/2/15/preparation.html). The source supports analyzing water use through proportional models and stated assumptions. The school cleaning data are original practice cases.
- No verdict rests on memory. Timing, handoffs and mechanical checks were excluded by the assigned question-only scope.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the full section plan, all nine non-day pieces, the unit plan and the relevant course rules and ledger rows. The section preserves the assessment materials, exit cases and repair sequence. One unit-plan promise is missing from day 31’s design. The printed recommendation also needs a small wording correction.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-5.md:191-192` | FIRM | lost | `s02.md:236` explicitly assigns model choice to students. The section prescribes the table, equations, repeated addition and coordinate plots without giving students a decision about which model to use. The written recommendation provides no such choice either. | Keep the required constructions. In the six-minute recommendation, have students choose which of their table, equations or plots best supports their comparison and use it as evidence. Carry that direction into the day and home versions. |
| `cleaning.md:25` | SOFT | content | The sheet repeats the opening question of `items.csv:312` but omits “Use your predictions.” The full direction survives on the student page at `d031.md:139`, so the task remains available. | Add “Use your predictions.” to the sheet’s question, matching `s02-P31-4`. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead: none.

For the layer above: none.

For the layers below: Carry the model-choice correction into day 31. The separate written-feedback finding is in the days report.

Checked / not checked:
- Checked the section’s daily promises, supplied representations, question references, assessment ownership, paper returns, repair routes and shorter versions against the unit plan and relevant CSV rows.
- Both `dayshape.py` reports showed zero engine faults. The full `lesson.py check` stopped because the sandbox had no writable temporary directory. The course-specific check without browser printing reported zero failures across the four days and nine pieces. `frame.py check math-grade-7` reported zero failures.
- Verified the day 34 handoff against `u03-1.md:101-103` and `handbacks.csv:45-46`. Its receiving day page is not written yet.
- Checked source and credit agreement against the repository records. No outside source verification or memory-based factual judgment was needed for this assigned read.
- Did not independently assess timing feasibility, solve every question or inspect rendered print pages.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:2.5": {"courses/math-grade-7/u02-5/bands.md": "93fee506907c1ff3", "courses/math-grade-7/u02-5/cleaning.md": "383f5a81fe3de78f", "courses/math-grade-7/u02-5/components.md": "f2a7ac3992b4a562", "courses/math-grade-7/u02-5/evidence-retry.md": "0e3c2d2f330c20d6", "courses/math-grade-7/u02-5/graph-30.md": "4a9ead91727452a0", "courses/math-grade-7/u02-5/graph-31.md": "9b23d6a9726f57e8", "courses/math-grade-7/u02-5/graph-33.md": "17006692a525a556", "courses/math-grade-7/u02-5/linked.md": "6ff20de4e4ce3e3c", "courses/math-grade-7/u02-5/opener.md": "ab5e4376f43927ae", "docs/courses/math-grade-7/u02-5.md": "aa7c33371303caae"}} -->
