STATUS: FAIL  
Line: days math-grade-7 41-44

I read days 41 through 44 in order, including their teacher, student, home and alternate schedules, expanded item stems, keys, pieces, materials, incoming repairs and outgoing handoffs. The scored questions have identifiable teaching precedents and fresh cases. The two Application days each allocate four minutes to the five minutes of grade 7 proportional retrieval recorded above them. Day 44 also inherits the section's short-day and retry defects, counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d041.md:34-36` | FIRM | lost | `days.csv:42` and `s03.md:141` allocate five opening minutes to grade 7 proportional reasoning. The page assigns 60 seconds to yesterday's circle repair, then 120 + 90 + 30 = 240 seconds to the proportional table. The first minute retrieves geometry. Only four qualifying minutes remain. The course's time accounting requires the named allocation to be preserved (`scope-and-sequence.md:140`). | Return the slip in its prepared folder during minute one. Have students use the two arc chains to record total arcs and arcs on one edge as a proportional table, including the constant one half. Keep the existing 120-second multiplier problem, 90-second scan and 30-second confirmation. Add the first-minute proportional prompt to the item data. Preserve the separate five-minute repair. |
| `d042.md:34-36` | FIRM | lost | `days.csv:43` and `s03.md:142` likewise reserve five opening minutes for proportional reasoning. Reading the cue and marking a square unit takes 60 seconds. The rate task, scan and confirmation occupy 120 + 90 + 30 = 240 seconds. A square-unit label alone does not supply the missing minute of grade 7 proportional work. | During the opening minute, have students mark the square unit on the returned work and complete a short proportional rule for coverage by identical tiles, for example 2 cm² per tile, 3 tiles covering 6 cm² and 5 covering 10 cm². Require the multiplier. Keep the existing rate task and scan. Add the tile prompt to the item data. |
| `d041.md:48-56` | SOFT | engine | The full-class repair route clearly protects ten uninterrupted minutes alone and a 90-second fresh repair attempt. The final five minutes mix checking, teacher questions, estimates and rounding without specifying how much remains individual. The 13-minute floor is plausible but difficult to establish on that route. | Reserve the first three synthesis minutes for individual estimates, comparison and rounding before revealing answers. Use the final two minutes to discuss the change in coverage, precision and usefulness of estimates. This explicitly protects at least 13 independent minutes after repair. |
| `d042.md:54-56,120` | SOFT | content | The plan at `u03-3.md:177` calls for marking the thousandths in the product of 3.14 and 6.25. The actual repair supplies 19.625 directly and asks for rounding. The targeted rounding skill survives, but the planned connection to the area calculation is missing. | Show `3.14 × 6.25 = 19.625` on the rounding repair, ask students to mark the thousandths digit and retain the halfway-up instruction. Keep 19.63 as the check. |
| `d043.md:41-43` | SOFT | other | The first sheet is exchanged at the end of E2, then the final instruction says to collect both sheets. The intended custody is recoverable, but a substitute could keep the first sheet available during the derivation. | Say “Collect sheet one before giving sheet two. At the end collect sheet two and all scratch work, then match the sheets by folder number.” |
| `d044.md:43-48` | SOFT | one-adult | The page names the individual rows but leaves the four-group organization to the plan. The opener says to use four groups without listing their membership. A teacher working from the day and opener has to reconstruct the grouping. | Print the four groups on the opener or day page. Group A/G together, B/C/D together, E/F/Rule together, and H/I/Extension together. Preserve one assigned row per student and teacher support for the largest need. |

Counts: 2 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 41 | 1 | 1 |
| 42 | 1 | 1 |
| 43 | 0 | 1 |
| 44 | 0 | 1 |

The two day 44 defects originating in the section plan and repair piece are counted only in the section report. Day 44 requires those corrections before a passing reread.

Data fixes for the lead:

- `items.csv`, add `s03-P41-13`, day 41, section 3.3, practice, Warm-up, `7.RP.A.2b`, `m7-proportional-tables`. Ask for the arc counts on one edge for alternating strips of 8 and 10 sectors and the constant relating each count to the total. Key 4, 5 and one half. Add a wrong row for reporting 2 as the multiplier from total arcs to one edge, error G.
- `items.csv`, add `s03-P42-12`, day 42, section 3.3, practice, Warm-up, `7.RP.A.2c`, `m7-proportional-equations`. Ask for the rule and coverage of three and five tiles at 2 cm² per tile. Key `A = 2n`, 6 cm² and 10 cm². Add a wrong row for using linear units, error C.
- Record both added retrieval cases in the course ledger and reference their IDs on the corresponding pages. Retain the five-minute opening and existing `days.csv` allocations.
- `items.csv`, `s03-P42-5`, optionally restore the displayed product and digit-marking direction as described above. Retain the existing computation and answer and raise the version if changed.

For the layer above: none beyond the section findings already reported.

Checked / not checked:

- **Mechanical checks.** Both requested `dayshape.py report` commands returned zero engine findings. `frame.py check math-grade-7` returned zero failures. The filtered `lesson.py check` stopped because no writable temporary directory was available. Direct calls to its nonprinting day and additional gate checks returned notes only for the four days.
- **Engines.** Days 41 and 42 follow the explicit sequence. Each has a visible attempt, a 30 × 3-second scan and a stated teacher response before release. Day 43 uses the Check exception. Day 44's full version has the assignment-card check. The shortened version needs the section correction.
- **Day 41 timing.** Opening 60 + 120 + 90 + 30 = 300 seconds. Together 2 + 3 + 5 + 5 = 15 minutes. Repair 45 + 90 + 15 + 120 + 30 = 300 seconds, including 30 × 4 seconds for the scan. Independent block 5 + 10 + 5 = 20 minutes. Partners 1 + 1 + 2 + 1 = 5 minutes for all 15 simultaneous pairs. Exit allows 270 seconds before the 30-second collection. Total 50 minutes.
- **Day 42 timing.** Opening 300 seconds. Together 5 + 5 + 3 + 2 = 15 minutes, including the persistent retry. The two 90-second scans sit inside distinct five-minute activities. Independent work 5 + 5 + 10 = 20 minutes, including the two-minute recheck. Partners and exit each take five. Total 50 minutes.
- **Short Application days.** Both schedules total 3 + 32 + 5 + 5 = 45 minutes. The main block includes one return minute, one diagram minute, 15 Together minutes and 15 independent minutes. The separate five-minute synthesis preserves the remainder of the independent block. Partners drops on both days.
- **Day 43 timing.** Opening 60 + 10 + 80 + 90 + 60 = 300 seconds. Assessment 8 + 14 + 18 = 40 minutes with exchange and collection included. Reflection takes five minutes. The short day drops reflection. The nine responses receive 30 × (30 + 60 + 90) seconds = 90 minutes of marking in three batches.
- **Day 44 timing.** Opening 60 + 90 + 90 + 60 = 300 seconds. Comparison 120 + 30 × 5 + 30 = 300 seconds. Repair 2 + 2 + 1 + 4 + 1 = 10 minutes. Retry 5 + 5 + 5 + 4 + 1 = 20 minutes, including the 30 × 10-second scan. Change and exit take five each. Full total 50 minutes. Dropping comparison gives 45 minutes but removes I2 as reported above.
- **Preparation and marking.** Teaching and response pages allocate 6 + 3 = 9 preparation minutes. Assessment preparation allows 6 + 1 + 3 = 10. Ordinary marking allocates 30 × 20 seconds = 10 minutes including cues and filing. These are planned allowances, not observed classroom timings.
- **Reading and paper.** The nonprinting checks counted teacher prose at 743, 748, 496 and 745 words and student pages at 215, 242, 232 and 89 words. I also checked the added sheets, assigned repair rows and exits. The assigned routes fit the 400-word cap. Reading the entire repair sheet would exceed it, but the directions specify one row. Home schedules total 35, 35, 50 and 40 minutes respectively, with the assessment exception applied.
- **Handoffs.** Checked the day 40 Tomorrow line, section 3.2 opener, private circle record and `handbacks.csv:107-121`. The X39-C and X40-A/E/F follow-ups have reserved times. X41 has its next-day return, repair and B/C recheck. X42 is returned before assessment with displaced needs preserved. Day 45 and day 46 pages are unwritten, so receipt of X44 and later action on unresolved needs cannot yet be verified.
- **Safety and access.** The work uses paper models and supplied scenarios. No personal financial or family disclosure is required. The blank disk and separate sector are consistent with the assessment task. Physical print fit, classroom execution and actual preparation speed were not tested.

**Question-by-question teaching and answer check**

| Item | Where taught | Where I looked for its answer and what I found |
|---|---|---|
| `s03-X41` | `d041.md:40-44,50-56`, exact area, unchanged radius, fractional coverage, approximation and rounding. | Checked Area sketches, student prompts, spoken checks, repairs, partner comparison and returned X40. The 12.5 cm panel and its whole and half results are fresh. The key gives 156.25π cm², 78.125π cm² and approximately 245.31 cm². |
| `s03-X42` | `d042.md:40-48,56-64`, tracing, shading, calculations and unit reasons. | Checked Design choices, the two posted reasons, teacher examples, partner task and returned X41. The fountain's proposed calculations are deliberately swapped. Students must correct the assignments and explain both measures. The worked fountain correction is absent. |
| `s03-E1a` | `d037.md:42`, substitution of twice the radius into the circumference rule. | Checked the opening retrieval, packet front and covered classroom materials. The recalled circumference rule is absent from the supplied prompts. |
| `s03-E1b` | `d040.md:59-65` and `d041.md:40-42`, deriving and applying the area rule. | Checked the same assessment materials. No area formula is supplied. |
| `s03-E1c` | `d035.md:41,59` and `d037.md:42`, two opposite radii forming a diameter. | The packet supplies 6.5 cm, leaving the doubling and 13 cm answer to the student. |
| `s03-E1d` | `d037.md:42,52-56`, exact circumference and radius substitution. | The student may use their own preceding answers. No supplied work gives 13π cm. |
| `s03-E1e` | `d040.md:63-65` and `d041.md:40-50`, exact area from a radius. | The preceding student work supplies no authoritative answer. The fresh result is 42.25π cm². |
| `s03-E2a` | `d037.md:42,56` and `d042.md:40-48,58-60`, edge calculation, approximation and length units. | Checked sheet one's reverse and the earlier public-space examples. The 15 m display is fresh. The key gives 15π m and approximately 47.1 m with a length explanation. |
| `s03-E2b` | `d041.md:44-56` and `d042.md:56-60`, halving a diameter, squaring radius, estimating and choosing square units. | The cord prompt establishes the common display but does not supply its covering. The key gives 56.25π m² and approximately 176.625 m². |
| `s03-E3a` | `d040.md:41-49,59-63`, equal pieces, alternating arrangement and approaching dimensions. | Checked the drawing sheet, optional `disk.md`, earlier tracings and assessment directions. The disk has no divisions or dimension labels. The student must supply both views and the approaching 8.5π and 8.5 unit dimensions. |
| `s03-E3b` | `d040.md:45-49,59-63` and `d041.md:40`, preservation, improving approximation and generalization. | The prompt requests the argument without supplying its conclusion or reasoning. Earlier models and papers are put away. |
| `s03-P43-2` | `d040.md:59-63` and the student's completed day 43 work. | The private reflection follows collection. No suggested evidence is supplied to students and the response is unscored. |
| `s03-X44` | `d040.md:59-63`, `d041.md:40-42` and `d044.md:52-62`, connecting the two dimensions and diagnosing circumference used for area. | Checked the returned packet, Compare and Retry rows, opener display, teacher summary and change record. The radius-16 rug is fresh and prior materials close. Correct area is 256π cm², with base approaching 16π cm and height approaching 16 cm. |

The source checks are linked in the section report. No independent factual claim in this assessment review rests on memory. The findings about feasibility are judgments from the written schedules and stated class size.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-7:41": {"courses/math-grade-7/u03-3/d041.md": "37f5abf3fd68c0dc"}, "day:math-grade-7:42": {"courses/math-grade-7/u03-3/d042.md": "e4ed2f5ad18cdae3"}, "day:math-grade-7:43": {"courses/math-grade-7/u03-3/d043.md": "39e4b12c9f59155d"}, "day:math-grade-7:44": {"courses/math-grade-7/u03-3/d044.md": "9b45b8212a3a034f"}} -->
