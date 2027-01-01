STATUS: FAIL
Line: section math-grade-6 8.2

## Reader: clock (its own verdict: pass)

I read the section plan, all four pieces, the unit plan, the relevant course rules and the supporting data. The section has workable 50-minute and 45-minute allocations for one adult and 30 students, provided the teacher uses compact responses and keeps students moving into the main task during repairs. The detailed day instructions introduce timing faults that need correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u08-2.md:47,64-65,84-86` | SOFT | timing | The plan calls for scanning every response without distinguishing a single visible mark from several written numbers. On 145, even treating the three counts as one ordered written response costs 30 × 5 = 150 seconds. Three separate glances cost 30 × 3 × 3 = 270 seconds, leaving only 30 seconds of Teach for the demonstration, student answers and correction. | Specify one large ordered row for the three counts, allow 150 seconds to inspect it, and have students independently annotate the three scale readings during the scan. Specify a single visible check mark for each warm-up scan after students have worked the calculation. |
| `courses/math-grade-6/u08-2/display-146.md:8-14` | SOFT | other | The display master contains one histogram. The day calls for 15 sheets of paired half slips with a histogram on each reverse. Ordinary copying of the single master onto each reverse supplies 15 graphs for 30 tickets. The required two-copy reverse is feasible but implicit. | Supply a reverse master with two identical displays aligned to the two half slips, or specify two copies of the display per reverse in the print directions before cutting. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead: none.

For the layer above: none. The unit and course budgets can accommodate the work with revised procedures.

For the layers below: Both days need realistic opening scans, sustained independent work during coaching and separate time for unresolved earlier retries. Day 145 also needs fuller independent construction and synthesis work. See the days report.

Checked / not checked:
- Read the complete section plan, opener, Grouping grid, Histogram cards and Display 146.
- Checked the unit's timing requirements, relevant CSV rows, course defaults, lesson rules and the output of `dayshape.py shape`. The explicit engine requires at least 13 independent minutes.
- Checked the full and short allocations, paper quantities, repair responsibilities, preparation and marking estimates. No once-a-week route is specified.
- Mechanical reports, independent question and key review, and review of promises beyond their scheduling were outside this reader's assignment. No rendered pages or classroom trials were used.
- No outside sources were required for this timing review. The timing estimates use the brief's allowances and the supplied tasks.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all four pieces, the unit plan, the relevant course rules and data rows, and both days. The mathematics of both exit displays is sound. Three FIRM findings concern answers available before students attempt the corresponding questions. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `group.md:25-29`, `u08-2.md:67` | FIRM | key | P145-8 asks students to tally all three bins. The lower grid already shows the first bin's correct height of 2. Covering that graph until students finish tallying leaves the answer on the sheet they hold. This breaks `lessons.txt:63`, rule 38. The same graph appears in `d145.md:163`. | Remove the completed first bar from both copies. Retain the printed axes, scale and bin guides as the partial grid. Have students draw all three bars from their tallies and check against a teacher-held graph afterward. Update P145-9 accordingly. |
| `histograms.md:12-22`, `u08-2.md:85` | FIRM | key | P146-3 asks for a sketch of A from the table. The completed histogram immediately below the fold gives the exact drawing, including all four heights and boundaries. The fold violates `lessons.txt:63`, rule 38, and defeats the withdrawal of supplied construction bars in `s08.md:22`. The same answer appears in `d146.md:156`. | Give the table without the completed A graph. Have students retain their own sketch as card A. Keep a correct copy with the teacher for checking after everyone draws. Supply B and C for the subsequent reading tasks. Change the fold directions and the corresponding home directions. |
| `u08-2.md:85-86` | FIRM | key | The plan teaches why reflection about 30 pairs A's bars before asking students to sort A and B by that very property. P146-5 requires the outside and inside matches for A. `d146.md:38` explicitly traces both matches before the question at line 42. This breaks `lessons.txt:58`, rule 29. | Demonstrate reflection on a separate four-bin example, such as boundaries 40, 45, 50, 55, 60 and heights 3, 4, 4, 3. Reserve A and B for the sort. Trace their actual pairs and name their shapes only after students mark their evidence. Make the same change at home. |

Counts: 3 FIRM, 0 SOFT

Data fixes for the lead:

- `items.csv:1770`, `s08-P145-9`. Change `stem` to “Draw all three bars on the lower grid from your tallies. Label the width axis.” Change `answer`, `steps` and the meeting sample to require adjoining heights 2, 2, 1 and a paper-width axis in centimeters.
- `items.csv:1777`, `s08-P146-3`. Change `stem` to “Sketch histogram A from the table. Label the width and frequency axes.” Remove the reference to the fold.
- `materials.csv:338`, Histogram cards. Specify the table for A, student-drawn A, supplied B and C, and the teacher-held check copy.
- Retain the item IDs and raise the affected versions.

For the layer above: none

For the layers below: Apply the three fixes above to the duplicated student graphs and corresponding teacher and home directions. Additional day-level findings follow in the days report.

Checked / not checked:

- Checked section questions, exit reservations, mathematical evidence, the supplied and embedded SVG drawings, and the relevant item, error, material and ledger rows.
- Verified the mathematical source sequence against `source-map.csv:130-132` and [Interpreting Histograms](https://im.kendallhunt.com/MS/teachers/1/8/6/preparation.html), [Using Histograms to Answer Statistical Questions](https://im.kendallhunt.com/MS/teachers/1/8/7/preparation.html) and [Describing Distributions on Histograms](https://im.kendallhunt.com/MS/teachers/1/8/8/preparation.html).
- The numerical situations are invented practice data, recorded in `ledger.csv:1785-1791`. The error predictions are marked as from memory in `errors.csv:120-121,133`. No finding rests on an additional memory-based factual claim.
- Checked the course engine shape for context. Mechanical gates, timing and handoffs were outside this reader's assignment. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all four pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining sections' handoffs. The regular sequence preserves the histogram goals and both exit questions. Three promises remain unresolved, including a repair explicitly reserved by the preceding section and the course's compressed-calendar route. The section needs fixes before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-2.md:49,66-67 | FIRM | handoff | `u08-1.md:124`, `d144.md:93` and `handbacks.csv:172` reserve two minutes of day 145 Together for older starred work, separately from the five-minute E144 repair. The receiving plan reserves no such time. The receiving day substitutes the older retry for E144. | In day 145 Together, replace two minutes of repeated axis tracing for students with stars. Give one minute to increase each retry reading by 10 centimeters and redo the marked step, then one to check the shifted labels. Preserve the five solo minutes for E144. Carry this through to the day page and its home directions. |
| u08-2.md:51,64-69,84-89 | FIRM | lost | `scope-and-sequence.md:147,160,162` explicitly folds day 146 into day 145 in a year ten meetings short. Students must describe shape and gaps on the histogram they constructed. The plan provides two separate days and a five-minute reduction on each. Neither route implements that fold or explains where the description evidence and its repair go. | Add a compressed-calendar route to day 145 and its day page. Name the construction, the description of shape and gaps using day 144 language, the omitted repeat, the retained exit evidence and the papers passed to day 147. Give the combined 50- and 45-minute allocations. Specify how day 147 receives both kinds of need without assigning two repairs to one student in one slot. |
| display-146.md:8-14 | FIRM | handoff | `d146.md:18,62` requires Display 146 on the reverse of each of 30 half slips. The exit generator prints two fronts per sheet (`lesson.py:2726-2728`), but this separate blank piece contains one graph, and the blank-piece generator prints its body once (`lesson.py:3722-3727`). Following the stated duplex instructions gives 15 graphs for 30 tickets. | Supply a reverse master with two complete copies of Display 146 aligned to the two half slips. Specify 15 duplex sheets and the cut, and give the home route a single usable graph. Keep the exit data unchanged. |
| u08-2.md:66,85,87 | SOFT | content | The plan refers to band widths and a shortest band. `group.md:16`, `histograms.md:12,20,24,28` and the corresponding day pages use paper widths. The measurements and counts agree, but the object changes name. | Use “paper widths” and “narrowest paper” consistently in the plan, pieces and matching ledger description. |
| opener.md:14 | SOFT | handoff | The opener names the three practice sheets but omits the separate Display 146 from its set-out list. The day header does name it. | Add Display 146 to the set-out list and specify that it remains hidden until the exit. |

Counts: 3 FIRM, 2 SOFT.

Data fixes for the lead: Keep `handbacks.csv:172` as written. Its separate two-minute follow-up is the promise to restore. If the paper-width wording is standardized, change `ledger.csv:1786` from “Band widths at eighteen” to “Paper widths at eighteen” and update the corresponding references. Preserve the full-calendar `days.csv` rows.

For the layer above: `s08.md:183,232` and `u08-2.md:47` require the invented-data label on printed cards. `LESSON-DAY.md:235-239` explicitly removes that label from student print in every math grade. Clarify the unit requirement to retain the label in source files and teacher materials while following the existing student-print rule. The section source files carry the labels.

For the layers below: Restore the incoming starred work and compressed-calendar route on day 145. Correct the day 146 exit master and handout instructions. The separate day findings below cover the remaining repair collisions, written work, supports and home directions.

Checked / not checked:

- Read `u08-2.md`, `group.md`, `histograms.md`, `display-146.md` and `opener.md` in full.
- Compared the unit's goals, reserved exits, error register, retrieval, materials, source mapping and adjacent handoffs with the section. Both exit stems match `items.csv:1670-1671` exactly.
- Both requested `dayshape.py` reports returned zero off-engine plans and days. The section-only lesson check without rendering returned zero failures for all four pieces.
- The requested filtered `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. `frame.py check math-grade-6` returned zero failures. Printed pagination was not verified.
- Reviewed promises and factual agreement of the supplied displays. Separate pacing, blind question solving and visual-quality reviews were outside this assignment. No external research was required. Error predictions are identified as from memory in the plan.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:8.2": {"courses/math-grade-6/u08-2/display-146.md": "de07f198f7aaede8", "courses/math-grade-6/u08-2/group.md": "407dd128c694756c", "courses/math-grade-6/u08-2/histograms.md": "4a7f391e4bdafd2a", "courses/math-grade-6/u08-2/opener.md": "a4ffdd2a64286aac", "docs/courses/math-grade-6/u08-2.md": "e2ab0215c1002a0f"}} -->
