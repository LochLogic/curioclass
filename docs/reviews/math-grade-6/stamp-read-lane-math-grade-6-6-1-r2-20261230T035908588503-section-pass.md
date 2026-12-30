STATUS: PASS  
Line: section math-grade-6 6.1

I read the complete section plan, all seven non-day pieces, the unit plan, the relevant course rules and data rows, and the four day pages for alignment. Section 6.1 is ready for Claude's final read. The mathematical sequence supports the four exits, the diagrams agree with their questions, and the planned repairs have receiving slots. I found two SOFT issues in the section, along with data corrections and day-page discrepancies for their respective layers. No FIRM stands against the section plan or its pieces.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u06-1.md:84` | SOFT | content | The model introduces `x` as a variable and immediately uses a lowercase `x` as the multiplication sign in `6 x y = 30`. Students encountering adjacent-variable notation for the first time could read that as a product involving both unknowns. The following sentence establishes the intended meaning. | Write `6 × y = 30`, then `6y = 30`. Use the multiplication symbol in the corresponding day-page model. |
| `courses/math-grade-6/u06-1/tapes.md:12–24` | SOFT | other | The displayed master paraphrases `s06-P96-13` and `s06-P96-14`. It omits checking both totals, circling one group and comparing the whole labels. The student page and teacher directions supply those actions, so the work remains runnable. | Retain the two unfilled diagrams. Use the complete `[[s06-P96-13]]` prompt above them and `[[s06-P96-14]]` beneath them. Remove the duplicate abbreviated directions. |

Counts: 0 FIRM, 2 SOFT

**Data fixes for the lead:**

- `data/plans/math-grade-6/items.csv` has several practice items coded to the addition part of 6.NS.B.3 despite asking for other operations. Following `parts.csv:30–33`, change only `part` for `s06-P96-5` and `s06-P98-2` to `b`, `s06-P96-6` and `s06-P99-2` to `c`, and `s06-P96-7` to `d`.
- Match the three grade 5 retrieval rows to the owners explicitly named in `s06.md:41` and `days.csv:97`. Set `code`, `part`, `skill` for `s06-P96-9` to `5.NBT.B.7`, `a`, `m5-decimal-operations`, for `s06-P96-10` to `5.NF.B.4a`, `a`, `m5-fraction-times-whole`, and for `s06-P96-11` to `5.OA.A.2`, `a`, `m5-expressions`. In particular, finding three quarters of twelve is multiplication, while the current row calls it fraction division. Preserve the tasks, answers and unmarked status.
- `s06-P99-9` asks only for the multiplication check. The section plan at line 155 also requires labeling the factor and explaining why the check reverses division. Change the stem to “What multiplication checks your retry? Label the factor you divided by and explain why multiplying by it checks the division.” Add those two requirements to `steps` and the meeting sample. Keep the existing computation and answer, with an explanation that multiplying the quotient by the divisor restores the original dividend. Increment the item version.

**For the layer above:** The item metadata corrections above belong to the data layer. No change to the unit's goals, assessment demands, sequence or day budgets is needed.

**For the layers below:**

- `courses/math-grade-6/u06-1/d096.md:41–43` diverges from `u06-1.md:83` and `opener.md:14`. The day asks for two large digits per child in 60 seconds. At the section's three seconds per large mark, 30 × 2 × 3 = 180 seconds. Adding 45 seconds to attempt and 15 to confirm gives 240 seconds against 120 available, on both paths. Restore the plan's alternating-row display, one result per child, with 20 + 90 + 10 = 120 seconds. Restore the grade 5 retrieval scan of 30 expressions × 5 seconds = 150 seconds, with 60 seconds to attempt and 90 to correct, totaling 300 seconds.
- `d097.md:37,53` should say “Unless the repair opened class” before convening the group during On your own. The section plan at line 44 and `handbacks.csv:109` allocate one five-minute repair. The current reference to the largest *remaining* group can send a second group to the teacher after the whole-class repair. Keep other missed slips on their written correction.
- `d099.md:75–79` gives 35 home minutes and omits Together. This fits the general course range, but `s06.md:265` specifies 40 minutes including five guided minutes. Insert five minutes on `s06-P99-5` between Teach and On your own, with the adult checking the equation and multiplication before release.

**Checked / not checked:**

- Read `docs/pipeline/kit/lessons.txt` first, then the section plan, `opener.md`, `family.md`, `record.md`, `contrasts.md`, `tapes.md`, `hanger.md` and `rows.md`. Checked all required planning and engine references, the four complete day rows, the 51 section item rows, relevant wrong answers, standards parts, materials, handbacks, sources, source map, ledger and hard-to-see rows.
- Both requested `dayshape.py report` commands completed successfully. The reports found zero days and zero plans off their engines.
- The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check math-grade-6` returned zero failures.
- Ran the read-only lesson text and piece checks directly for this section. All seven pieces returned zero failures. The four days returned informational notes only. The course plan check returned no section-path failures. Printed page counts and physical half-slip fit remain unverified.
- All four blocks use the explicit engine. Day 96 totals 5 + 10 + 8 + 17 + 5 + 5 = 50 minutes. Days 97–99 each total 5 + 10 + 7 + 18 + 5 + 5 = 50. Dropping Partners preserves 45 minutes and the written conclusions. All four independent blocks exceed the 13-minute floor. The five-minute repair groups have concurrent named individual work.
- The section's guided checks fit the stated scan rates. Day 96 allows two model minutes, one labeling minute, 30 × 2 × 3 seconds of scanning and two feedback minutes, totaling eight. Day 97 uses 3 × (30 + 90 + 20) = 420 seconds. Day 98 uses 60 + 150 + 150 + 60 = 420 seconds. Day 99 uses 30 + 150 + 30 + 30 + 150 + 30 = 420 seconds. Fifteen pairs speak simultaneously. Day 98's 30 × 5 seconds of comparison reading fit the three minutes following individual writing.
- Checked the short independent routes. Day 97 uses 5 + 5 + 4 + 2 + 2 = 18 minutes. Day 98 uses 5 + 2 + 5 + 5 + 1 = 18. Day 99 uses 5 + 3 + 3 + 1 + 4 + 2 = 18. The stated marking totals also add up, with 30 × 20 seconds for sorting plus 12 × 20 seconds for corrections giving 14 minutes, or 16 minutes 40 seconds with twenty corrections.
- Checked the reading load with `lesson.words()`. Counting all student-page prompts, the exit, applicable practice sheet, longest assigned contrast and preceding exit gives 341, 217, 315 and 268 words respectively for days 96–99, before excluding teacher-read contexts. No required reading path identified exceeds 400 words. The family note has both languages. The component record includes every listed diagnostic and end-of-unit component. The record generator supplies the class tables.
- Checked the SVG content from source. The hanger has equal arms, one unknown box plus three identical unit squares on the left and eleven on the right. The stick tape has eight equal sections. The fractional tape has one known part labeled 5/12 and a stated total of 17/12. No factual diagram fault found. Visual quality was outside this read.
- Checked day 95's outgoing record and retry, the U, A, B, C and D repair routes, and day 100's receipt of E99. The receiving plan and day distinguish D, E and calculation slips. No required equipment, movement hazard or personal financial disclosure was found.

**Exit and assessment trace**

| Question | Where the required work is taught | Where I checked for an exposed answer |
|---|---|---|
| E96 | `u06-1.md:82–86`. Partition and bracket both tapes, define the letters, connect the equation and solve. The decimal operation is retrieved at lines 83 and 168. | Ribbon model, grouping and retrieval rows, Tape sketches, student page, opener, family note and assigned prior repair. The tank quantities and solved tape are reserved. |
| E97(a) | Lines 106–109. Substitution, true and false statements, strict boundaries, individual trials and a list with no solution. | The allowed inputs, worked equality, guided comparison, independent trials, early-finisher lists and prior tape. No completed table for the exit set. |
| E97(b) | Line 106 contrasts three allowed expression inputs with the single unknown in a separate equation. | The modeled expression and equation use different letters and values. The exit requires applying the distinction to its own set. |
| E98 | Lines 129–132. Matched removals, equal partitioning, nonzero divisors, equations and preservation of equality. | Both worked hangers, fractional model, independent equations, Worked contrasts and Level hanger. The exit drawing is unmarked and its solution is absent. |
| E99(a) | Lines 84–85, 129–131 and 152–154. Define a missing amount, write an additive equation, operate equally and check. | Hanger comparison, fractional tape, Equation rows, independent checks and E98 repair. The given sevenths and solution are reserved. |
| E99(b) | Lines 129–131 and 152–155. Recover a whole from fractional scaling, divide by a decimal multiplier and check by multiplication. | Fifths model, nine-share example, unfinished decimal row, retry and early-finisher story. No worked instance of the exit equation. |
| M1 and S1 | Lines 106–109 and E97. Test every candidate, reject equality at a strict boundary and distinguish no listed solution from no possible solution. | Section practice, repair contrasts, exit and relevant day 103 and 116 paper arrangements. Neither assessment's complete candidate case is supplied in practice. |
| M2a, M2b, S2a and S2b | Lines 84–85 and 106. Represent repeated quantities and distinguish allowable inputs from the solution of an equation. Section 6.2 continues expression writing before the diagnostic. | Section models, tapes and candidate work. Day 103 collects the expression before releasing the equation. Day 116 masks and separately releases its equation. |
| M3a, M3b, S3a and S3b | Lines 129–132 and 152–155, followed by E99. Equal operations, equation writing, rational calculation and substitution checks. | Practice records, contrasts, exits and assessment prompts. The assessment length pairs and their worked solutions are absent from the section's practice. |

- Verified the four cited base lesson narratives and their adaptation licenses against [Tape Diagrams and Equations](https://im.kendallhunt.com/MS/teachers/1/6/1/preparation.html), [Truth and Equations](https://im.kendallhunt.com/MS/teachers/1/6/2/preparation.html), [Staying in Balance](https://im.kendallhunt.com/MS/teachers/1/6/3/preparation.html) and [Practice Solving Equations and Representing Situations with Equations](https://im.kendallhunt.com/MS/teachers/1/6/4/preparation.html).
- The anticipated error patterns are marked from memory in the plan and register. Timing estimates are locally chosen and untested. No classroom trial, full blind key read or final read was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.1": {"courses/math-grade-6/u06-1/contrasts.md": "31354e6c917b3bc3", "courses/math-grade-6/u06-1/family.md": "26b1908951227e27", "courses/math-grade-6/u06-1/hanger.md": "4be4531a46321f1f", "courses/math-grade-6/u06-1/opener.md": "124808bee8df8f0a", "courses/math-grade-6/u06-1/record.md": "6675c43dcdf64cbd", "courses/math-grade-6/u06-1/rows.md": "3ca305f079cf6ccf", "courses/math-grade-6/u06-1/tapes.md": "748e86318f96b08d", "docs/courses/math-grade-6/u06-1.md": "6e509d0e7f5592b3"}} -->
