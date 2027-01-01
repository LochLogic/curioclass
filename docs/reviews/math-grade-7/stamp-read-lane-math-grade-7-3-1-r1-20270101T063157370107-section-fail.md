STATUS: FAIL
Line: section math-grade-7 3.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all nine non-day pieces, the four day pages, the unit plan and the relevant course rules and ledger rows. I walked the schedules for one teacher and 30 students. The section's common timing instructions conflict with the scheduled opening, and the no-printer preparation requires substantially more time than the plan provides. Both problems carry into the shorter lessons.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-7/u03-1.md:85 | FIRM | timing | The plan reserves the last minute of **each** part for passing or filing. All four openings already require 60 seconds for the return, 120 for retrieval, 30 × 3 = 90 for the scan and 30 for feedback. That is 300 seconds before the reserved minute, or 360 against 300. Even the scan finishes 30 seconds into the reserved minute. Dropping Partners leaves this unchanged. | Replace the blanket reservation with specific transitions. In the opening allow 60 seconds for the return, 90 for retrieval, 90 for the scan, 30 for feedback and 30 to file and take out the next sheet. Make the corresponding changes on all four days. |
| docs/courses/math-grade-7/u03-1.md:83, 92, 116-117, 141-142 | FIRM | timing | The preparation allowance provides seven minutes for copying and checking. The no-printer routes on d034:67, d035:69 and d036:68 require 30 individual handwritten or traced exit sheets. Seven minutes gives 420 ÷ 30 = 14 seconds each. Day 34 alone has 17 numerical axis labels and eight data values. Even allowing just one second per number takes 30 × 25 = 750 seconds, before ruling the grids or writing headings. Days 35 and 36 require exact prompts of 26 and 47 words respectively. At just one second per word those take 780 and 1,410 seconds before drawing anything. | Give the no-printer route a separate first-use preparation allowance. For example, budget 30 sets at four minutes each, 120 minutes per day of material, for days 34 to 36, including the calibrated drawings and checks. State which cards are reusable and supply separate numbered response paper where needed. Keep the regular printed preparation figures for the printed route. |
| docs/courses/math-grade-7/u03-1.md:83-85, 129-132, 154-159 | SOFT | other | The relevant materials rows cover the work sheets, exits, record, family note and Graph 33. The common desk supplies and equipment are incomplete in the ledger. The earlier `rate folder` and `straight edge` rows end on day 33. The new rows do not account for the complete desk sets, closed trays or the transfer that must survive day 36. The day pages name most of these, so the ordinary printed route remains possible. | Add the common desk and equipment rows below. Extend the recorded life of the transferred measurement through day 37. |
| docs/courses/math-grade-7/u03-1.md:154 | SOFT | timing | Three two-minute rotations use six minutes. The subsequent two-minute repeat works if the three students choose different lids. If all three doubt the same lid, each gets at most 120 ÷ 3 = 40 seconds with it, including exchanges. The page has no rule for that collision. The original rounds allow 120 seconds apiece. | Before the repeat, assign one lid to each student in the trio and have them identify the doubtful reading for that lid from their own records. For a disputed reading on the same lid, let the trio compare the assigned student's repeat after each has completed an individual measurement. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead:

- In `materials.csv`, add `circle desk set,34,34 35 36 37,desk,student,"Numbered folder, pencil, notebook and scrap for showing responses. Optional calculator after estimation where named.",no`.
- Add `circle measuring tools,34,34 35 36 37,desk,student,"Checked millimeter ruler or paper scale. Keep available for missing measurements on day 37.",no`.
- Add `circle equipment trays,35,35 36,teacher storage,class,"Closed trays for 30 covered compasses on day 35. Ten trays of three clean plastic lids on day 36.",no`.
- Add `rim transfer,36,36 37,numbered folder,student,"Short loose thread and flexible transfer strip. Keep the marked length with the Rim graph slip through return and repair.",no`.
- Add `handwritten circle sets,34,34 35 36,numbered folder,student,"Without printing prepare 30 complete sets per day before first use. Allow 120 minutes per day of material including the individual exit diagrams, prompts, scale checks and response paper.",no`. The allowance is a planning estimate, untested.

For the layer above: `docs/courses/math-grade-7/scope-and-sequence.md:148` gives a 45-minute allocation of 3 minutes retrieval, 32 main work, 5 synthesis and 5 exit. `DEFAULTS.md:6` gives a four-minute minimum Warm-up. Specify that the first minute of the main allocation may be used for the return alongside the three retrieval minutes, making a four-minute opening. The remaining allocation would be 31 minutes main work, 5 synthesis and 5 exit. This resolves the ambiguity without cutting a return or an individual check.

For the layers below: The common repair scan overruns its final minute, days 35 and 37 need more sustained work for early finishers, and day 37 needs the equipment and time for the conditional measurement. Details follow.

Checked / not checked:

- Checked the 50-minute and 45-minute paths, the home paths, first-use preparation, individual equipment, passing, filing, collection, marking and both sizes of repair group.
- Checked the source dimensions and contents of the measurement sheets and slips, including Graph 33. No rendered copies or physical classroom trial were available.
- The course has five meetings a week. No once-a-week path or shorter-year fold applies to these four days.
- Mechanical checks, question quality, answer keys and curricular handoffs were left to the other readers as assigned. No outside source or memory-based factual claim was needed for this timing read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all nine non-day pieces, the unit plan, the relevant course rules and data rows, and the four days. The question review finds one FIRM. Day 36 schedules practice of the same unit-point interpretation that the exit separately scores. The other three exits use new cases and have mathematically sound answers.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u03-1.md:155` | FIRM | key | Lines 49, 52 and 54 reserve the individual unit-point explanation for exit 36. Line 155 has students interpret the same rule at one centimeter beforehand. `items.csv:390` asks for that prediction, and `d036.md:56` confirms exactly the explanation credited by `items.csv:353`. The new measurement and comparison pair do not change the answer to this separately scored question. This breaks UNIT-PLAN.md rule 4. | Keep the exit intact. In practice interpret zero and a diameter of 3 cm, giving a circumference of 3π cm. Retain the general rate and equation. Reserve the interpretation at 1 cm for the exit. Change the practice row and day confirmation together. |
| `docs/courses/math-grade-7/u03-1.md:186` | SOFT | content | “Why trust a point farther from zero?” suggests that distance from the origin alone establishes reliability. The valid comparison in `d036.md:52` assumes the same absolute measurement error. | Ask, “If two diameters have the same possible measuring error, why is that error a smaller fraction of the larger diameter?” Accept a comparison of the two error fractions. |

Counts: 1 FIRM, 1 SOFT.

Data fixes for the lead:

- `items.csv:390`, `s03-P36-5`. Change the stem to “Invented for practice. Explain what the class rule predicts at zero and at three centimeters across.” Change the answer, steps and positive sample to give zero at zero and 3π centimeters around for 3 centimeters across. Change the negative sample to “Three centimeters around gives 3π centimeters across.” Preserve the item ID and raise its version.

For the layer above: none.

For the layers below: Carry the practice change into `d036.md:56,79,116`. The days report lists the separate question faults. The repeated unit-point answer is counted here only.

Checked / not checked:

- Checked all nine pieces, including the SVG geometry, scales, labels, blank grids, printed rulers and exit masters. The drawings support the intended measurements.
- Checked the mathematical content against `sources.csv:29-32` and the linked preparation narratives for [How Well Can You Measure?](https://im.kendallhunt.com/MS/teachers/2/3/1/preparation.html), [Exploring Circles](https://im.kendallhunt.com/MS/teachers/2/3/2/preparation.html), [Exploring Circumference](https://im.kendallhunt.com/MS/teachers/2/3/3/preparation.html) and [Applying Circumference](https://im.kendallhunt.com/MS/teachers/2/3/4/preparation.html).
- Recomputed the invented mathematical cases independently. The predictions about errors A, G and I are marked as resting on memory in the unit register. I did not treat them as observed student results.
- Mechanical checks, timing and handoff review were excluded by the assigned reader role. No safety fault was found in the question materials.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all nine non-day pieces, the unit plan and the relevant course rules and ledger rows. The sequence from repeated square measurements through circular boundaries is consistent with the unit's goals. The record and exit masters carry the intended evidence. The section is not ready for a final read because its repair routine does not secure a second opportunity for students who miss the first repair.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-1.md:66-73,85; opener.md:18 | FIRM | handoff | `lessons.txt:40` requires a student who misses a repair to get a second try on a named day with its own minutes. The plan gives one fresh try in the next independent block. The receiving pages scan that try and stop. This affects H and I from exit 34, A from 35, G and I from 36 and A from 37. Day 37's radius contrast gives some further practice for A, but there is no general route for persistent misses. `u03-3/d044.md:43-52` gives priority to assessment and design errors and assigns only one row, so it cannot guarantee these students a second place. | Add a persistent-miss rule to field 4 and the opener. After the first repair, record any unresolved letter. Reserve a distinct short follow-up within named practice on days 36, 37, 38 and 39 respectively, with a fresh case for the recorded letter, a check and named work for everyone else. Preserve each day's first five independent minutes for yesterday's exit. Carry the assignments onto both sending and receiving pages and keep them on the short path. |
| u03-1.md:66 | SOFT | handoff | The plan says “more than ten of thirty,” while `s03.md:103`, `UNIT-PLAN.md:114` and the opener use more than a third of the class. These agree for 30 students but the fixed count is less useful for another enrollment. | Use “If more than a third of the class are nearly or not yet” throughout field 4. |
| family.md:12,16 | SOFT | lost | `s03.md:120` promises families an explanation of why circumference grows with diameter. Both versions of the note retain measuring, rearranging and choosing units, but omit the explicit diameter relationship. | Add a short sentence in each language saying that the distance around grows by the same factor as the distance across the center. |

Counts: 1 FIRM, 2 SOFT.

Data fixes for the lead: For the persistent-miss follow-ups, add the fresh practice rows and their corresponding wrong-answer rows once the receiving-day cases are selected. Keep the existing first-return and first-repair rows in `handbacks.csv`. Do not add a third handback for the original slip.

For the layer above: none.

For the layers below: Restore the specified retrieval numbers, planned contrasts and discussion, student supports, alternate-room materials and short-calendar arrangements detailed in the days report. Carry the persistent-miss rule onto the receiving days.

Checked / not checked:

- Read `u03-1.md`, `s03.md`, all nine pieces, the relevant frame and scope and sequence passages, `DEFAULTS.md`, the engine and lesson-day rules, the section-plan rules and the specified repository instructions.
- Checked section ownership, the record's exit and assessment columns, master data and dimensions, material names, source mapping, instrument use, error letters and adjacent-day promises.
- Both `dayshape.py` reports returned zero engine departures. The frame check returned zero failures.
- The full lesson check stopped because the sandbox had no usable temporary directory. The course-filtered equivalent with browser sizing disabled returned zero failures for all nine pieces and four days.
- Printed page fit and rendered appearance were not checked. Independent timing and blind question solving belong to the other readers.
- No external factual claims were needed for this handoff read. The predictions for A, G and I are marked from memory in `errors.csv:21,27,29`. I did not independently verify those predictions.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:3.1": {"courses/math-grade-7/u03-1/family.md": "b915ef493f77c69b", "courses/math-grade-7/u03-1/opener.md": "3211ad2909a12f96", "courses/math-grade-7/u03-1/record.md": "71f6f1c106312fcb", "courses/math-grade-7/u03-1/rims.md": "e0a5582bdac02b06", "courses/math-grade-7/u03-1/spans.md": "0b5168988b71ef8e", "courses/math-grade-7/u03-1/squares.md": "1d32cdbb428c1687", "courses/math-grade-7/u03-1/ticket-34.md": "70dacfdf11190768", "courses/math-grade-7/u03-1/ticket-35.md": "f1eb68a34db9b30e", "courses/math-grade-7/u03-1/ticket-36.md": "0d9227df451cc666", "docs/courses/math-grade-7/u03-1.md": "a0e766a5cad22808"}} -->
