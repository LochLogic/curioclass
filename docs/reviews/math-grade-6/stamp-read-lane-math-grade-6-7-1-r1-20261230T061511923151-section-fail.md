STATUS: FAIL
Line: section math-grade-6 7.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 13 supporting pieces, the unit plan, the relevant course rules and data, and days 120 through 123. The scheduled parts total 50 minutes each, but the section requires more individual checking than its opening minutes permit. The parallel assignments during repairs also leave substantial gaps for students who finish quickly. The compressed-year schedule has no allocated time for its additional ordering task.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u07-1.md:79,97-98,123,148,173,190` | FIRM | timing | The plan requires scanning all 30 sheets after each question and checking corrections before moving on. Each two-minute reasoning slot needs at least 30 × 3 = 90 seconds for the first scan and 10 × 3 = 30 seconds for corrections. That consumes all 120 seconds before students read, calculate or receive feedback. Day 120 also returns the previous slip here. Its four-minute decimal review has the same problem twice, with 2 × (90 + 30) = 240 seconds before either explanation. Both classroom lengths retain these demands. | Limit the individual teacher scan requirement to the designated Together checks and the opening thermometer check. Have everyone record the mixed-practice answers, then check against the teacher's displayed working. Allow 15 seconds to open folders and follow the cue, 45 to solve, 30 to model and 30 to correct in the reasoning slot. Use 90 seconds to calculate, 60 to demonstrate and 30 to revise for the algorithm. Preserve day 120's split across Warm-up and Teach. Use two minutes per decimal retrieval with a class check. Update all four day pages and the opener accordingly. |
| `u07-1.md:79,100,126,151,176`; `courses/math-grade-6/u07-1/opener.md:10` | FIRM | one-adult | The first five independent minutes require the teacher to coach one group. The other students have too little sustained work. Even allowing 120 seconds for day 120's two unit labels and counting 41 spaces, 120 seconds for day 121's five missing labels and fold check, 90 seconds for day 122's arrow and turned sketch, and 150 seconds for day 123's reconstruction of a simple fraction such as -1/2, the respective gaps are 180, 180, 210 and 150 seconds. The day pages give no next task until the repair ends. The same gaps occur at 45 minutes. | Let students without a repair start the following independent tasks immediately after their opening assignment. Give early finishers a continuing written verification using another representation. On days 120 and 122 have them redraw the scales in the other orientation and explain corresponding positions. On days 121 and 123 have them reconstruct the placement with a second partition and justify why it agrees. Print the continuation on the student pages. Keep one five-minute repair for students with a cue. |
| `u07-1.md:148-153,173-178`; `docs/courses/math-grade-6/scope-and-sequence.md:147,159,162` | FIRM | timing | The compressed-year route folds day 123 into day 122 and requires ordering a mixed signed set immediately after comparisons. Day 122 already spends 5 + 10 + 5 + 20 + 5 + 5 = 50 minutes, or 45 without Partners. Its independent work is fully assigned as 5 + 10 + 5 minutes. There is no second card sort on day 122 to remove. Even a five-minute ordering task makes 55 or 50 minutes respectively. | Write a compressed-year alternative in the plan and day 122. Keep five minutes of repair, allow five for the turned comparison, five for the fraction comparison and its explanation, then five to order a mixed signed set and justify neighboring positions. Retain the five-minute exit. Drop Partners only on the 45-minute route. Give the mixed task a printed prompt, key and item row. |
| `u07-1.md:77`; `opener.md:10`; `record.md:8-16` | SOFT | timing | Eight preparation minutes leave three minutes after copying. Filing 30 slips and laying out 30 covered exits allows 180 ÷ 30 = 6 seconds per seat, including movement, before arranging practice, pencils and scraps. Day 120 also requires 30 private component records. A prepared room could manage the ordinary distribution, but the first day's extra preparation has no separate allowance. | Prepare numbered folders, reusable folded covers and the 30 individual record forms as a separate unit-opening preparation job. State its estimated minutes and distinguish it from the daily eight minutes. Keep class summary tables in the teacher file. |
| `u07-1.md:77-81`; `data/plans/math-grade-6/materials.csv:242,260-265` | SOFT | other | The daily materials headers name a board and teacher key, but the materials rows covering these four days do not. The Exit slip 123 row also calls for an attached drawing although that exit uses a written chain and has no insert. The generated keys and ordinary paper alternatives make the lessons possible. | Add room-level rows for the board or paper display and the generated daily keys. Remove the attached-drawing instruction from the Exit slip 123 row. |

Counts: 3 FIRM, 2 SOFT.

Data fixes for the lead:

- In `materials.csv`, change the `Exit slip 123` note to `Number the half slip. Return privately.`
- Add `Unit 7 board,120,120 121 122 123,front table,room,Use large paper for displays if needed.,no`.
- Add `Daily teacher keys,120,120 121 122 123,teacher file,room,Keep the generated answer key for each day private.,no`.
- For the compressed route, add practice item `s07-P122-10`, day `122`, unit `7.1`, code `6.NS.C.7a`, part `a`, judged `teacher`. Suggested stem is “Order -2.4, -0.4, -3/10 and -0.2 from least to greatest. Explain each neighboring position.” The key is `-2.4 < -0.4 < -3/10 < -0.2`, with the three corresponding left-to-right comparisons. Add the matching wrong-answer row for reversing negative order. Use this item only on the compressed route.

For the layer above: none. The existing course budgets can accommodate the changes.

For the layers below: Apply the shared opening and parallel-work fixes to all four days. Add the compressed route to day 122. The additional day-specific timing findings follow.

Checked / not checked:

- Checked the section's timing against `s07.md`, the selected frame and scope lines, `DEFAULTS.md`, the applicable engine and lesson rules, and the relevant CSV rows.
- Checked the 30-student paper quantities, previous slips, feedback folders, practice and retry sheets, exit inserts, record and family note. The day 119 slip exists.
- Ran `python -X utf8 scripts/dayshape.py shape --course math-grade-6`. The reported block is 50 minutes with a 13-minute individual-work floor.
- Timing estimates are desk calculations using the brief's scan assumptions. They are untested in a classroom. No outside sources or memory-based evidence were needed.
- Mechanical reports, content judgments, key solving and general hand-off review were left to the other readers as assigned. No printed output was rendered.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 13 supporting pieces, the unit plan, the relevant course rules and data rows, and the four days. The exit questions have correct mathematical answers and usable drawings. Two faults need correction before the final read. The day 122 practice sheet reuses the guided drawing for independent work, and the day 123 practice sheet and plan specify a different interval from the keyed question.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| practice-122.md:12-16, u07-1.md:150-151 | FIRM | content | The guided warmer-direction task and independent comparison use the same drawing with both dots already present. The student has already marked the increasing direction on that exact pair before checking its order. This breaks lessons.txt:43, which requires a fresh independent case and specifically includes reuse of the guided drawing. | Give Together its own thermometer with only the dot at -2.4 and two-tenths intervals. Give On your own a separate, initially unmarked-by-the-student thermometer with the two dots at -2.4 and -0.4, using tenths. Keep the comparison and its positional defense. Make the same change in d122.md:123,139 and its teacher directions. |
| u07-1.md:176, practice-123.md:23 | FIRM | key | Both specify an interval from -1.6 to -1.15. The actual question and key in items.csv:1416 use -1.55 to -1.15. The mark for -13/10 is two thirds of the way across the first interval and five eighths across the second. A correct scaled drawing on the practice sheet cannot match the keyed interval. Also, -1.6 is reserved for M3 in s07.md:63,277. | Use -1.55 and -1.15 in the section plan and practice sheet. Retain the existing item and key. The mark is -1.3, 0.25 right of the left endpoint and 0.15 left of the right endpoint. |

Counts: 2 FIRM, 0 SOFT

Data fixes for the lead: none. Retain the existing s07-P123-8 row.

For the layer above: none.

For the layers below: Separate the day 122 guided and independent drawings as described above. The days report lists the additional question and key faults.

Checked / not checked:

- Checked the four planned exits, their answers, likely errors, reserved cases, practice sheets, retry sheets, exit inserts, family prompt and component record.
- Read the SVG code, including the tick spacing, labels and dot coordinates. The illustrated quantities are mathematically correct.
- Verified sources.csv:76-79 against [Positive and Negative Numbers](https://im.kendallhunt.com/MS/teachers/1/7/1/preparation.html), [Points on the Number Line](https://im.kendallhunt.com/MS/teachers/1/7/2/preparation.html), [Comparing Positive and Negative Numbers](https://im.kendallhunt.com/MS/teachers/1/7/3/preparation.html) and [Ordering Rational Numbers](https://im.kendallhunt.com/MS/teachers/1/7/4/preparation.html). Verified source 120B against the [NIST temperature table](https://www.nist.gov/pml/owm/si-units-temperature).
- The predicted student errors are identified as from memory in the plan and error register. The mathematical conclusions in this report were independently calculated.
- Read the course shape with dayshape.py shape. Mechanical gates, timing and handoff reviews were left to the other assigned readers. No rendered-print inspection was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 13 companion pieces, the unit plan, the applicable course rules and ledger rows, and the receiving pages for the promised handoffs. The ordinary sequence carries the four exit goals and initial repairs. The section is not ready for final reading because several promises disappear between versions, including a second opportunity after an unsuccessful repair and the compressed-calendar lesson.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-1.md:59,79 | FIRM | handoff | The repair sequence ends after one changed try. `lessons.txt:26` requires a second place when that repair fails. The receiving instructions at d121:57, d122:54, d123:54 and d124:57 finish with checking the attempt. The following days take their groups from a different exit. No subsequent slot receives persistent A, B, P, L or C misses. | Add a named two-minute follow-up within the next day's guided work, replacing an existing repeated example. Route persistent A to day 122, B/P/L to 123, C from E122 to 124 and C from E123 to 125. Give each letter its own written reconstruction and check. Preserve the newer exit's five-minute repair. Carry the instructions through the receiving plans and pages. |
| u07-1.md:148-153,173-178 | FIRM | lost | `scope-and-sequence.md:147,159,162` expressly folds day 123 into 122 on the shorter-year calendar. Neither day block provides that route. Both day pages merely drop Partners for a shorter period. Omitting day 123 therefore loses its mixed ordering, E123 and the identified evidence for day 124. | Write the combined route for both period lengths. Retain the opening, thermometer model, guided comparison and E121 repair. Use the mixed-set ordering immediately after paired comparison work, omit the repeated card sort, and preserve both independent exit prompts. Name the papers, feedback route and day 124 priority rule. One possible allocation is 5 + 10 + 5 + 20 + 5 + 5 = 50, with 15 instead of 20 independent minutes for 45. |
| u07-1.md:79,123,148,173 | FIRM | handoff | The plan promises private return and action during the warm-up. `handbacks.csv:136-139` names only five On your own minutes, with an untimed opening in the note. Unlike X119 at rows 134-135, none of X120 through X123 has a named return minute. The receiving pages allocate the opening's entire five minutes to two and three minutes of practice. `lessons.txt:17` requires time for opening the folder and using the cue. | Identify the first mixed-practice minute as the private return and first mark, as on day 120. Put that minute in the sending and receiving instructions and matching Warm-up rows. Preserve the separate five-minute repair. |
| u07-1.md:176; practice-123.md:23 | FIRM | content | The planned changed gap runs from -1.6 to -1.15. `items.csv:1416`, including its stem, answer, steps and sample, uses -1.55 to -1.15. The student page at d123:145 pulls the latter. Teachers using the separate master and the generated key would check different endpoints. The unit also reserves -1.6 in M3 at s07:63,277. | Use -1.55 to -1.15 in the section plan and practice master, retaining the existing item row and the insertion of -13/10. |
| practice-120.md:12; practice-121.md:20,24; practice-122.md:20; practice-123.md:12 | FIRM | lost | The separately printable practice masters omit instructions that the corresponding item rows require. Examples include why 4 alone is unclear, explaining the upright interval size and the two-reflection finish, why distance alone can fail, and the one-tenth scale for the card strip. `LESSON-DAY.md:54-59` and `lessons.txt:11` require the questions to stay together across copies. The card strip has only one labeled tick, so its interval cannot be recovered uniquely from that master. | Pull the corresponding stems into the masters by item ID, preserving their drawings and contextual givens. Synchronize P120-4, P121-7/8, P122-8 and P123-3 in particular. Check the remaining shortened master instructions against their full rows in the same pass. |
| opener.md:10 | SOFT | other | The opener supplies operating directions but no plain-language error register or explanation of why the model works, both assigned to the opener by `LESSON-DAY.md:32-34`. The individual days contain the relevant explanations. | Add a compact explanation of equal units, reflection and increasing direction, followed by the five error letters and their distinct repair moves. |
| record.md:14; materials.csv:265 | SOFT | other | The record and d120:28 require one private record per student. The materials row says `per=room`, although its note correctly says one copy per student. | Change `per` to `student` and retain the teacher-file location. |
| materials.csv:242 | SOFT | other | Exit slip 123 is described as having an attached drawing. E123 is text only, and d123:18 correctly calls for no insert. | Remove the attached-drawing instruction from this row. Retain numbering and private return. |

Counts: 5 FIRM, 3 SOFT.

**Data fixes for the lead**

- In `handbacks.csv`, add `120,121,s07-X120,Warm-up,1`, `121,122,s07-X121,Warm-up,1`, `122,123,s07-X122,Warm-up,1` and `123,124,s07-X123,Warm-up,1`. Leave `error` empty and specify the first mixed-practice minute and the appropriate opening mark in `note`. Retain the existing five-minute On your own rows.
- In the existing repair-row notes at lines 136-139, name the persistent-miss follow-up day, part and two minutes. Record the corresponding second-try prompts in `items.csv` when written.
- In `materials.csv:265`, set `Component record.per` to `student`. At line 242, change the note to “Number the half slip. Return privately.”
- In `materials.csv:237`, change `Repair choices.used_days` from `119` to `119 136`. Day 119:63 files the marked factor work, and u07-5.md:16,84 explicitly brings it back.
- Keep `s07-P123-8` as written. Synchronize the two prose copies.

**For the layer above:** none. The existing scope supplies the calendar fold, and the unit's reserved assessment values allow the corrected practice interval.

**For the layers below:** Carry the second opportunities, named return minutes and compressed-calendar route onto the affected day pages. The separate day report covers the additional page-level discrepancies.

**Checked / not checked**

- Read the section plan and every companion piece, days 120-123, s07.md, DEFAULTS.md, applicable scope and frame lines, engine and lesson rules, and matching CSV records.
- Traced the day 119 decimal repair to day 120, the factor notes to the day 136 plan, and E123 to day 124. Day 136 itself is unwritten.
- Both requested day-shape reports passed. The plans report found zero engine faults.
- The ordinary lesson check stopped because the sandbox had no writable temporary directory. Its no-render rerun reported zero failures for all 13 section pieces. `frame.py check math-grade-6` passed.
- Verified the freezing reference against [NIST, SI Units: Temperature](https://www.nist.gov/pml/owm/si-units-temperature). The predicted errors are identified as from memory in the supplied plan and register.
- This was the promises read. I did not independently assess classroom pacing, blind-solve the assessment, or inspect rendered print layouts.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:7.1": {"courses/math-grade-6/u07-1/family.md": "e5071a85299c73bd", "courses/math-grade-6/u07-1/insert-120.md": "0fafab3b64d5db1f", "courses/math-grade-6/u07-1/insert-121.md": "b81835059ff7f069", "courses/math-grade-6/u07-1/insert-122.md": "4695bf5a0b3b04e9", "courses/math-grade-6/u07-1/opener.md": "3f770ac09e32bc96", "courses/math-grade-6/u07-1/practice-120.md": "bfd77aea4c8bfb45", "courses/math-grade-6/u07-1/practice-121.md": "b6aca58e5feeb283", "courses/math-grade-6/u07-1/practice-122.md": "22cf40769f925463", "courses/math-grade-6/u07-1/practice-123.md": "92937ad021823c06", "courses/math-grade-6/u07-1/record.md": "b882337244ccc4f2", "courses/math-grade-6/u07-1/route-121.md": "00c7bb5e7f588adc", "courses/math-grade-6/u07-1/route-122.md": "ba0e26b76a447099", "courses/math-grade-6/u07-1/route-123.md": "098be25e108aa380", "docs/courses/math-grade-6/u07-1.md": "f2b75bed422a07bf"}} -->
