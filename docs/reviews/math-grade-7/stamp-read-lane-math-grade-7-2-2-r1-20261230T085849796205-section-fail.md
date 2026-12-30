STATUS: FAIL
Line: section math-grade-7 2.2

## Reader: clock (its own verdict: fail)

I read the complete section plan, all four section pieces, the unit plan, the applicable course rules and the relevant ledger rows. I traced the six days for one adult and 30 students, including the shorter lessons and the one-child versions. The section needs a revised repair schedule and enough independent work to occupy students while the teacher works with a group.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-2.md:100,122,139,163,187,210 | FIRM | timing | The plan assigns a five-minute common repair to a five-minute opening that already holds the return and retrieval. On days 17–20, 60 seconds for folders + 120 for retrieval + 300 for repair = 480 seconds against 300, before checking any answers. The shorter lessons retain the same opening. Unit plan s02.md:121 expressly preserves retrieval and takes the repair from parallel practice. | Keep the opening for the return, retrieval and initial check. On day 17 use the first five minutes of Teach for the common repair, as handbacks.csv:79 specifies. On days 18–20 replace five minutes of parallel practice with the largest group's repair. Specify which practice is replaced and give any other group its private cue. Preserve these arrangements on short days. |
| u02-2.md:142,166,189,213,264–269 | FIRM | one-adult | The independent assignments leave substantial gaps, especially for students outside the teacher's group. Day 18 gives 600 seconds to draw and label two reciprocal rates, then 300 to write their reverse equation. Day 19 gives 600 seconds for two divisions by 14 with an optional table. Day 20 gives 600 seconds for two products. Even allowing 60 seconds to draw headings, 60 per calculation and 60 to label and check leaves 600 − 240 = 360 seconds on days 19 and 20. Day 22 gives 600 seconds to complete two products and choose a conflicting number, then another 600 to verify them. Day 17 likewise gives eight minutes for three supplied substitutions after the initial equations. There is no next case for an early finisher. This breaks lessons.txt:45, which requires work throughout the group and independent period. | Add a second, independently checkable case for each teaching day and each day 22 retry route. Give the cases their own keyed rows. Have students outside the group start the second case when the first is checked. Name the extra case that returning students omit. On day 22 require a second deceptive record or reversed-unit example for students who finish their assigned retry early. Retain the final scale checks and change record. |
| u02-2.md:116,122,253–265 | SOFT | timing | The day 22 preparation estimate leaves four minutes after the stated five minutes of copying. Matching and filing three returned papers and marking one retry choice at even eight seconds per student takes 30 × 8 = 240 seconds. That leaves no margin for preparing the covered contrasts, prompts and folded cards. | Preassemble the numbered packets as part of day 21 marking, identify the retry choice then, and have folded scrap ready before day 22. Time the remaining setup and adjust the preparation estimate if needed. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead: In handbacks.csv rows 25–27, retain the opening return and private cue, remove the instruction to fit the common repair within retrieval, and add a five-minute `On your own` route for the largest need on the respective receiving day. Keep row 79's day 17 replacement. Add the additional practice cases to items.csv with their answers and checks when written.

For the layer above: none. The unit plan already permits replacing parallel practice for repairs at s02.md:121.

For the layers below: Days 17–20 need realistic opening and guided-check schedules. Days 18 and 20 need executable 40-minute cuts. Day 22 needs revised return, comparison and repair timings on both paths. See the days report.

Checked / not checked:
- Read u02-2.md, components.md, directions.md, opener.md and rule-retry.md in full, together with the unit record and applicable materials and handback rows.
- Checked the 50-minute schedule, shorter classroom versions, home versions, paper alternatives, preparation, marking and individual repair routes. No once-a-week version is specified.
- The course shape command ran successfully. Mechanical reports, question quality, keys and independent handoff findings were outside this reader's assigned scope.
- Timing estimates are desk simulations using the brief's allowances. No classroom trial, external source or memory-derived factual claim was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all four pieces, the unit plan, relevant course rules and data rows, and the six days. The assessment mathematics is sound, including the counter diagram. The section needs a fresh numerical retry on day 22. Three smaller issues concern conflicting retrieval numbers and repeated calculations.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-2.md:269`, `rule-retry.md:16-18` | FIRM | content | Both numerical retry choices reuse solved work. Day 14 already supplies 99 for nine groups of eleven (`d014.md:48-50`). Day 16 supplies 77 and 132 for seven and twelve groups of eleven (`d016.md:36-42`). The table retry therefore supplies the same starting pair and requests two previously solved outputs. The direction retry also repeats the 17-to-85 calculation available in `s02-P16-8` and previously required in `s01-P12-13`. Kit lesson 61 explicitly treats previously solved retry numbers as answers in hand. Covering earlier work does not make these new cases. | Use `(7,133)` with inputs 9 and 12. Expect 171 and 228, with any different output at 12 breaking the rule. Use 229 as the contrasting example. Keep 17 beads per ring but request 153 beads, giving nine rings. Update the corresponding challenge example, sheet, day and data together. |
| `u02-2.md:281` | SOFT | key | The section's day 17 retrieval says to triple 13 cm to 39 cm. The actual question, teacher check and ledger all use 16 cm and 48 cm. The plan gives a correct answer to a different question. | Replace “Triple a 13 cm line to 39 cm” with “Triple a 16 cm line to 48 cm.” |
| `u02-2.md:281,165`, `items.csv:159,161` | SOFT | content | The opening already establishes 9 and its reciprocal 1/9. Together then asks for the reciprocal of 9 again. Students still have to interpret seam and stitch units, but the numerical decision is available from the opening. The opening also uses `(7,63)`, the numerical pair reserved for exit 22. | Use `(4,32)` and `(9,72)` for the opening, giving `y = 8x` and `1/8`. Retain the nine-stitch case and the reserved dispenser exit. |
| `u02-2.md:213`, `items.csv:174,176` | SOFT | content | The independent table establishes `8 × 13 = 104` immediately before the scale question asks for `104 ÷ 8`. The preceding work supplies the complete numerical fact. Choosing its direction and drawing units still requires interpretation. | Use a 128 m wall at 8 m per cm. Expect 16 cm. Reveal that answer after attempts. |

Counts: 1 FIRM, 3 SOFT

**Data fixes for the lead**

- `items.csv`, `s02-P22-4` — Replace `(7,77)` with `(7,133)`. Change the answer to `y = 19x`, outputs 171 and 228, with any different output at 12 accepted. Set `compute` to `133/7|9*19|12*19` and `value` to `19|171|228`.
- `wrongs.csv`, `s02-P22-4`, error A — Replace `79 and 82` with `135 and 138`.
- `items.csv`, `s02-P22-5` — Replace 85 with 153 and five rings with nine rings. Set `compute` to `153/17` and `value` to `9`.
- `items.csv`, `s02-P22-6` — Update the illustrative record to `(7,133), (9,171), (12,229)`. Explain that 229 conflicts with 228. Set `compute` to `7*19|9*19|12*19` and `value` to `133|171|228`.
- `ledger.csv:295` — Change the case to “Nineteenfold continuation and seventeen beads per ring.”
- For the optional numerical changes, update `s02-P18-1` to `32/4|72/9|F(1;8)` with `8|8|1/8`, its wrong answer to “Reverse by 8,” and `s02-P20-7` to `128/8` with `16`, its wrong answer to `1,024 cm`. Update the corresponding descriptions in `ledger.csv:297`.

**For the layer above:** none. The unit plan permits fresh retry numbers while preserving the assigned mathematical work.

**For the layers below:** Apply the retry changes to `d022.md:57` and the optional retrieval changes to `d018.md:36` and `d020.md:52`. The separate day findings appear below.

**Checked / not checked**

- Checked question wording, numerical solutions, taught methods, alternative answers, student access to answers, assessment displays, and earlier practice cases.
- Read both copies of the counter SVG. Each has three closed bag outlines containing five separate counters apiece. Neither prints the numerical answer.
- Verified the teaching sources against [Lesson 4, Proportional Relationships and Equations](https://im.kendallhunt.com/MS/teachers/2/2/4/preparation.html), [Lesson 5, Two Equations for Each Relationship](https://im.kendallhunt.com/MS/teachers/2/2/5/preparation.html), [Lesson 6, Using Equations to Solve Problems](https://im.kendallhunt.com/MS/teachers/2/2/6/preparation.html), and [Lesson 7, Comparing Relationships with Tables](https://im.kendallhunt.com/MS/teachers/2/2/7/preparation.html). The numerical contexts are locally invented practice cases.
- The skipped-row and missing-unit misconceptions are identified as memory-based hypotheses in the unit error register. No finding relies on an unverified claim about their frequency.
- Mechanical checks, timing and handoffs were excluded by the assigned reader role. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all four pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining handoffs. The six days preserve their main mathematical goals and the assessment's nine components. The section is not ready for final read. Several promised repairs have no receiving slot, the shorter calendar loses required work, and the plan disagrees with the data about one retrieval task.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-2.md:139–142 | FIRM | handoff | Section 2.1 at `u02-1.md:74`, `d016.md:91–93` and `handbacks.csv:24,79` promise the conversion and cart repair in the first five minutes of Teach when many miss, followed by `s02-P16-7` for remaining B or H misses. The receiving plan substitutes a general discussion of labels. It loses both the old-slip repair and the reserved retry. | Restore the five-minute conversion and cart comparison in place of repeated bead sketches. In the first five minutes of independent work substitute the assigned B or H part of `s02-P16-7` for extra wheel sketches. Check it in minute five. Preserve both branches on shorter days and on `d017.md:36–52`. |
| u02-2.md:100,163–166,187–189,210–213 | FIRM | handoff | `s02.md:121` requires a five-to-ten-minute repair in the next teaching core when many miss. The section assigns it to the opening, already occupied by return and retrieval. Its independent groups do not cover the promised second attempts. For example, a student who still skips rows after exit 17 gets coefficient labels on day 18, and a student still reversing the cutter rate gets a gap comparison on day 20. `wrongs.csv:53–57` identifies the distinct misses. | Preserve the opening retrieval. Replace five minutes of parallel core work with the largest need. Give other misses their individual cue. Reserve one independent retry in the first five minutes of On your own, with separate instructions for A or C on day 18, B on day 19, and A or B on day 20. Name the check and what the retry replaces on each day. |
| u02-2.md:110,264–269 | FIRM | handoff | Exit 20 has a promised comparison and fresh attempt on day 22. The same ten minutes serve the assessment repair, with only one route allowed. A student who overclaimed on exit 20 and reversed the dispenser equation on day 21 cannot receive both. `handbacks.csv:29` reserves five minutes for the earlier slip, while `s02.md:130` requires the recorded assessment repair. | Separate the earlier slip's comparison and fresh attempt from the assessment repair. For different needs, give the earlier slip its own five-minute correction and fresh case during the opening portion of independent work, replacing parallel work. Preserve the assessment repair and its independent retry. State the route when the two needs coincide and when they differ. Match the ledger to the actual slots. |
| u02-2.md:104–108,264–269; rule-retry.md:16–18 | FIRM | handoff | The combined table route tests a possible continuation but never requires the A student to compare a fixed difference with a fixed ratio or the C student to compute every quotient. The direction retry asks for an equation and a count, without requiring the H student's missing rate label. Those repairs are specifically promised in field 4 and `errors.csv:11,13,18`. | Give the same table sheet separate A, C and F directions. A compares differences and quotients, C marks and tests every row, and F supplies a conflicting continuation. Require a labeled rate and one-unit pair for H, and a reverse-factor check for B. Check the assigned feature on day 22. Update the corresponding item rows and keys. |
| u02-2.md:142,166,189,213 | FIRM | content | `days.csv:18–21` allocates 45 major-work minutes each day. `s02.md:26` excludes openings from that count. Each planned core spends its final two independent minutes on an item coded only `7.G.A.1` in `items.csv:158,164,169,176`. That leaves at most 43 major minutes per day, 172 instead of 180 across the four days. `frame.md:19` requires an explicit major-code activity for connected geometry to count. | Retain the four scale checks and make each explicitly practice a grade 7 proportional constant or equation as well. Ask for and check the rate or rule behind the length result. Update the item wording, key and evidence mapping to support the allocation. |
| u02-2.md:134,158,182,205,289 | FIRM | lost | `scope-and-sequence.md:148` promises a 45-minute path with 3 minutes of retrieval, 32 of main work, 5 of synthesis and 5 of exit evidence. Dropping Partners alone on days 17–20 gives 5 + 35 + 0 + 5. There is no named synthesis or deferred work on this path. | Add the 45-minute path to field 10 and the four day pages. Name the three-minute retrieval, the 32-minute main task including scan and repair, the five-minute explanation and revision, and the intact exit. Identify which repeated work moves to a later opening. |
| u02-2.md:281 | FIRM | content | Day 17's length retrieval says 13 cm becomes 39 cm. `items.csv:152`, `ledger.csv:297` and `d017.md:36` use 16 cm and 48 cm. A teacher following the plan would check a different answer. | Change field 8 to “Triple a 16 cm line to 48 cm.” Keep the existing item and ledger values. |
| rule-retry.md:32 | FIRM | content | The sheet offers plotting as a verification method. `u02-2.md:265,293` specifies grouping or substitution and defers graph evidence to section 2.4. `d022.md:57` also specifies grouping or substitution. | Change the sheet heading to “My check by grouping or substitution.” |
| u02-2.md:275; d018.md:46,76 | SOFT | lost | The exact planned arrow question appears at home. The classroom asks students to point to what one counts, which preserves the idea but leaves the planned oral question implicit. | Put the planned question in Together on day 18, with one liter or one stitch as the expected response for the relevant example. |

Counts: **8 FIRM, 1 SOFT**

Data fixes for the lead:

- Preserve `handbacks.csv:24,79` and implement their existing day 17 promises. For rows 25–27, record the actual common-repair and independent-retry routing once revised.
- Revise `handbacks.csv:29` to name the separate day 22 slot for `s02-X20` when the assessment need differs.
- Revise `items.csv:182–183` (`s02-P22-4`, `s02-P22-5`) to require the assigned repaired feature and key it explicitly. Retain the IDs and raise the versions.
- Revise `s02-P17-8`, `s02-P18-6`, `s02-P19-5` and `s02-P20-7` to carry the explicit proportional work described above. Preserve the geometry practice.
- No data change for the 16 cm retrieval.

For the layer above: none. The section can meet the existing unit and course requirements.

For the layers below: Carry the section fixes through days 17–22. Additional day-specific faults are in the days report.

Checked / not checked:

- Read `u02-2.md`, `components.md`, `directions.md`, `opener.md`, `rule-retry.md`, the complete unit plan, relevant course rules, and the section's data rows.
- Checked the assessment ownership, displayed data, counts, score components, piece titles, material use, reserved cases, error routes, and adjoining section plans.
- Both `dayshape.py` reports returned zero engine faults. `frame.py check math-grade-7` returned zero failures.
- The filtered repository-wide lesson check did not finish during this read. The range-specific `lesson_course.py` check with print rendering disabled returned zero failures for the six days and four pieces.
- Checked source assignments against the repository's source rows. No outside source investigation was required for this handoff read. The C and H misconceptions are identified as memory-derived in `errors.csv:13,18`.
- Did not judge rendered appearance, independently solve every key, or conduct the separate one-adult timing read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:2.2": {"courses/math-grade-7/u02-2/components.md": "f19c0ca7bf0c5122", "courses/math-grade-7/u02-2/directions.md": "31f97da7bbaeaa6f", "courses/math-grade-7/u02-2/opener.md": "6a649476f84439d3", "courses/math-grade-7/u02-2/rule-retry.md": "3014b52f67d51f10", "docs/courses/math-grade-7/u02-2.md": "35a724357120d670"}} -->
