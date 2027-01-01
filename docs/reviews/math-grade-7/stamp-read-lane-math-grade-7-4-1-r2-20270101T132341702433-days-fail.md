STATUS: FAIL
Line: days math-grade-7 47-50

I read days 47 through 50 in order, including their teacher, student and home instructions, expanded question rows, exits, keys and incoming and outgoing handoffs. All four lessons address their recorded goals. The openings, principal independent blocks and exits have workable arithmetic on both schedules. Day 49 has one substantive engine fault. I found no incorrect exit calculation or same-question answer supplied before an exit.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d049.md:42-46` | FIRM | engine | The teacher gives four minutes **alone** to calculate both rates, multiply them and explain their units, then models the result. The first `Show: boards` follows this independent assignment. This breaks I2 in `ENGINES.md:53` and the explicit engine's guided-before-independent order. The later scan cannot check readiness before the earlier release. | Keep the ten-minute Teach and five-minute Together allocations. Make the second five Teach minutes guided work on `s04-P49-7`. Have everyone identify the two divisors, calculate one direction at a time with teacher prompts, and explain the product together after attempting it. Keep the existing Together scan before releasing students to independent work. |
| `d047.md:52-54`, `items.csv:579` | SOFT | key | `s04-P47-5` follows the doubling task and asks for the rectangle's remaining dimension without specifying which copy. The key gives 4/5 m for the original. The doubled copy gives 8/5 m by the same valid reasoning. | Specify “the original rectangle” in the question and teacher directions, or accept both dimensions when the student identifies the copy and shows matching arithmetic. |
| `d048.md:46,107-117` | SOFT | content | After the liquid retry, `s04-P48-3` says only “Triple both side lengths.” Returning students have just worked with liters and skipped the separate enlargement prompt. The intended rectangle is unnecessarily implicit. | Begin the prompt with “Return to the five-band rectangle on Paper banners. Triple both side lengths.” |
| `d049.md:58,129` | SOFT | content | The reverse check jumps from seconds per meter to 24 seconds without naming the distance that converts the rate into elapsed time. A student dividing the rate directly by 60 recovers minutes per meter instead. | State that students multiply `360/11` seconds per meter by `11/15` meter to recover 24 seconds, then divide by 60 to recover 2/5 minute. |
| `d049.md:42`, `items.csv:709` | SOFT | key | The teacher-judged sample for `s04-P49-7` names the reciprocal rates and canceled units but leaves the requested multiplication and numerical product implicit. | Include `(3/2 kg/m) × (2/3 m/kg) = 1` in the answer, required features and meeting sample, with the explanation that both factors and units cancel. |
| `d050.md:52-54,112-118` | SOFT | content | The teacher specifies ninths horizontally and sevenths vertically. The student working independently sees only “Use your grid.” A student returning from the repair group can lose plotting time choosing a scale. | Print the two suggested axis increments beside the path directions. Leave the coordinates and unit rate for students to determine. |

Counts: 1 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 47 | 0 | 1 |
| 48 | 0 | 1 |
| 49 | 1 | 2 |
| 50 | 0 | 1 |

Data fixes for the lead: Clarify `s04-P47-5` and `s04-P48-3` in `items.csv` as specified above, keeping their answers. Complete the `answer`, `steps` and meeting `samples` for `s04-P49-7`. Preserve the IDs and advance the affected versions. No exit-value or wrong-answer changes are needed.

For the layer above: The section opener's unresolved receiving slots on days 51 and 52 are reported and counted in the section report. No additional change to the unit plan is needed.

Checked / not checked:

- **Engine and timing.** Each full opening takes 60 + 90 + 90 + 60 = 300 seconds. Each shortened opening takes 60 + 60 + 90 + 30 = 240 seconds, with the return counted in the main allocation. The full lessons total 5 + 15 + 20 + 5 + 5 = 50 minutes. The short lessons total 1 + 3 + 15 + 5 + 11 + 5 + 5 = 45 minutes. Students receiving repair retain two independent retry minutes plus 13 core minutes on the full path or 11 on the short path. No checking or partner minutes are needed to reach 13.
- **One adult.** The day 47 bracket scan takes 30 × 2 × 3 = 180 seconds. Days 48 and 49 allow 30 × 5 = 150 seconds per specified scan. Day 50 allows 30 × 3 = 90 seconds. Fifteen simultaneous pairs allow one minute per partner. Each exit reserves 30 seconds for preparation and distribution, four minutes independently and 30 seconds for collection. Marking allows 30 × 20 = 600 seconds including cue and filing. Each home schedule totals 38 minutes.
- **Reading and materials.** Conservative combined counts using `lesson.words()` for the student page, relevant banner sheet and exit were 384, 328, 295 and 306 words respectively, within the 400-word limit. Teacher counts fit the current kit 21 allowance in `voice.txt:1-4`, which supersedes the older teacher-prose limit. Checked paper alternatives, privacy, supplied financial contexts and accessible response options.
- **Exit 47, `s04-X47`.** Fraction division is taught at `d047.md:40`, the inclusive whole at lines 44-46, and normalization to one and 100 at lines 52-54. Checked the banner sheet, displayed practice, spoken comparisons and Mixture. The table supplies the quantities, leaving students to derive 2/5 and 40% and explain the whole.
- **Exit 48, `s04-X48`.** `d048.md:40-42,48-54` teaches the constant, area-unit cancellation, unchanged whole and scaling. Checked the returned banners, liquid retry, enlargement and partition questions. None supplies the exit's 1/2 and 50-per-hundred comparison.
- **Exit 49, `s04-X49`.** `d049.md:40-46,52-60` teaches labeled quotient directions, reciprocal meanings and rate interpretation. Checked the ribbon, feed, mass, wire and ink cases. The cart's 5/6 km/h and 6/5 h/km remain fresh.
- **Exit 50, `s04-X50`.** `d050.md:40-46,52-60` teaches unit cancellation, fixed width, doubling, the unit column and the area rate. Checked the path, patches, belt, tile and reverse-rule practice. The fabric table and comparison of 3/2 against 5/4 square meters per meter remain fresh.
- **Handoffs.** Checked the day 46 plaza promise, returns through day 50, the repair thresholds and continuing cases, and the relevant receiving lines on days 51 and 52. The cross-section discrepancy is counted in the section report.
- **Mechanical checks.** Both day-shape reports passed. The full filtered lesson check stopped on the sandbox's temporary-directory restriction. The fallback frame check and source-only `lesson_course.py math-grade-7 47 50` check returned zero failures. The day 47 note about 21 refers to the kit number. Printed layout and physical classroom timing remain unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-7:47": {"courses/math-grade-7/u04-1/d047.md": "591469f563bf307c"}, "day:math-grade-7:48": {"courses/math-grade-7/u04-1/d048.md": "cd04f1b765c9a856"}, "day:math-grade-7:49": {"courses/math-grade-7/u04-1/d049.md": "2152f7706465ade5"}, "day:math-grade-7:50": {"courses/math-grade-7/u04-1/d050.md": "c227f7ea7cb64403"}} -->
