STATUS: FAIL
Line: days math-grade-6 96-99

I read days 96 through 99 in order, including their teacher, student and home text, item rows, pieces and adjoining hand-offs. All four days use the explicit engine in substance. The remaining day-level FIRM concerns the day 98 display, which combines answers that the lesson requires students to receive separately. The two faults originating in the section plan are counted there only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d098.md:36-38,52 | FIRM | key | The page promises independent retries for successive letters and directs the teacher to reveal assigned answers only after attempts. The generated Warm-up display groups P98-3, P98-10, P98-11 and P98-12 on one answer screen (`scripts/lesson.py:2927-2956,3037-3048,3078-3084`). For example, a student with A and B can see the answer and explanation for B while checking A, before attempting B in On your own. This breaks the same-question rule in AGENTS.md:110-113. | Separate the rectangle retrieval and each A, B and C retry into distinct conditional display groups. Begin each branch with its own “If” paragraph. Direct the teacher to skip unassigned answer screens and reveal only the completed route's answer. Verify that the projected sequence keeps later retries hidden. |
| d096.md:48 | SOFT | engine | The two numerical scans use 30 × 2 × 3 = 180 seconds. Modeling, labeling and confirmation use another 300 seconds, exactly filling eight minutes. P96-12 also asks how the equation describes the situation. Students write that explanation, but the teacher checks only the numbers. | During the two confirmation minutes, ask students to underline the part of each equation naming the whole. Check that feature while confirming the totals. |
| d097.md:74-79 | SOFT | ladder | The home route evaluates 6m and tests a list with no successful candidate. It omits the classroom's particularly useful positive example of an equation fixing one unknown before E97(b). Day 96 supplies earlier experience with a fixed unknown, so the prerequisite is present. | In the existing ten Teach minutes, revisit one solved ribbon equation from day 96 and contrast its fixed unknown with the three allowed inputs in P97-3. |
| d098.md:36-38 | SOFT | timing | The widespread repair assigns 2 + 2 + 1 = 5 minutes, then also calls for the rectangle retrieval and its confirmation. The plan intends that retrieval to be embedded, but its place inside the five minutes is unclear. | Give the rectangle substitution the first 30 seconds of the two correction minutes. Use the remaining 90 seconds for the marked row, two minutes for the independent retry and one for feedback. |
| d099.md:64; u06-1.md:153 | SOFT | other | The plan requests two blank work areas. The standard generated slip gives one ruled line after (a), then a shared tall box and line after (b). Both solutions can use the available space, but the separation promised to the teacher is unclear. | Prepare the half-sheet master with two distinct blank areas labeled (a) and (b), keeping the complete prompt and the independent variable definitions. |

Counts: 1 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 96 | 0 | 1 |
| 97 | 0 | 1 |
| 98 | 1 | 1 |
| 99 | 0 | 1 |

Data fixes for the lead: None additional. Apply the P98-12 change specified in the section report.

For the layer above: The section report identifies the day 96 scan budget and the repeated day 98 input. The unit plan's home-minute conflict is also recorded there.

Checked / not checked:

- **Engines.** I1 is visible in the ribbon partitions and subsequent mixed calculations or replacement repairs. I2 uses `Show: boards` with teacher actions at d096:48, d097:48, d098:48 and d099:50. I3 has scheduled blocks of 17, 18, 18 and 18 minutes against the 13-minute floor, with prior-exit groups and named independent work. I4 has individual five-minute exits and Tomorrow directions on every day.
- **Minutes.** Day 96 totals 5 + 10 + 8 + 17 + 5 + 5 = 50. Days 97 through 99 each total 5 + 10 + 7 + 18 + 5 + 5 = 50. Removing Partners yields 45 on each path. Day 97's guided rounds take 3 × (30 + 90 + 20) = 420 seconds. Day 98's guided check takes 60 + 150 + 150 + 60 = 420 seconds. Day 99's takes 30 + 150 + 30 + 30 + 150 + 30 = 420 seconds. The day 98 partner reading takes 30 × 5 = 150 seconds within 180 seconds of simultaneous comparison and revision.
- **Day 96, E96.** The tape structure is taught at lines 36 and 46-48, then independently applied at 52-54. Decimal subtraction was modeled at d082:52. The ribbon, clips, sticks, returned algorithm materials and student page do not supply the tank solution.
- **Day 97, E97(a).** Lines 40-48 teach substitution, truth and strict comparison. Lines 54-58 cover rejection and an empty candidate result. The supplied trials and Worked contrasts do not give the exit's three substitution rows.
- **Day 97, E97(b).** Lines 40-42 distinguish allowed expression inputs from the unknown in an equation. The student frame and earlier examples use different cases. Notes are put away at line 62.
- **Day 98, E98.** Lines 42-44 teach weight meanings, matched removals and written operations. Lines 48 and 54 connect solving to checking. The untouched hanger contains the correct givens and no solution marks. The detected answer exposure concerns the earlier repair, not E98.
- **Day 99, E99(a).** Lines 42 and 56 rehearse equal subtraction and a fractional missing part. Day 96 lines 46-54 establish variable definitions and story equations. Neither Equation rows nor the displayed examples give the exit's seventh-based solution.
- **Day 99, E99(b).** Day 98 lines 44-54 and day 99 lines 44-60 teach fractional scaling, equal division, decimal calculation and substitution. The supplied tape, retry and multiplication check use different quantities. Neither length answer is supplied.
- **Hand-offs.** Checked d095:116 into d096:34,40,54, the four Tomorrow sections, the E97 multi-letter routes and d100:34-36,50. Day 117's planned priority retry exists in the unit and section plans. Its lesson page remains unwritten, so receipt there cannot yet be verified.
- **Reading and delivery.** The four student-page counts are 188, 98, 173 and 151 words. Conservative totals including applicable slips, displayed pieces, assigned repair material and returned questions remain below 400. Home blocks take 40, 40, 40 and 35 minutes. No physical equipment hazard or personal disclosure requirement was found.
- **Mechanical checks.** Both dayshape reports passed. The ordinary lesson check encountered the temporary-directory restriction. The printing-disabled rerun reported zero failures on every named day and piece. `frame.py check math-grade-6` passed. The notes about day 117 and kit number 21 are informational. No rendered pages, classroom trial or separate blind key read were performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:96": {"courses/math-grade-6/u06-1/d096.md": "b449d78ac2af4c7d"}, "day:math-grade-6:97": {"courses/math-grade-6/u06-1/d097.md": "6b90d180022cf651"}, "day:math-grade-6:98": {"courses/math-grade-6/u06-1/d098.md": "1bc501bd763e8e16"}, "day:math-grade-6:99": {"courses/math-grade-6/u06-1/d099.md": "6225804c28f78d68"}} -->
