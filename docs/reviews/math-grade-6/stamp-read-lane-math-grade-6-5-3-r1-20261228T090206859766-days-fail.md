STATUS: FAIL
Line: days math-grade-6 88-92

## Reader: clock (its own verdict: fail)

I walked days 88 through 92 in order, including the ordinary and widespread-miss openings, small-group routes, 45-minute versions and one-child home versions. Two additional timing faults stand. All five ordinary openings overrun their scan allocation, and day 88 lacks sufficient time to record the required retrieval attempts. The recurring guided-check and independent-work faults are counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d088.md:37, d089.md:37, d090.md:36, d091.md:36, d092.md:36 | FIRM | timing | Every ordinary Warm-up assigns 60 seconds to return and trace the slip, 120 to retrieve, 60 to scan and 60 to revise. Even one mark per child needs 30 × 3 = 90 seconds. The minimum total is 60 + 120 + 90 + 60 = 330 seconds against 300. Reading each written response at five seconds gives 390 seconds. This applies on both classroom paths. The widespread-repair branch fits when tracing the marked step is the first repair minute. | Keep the first 60 seconds for the return. Give 60 seconds for the short retrieval, 150 seconds to inspect the 30 written answers and 30 seconds for final correction. Have students check their calculation or explain the multiplier in writing while the teacher works through the rows. Keep the widespread-repair branch separate. |
| d088.md:41 | FIRM | timing | The teacher must note all 30 unmarked attempts on the class list in the last minute of the five-minute retrieval. A glance alone takes 30 × 3 = 90 seconds. Four minutes writing plus 90 seconds checking gives 330 seconds against 300, before recording any ticks. The next five minutes belong to the area model under `s05.md`, field 4. | Give three minutes for the attempt and two minutes for the row-by-row record. Check only whether the attempt is present, allowing three seconds to look and one second to tick each student. Have students verify their multiplication while the teacher records. Preserve the five model minutes. |
| d088.md:17-19,41,53 | SOFT | other | The page names a class list and notebook grid paper. `materials.csv:182` lists only pencil, notebook, blank paper and folder. The unit's Algorithm record begins on day 93 in row 193. The notebook and blank-paper alternatives make the activity possible, but the day 88 supply record is incomplete. | Identify the teacher's numbered class list explicitly and include grid paper in the day 88 supply record. State that students may rule the needed columns on notebook paper. |
| d090.md:64 | SOFT | timing | Two independent long divisions and an exact fractional share are tight in five minutes. After 30 seconds for clearing and distributing, 15 seconds for naming and 30 seconds for collection, 225 seconds remain, about 112 seconds per algorithm. The teacher can scan attempts concurrently, so an overrun is plausible but unproved. | Stage the half slips face down before class, keep their blank backs available for working and clear examples during the transition. Reserve the final half minute for collection and retain both algorithms. |

Counts: 2 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 88 | 2 | 1 |
| 89 | 0 | 0 |
| 90 | 0 | 1 |
| 91 | 0 | 0 |
| 92 | 0 | 0 |

The shared Warm-up finding is charged once to day 88 and applies to all five days.

Data fixes for the lead:
- In `materials.csv:182`, append to the note for `Decimal work supplies` the sentence “On day 88 use notebook grid paper or rule columns on blank paper.”
- Add `Day 88 class list,88,88,teacher file,room,Numbered list for recording unmarked retrieval attempts.,no` to `materials.csv`. Reuse the teacher's existing roster or the student column of the unit record.
- In `handbacks.csv:104`, replace “First five-minute round for a small group” with “Third five-minute round for a small group.” The actual five-minute appointment is round three in `d091.md:93`, `d092.md:52` and `u05-3.md:179`.

For the layer above: The home timing conflict is recorded in the section report. No additional change is needed.

Checked / not checked:
- Full classroom totals are 50 minutes. Omitting Partners gives 45 minutes on each day. All five home versions total 40 minutes.
- Checked the first five-minute repair on days 88 through 90, both separate five-minute rounds on day 91 and the third-round repair on day 92. A student attending both day 91 rounds has a specified omission and ten subsequent practice minutes.
- Checked simultaneous partner turns, chart collection, exit distribution and collection, and after-class sorting. Thirty slips at 20 seconds take ten minutes. Day 89's 30 seconds per slip take fifteen minutes.
- Checked supplies and paper handling against the day headers, material rows and available source pages. No safety fault found.
- Mechanical checks and independent question and key review were excluded by the assigned division of work. No classroom trial or rendered-page inspection was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 88 through 92 in order, solved all 42 item rows, checked the additional home questions and compared the answers with the keys, teaching and student materials. All six exit rows have correct answers, prior instruction and fresh calculations. The practice questions contain several requirements beyond their prompts, a printed answer to an earlier question and a missing explanation on the home path. The repeated day 89 calculation is counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `items.csv:889`, `d088.md:49,116` | FIRM | key | `s05-P88-4` asks what area remains. “120 square units” answers it completely. The required `steps` instead demand the subtraction equation. The teacher asks students to show the amount. This breaks `lessons.txt:56,58`. | Require 120 square units. Put `570 − 450 = 120` after `Extra, never required:` as a worked explanation. |
| `items.csv:893`, `d088.md:61,124` | FIRM | key | `s05-P88-8` requires both numerical remainders in `steps`. A student can correctly explain that the wider first cut removes more area because both rectangles have the same fixed side and total area. The prompt does not require quoting both amounts. | Accept the width of 30 with either a valid fixed-side argument or a correct comparison of the remaining areas. Keep 161 and 391 as the numerical example. |
| `d088.md:81` | SOFT | key | The home instruction names P88-5 through P88-7 using only the first and last references. `scripts/lesson.py:2540-2554` collects explicitly referenced items, so the parent receives no keyed P88-6 entry for the second rectangle. | Name `[[s05-P88-5]]`, `[[s05-P88-6]]` and `[[s05-P88-7]]` individually. |
| `d089.md:80-83`, `items.csv:895,897` | FIRM | ladder | The home path supplies the digits of 805 and immediately asks which operations repeat, including at zero. It never demonstrates the multiplication, subtraction or exchange that the child must then restore independently in P89-4. The classroom demonstration is at line 43. Grade 5 supplies partial quotients, and `ledger.csv:928,944` introduces the compact notation here. | Before asking P89-2, have the parent show 56 hundreds divided among seven, subtract 56 hundreds, bring down three tens, write zero tens, subtract zero, trade the three tens and include five ones. Then ask the child to identify the cycle. |
| `items.csv:896`, `d089.md:51,116` | SOFT | content | “How many hundredths come next?” can mean the traded amount alone, the amount available after including the six, or the next quotient digit. The intended answer is 56. | Ask “After you trade the five tenths and include the next dividend digit, how many hundredths are available to share?” |
| `items.csv:910`, `d091.md:54,113` | FIRM | key | P91-3 asks for a rebuilt division and a multiplication test of the tenths place. A complete division with `16 × 0.5 = 8` supplies both. The key additionally requires `16 × 0.54 = 8.64`. That second multiplication is unasked under `lessons.txt:58`. | Require the rebuilt division and a valid multiplication test of the tenths digit. Move the whole-quotient multiplication to `Extra, never required:`. |
| `items.csv:911`, `d091.md:54,115` | FIRM | key | P91-4 asks students to restore a digit and check the result by multiplication. `0.504` with `13 × 0.504 = 6.552` satisfies both requests. The key also requires stating that only five hundredths are available. | Require the restored zero and the multiplication check. Keep the five-hundredths explanation as optional reasoning. |
| `items.csv:912`, `d091.md:54,117` | FIRM | key | P91-5 asks students to test the place of the four by multiplying back. `18 × 4.2 = 75.6`, followed by rejection of the proposed placement, answers that question. The key additionally requires the corrected quotient and a second product. | Ask “Test the proposed quotient by multiplying back. If the four is misplaced, correct the quotient and verify your correction by multiplication.” Retain both products in the key. |
| `items.csv:911,913`, `d091.md:115-119` | FIRM | content | P91-4 prints `0.5□4`. P91-6 on the same student side prints `0.504` and explicitly identifies two zeros. A child can copy the missing digit before attempting the calculation. The home path uses this student page too. `lessons.txt:46` prohibits an answer printed on a sheet even when covered. | Replace P91-6 with “Look back at your completed quotient for 6.552 ÷ 13. Explain what each placeholder does and name the places of the other digits.” Keep the completed decimal exclusively in the teacher key. |
| `items.csv:915`, `d092.md:22,42,101,107` | FIRM | key | P92-2 asks what stayed the same. The title and student goal already identify the quotient. “The number of groups” correctly answers the question, but the required key also demands the numerical count of 12. The question never asks for that count. | Ask “How many groups of 0.6 fit in 7.2? How many groups of six tenths fit in 72 tenths? What stayed the same?” Ask before displaying either completed multiplication equation. |
| `items.csv:921`, `d092.md:58,119` | FIRM | key | P92-8 asks for a comparison using multiplication. A student can show `96.3 × 10 = 963` and `9 × 10 = 90`, then correctly explain the equal quotients. The key requires two different products using 10.7 and excludes this valid multiplication argument. | Accept either matched-factor multiplication with an equal-quotient explanation or multiplication of each divisor by 10.7 to recover its dividend. |
| `d092.md:50-52` | SOFT | content | The small-group instruction names 94.5 before saying when students supply the missing dividend in P92-6. The general round instruction gives students an attempt first, but the group wording makes premature disclosure possible. | Say “Have each student write the matching dividend first. After the attempt, label 94.5 and 45 as counts of hundredths.” |

**Counts: 9 FIRM, 3 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 88 | 2 | 1 |
| 89 | 1 | 1 |
| 90 | 0 | 0 |
| 91 | 4 | 0 |
| 92 | 2 | 1 |

**Data fixes for the lead**

All rows below are in `data/plans/math-grade-6/items.csv`. Preserve the IDs and raise the affected versions.

| Item | Exact change |
|---|---|
| `s05-P88-4` | `steps` → `Needed for has it: 120 square units. \| Extra, never required: 570 − 450 = 120.` |
| `s05-P88-8` | `steps` → `Needed for has it: Width 30, with a correct explanation using the fixed side and greater area removed, or a comparison of the remaining areas. \| Extra, never required: 161 < 391.` |
| `s05-P89-3` | Replace `stem` with the clarified exchange question above, retaining the opening sentence identifying 9.36 ÷ 8 and the five remaining tenths. |
| `s05-P91-3` | `steps` → `Needed for has it: Correct division to 0.54 and a multiplication test showing that five tenths per share uses eight wholes. \| Extra, never required: 16 × 0.54 = 8.64.` |
| `s05-P91-4` | `steps` → `Needed for has it: Restore zero hundredths and verify 13 × 0.504 = 6.552. \| Extra, never required: Five hundredths cannot form thirteen groups of one hundredth.` |
| `s05-P91-5` | Retain the first sentence identifying 7.56 ÷ 18 and the proposed 4.2. Replace the second sentence with the three instructions in the finding. |
| `s05-P91-6` | Replace `stem` with the backward reference in the finding. Retain the existing answer and look-fors. |
| `s05-P92-2` | Replace `stem` with the three questions in the finding. Retain 12 as the group count in both representations. |
| `s05-P92-8` | `steps` → `Needed for has it: Equal quotients justified by multiplying both entries by ten, or by verifying both divisions with the common quotient 10.7.` |

The `s05-P89-5` and corresponding wrong-answer changes are specified in the section report.

**For the layer above:** none.

**Checked / not checked**

- Checked 36 practice rows and six exit rows, their wrong-answer records, home questions, additional prompts, printed pieces, student-page ordering, visible labels and teacher demonstrations.
- Traced opening skills to grade 5 division day 66 and grade 6 days 31, 54, 63, 64 and 68. Checked the corresponding instructional lines and earlier unit 5 examples for repeated cases.
- Verified exit instruction and answers individually.

| Exit | Teaching checked | Independent result |
|---|---|---|
| X88 | `d088.md:43-55` | 52 groups, with a valid complete rectangle partition. |
| X89 | `d089.md:41-45,55-57` | 309, with hundreds, zero tens, ones and the repeated removal cycle. |
| X90a | `d089.md:43`, `d090.md:46-54` | 203, including the empty tens place. |
| X90b | `d089.md:45`, `d090.md:40,54,60` | 219 5/18 centimeters per project. |
| X91 | `d089.md:49-51`, `d091.md:40-54` | 2.43 meters per group, with all three places interpreted. |
| X92 | `d092.md:40-52` | 579.6 ÷ 28 = 20.7, with other equivalent whole-divisor rewrites accepted. |

- No exit answer was available to copy from the preceding student materials or modeled calculations. The arithmetic was independently calculated. The base-lesson sources are linked in the section report. Error predictions remain marked from memory.
- Inspected the drawing code and the student and home page generation logic. Rendered appearance, mechanical checks, timing and handoffs were outside this assigned read. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 88–92 in order, including their teacher, student, home, alternative-room, shorter-day and Tomorrow directions. All 36 practice rows and six exit rows occur in the classroom lessons. The daily part headings and total minutes match the section plan. The returns generally reach their intended days, including the private hold of E92 through both assessment sittings. The following promises remain incomplete or contradictory.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d088.md:82`, `d089.md:84`, `d090.md:81`, `d091.md:81`, `d092.md:79` | FIRM | handoff | Every home exit says to save the slip for the next lesson. None of the receiving home blocks names or uses the saved slip. This also occurs from `d087.md:83` into day 88. The day 92 instruction is particularly misleading because the next two sittings must remain independent, and `d095.md:85–91` names only the two assessment papers and comments. | In each receiving home opening on days 88–92, reserve the first minute for the previous slip and a marked step or confirmed correct step. On day 92 tell the adult to retain E92 privately through both sittings. Name it in day 95’s home Return and repair and use the first minute there for its cue. |
| `d088.md:35,53`, `u05-2.md:39–42` | FIRM | handoff | Section 5.2 explicitly promises new numbers for its product-unit repair on day 88. Both day 88 branches return to 840 thousandths from `2.4 × 0.35`, already worked on day 84 in `d084.md:42` and `items.csv:849`. The promised fresh product is missing. | Use a fresh matched example in both branches, such as `2.7 × 0.31 = 0.837`. Multiply tenths by hundredths, compare the result with one, then correct the marked E87 unit. Record the new example and its check in the corresponding practice data. |
| `d089.md:41–45`, `u05-3.md:50`, `ledger.csv:910` | FIRM | lost | Both the section error table and the written case ledger assign the `6,306 ÷ 6` contrast to day 89. The day models `5,635 ÷ 7` and restores `3,105 ÷ 15`, but never shows the promised comparison of 151 with 1,051. Its first actual appearance is a conditional repair on day 90. | Include the brief `6,306 ÷ 6` contrast during day 89’s placeholder explanation. Show why the zero hundreds preserves the thousands digit. Keep the subsequent repair opportunity for students who still miss the place. |
| `d088.md:81`, `items.csv:890–892` | FIRM | lost | The home block directs the parent to give `s05-P88-5` through `s05-P88-7` but names only the endpoints. `scripts/lesson.py:2540,2584–2585` builds the parent’s question and answer table from explicit references. The second rectangle’s question and key, `s05-P88-6`, disappear from that table. | Write all three references explicitly in the 15-minute Alone line. Keep the two sketched rectangles and the final comparison. |
| `d089.md:41–45,57`, `d090.md:54`, `d091.md:54` | FIRM | lost | The pages reassign promised work inside the named parts. `u05-3.md:108` assigns ten minutes to the day 89 chart, while its page gives seven. Line 110 assigns nine minutes to checking 207 and reconstructing the last exchange, while the page gives six and inserts another case. Lines 133 and 156 assign ten minutes respectively to the second day 90 and day 91 records, while each page gives seven and inserts a three-minute retry. These are instructions a teacher would schedule differently. | Keep the chart in use through the day 89 remainder contrast. Restore the promised independent allocations, incorporating the fresh retries as checks within those records where possible. Where a separate changed case is essential to the unit’s fluency requirement, explicitly allocate it in the section plan and reconcile the remaining minutes on both pages. Preserve the repair rounds and exit. |
| `d088.md:61`, `d089.md:63`, `d090.md:60`, `d091.md:60`, `d092.md:58` | FIRM | handoff | All five Partners blocks end with students writing and filing their conclusions. None names when the pairs check their conclusions against a correct result. `docs/pipeline/kit/lessons.txt:44` expressly requires a named answer-check moment for pairs working away from the teacher. The earlier individual checks do not cover the subsequent partner questions. | Keep the minute of preparation and two speaking minutes. Use one minute to write, then one minute to reveal the matching partner item’s answer, check and file. Add the appropriate check direction to each existing Partners block. |
| `d088.md:73–81`, `d089.md:75–83`, `d090.md:72–80`, `d091.md:72–80`, `d092.md:70–78` | FIRM | lost | `u05-3.md:205` promises that the child explains a removal while the adult covers the following row. The home versions mention covering work or asking about a place, denominator or group count, but none directs the child to explain which amount was removed before the next row is uncovered. | Add this routine to the existing home model or practice directions. On day 88, for example, cover the next subtraction and have the child explain why 20 groups of 24 remove 480. On subsequent days ask for the product removed in the selected place before revealing the next row. |
| `d092.md:52`, `d091.md:93`, `u05-3.md:52` | FIRM | handoff | The widespread H repair labels the dividend and quotient correctly. The smaller group instead labels 94.5 and 45, the transformed dividend and divisor. Neither is the quotient. The promised H repair addresses a lost quotient unit, and the third-round instruction never requires the group to label that quotient’s place. | Keep the group in round three. First identify 468 hundredths and 39 hundredths in the planned contrast. Then distinguish the renamed dividend and divisor in `s05-P92-6` from the quotient of 2.1 groups. Have students label the quotient places on their marked E91 slip. |
| `d091.md:17–18`, `materials.csv:190` | SOFT | other | “One class set” of Covered division records is ambiguous beside the ledger’s one room copy and the page’s display directions. A teacher could prepare unnecessary student copies. | Use “one teacher copy of Covered division records, displayed one record at a time,” matching days 90 and 92 and the ledger. |
| `d091.md:93`, `items.csv:809` | SOFT | key | The page describes correct long division for “has it,” while the item explicitly asks the teacher to follow the student’s own digits after a slip. The page does not distinguish a calculation slip from a second place-value error when sorting. | Add “After a calculation slip, judge the place explanations against the student’s own digits. Count the slip once.” Preserve the existing overall accuracy requirement. |

Counts: 8 FIRM, 2 SOFT. Repeated patterns are counted once overall.

| Day | FIRM affecting day | SOFT affecting day |
|---|---:|---:|
| 88 | 5 | 0 |
| 89 | 5 | 0 |
| 90 | 4 | 0 |
| 91 | 4 | 2 |
| 92 | 4 | 0 |

**Data fixes for the lead:** Add a day 88 practice row for the fresh C repair if students answer the replacement example. Use a new stable item ID, the standard `6.NS.B.3`, part `c`, the product `2.7 × 0.31`, computed value `0.837`, and a matching wrong row for `8.37` under error C. Update the day 88 case ledger to identify that fresh repair. The E91 handback note correction is counted in the section report.

**For the layer above:** The home-minute conflict and the short-route synthesis correction are recorded in the section report. No change to a `days.csv` goal, standard or exit requirement is needed.

**Checked / not checked:**

- Traced all five instructional sequences, six exit stems, 36 practice items, error letters, material counts and `used_days`, incoming E87 and outgoing E92.
- Confirmed the classroom destinations for I on day 89, E on days 90 and 91, F on day 91, H on day 92 and G on day 95. Day 91 provides separate E and F rounds. Day 95 provides the matching repair routes and changed retries, with unresolved work carried into the day 96 plan.
- Confirmed that all home versions retain their original paper exits, including both E90 parts. All five classroom short routes drop Partners first. The lost day 89 synthesis is counted once in the section report.
- Both day-shape reports and the frame check passed. The full lesson check encountered the temporary-directory restriction. Its scoped, non-rendering replacement reported zero failures and two informational notes about the kit number 21.
- Printed page fit, independent timing feasibility and a separate blind answer-key solve were outside this read. No unsafe handoff was identified. No findings rely on outside sources or memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:88": {"courses/math-grade-6/u05-3/d088.md": "081b20e3656e8d37"}, "day:math-grade-6:89": {"courses/math-grade-6/u05-3/d089.md": "f92af3235db43d7b"}, "day:math-grade-6:90": {"courses/math-grade-6/u05-3/d090.md": "6ac4c88cc8938946"}, "day:math-grade-6:91": {"courses/math-grade-6/u05-3/d091.md": "3f09dc83752946ae"}, "day:math-grade-6:92": {"courses/math-grade-6/u05-3/d092.md": "202c8884b88c259b"}} -->
