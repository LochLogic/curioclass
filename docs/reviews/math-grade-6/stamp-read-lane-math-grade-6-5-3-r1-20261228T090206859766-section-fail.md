STATUS: FAIL
Line: section math-grade-6 5.3

## Reader: clock (its own verdict: fail)

I read the section plan, all three pieces, the five day pages, the unit plan and the relevant course rules and data. The section has two recurring timing faults for one teacher and 30 students. The prescribed scan rate is too fast, and four independent practice blocks leave early finishers without enough work. Both problems remain on the 45-minute path.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| opener.md:14, u05-3.md:63,85,109,132,155,178 | FIRM | timing | The opener allows two seconds per paper and requires checking everyone again after widespread misses. The brief requires at least three seconds for one mark. Two scans cost 30 × 3 × 2 = 180 seconds. On days 88, 90 and 91, the prescribed 120 seconds to answer and 60 to revise bring Together to 360 seconds before reteaching, against 300 available. Day 89 needs 240 + 60 + 90 + 60 + 90 = 540 seconds against 480. Day 92 needs 60 + 90 + 60 + 90 + 60 = 360 against 300, before the corrective explanation. Dropping Partners saves nothing inside these blocks. | Replace the two-second rule with a single large response mark after students calculate privately. On days 88, 90, 91 and 92 use 45 seconds to present and answer, 90 to scan, 30 to model and revise, 90 to rescan and 45 to finish. Prepare the starting records beforehand. On day 89 use 195 seconds for the continuation, then 60 to model and answer, 90 to scan, 30 to correct, 90 to rescan and 15 to finish. Carry these timings into the five day pages. |
| u05-3.md:86,110,133,156 | FIRM | one-adult | The first independent assignment on days 88, 89, 90 and 91 has no sustained follow-up for students outside the repair group. The day pages explicitly allow returning students to complete the same assignment in five of ten minutes on days 88, 90 and 91, and three of eight on day 89. That leaves 600 − 300 = 300 seconds or 480 − 180 = 300 seconds without further named work for a student who finishes at the returning group's pace. For example, P89-4 supplies both outside digits and asks for the missing tens step. Its multiplication check also has a separate three-minute allocation. This exceeds the two-minute limit in the brief and breaks lessons.txt rules 25 and 59. | Split the first block into the common five-minute task, three minutes on day 89, and a five-minute extension for students who do not attend repair. Give them a second partition to reconstruct and check on day 88, a second covered quotient place on day 89, a second started division on day 90 and a second proposed decimal quotient on day 91. Supply keyed cases and name the task returning students omit. Preserve the two separate repair rounds on day 91. |
| opener.md:16, u05-3.md:65 | SOFT | timing | The five supervised minutes for an absent student's exit have a duration but no scheduled placement. Taking them from the next opening would consume all 300 seconds already assigned to hand-back and retrieval or repair. | Name a separate supervised five-minute sitting before answers are shared. State when the returning student takes it and keep the previous slip private until then. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead: Add the four extension items to `items.csv` with corresponding `wrongs.csv` rows when their cases are written. Suggested unused IDs are `s05-P88-9`, `s05-P89-8`, `s05-P90-8` and `s05-P91-7`. The existing day totals can remain unchanged.

For the layer above: Revise `docs/courses/math-grade-6/s05.md:195`. Its home schedule totals 5 + 10 + 20 + 10 + 5 = 50 minutes. `DEFAULTS.md:8` and `LESSON-DAY.md:257` allow 30 to 40 minutes. Specify a 40-minute teaching-day home path, varying the model and practice allocations as needed, with five minutes reserved for the exit. All five existing home paths already total 40 minutes.

For the layers below: Apply the two recurring fixes above to the affected days. The days report lists additional faults originating in the individual pages.

Checked / not checked:
- Checked 30-student classroom timing, both classroom lengths, home timing, repair branches, preparation, collection, marking and physical materials.
- Verified the three section pieces, the earlier Place chart and the source rows for the generated exits. No once-a-week or compressed-year fold applies to days 88 through 92.
- Ran the course shape lookup. Mechanical reports, question quality and general hand-off review belong to the other readers under the narrowed assignment.
- No outside sources were needed. Timing judgments use the supplied thresholds and the written allocations. They are untested classroom estimates.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all three section pieces, the unit plan, the applicable course rules and the supporting data. The five planned exits have correct mathematics and fresh cases. One independent practice question repeats the calculation completed during guided instruction. The section needs that correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u05-3.md:109-110` | FIRM | content | Together completes 9.36 ÷ 8, including the exchange into 56 hundredths and the quotient 1.17. On your own then requires students to reconstruct that same exchange. `d089.md:51,57` and `items.csv:896,898` implement the repetition. This breaks `lessons.txt:43`, which requires a new case for independent work. | Keep the guided calculation. Replace the independent reconstruction with 8.76 ÷ 4, starting from three remaining tenths. Students exchange those tenths, include six hundredths and check that four times nine hundredths removes 36 hundredths. The quotient is 2.19. Change the corresponding day instruction and item row together. |

Counts: 1 FIRM, 0 SOFT.

**Data fixes for the lead**

- `items.csv:898`, `s05-P89-5`. Set `stem` to “Rebuild the last exchange of 8.76 ÷ 4 from the remaining three tenths. Check the last product with units.” Set `answer` and the meeting sample to “30 + 6 = 36 hundredths. Four times nine hundredths removes 36 hundredths.” Set `compute` to `3*10+6|36//4` and `value` to `36|9`. Require the exchange and the product with units in `steps`. Change the nonmeeting sample to “9 wholes each.”
- `wrongs.csv:916`, `s05-P89-5`. Change `shown` to “9 wholes each.” Keep error H. Raise the changed item and day versions.

**For the layer above:** none.

**For the layers below:** Change `d089.md:57` to direct students to the fresh exchange. The additional day-specific findings follow in the days report.

**Checked / not checked**

- Checked all planned exit answers, wrong-answer examples, independent cases, reserved assessment cases and the actual SVG labels and partitions in `rectangles.md`. The two rectangles correctly represent the supplied cuts. The missing areas and widths are unmarked.
- Checked `division.md`, `opener.md`, the earlier Place chart, the relevant item and error rows, and the case and skill ledger entries.
- Verified `source-map.csv:80-84` against the preparation narratives for [partial quotients](https://im.kendallhunt.com/MS/teachers/1/5/9/preparation.html), [long division](https://im.kendallhunt.com/MS/teachers/1/5/10/preparation.html), [decimal continuation](https://im.kendallhunt.com/MS/teachers/1/5/11/preparation.html), [decimal dividends](https://im.kendallhunt.com/MS/teachers/1/5/12/preparation.html) and [decimal divisors](https://im.kendallhunt.com/MS/teachers/1/5/13/preparation.html). These support the mathematical methods. The particular exercises are local calculations.
- The predicted errors are explicitly from memory in the section plan and error register. I independently calculated their mathematical consequences.
- Mechanical checks, timing and handoffs were excluded by the assigned division of work. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the full section plan, its opener, Division rectangles and Covered division records against the unit plan, course rules, relevant ledger rows and receiving pages. The division sequence, assessment reservations and named repair routes are substantially intact. Three discrepancies need correction before the final read, including a conflicting repair assignment and a short-day cut that loses the planned synthesis.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `handbacks.csv:104`, `u05-3.md:179` | FIRM | handoff | The ledger assigns the E91 small group to the **first** five-minute round on day 92. The section plan, `d091.md:93` and `d092.md:52` all assign it to the **third** round. Following the ledger puts the group on a different calculation. | Change the note on the `91,92,s05-X91` row to specify the third five-minute round. Keep the five minutes and the widespread Warm-up alternative. |
| `u05-3.md:99,110–112`, `s05.md:162` | FIRM | lost | The unit specifically assigns day 89 five synthesis minutes. The section assigns the comparison of fractional and decimal stopping points solely to Partners, then drops Partners first. The remaining independent tasks never compare the two stopping points. The 45-minute route therefore loses the synthesis required by `scope-and-sequence.md:143`. | On the short route, retain an individual comparison of `5/8` and `0.625` within the final independent minutes, replacing a repeated reconstruction. Drop the partner exchange. State this substitution in the plan and `d089.md:88`. |
| `u05-3.md:201`, `opener.md:10–16` | FIRM | lost | The plan promises raised blank grids, including on exits, consistent with `s05.md:191`. The opener and all five teacher pages omit that accommodation. Enlarging blank spaces and taking dictation do not supply the promised tactile grid. `LESSON-DAY.md:313–314` requires the opener and teacher page to stand alone. | Add the raised blank grid option to the opener’s supply and access directions. Specify that it remains available on exits, without prepositioned numbers, place labels or suggested steps. |
| `u05-3.md:185`, `items.csv:888,895,915` | SOFT | other | The three quoted discussion questions differ from their actual item stems. The underlying questions remain recognizable, although the day 89 item asks for multiple steps where the plan says one. | Use the exact stems of `s05-P88-3`, `s05-P89-2` and `s05-P92-2` in field 7, or identify them by item ID without presenting abbreviated wording as quotations. |

Counts: 3 FIRM, 1 SOFT.

**Data fixes for the lead:** In `data/plans/math-grade-6/handbacks.csv:104`, retain the existing row identifiers, part and minutes. Replace `note` with `Return face down at opening. Third five-minute round for a small group. Move one widespread repair to Warm-up instead.`

**For the layer above:** Reconcile `s05.md:195` with `DEFAULTS.md:8` and `LESSON-DAY.md:257–260`. The unit prescribes 5 + 10 + 20 + 10 + 5 = 50 minutes at home. The course and shared teaching-day rule allow 30 to 40. Replace the unit’s fixed home allocation with a 30-to-40-minute teaching-day route preserving the model, independent work, explanation to the adult and original exit. Retain its separate assessment and revision requirements. All five current home blocks total 40 minutes.

**For the layers below:** The days report identifies missing home handoffs, a previously solved repair, a missing home item reference, an omitted contrast, discrepancies in planned work allocations and a missing partner-check routine. The day 89 short-route correction and common grid accommodation above also need to reach the teaching materials.

**Checked / not checked:**

- Read all three section pieces, the full section and unit plans, applicable course rules and targeted data rows. Traced the incoming day 87 promises and outgoing days 93–95 arrangements.
- Verified the section’s exit wording against all six exit rows, its model withdrawals, materials, planned practice, repair letters and assessment reservations.
- Both requested `dayshape.py report` commands reported zero engine faults. The course shape and `frame.py check math-grade-6` also passed.
- The filtered full `lesson.py check` stopped because the sandbox had no usable temporary directory. The scoped `lesson_course.py math-grade-6 88 92` check with browser rendering disabled reported zero failures across the five days and three pieces. Printed fit remains unchecked.
- This was the assigned promises and mechanical read. Independent timing and question-solving reviews remain with the other readers. No outside source lookup was required for these findings. None rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:5.3": {"courses/math-grade-6/u05-3/division.md": "b380ce7dbf8844c6", "courses/math-grade-6/u05-3/opener.md": "6af8b8c0dd441263", "courses/math-grade-6/u05-3/rectangles.md": "4cfef337dd5db13c", "docs/courses/math-grade-6/u05-3.md": "ce1aabda63cda13e"}} -->
