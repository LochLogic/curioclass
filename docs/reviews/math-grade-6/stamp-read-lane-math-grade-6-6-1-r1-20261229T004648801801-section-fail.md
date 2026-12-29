STATUS: FAIL
Line: section math-grade-6 6.1

## Reader: clock (its own verdict: fail)

I read the section plan, all seven supporting pieces, days 96 through 99, the unit plan and the relevant course rules and ledger rows. I tested the schedules for one teacher and 30 students. The guided checks need more time, and two partner exchanges leave fast finishers without enough work. The independent repair groups can run concurrently with the written practice.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-1.md:63,104,127,150`, `opener.md:12` | FIRM | timing | The section prices a glance at two seconds. The brief requires at least three seconds for one mark and five for a written answer. Day 97's three successive verdicts require 3 × 30 × 3 = 270 seconds of scanning. The day supplies another 3 × 30 = 90 seconds of writing, totaling 360 seconds in 300 before feedback. Day 98 asks for a solution, verification and explanation. Even treating the solution and verification as one written response, reading that and the reason takes 30 × (5 + 5) = 300 seconds before drawing, writing or correction. Day 99's widespread-error branch requires an equation from everyone and another attempt from everyone. Two written checks take 2 × 30 × 5 = 300 seconds before either attempt or the model. The shortened paths retain these blocks. | Change the opener's scan allowance to three seconds per large mark and at least five per written response. Give Together seven minutes on days 97 through 99, taking two minutes from Partners. Specify the sequence of writing, scanning, feedback and retry in the day pages. Have students continue checking or explaining on paper during the longer scans. Keep the short path at 45 minutes by dropping the remaining five minutes of Partners. |
| `u06-1.md:106,152` | FIRM | one-adult | Days 97 and 99 allocate seven minutes to two simultaneous one-minute speaking turns and a very short written result. Day 97 records the missing trial. Day 99 records the multiplication already used to confirm the retry. Even allowing 30 seconds to launch, 120 for turns, 60 to write, 30 for confirmation and 60 to compare and revise gives 300 seconds. A student completing those actions has 420 − 300 = 120 seconds without named work. | Use the five-minute Partners blocks resulting from the preceding fix. On day 97 require the written trial and a sentence distinguishing the two claims. On day 99 have students annotate which factor restores the original total and explain why that checks the division. Keep the private writing alternative. |
| `u06-1.md:102,125,148,163` | SOFT | timing | The ordinary openings are tight. Two single-result scans cost 2 × 30 × 3 = 180 seconds, leaving 120 seconds for opening the folder, acting on the return, calculating and correcting. Day 98 also asks students to verify the missing factor. The schedule can work if the teacher starts scanning completed first answers while others continue working. | Specify that folders are already at seats, students flag the returned step immediately, and the teacher begins scanning completed results during calculation. Keep the widespread repair as a replacement for both calculations. |
| `u06-1.md:44,49-51`, `contrasts.md:10-16` | SOFT | one-adult | Day 98 may have three simultaneous repair routes. The section calls for separate written contrasts at desks, while the materials ledger provides one teacher copy. Students can copy the relevant examples, but the display sequence and copying time are left implicit. | Prepare three lettered board areas before class. Give students the first minute of their five-minute route to copy the assigned givens and make their own attempt. Reveal the matching contrasts together after attempts. Keep the teacher with the priority group. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead: In `data/plans/math-grade-6/days.csv` rows 97, 98 and 99, set `opens` to `Teach 10; Together 7`, `opens_min` to `17`, and `by_hand` to `On your own 18; Partners 5; Exit ticket 5`. Retain the other columns.

For the layer above: `docs/courses/math-grade-6/s06.md:265` assigns home instruction 5 + 10 + 20 + 10 + 5 = 50 minutes. `DEFAULTS.md:8` and `LESSON-DAY.md:257` require 30 to 40 minutes. Replace the ordinary home allocation with five opening minutes, ten teaching minutes, up to five guided minutes, fifteen independent minutes and five exit minutes. Fold the explanation to the adult into those parts. This gives 35 to 40 minutes and preserves the exit.

For the layers below: Apply the two timing and supervision fixes to `d097.md:46-58,83`, `d098.md:44-56,81` and `d099.md:46-58,82`. The shared faults are counted here once.

Checked / not checked:
- Checked all section pieces, the unit plan, course timing rules, relevant CSV rows, the returned unit 5 materials and the engine's minute floors.
- Checked the ordinary and widespread-error openings, concurrent repair routes, partner turns, paper movement, exit collection and marking budgets.
- Ran `dayshape.py shape --course math-grade-6`. The explicit engine permits the proposed 17 combined teaching and guided minutes.
- Mechanical checks, mathematical correctness and assessment coverage belong to the other readers. No outside source was needed for this timing review. The timing estimates are calculations from the supplied brief and pages, with no classroom observations or memory-derived claims.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, all seven non-day pieces, the unit plan and the relevant course and item records. The four exit questions are mathematically sound, and the supplied drawings support their intended uses. Two faults remain in the practice design and its recorded answers. The section needs correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u06-1.md:81-82` | FIRM | content | The first independent task checks the very ribbons just solved together. Students already have both equations, both lengths and the total. Day 96 lines 46-52 explicitly confirm 24 and 5 before this task. This breaks `lessons.txt:43`, which requires a new independent case. | Finish the ribbon checks in Together. Start On your own immediately with the unfilled clip and stick sketches. Use the released two minutes for students to explain independently how their equations account for the totals. Make the same change in `d096.md:52`. |
| `docs/courses/math-grade-6/u06-1.md:105,128,165-166` | FIRM | key | Five planned practice cases have different operands or candidates from their live item rows. The plan gives 4.087 and 3.468 where P96-4 and P96-6 require 9.087 and 1.768, and 9.365 where P97-2 requires 11.365. P97-5 starts with 4 rather than 1, giving 20 rather than 5. P98-8 uses 14.4 rather than 15.2, giving 18 rather than 19. These are conflicting answer instructions for the same planned practice. `lessons.txt` rule 23 requires corrections everywhere the old wording stood. | Preserve the live items. In line 105 use `{1, 6, 8}` and products `5, 30, 40`. In line 128 use `0.8c = 15.2`, giving `19`. In line 165 use `8.18 + 0.907 = 9.087` and `1.04 × 1.7 = 1.768`. In line 166 use `8.47 + 2.895 = 11.365`. |

Counts: 2 FIRM, 0 SOFT

Data fixes for the lead: none for the section findings. The existing numerical item rows are correct.

For the layer above: none.

For the layers below: Day 96 repeats the solved ribbon case. This is counted above. Additional question and key faults appear in the days report.

Checked / not checked:

- Checked the section's questions, worked contrasts, assessment reservations, family question, supplied diagrams and answer records against the unit plan.
- Verified the four teaching sources in `sources.csv:57-60` against [Tape Diagrams and Equations](https://im.kendallhunt.com/MS/teachers/1/6/1/preparation.html), [Truth and Equations](https://im.kendallhunt.com/MS/teachers/1/6/2/preparation.html), [Staying in Balance](https://im.kendallhunt.com/MS/teachers/1/6/3/preparation.html) and [Practice Solving Equations and Representing Situations with Equations](https://im.kendallhunt.com/MS/teachers/1/6/4/preparation.html). The teaching purposes agree with the adaptations.
- Checked invented quantities by calculation. The predicted errors are identified as from memory in `errors.csv:67-71,87` and `u06-1.md:182`.
- Mechanical checks, timing and handoffs were outside this reader's assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all seven non-day pieces, the unit plan, the applicable course rules and the corresponding ledger rows. I traced the promises through days 96 to 99, the incoming day 95 work, the receiving day 100 and the planned day 117 response. The section needs corrections before final reading. Five practice questions have different numbers in the plan and the teaching data. The shortened schedule also loses promised synthesis, and the response arrangements leave a gap for students with several persistent errors.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-1.md:105,128,165-166` | FIRM | content | Five practice cases disagree with `items.csv:1027,1029,1039,1042,1052`. The discrepancies change the calculations, candidate list and expected answers. The day pages follow the item rows. A teacher preparing from the section plan would check different work. | In line 165 use 8.18 + 0.907 = 9.087 and 1.04 × 1.7 = 1.768. In line 166 use 8.47 + 2.895 = 11.365. In line 105 use {1, 6, 8} and products 5, 30, 40. In line 128 use 0.8c = 15.2 and c = 19. Preserve the existing item IDs and keys. |
| `u06-1.md:44,49-53` | FIRM | handoff | The plan promises to recheck other flagged steps during the remaining independent work. A student can have A, B and C together on E97, or D and E together on E99. After the first five-minute route, no separate task or minute is assigned to the other letters. The remaining day 98 work concerns equations and balance. Day 100 concerns fraction bars. The later response also assigns only one priority contrast and retry (`s06.md:145,212`, `u06-6.md:64,161-164`). | Name a separate recheck and changed attempt for each outstanding letter. Give students with additional flags a scheduled follow-up before the next assessment of that skill, with a separate five-minute slot per remaining route. Record the route, day and minutes in the receiving plans and handback schedule. Retain day 117 for its single priority retry. |
| `u06-1.md:63,83,106,129,152` | FIRM | lost | The instruction to drop the entire partner exchange removes the planned written synthesis. `scope-and-sequence.md:143` retains synthesis on the 45-minute path. In particular, day 97 loses the distinction between no listed solution and no solution, and day 98 loses the written explanation of preserved equality. | Drop the spoken exchange first. On days 97 to 99 retain two minutes of the seven for the individual written conclusion, giving 50 − 7 + 2 = 45 minutes. On day 96 retain the one-group and whole comparison within the independent sketch check before dropping the five-minute exchange. Specify the same arrangement on the four day pages. |
| `u06-1.md:72`; `opener.md:10` | FIRM | other | Day 96 promises one new printed item per student. The opener sends the family note, and `d096.md:11,18,28` correctly provides two student items, the note and the ticket. `materials.csv:203-205,207` also describes the practice sheets as one per student although the day pages display them for copying. | Set day 96 `new_print: 2`. State that the two student prints are the note and ticket. Specify the displayed originals and student-drawn copies of Tape sketches and Equation rows in the materials ledger, keeping Level hanger on the individual day 98 ticket. |
| `u06-1.md:79,81`; `s06.md:13` | SOFT | lost | The unit hook asks why the unknown pieces differ. The section elicits what six counts and the two lengths, so the contrast is present, but the explicit causal question disappears. | Include “Why are the missing lengths different when both ribbons total 30 centimeters?” in the ribbon discussion and the corresponding practice row. |
| `u06-1.md:44` | SOFT | handoff | “More than ten of thirty” fixes the threshold to a class of thirty. The opener and day pages correctly use more than a third, as required by `UNIT-PLAN.md:114`. | Replace the fixed count with “more than a third of the class.” |
| `record.md:14-56` | SOFT | other | The component record provides the detailed assessment fields. The generated class table supplies exit columns, but the piece gives no directions for using it as the quick record described in `LESSON-DAY.md:244-246`. | Identify the generated exit-column class list as the quick record and give its three marks, shown, with help and not yet. Explain when to keep the full component record. |

**Counts: 4 FIRM, 3 SOFT.**

**Data fixes for the lead:**

- `materials.csv:205`, Tape sketches, and `:207`, Equation rows. Change `per` to `room`, `kept_in` to `teacher file`, and the note to “Display one unfilled master. Each student copies the diagram and work lines on Unit 6 paper.” Retain their existing `made_day` and `used_days`.
- `materials.csv:206`, Level hanger. Retain `per=student` and `used_days=98 99`. Replace the unrelated assigned-letter note with “Print with the day 98 exit prompt on one half sheet. Return the marked drawing on day 99.”
- `handbacks.csv:110,112` currently provide only the initial five-minute priority route. Add separate follow-up rows once the additional receiving slots are allocated. The present plans supply no defensible additional day and minute to enter.
- No numerical changes to `items.csv` are needed for the five practice discrepancies.

**For the layer above:**

- `s06.md:265` prescribes 5 + 10 + 20 + 10 + 5 = 50 minutes at home. `DEFAULTS.md:8` and `LESSON-DAY.md:257-260` require 30 to 40 minutes on teaching days. Replace the home allocation with a 30-to-40-minute selection from the same items, retaining an explanation to the adult and the five-minute independent exit. The four existing home blocks total 40, 40, 40 and 35 minutes.
- `s06.md:145,212` allocates one changed retry per student on day 117. Specify where additional persistent errors receive a distinct earlier follow-up. A single assigned card cannot close several different error letters.

**For the layers below:** The day report identifies the missing student sentence frames, missing home calculation references, missing home cover routine and missing teacher check of the written comparison. Apply the section-level repair and shortened-path corrections to the receiving day pages without counting those faults again.

**Checked / not checked:**

- Read `u06-1.md`, `contrasts.md`, `family.md`, `hanger.md`, `opener.md`, `record.md`, `rows.md` and `tapes.md` in full.
- Checked the unit plan, relevant frame and scope-and-sequence lines, course defaults, engine rules, lesson-day rules, section-plan rules, applicable CSV rows, incoming and outgoing work.
- Both verbose day-shape reports found zero off-engine days or plans. The frame check reported zero failures.
- The filtered full lesson check stopped because the read-only sandbox had no usable temporary directory. The scoped lesson check with printing disabled reported zero failures across all four days and seven pieces.
- Day 117 has a plan and repair and retry materials. Its day page is unwritten, so delivery of the later handoff remains unverified.
- This was the promises and mechanical-check read. Independent timing and question-quality reviews belong to the other readers. No outside source was required for this comparison. No finding rests on memory.

**Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).**

<!-- read-hashes {"section:math-grade-6:6.1": {"courses/math-grade-6/u06-1/contrasts.md": "31354e6c917b3bc3", "courses/math-grade-6/u06-1/family.md": "26b1908951227e27", "courses/math-grade-6/u06-1/hanger.md": "4be4531a46321f1f", "courses/math-grade-6/u06-1/opener.md": "ec77262faedb209b", "courses/math-grade-6/u06-1/record.md": "6675c43dcdf64cbd", "courses/math-grade-6/u06-1/rows.md": "3ca305f079cf6ccf", "courses/math-grade-6/u06-1/tapes.md": "748e86318f96b08d", "docs/courses/math-grade-6/u06-1.md": "8eadba19fe6530e3"}} -->
