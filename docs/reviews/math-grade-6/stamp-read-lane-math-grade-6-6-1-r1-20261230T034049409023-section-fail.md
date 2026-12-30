STATUS: FAIL
Line: section math-grade-6 6.1

## Reader: clock (its own verdict: fail)

I read the section plan in full, all seven supporting pieces, the four day pages for timing, the unit plan, and the relevant course rules and ledger rows. I walked the 50-minute and 45-minute paths for one teacher and 30 students, including repair branches, paper handling and marking. Both schedules add up on paper. Day 96 depends on two scan rates that undercount the work, and the marking allowance fails for a foreseeable distribution of errors. The section needs a fix round before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-1.md:63,80`, `opener.md:12` | FIRM | timing | Day 96 gives two exceptions to the minimum scan times. Two grouping digits require 30 × 2 × 3 = 180 seconds. With 45 seconds to calculate and 15 to confirm, that takes 240 seconds against 120. The grade 5 row contains two numerical results and a written expression. Even allowing only three seconds for each numerical result, reading it takes 30 × (3 + 3 + 5) = 330 seconds. Writing and correction bring that to 450 against 300. With the 180-second algorithm block, Teach needs **870 seconds against 600**, an overrun of 4 minutes 30 seconds on both paths. The grouping scan also gives students no further task for three minutes. | Remove both exceptions. For grouping, display the facts in advance, allow 20 seconds to calculate, 90 to scan one designated large result per student, alternating which result by row, and 10 to confirm both units. Students verify both products during the scan. For grade 5 retrieval, retain all three answers, allow 60 seconds to write, 150 to read every expression while students perform the three checks, and 90 to model and correct all three results. Keep the algorithm block and the separate Together check intact. Update `d096.md:41–43` and the opener together. |
| `u06-1.md:44,63,94,140`, `opener.md:14` | FIRM | timing | The plan promises a written correction on every missed slip outside the largest repair group. Four minutes at 20 seconds each covers 12 slips. On E97, ten students each missing A, B and C leaves 20 after selecting one group. Sorting and corrections take 30 × 20 + 20 × 20 = **1,000 seconds, or 16 minutes 40 seconds**, against 14 minutes. E99 can produce the same distribution across D, E and calculation errors. Neither path limits the number of other misses to twelve. | Retain the five-minute repair and every individual correction. State that marking takes ten minutes plus 20 seconds per remaining missed slip. Give the 14-minute ordinary estimate and the 16-minute-40-second example, with extra time for larger loads. Update the opener and the matching `mark_why` and Tomorrow lines, particularly on days 97 and 99. |
| `u06-1.md:102,125,148,163` | SOFT | timing | The ordinary two-minute opening on days 97 to 99 leaves only 120 − 30 × 3 = **30 seconds** outside the first scan. Students must open the returned work, mark the relevant step and produce the first result. Day 98 also asks for a verification. This can work with folders already openable at desks and students continuing their verification during the scan, but the first calculation has little margin. | Specify that folders and the first prompt are ready at desks. Allow 10 seconds to locate the cue and 20 to produce the large result. Start the scan with completed papers while students verify. Put the brief confirmation at the beginning of the three-minute algorithm interval. |
| `u06-1.md:129,159` | SOFT | one-adult | On day 98 the teacher reads 30 comparisons at five seconds each during 180 seconds of partner turns and revision. That leaves **30 seconds** to move between papers and redirect unfinished explanations. It fits if papers are visible in seating order, with very little margin for individual discussion. The short path has ample reading time during the two five-minute equations. | Have students leave their comparisons visible at the top of the page. Specify a row-order walk and one shared correction cue during the final 30 seconds. Leave individual discussion for the next available repair. |

Counts: 2 FIRM, 2 SOFT.

Data fixes for the lead: none. The proposed section fixes preserve the existing day lengths, part allocations, practice items and handback rows.

For the layer above: none.

For the layers below:

- **Day 96, `d096.md:41–43`.** Carry through the revised grouping and retrieval timings from the first finding. This is the same fault, counted once.
- **Day 98, `d098.md:37`, FIRM timing.** The widespread-error opening gives one minute to substitute the rectangle dimensions and confirm 72. The section's guided-work rule at `u06-1.md:63` requires seeing all 30 results before confirmation. The scan alone needs 30 × 3 = 90 seconds, already 30 seconds over the first minute before students calculate. On both paths, use 30 seconds to open, mark and calculate, 90 to scan while students begin correcting their returned row, 15 to confirm the area, 45 to finish the correction, 90 for the assigned independent case and 30 to confirm and revise. Total 300 seconds. This is a day-page fault because the section plan does not impose the one-minute limit.
- **Days 97 and 99, `d097.md:11,92` and `d099.md:11,91`.** Carry through the variable marking budget from the second finding. Counted once at section level.

Checked / not checked:

- Checked all four classroom schedules, including the 45-minute omission of Partners, retained written conclusions, individual and widespread repairs, concurrent student work, early finishers, exit handling and supervised completion.
- Checked the home schedules, which total 40, 40, 40 and 35 minutes respectively. The course has no separate once-a-week path.
- Checked the named paper materials against `materials.csv`, the supporting pieces, the earlier repair sheets and the exit item rows. No additional missing essential paper or unsafe handling found.
- Checked the course shape with `dayshape.py shape`. Mechanical reports and lesson checks were left to the other readers as assigned.
- Did not independently judge mathematical keys, question exposure, curriculum alignment or handoff completeness. No external sources were needed for this timing read. Timing estimates are desk calculations, untested in class. No finding rests on remembered evidence.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all seven supporting pieces, the four day pages as question context, and the corresponding data rows. I solved all 46 practice questions and four exits, including the alternative repair and home paths. All four exits have correct mathematical answers and fresh cases. The section's question set needs corrections before final read because several practice keys require evidence the question does not request or exclude mathematically correct responses.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/math-grade-6/items.csv:1031` | FIRM | key | **s06-P96-8.** The stem gives `817 ÷ 16`, and the key explicitly accepts `817/16` as complete evidence. A student can transcribe the two numbers with a fraction bar without performing the division. This defeats the assigned standard-algorithm calculation in `u06-1.md:80,165` and the requirement in `lessons.txt:52` that credit require the particular skill taught. | Ask “Use long division to find 817 ÷ 16. Give the exact quotient as a mixed number or decimal.” Require division work showing 51 remainder 1 and the exact quotient `51 1/16` or `51.0625`, or equivalent correct division work. |
| `data/plans/math-grade-6/items.csv:1035,1049` | FIRM | key | **s06-P96-12 and s06-P98-5.** Both `Needed for has it` cells require more than their prompts. P96-12 asks for two length labels and an explanation. A student who writes “24 cm, 5 cm. The equation relates the parts to the total” has answered both requests, yet the key also requires the two equations already written for the class at `d096.md:47`. P98-5 asks how to isolate one load. “Divide both sides into four equal shares” fully answers that question, yet the key additionally requires the numerical weight. This breaks `lessons.txt:56,63`. | For P96-12 require the two correct labels and an explanation of how the equation relates the quantities. Move the displayed equations to optional example work. For P98-5 append “How much does one load weigh?” to the stem so that the keyed 13 units is requested. |
| `data/plans/math-grade-6/items.csv:1050` | FIRM | key | **s06-P98-6.** The required explanation repeats the model's particular zero-multiplier argument. A student can correctly solve and check `b = 25` and explain “Our numbers are nonnegative and division by zero is undefined, so the divisor must be positive.” That is the reasoning explicitly supported by `u06-1.md:11,14`. The key requires the additional assertion about every possible value of a zero product. It excludes a sufficient correct reason under `lessons.txt:56`. | Require a correct solution, substitution check and explanation that the divisor must be nonzero and therefore positive in this domain. Accept either the undefined-division argument or the zero-product argument. Keep the longer model as a sample. |
| `data/plans/math-grade-6/items.csv:1057,1061,1133` | FIRM | key | **s06-P99-4, s06-P99-8 and s06-P98-13.** The keys prescribe particular operations where the prompts permit other valid methods. Section plan line 11 explicitly allows diagrams or equal operations and prescribes no equation algorithm. For P99-4 a student can multiply both sides by 5 and then divide by 4, and independently reason that 80% is 16 so 10% is 2 and 100% is 20. For P99-8 a student can multiply both sides by `5/8` and explain that `1.6 × 5/8 = 1`. For P98-13 a student can solve `2y = 14` by multiplying both sides by `1/2`. The required look-fors name only the particular modeled methods. | Replace the required look-fors with method-neutral mathematical criteria. P99-4 requires two valid solution routes giving 20. P99-8 requires 13 and a valid explanation of the operation. P98-13 requires the two requested equation forms, both true at 7, with valid matching changes shown. Retain the existing calculations as examples. |
| `data/plans/math-grade-6/items.csv:1134` | FIRM | key | **s06-P99-10.** The question asks for a story fitting `0.4w = 6.8` and an explanation of the numerical comparison. The key requires 6.8 to be a part of the same quantity measured by `w`. A correct story can instead use a rate. For example, each strip is 0.4 meter long and `w` strips total 6.8 meters. There are 17 strips. The numerical value exceeds 6.8 because multiplying a positive number by 0.4 reduces it. The 6.8 meters are not part of a count of 17 strips. The key rejects this valid representation, contrary to `u06-1.md:151,174` and `lessons.txt:56`. | Accept any coherent multiplication story with consistent units, a defined `w` and a valid numerical comparison using the multiplier between zero and one. Keep the tank story as one example. |
| `data/plans/math-grade-6/items.csv:1042` | SOFT | key | **s06-P97-5.** The prompt asks students to show each substitution. The meeting sample lists the products in order without actually showing the three substitutions. The correct comparisons remain recoverable, but the sample underspecifies the requested work. | Show `5 × 1 = 5`, `5 × 6 = 30` and `5 × 8 = 40`, and state that none equals 35. Include the three trials in the meeting sample. |
| `data/plans/math-grade-6/items.csv:1062` | SOFT | key | **s06-P99-9.** The row asks only for the multiplication check. Section plan line 152 and `d099.md:59` additionally require labeling the factor and explaining why the product checks division. The teacher directions preserve those demands, but the item and its key do not. | Ask “What multiplication checks your retry? Label the factor you divided by and explain why multiplying restores the original total.” Include `1.6 × 13 = 20.8` and the inverse-operation explanation in the look-fors. |

Counts: 5 FIRM, 2 SOFT

**Data fixes for the lead:** Update `data/plans/math-grade-6/items.csv` as specified in the table. The affected rows are `s06-P96-8`, `s06-P96-12`, `s06-P97-5`, `s06-P98-5`, `s06-P98-6`, `s06-P98-13`, `s06-P99-4`, `s06-P99-8`, `s06-P99-9` and `s06-P99-10`. Keep their IDs, update the relevant `stem`, `answer`, `steps` and `samples` cells, and advance versions for changed items and their days. No mathematical changes to the exit rows or `wrongs.csv` are needed.

**For the layer above:** none.

**For the layers below:** `d098.md:49,80` asks which values satisfy `0 × w = 0` in class and at home. The answer is every allowed value. Give this question its own practice row and reference it on both paths, as required by `LESSON-DAY.md:54–56,291`. The mathematical explanation itself is correct. Keep the day pages aligned with the revised practice prompts above.

**Checked / not checked:**

- Checked every question in student order, including the assigned calculation alternatives, guided work, independent work, partner prompts, extensions, repair trials, exit tickets and home questions.
- Checked earlier teaching for the retrieval tasks, including days 4, 53, 61, 65, 69, 83, 87, 90 and 92. Checked the carried repair sheet and the previous day's assigned retry cases for answer reuse.
- **E96** is taught at `d096.md:37,47–55`, with decimal subtraction previously taught at `d083.md:42`. The required starting volume is 5.5 liters. Neither the supplied tapes nor the worked ribbons provide that answer.
- **E97** is taught at `d097.md:41–55`. The three evaluated sums are 5, 8 and 12. Only 3 satisfies the equation, only 7 satisfies the inequality, and all three are allowed expression inputs. The preceding examples do not supply that combined result.
- **E98** is taught at `d098.md:47–59`. The SVG at `hanger.md:14` has equal arms, one unknown box and three unit weights opposite eleven unit weights. Removing three from each side gives eight units. The drawing contains no solution label or completed removal.
- **E99** is taught through `d096.md:47–55`, `d098.md:47–59` and `d099.md:41–55`. The original lengths are `4/7` meter and `8.5` meters. The practice rows supply neither completed exit calculation.
- Read the SVG code in `tapes.md`, `rows.md` and `hanger.md`. The drawings supply the required partitions and quantities without labeling the unknown answers. Checked the comparison sheet against its assigned uses.
- Verified the cited base-lesson narratives against `sources.csv:57–60` and `source-map.csv:87–90`, using [Tape Diagrams and Equations](https://im.kendallhunt.com/MS/teachers/1/6/1/preparation.html), [Truth and Equations](https://im.kendallhunt.com/MS/teachers/1/6/2/preparation.html), [Staying in Balance](https://im.kendallhunt.com/MS/teachers/1/6/3/preparation.html) and [Practice Solving Equations and Representing Situations with Equations](https://im.kendallhunt.com/MS/teachers/1/6/4/preparation.html). The mathematical activities are supported. The fictional quantities are practice data. The predicted student errors are identified as from memory in the section plan and error register.
- Read the course shape with `dayshape.py shape`. Mechanical gates, timing and handoff review were excluded by the assigned reader split. No files were changed, and no rendered build or earlier review was opened.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all seven non-day pieces, the unit plan, the relevant course records and the day pages needed to trace the handoffs. The four exits match their item rows, and the repair letters have receiving days and later priority retries. One FIRM remains. The section promises a different error D example from the one section 6.2 actually supplies for day 100. Correct that handoff before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u06-1.md:44,52` | FIRM | handoff | Line 44 directs the teacher to use each contrast on its receiving day. Line 52 assigns `x + 8 = 21`, with solution 13, to both days 99 and 100. Day 99 keeps that promise. The receiving section plan `u06-2.md:53`, its `contrasts.md:12` and `d100.md:51` instead assign `x + 11 = 29`, with solution 18. A teacher following the outgoing plan would prepare the wrong comparison for day 100. | Split the D entry by day. Retain `x + 8 = 21` and 13 for day 99. For day 100 specify the section 6.2 contrast, leaving 29 after changing only the left side versus subtracting 11 from both sides to obtain 18. Keep the five-minute allocation. |
| `docs/courses/math-grade-6/u06-1.md:103` | SOFT | lost | The unit plan at `s06.md:14` names the supporting question “What makes a candidate a solution?” The section defines both terms and students justify rejections, but the planned question itself disappears. Its mathematical substance survives. | Ask the supporting question during day 97 Teach, immediately after contrasting the true and false equations. Have students refer to whether substitution makes the statement true. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead: none.

For the layer above: none.

For the layers below:

- **Day 99, home version.** `d099.md:75-79` omits the five guided minutes promised by `s06.md:265`. The home sequence totals 5 + 10 + 15 + 5 = 35 minutes. Insert five minutes of Together using `s06-P99-5` before independent work, restoring the planned 40 minutes and retaining E99.
- **Day 98, question record.** `d098.md:49,80` asks which values make `0 × w = 0` in both classroom and home teaching. No item row carries that question, contrary to `LESSON-DAY.md:54-56` and `DEFAULTS.md:10`. Add a practice row with the question and its explanation, then reference the same ID in both versions and on the student page.
- **Read-aloud support.** `u06-1.md:174` and `s06.md:261` promise that short situations are read aloud. The ordinary classroom directions explicitly do this for the ribbons at `d096.md:37`, but the clips and sticks at `d096.md:41,53` are left to the display. The general read-aloud direction at line 67 is conditional on lacking copies. State the read-aloud routine in the opener or carry it into the ordinary classroom directions for the supplied short situations.

Checked / not checked:

- Read the required kit lessons, engine rules, lesson-day rules, section-plan requirements, course defaults and relevant frame and scope lines.
- Traced all 50 item IDs for days 96 through 99. All four section exit stems match `items.csv` verbatim. All four home versions retain their exit.
- Checked the incoming day 95 papers and retry, the four exit returns, error routes U, A, B, C, D and E, the day 117 priority retry sheets and the day 119 follow-up.
- Checked the section pieces, material counts and use days, model withdrawal, short-path conclusions, family note, assessment record and assessment ownership.
- Both verbose day-shape reports passed with zero days or plans off engine. The optional interleaving note is informational.
- `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. `frame.py check math-grade-6` passed with zero failures. The additional non-print `lesson_course.py` check for days 96 through 99 reported zero failures across the four days and seven pieces. Printed fit remains unverified.
- Independent timing and question-quality judgments were outside this reader’s assignment. No outside factual research was required for the handoff findings. The error predictions are identified as from memory in the supplied files. No verdict here relies on an unverified recollection.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.1": {"courses/math-grade-6/u06-1/contrasts.md": "31354e6c917b3bc3", "courses/math-grade-6/u06-1/family.md": "26b1908951227e27", "courses/math-grade-6/u06-1/hanger.md": "4be4531a46321f1f", "courses/math-grade-6/u06-1/opener.md": "9c5836034a449b98", "courses/math-grade-6/u06-1/record.md": "6675c43dcdf64cbd", "courses/math-grade-6/u06-1/rows.md": "3ca305f079cf6ccf", "courses/math-grade-6/u06-1/tapes.md": "748e86318f96b08d", "docs/courses/math-grade-6/u06-1.md": "950834c20309f46d"}} -->
