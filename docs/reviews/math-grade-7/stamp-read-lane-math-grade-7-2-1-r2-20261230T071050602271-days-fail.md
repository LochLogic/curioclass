STATUS: FAIL
Line: days math-grade-7 13-16

I read all four days in order, including the teacher, student, home and shortened paths, and checked the incoming day 12 promise and outgoing day 17 instructions. All four days use the explicit engine, provide visible retrieval and independent exit evidence, and teach the mathematical work their exits require. The day 16 to 17 repair is lost at the receiving page. The separate shortened-path omission is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d016.md:89-91; u02-2/d017.md:36-52 | FIRM | handoff | Day 16 promises a five-minute conversion and cart repair if more than a third miss, followed by one independent B or H retry from s02-P16-7. Section plan line 74 and handbacks.csv:24 require both. Day 17 returns the slip but switches to labeling variables and wheel equations. It never checks the decimal conversion, revisits the old cart calculation or administers the reserved retry. This breaks LESSON-DAY.md:145-149. | Keep day 16's promise. On day 17 replace the first five minutes of repeated bead sketches when needed with the old conversion and cart repair. In the first five minutes of independent work, give remaining misses their branch of s02-P16-7 in place of extra wheel sketches, help the largest group and reveal the key in minute five. Keep the remaining five minutes for both equation attempts. Update u02-2.md:139-142 to match. |
| d013.md:52-54, 105-127; batches.md:27-34 | SOFT | content | The sheet tells students exactly which arms to measure before the practice question asks what they would measure. Students still have to make the measurements and test the products, but the choice of measurements provides little evidence. | Ask the first sentence of s02-P13-5 while the measurement directions and arm table are covered. Uncover them after students identify the corresponding lengths. |
| d014.md:44 | SOFT | engine | The scan explicitly reads the two bunch totals while students tackle the divisor question. The teacher then responds to missing divisor labels without an explicit first look at those labels from everyone. The totals do receive an every-student check. | Have students write both totals and circle the divisor heading before raising the paper. Read those three marks together in the existing five seconds per paper. |
| d015.md:54-56, 85-89 | SOFT | other | The short and folded paths name the first two rows in the teacher directions, while the displayed practice prompts still ask for all four. The actual stop point depends on an extra instruction from the teacher. | Display only the first two rows in each shortened comparison. Identify 9 and 13 as the deferred inputs on the 45-minute path. |
| d016.md:56-58 | SOFT | content | The exit does not explicitly clear the conversion and trip work. These are different numerical cases, so the displayed models do not supply the completed answer to the exit. | Have students close notebooks and folders and clear the board in the existing final filing minute before distributing or turning over the exit. |

Counts: 1 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 13 | 0 | 1 |
| 14 | 0 | 1 |
| 15 | 0 | 1 |
| 16 | 1 | 1 |

Data fixes for the lead: none. `handbacks.csv:24` and `items.csv:217` already contain the missing day 17 repair and retry. Preserve those rows and change the receiving instructions.

For the layer above: none

Checked / not checked:

- **Mechanical checks.** Both verbose day-shape reports found zero deviations. The standard `lesson.py check` stopped at the sandbox's unavailable temporary directory. `frame.py check math-grade-7` returned zero failures. The nonprinting scoped check returned zero failures for all four days and all four pieces. The broader nonprinting run also reported zero failures on the four days when it reached them. Its day 13 NOTE concerns `kit: 21`, present on both the plan and page.
- **Day 13, I1-I4.** Retrieval at line 36, every-student board check and correction at 46-48, independent measurements and products with the plaza group at 52-54, exit and return at 62 and 93. Day 12:124-126 supplies the incoming repair. The two ratio representations are connected to multiplication.
- **Day 14, I1-I4.** Retrieval at 36, guided checks at 40-44, panel work and cart retry at 48-50, exit and return at 58 and 91. Excluding three minutes of peer exchange, one of revision and one of filing leaves 15 minutes of individual work, above the 13-minute floor.
- **Day 15, I1-I4.** Retrieval at 36, guided board check at 48-50, table comparison and retry at 54-56, exit and return at 64 and 97. The folded path substitutes the cart retry and preserves independent exit 15.
- **Day 16, I1-I4.** Retrieval at 36, guided checks at 40-44, independent trip work and gap retry at 48-50, exit at 58. Tomorrow at 89-91 supplies the required directions, but the receiving page loses them.
- **Timing.** Days 13 and 15 total 5 + 10 + 5 + 20 + 5 + 5 = 50 minutes. Days 14 and 16 total 5 + 15 + 20 + 5 + 5 = 50. Each standard opening allows 60 + 30 + 120 + 90 = 300 seconds. A large-mark scan costs 30 × 3 = 90 seconds, and a calculation scan costs 30 × 5 = 150 seconds. The five-minute guided checks on days 13 and 15 allow 90 + 90 + 30 + 90 = 300 seconds, including a full-class recheck. Day 14's guided allocation is 5 + 3 + 2 + 2.5 + 2.5 = 15 minutes. Day 16's is 5 + 4 + 3 + 3 = 15. Fifteen pairs work simultaneously for 1 + 1 + 2 + 1 = 5 minutes. Collection is inside the exit. Marking budgets 30 × 20 seconds = 10 minutes.
- **Short paths.** The 40-minute classroom routes retain 5 + 15 + 15 + 5 minutes. The 45-minute routes retain 3 + 32 + 5 + 5, with 2 + 15 + 15 inside the main block. Folded day 15 totals 5 + 10 + 10 + 5 + 15 + 5 = 50. Each home route totals 40 minutes. The deferred-row hand-off is reported above.
- **Exit 13, items.csv:83.** Day 13:40-42 teaches labeled division, comparing every batch and the consequence of skipping one. Lines 48-54 teach checking a prediction by multiplication. Checked the opening, both mixture panels, measured paths, products, partner directions and student page. None gives the cart correction of 54 meters or the complete rate argument.
- **Exit 14, items.csv:84.** Day 14:36-44 teaches checking all three quotients and identifying the divisor. Lines 48-54 teach interpreting the rate across unequal steps. Checked the returned cart, copy factors, bunches, panels, retry and displayed prompts. The earlier cart shares a numerical rate but uses different time units and does not establish the new verdict.
- **Exit 15, items.csv:85.** Day 15:42-44 introduces the fixed multiplier and the additive counterexample. Lines 54-60 require a failed product and comparison with a fixed gap. Checked the returned verdict, panel examples, practice tables, retry, definition and partner exchange. The practice gaps are 5 and 12. Neither supplies the exit's gap of 6 and ratio contradiction.
- **Exit 16, items.csv:86.** Day 7:39 and day 16:42-44 establish the meter-centimeter conversion. Day 13:40-42 and day 16:48-54 establish distance per time and the contrasting units. Checked the returned gap item, conversion matches, trip tables, repair, supports and partner directions. The conversion factor is supplied as intended, but the 270-centimeter result and 3.5 meters per second still require independent work.
- **Reading, materials and safety.** Used `lesson.words()` across student text, prompts, relevant sheets, slips and retries. The ordinary paths fit the 400-word cap. The folded route has the least margin, so show only the assigned retry branch. The listed paper, ruler, folder, notebook and scrap support the tasks. No physical mixtures, household disclosures or unsafe movement are required.
- **Limits.** Print fit and physical writing space remain unverified. Timing is a desk calculation, not a classroom trial. This was a contributor page read, not a blind key read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-7:13": {"courses/math-grade-7/u02-1/d013.md": "b86bbe3d13697504"}, "day:math-grade-7:14": {"courses/math-grade-7/u02-1/d014.md": "1c60786e31b0aa47"}, "day:math-grade-7:15": {"courses/math-grade-7/u02-1/d015.md": "5e0a0238e6470ea7"}, "day:math-grade-7:16": {"courses/math-grade-7/u02-1/d016.md": "a2782848b5a6e30c"}} -->
