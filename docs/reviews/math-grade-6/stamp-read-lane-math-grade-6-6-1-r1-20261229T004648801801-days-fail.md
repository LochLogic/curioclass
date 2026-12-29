STATUS: FAIL
Line: days math-grade-6 96-99

## Reader: clock (its own verdict: pass)

I walked the four teacher pages in order, including preparation, returns, instruction, independent work, repair branches, partner turns, exits and subsequent sorting. I also checked the shorter classroom, paper-only and home routes. The blocking findings originate in the section schedule and are counted in the section report. I found no additional independent FIRM on the day pages. The affected days still need the section fixes before a final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d096.md:28,40,42` | SOFT | timing | The three-minute algorithm segment allows 180 − 30 × 3 = 90 seconds outside the result scan. The five-minute retrieval segment also asks the teacher to record attempts and respond to three kinds of miss. Recording three separate answers for every student would take at least 90 × 5 = 450 seconds. The page can work if students retain the written attempts and the teacher records only observed needs while circulating. | Say that students keep all three attempts on their paper. Have the teacher record one priority need per student as needed, use the board to underline the first mismatch and demonstrate common corrections to everyone. |
| `d096.md:52-54`, `d097.md:54,103`, `d098.md:101`, `d099.md:102` | SOFT | other | All four days direct students to notebooks. Their materials lines and the Unit 6 paper row supply paper but do not name notebooks. The loose-paper route works, although the repeated instruction creates uncertainty about what students should bring and keep. | Replace notebook references with numbered Unit 6 paper kept in the student's folder, or explicitly include a notebook in the existing Unit 6 paper row and materials lines. |
| `d096.md:17-18,52`, `d099.md:17-18,54,114` | SOFT | other | Tape sketches and Equation rows exist, but `materials.csv:205,207` calls for one per student while both day pages use a display and student copies on paper. Preparing 30 extra sheets is unnecessary for the stated classroom route. | Make both material rows describe one display master per room, with each student copying the diagrams onto Unit 6 paper. Retain the hand-drawn alternative. |

Counts: 0 FIRM, 3 SOFT

- Day 96: 0 FIRM, 3 SOFT.
- Day 97: 0 FIRM, 0 additional SOFT.
- Day 98: 0 FIRM, 0 additional SOFT.
- Day 99: 0 FIRM, 0 additional SOFT.

Repeated findings are counted on their first day. The section report separately counts the blocking guided checks on days 97 through 99 and the partner-work gaps on days 97 and 99.

Data fixes for the lead: In `materials.csv:205,207`, set `kept_in` to `teacher file`, `per` to `room`, and `note` to `Display one master. Students copy the practice diagram and unfinished lines onto numbered Unit 6 paper.` The notebook wording can be resolved in prose without changing another row. The timing changes to `days.csv` are listed in the section report.

For the layer above: Apply the section report's guided-check and partner-time corrections. No additional change.

Checked / not checked:
- Full classroom totals are 50 minutes each. The printed shorter totals are 45, 43, 43 and 43 minutes respectively. The section fixes bring all four shorter paths to 45 minutes.
- Day 95 already places both revised papers and the assigned retry in folders. The day 96 return and flag can therefore fit the opening minute. The prior record, route sheet and six retry masters exist.
- Checked the five-minute repair groups against the work available to everyone else, including the day 96 returners' shorter practice and the day 98 parallel routes.
- Checked exits with slips already at desks, scanning during independent writing and face-down pickup. Thirty slips at twenty seconds each give ten minutes of sorting. The five supervised completion minutes are separately assigned before the next class.
- Home totals are 40, 40, 40 and 35 minutes. No once-a-week route is specified for this course. No unsafe handling or movement was identified.
- Mechanical checks and the other readers' content and hand-off judgments were outside this assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read all four days in order, solved all 39 practice items and four exits, and checked the additional spoken, repair and home questions against the materials available when students answer. The four exit solutions are correct. I found four additional FIRM faults involving answers supplied by the question or teacher and one unrequested scoring requirement. The independent ribbon repetition is counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/math-grade-6/items.csv:1024`, `d096.md:36,75,105` | FIRM | content | P96-1 asks what six counts immediately after stating “6 centimeters” and “six equal pieces.” The home question expects precisely those two words from the stem. A student can reproduce that distinction without interpreting either tape. This breaks `lessons.txt:37,52`. The sketch itself remains worthwhile. | Keep both givens and the sketch. Replace the final question with “Why are the missing lengths different even though both ribbons total 30 centimeters?” Require an explanation that one missing length is the remainder after removing 6 centimeters, while the other is one of six equal shares. Use the same question and expectation at home. |
| `d097.md:75-76,109`, `items.csv:1040` | FIRM | content | The home question “Which numbers may go in?” expects all three. The preceding instruction supplies `{2, 4, 9}`, and P97-3 explicitly calls them “the three allowed inputs.” The student can copy the entire answer. This breaks `lessons.txt:37,52`. | After evaluating the three inputs, ask “Why did changing m change the result?” Expect that each result is six times its input, with two examples from the child's calculations. Keep the evaluation item. |
| `data/plans/math-grade-6/items.csv:1048`, `d098.md:40,73,109` | FIRM | key | P98-4 asks which matching removals explain the crossed weights. “Remove 2.5 units from each side” completely answers it. The `Needed for has it` cell additionally requires the remaining weight of 16 units. The prompt never requests that calculation. This breaks `lessons.txt:56,59`. Reading the crossed marks is itself permitted. | Append “How much weight remains on each side?” to P98-4. Keep the existing answer and require both the matching removals and the remaining 16 units. Have students answer before the teacher labels 16. |
| `d099.md:54,58`, `items.csv:1062` | FIRM | content | After the retry, the teacher confirms that multiplication by 1.6 restores 20.8. P99-9 then asks for that same multiplication check. Students already have their retry result, 13, and have just been told the operation and restored total. The entire keyed statement can be assembled from the confirmation. This breaks `lessons.txt:37,42`. | Remove the confirmation from line 54. Have each student write the multiplication check at the start of Partners, then compare explanations. Confirm `1.6 × 13 = 20.8` only after both partners have written their checks. |
| `data/plans/math-grade-6/items.csv:1031` | SOFT | key | P96-8 asks for the exact value of `817 ÷ 16`. Its key permits `817/16`, which merely rewrites the given division and supplies no evidence of the intended standard algorithm or treatment of the remainder. | Ask “Use long division to find the exact share as a mixed number or decimal. Show what happens to the remainder.” Accept `51 1/16` or `51.0625` with correct work. |
| `data/plans/math-grade-6/items.csv:1038` | SOFT | key | P97-1 permits two benchmark percentages. Its required-answer wording lists only half plus a quarter. A student using `100% − 25%` also satisfies the prompt and obtains 69. The key does not explicitly reject this route, but its required-answer wording is unnecessarily narrow. | Require two valid benchmark percentages applied to the same whole and a result of 69. Give both `46 + 23` and `92 − 23` as examples. |
| `data/plans/math-grade-6/items.csv:1049` | SOFT | key | P98-5 asks how equal shares isolate one load. Its key also names 13 units. The calculation is a natural completion of the model, but the prompt could make the expected endpoint explicit. | Append “What does one load weigh?” |
| `data/plans/math-grade-6/items.csv:1050`, `d098.md:46` | SOFT | ladder | P98-6 asks why the divisor must be positive here. The earlier missing-factor lesson establishes that zero has no reciprocal, but the current explanation of the nonnegative domain is implicit. A student could reasonably explain that the actual divisor is the positive fraction `3/5` without addressing the general restriction. | Ask “We are using nonnegative factors. Why could we not undo the multiplication by dividing if the factor were zero?” Accept any explanation that multiplication by zero loses the original value. |
| `data/plans/math-grade-6/items.csv:1057`, `d099.md:42-44,75` | SOFT | key | P99-4 requests two ways to solve. The required-answer wording names rebuilding fifths and dividing by `4/5`. A valid pair of methods could instead include multiplying by the reciprocal and reasoning from an equivalent proportion. | Name the two intended methods in the prompt, including the home version, or explicitly accept any two mathematically distinct correct methods. |

Counts: 4 FIRM, 5 SOFT

- Day 96: 1 FIRM, 1 SOFT
- Day 97: 1 FIRM, 1 SOFT
- Day 98: 1 FIRM, 2 SOFT
- Day 99: 1 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`, `s06-P96-1` — replace the final stem question with “Why are the missing lengths different even though both ribbons total 30 centimeters?” Update `answer`, `steps` and the meeting sample to require the two correctly partitioned tapes and the distinction between removing a known length and finding one equal share. Keep the existing nonmeeting example.
- `items.csv`, `s06-P98-4` — append “How much weight remains on each side?” to `stem`. Keep the existing calculation, answer and required steps.
- The five SOFT recommendations apply to `s06-P96-8`, `s06-P97-1`, `s06-P98-5`, `s06-P98-6` and `s06-P99-4` as specified above.

For the layer above: The day 96 independent repetition and the five conflicting practice cases originate in the section plan and are counted in the section report. No unit-plan change is required.

Checked / not checked:

- Checked day 96 P1-P14, the returned retry alternatives, the spoken questions, home work and X96. The new tank case yields 5.5 liters. Tape interpretation and equations are taught at `d096.md:36,46,52`.
- Checked day 97 P1-P7, the whole-as-part repair, home work and both X97 parts. Substitution gives 5, 8 and 12. Only 3 solves the equality and only 7 satisfies the strict inequality. All three inputs are allowed in the expression. Teaching appears at `d097.md:40-48,54`.
- Checked day 98 P1-P9, all three candidate and variable repairs, home work and X98. The hanger SVG at `hanger.md:14` has equal arms, three unit weights beside the box and eleven opposite. The box weighs 8 units. Matching operations are taught at `d098.md:40-46`. The earlier zero-reciprocal explanation appears at `d069.md:46`.
- Checked day 99 P1-P9, the one-sided-change repair, home work and both X99 parts. The original lengths are `4/7` meter and `8.5` meters. Both substitution checks work. Teaching appears at `d098.md:40-52` and `d099.md:40-54`.
- Inspected the SVG code for both tape sketches and Equation rows. The diagrams supply the given quantities without printing the missing values. Checked student-facing titles, directions, support frames, worked contrasts and the family note for prior answers.
- Checked the linked teaching sources listed in the section report, the item and wrong-answer records, relevant earlier teaching lines and returned papers. The error predictions rest on memory as marked in the source records. The numerical conclusions come from independent calculation.
- Mechanical gates, timing, general handoffs and artwork quality were outside this reader's assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read all four day files in order, including their teacher, student, home, other-room and shorter-calendar paths. I matched all 39 practice rows and four exit rows against the section plan, the day files and the supporting pieces. The main classroom sequence preserves the four exit goals and the scheduled first handbacks. The remaining day-level faults concern support promised to students, the home teaching instructions and the teacher’s use of the written comparison.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d096.md:87,97-133`; `d097.md:87,97-117`; `d099.md:86,96-120` | FIRM | lost | `LESSON-DAY.md:207-208` requires a sentence frame in Words and supports to appear on the student page too. All three frames are absent from the student pages. The substitution frame is also expressly promised in `u06-1.md:174`. | Print “Each piece stands for ___.” under day 96’s tape work, “I substituted ___ and got ___, so ___.” under day 97’s trials, and “I checked by ___.” under day 99’s checked equation work. Keep these off the independent exit slips. |
| `d096.md:74-76,109-119` | FIRM | handoff | The home parent is told to choose the calculation matching the flagged step. None of the six selectable calculations is named by ID in the home block. `LESSON-DAY.md:250-254,264-269` requires named items so the generated parent guide supplies their answers. The guide therefore omits the calculation that carries forward the day 95 feedback. | Name `s06-P96-3` through `s06-P96-8` in the home Teach line, identifying division, addition, subtraction, multiplication, decimal division and exact shares respectively. Tell the parent to use just the one matching the flagged step. |
| `d096.md:70-79`; `d097.md:70-79` | FIRM | handoff | `u06-1.md:178` promises the home student a paper cover, a written change and an explanation to the adult. The home blocks draw the ribbons and point to the prior unknown, but neither carries out that cover-and-restore routine. Day 97’s folded sheet hides lines of text instead. | In the day 97 home opening, use the returned tank slip. Cover its known segment, label the remaining span, write the addition that restores the total and explain it to the adult. Use the remaining opening time for the benchmark question. |
| `d098.md:54-56` | FIRM | lost | `u06-1.md:159` directs the teacher to read the written comparison during class and look for both the same change and matching totals. The day has students write and check against the board, but gives the teacher no instruction to read their comparisons. | During the seven-minute partner part, have the teacher read each student’s written comparison while students check and revise. Specify the two look-fors and direct an incomplete explanation back to the marked removal or partition. |
| `d096.md:83`; `d097.md:83`; `d098.md:81`; `d099.md:82` | SOFT | lost | The longer versions all repeat the same invitation to compare two checks. The section’s extension of inventing a different story for the same equation and defending the labels (`u06-1.md:174`) never reaches a day page. | Put that extension on day 96 or 99 and retain the other days’ checking extensions. |
| `d096.md:40,52`; `d098.md:40-42` | SOFT | other | The section promises that short situations will be read aloud (`u06-1.md:174`). The ribbon hook explicitly does this, but the classroom instructions leave it implicit for the clip, stick and hanger situations. | Add a brief direction to read the story wording aloud before students read the symbols and diagram labels independently. |

**Counts: 4 FIRM, 2 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 96 | 3 | 2 |
| 97 | 0 | 0 |
| 98 | 1 | 0 |
| 99 | 0 | 0 |

Repeated findings are counted once on the first affected day. The frame finding also affects days 97 and 99, the home cover finding also affects day 97, the extension finding affects all four days, and the read-aloud finding also affects day 98. Section-level findings are counted only in the section report.

**Data fixes for the lead:** None beyond the section report. The existing practice and exit IDs support the day-page corrections.

**For the layer above:** The section report identifies the conflicting practice numbers, incomplete routing of additional errors, printing discrepancy, shortened-path synthesis and incompatible unit home allocation.

**Checked / not checked:**

- Day 95’s revised Measurement plan, Short algorithm paper and Assigned retry reach day 96’s first minute. The three-minute calculation and five-minute group use the flagged operation and Four repair routes.
- E96 returns on day 97, E97 on day 98, E98 with Level hanger on day 99, and E99 on day 100. The initial five-minute repair slots agree with `handbacks.csv:109-112`.
- Checked the U, A, B, C, D and E routes against `errors.csv`, `wrongs.csv`, both sections’ worked contrasts and the planned day 117 cards. Day 100 separately addresses calculation slips.
- All four section-plan exit stems match their item rows exactly. All practice IDs occur on the corresponding classroom and student pages. The teacher’s check values on days 97 and 98 agree with the item keys.
- All four full-day part sequences and minutes agree with their section-plan blocks. Each has `Show: boards`, a named response to misses, independent work, a five-minute exit and a next-day handoff.
- All four home paths retain their own exit. The no-copy alternatives retain the exit evidence, including the day 98 hanger drawing.
- Both day-shape reports and the frame check passed. The full lesson check could not finish in the read-only sandbox. The scoped non-print check reported zero failures. Printed fit was not verified.
- Day 117’s actual receipt of unresolved work remains unverified because its day page is unwritten. No safety issue was identified in the work reviewed.
- No independent minute-by-minute feasibility or blind key review was performed under this reader assignment. No finding rests on memory.

**Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).**

<!-- read-hashes {"day:math-grade-6:96": {"courses/math-grade-6/u06-1/d096.md": "59cddbf73b708b94"}, "day:math-grade-6:97": {"courses/math-grade-6/u06-1/d097.md": "07c2fd73db52bf7a"}, "day:math-grade-6:98": {"courses/math-grade-6/u06-1/d098.md": "5d9d71667b8b702e"}, "day:math-grade-6:99": {"courses/math-grade-6/u06-1/d099.md": "bb2507789c94d200"}} -->
