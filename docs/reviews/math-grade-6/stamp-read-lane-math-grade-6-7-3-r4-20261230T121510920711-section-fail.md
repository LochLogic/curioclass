STATUS: FAIL
Line: section math-grade-6 7.3

## Reader: clock (its own verdict: fail)

I read the complete section plan, all twelve supporting pieces, the unit plan, the relevant course rules and the supporting data. The ordinary lesson schedules fit their stated totals, including the shorter versions. The assessment marking schedule conflicts with the unit plan and understates the time needed to judge the component record. The section needs a correction before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-3.md:197-208`, `opener.md:24`, `u07-1/record.md:18-24` | FIRM | timing | The unit plan at `s07.md:182` allows 120 seconds per packet, or 60 minutes for 30. The section requires 210 seconds, or 105 minutes. Even its 135-second judgment allowance is short for a complete packet with separately written explanations. The record has 37 judgments. Fourteen can require reading written responses, including both zeros, three reflection explanations, position and temperature reasons, both distance interpretations, the debt explanation, both definitions and both infinitude explanations. Even allowing only three seconds for each remaining mark gives 14 × 5 + 23 × 3 = 139 seconds. Recording, cues and filing add 75 seconds, making 214 × 30 = 6,420 seconds, or 107 minutes, before any difficult answer. | Resolve the unit allowance with the lead. Budget 165 seconds for judgment, 40 for recording, 20 for cues and 15 for handling. That gives 240 seconds per packet and three 40-minute batches for 30 students. Update the section, opener and day 130 together. Keep every component. |
| `u07-3.md:80-84,98-104`, `materials.csv:260-265,294-296` | SOFT | other | The materials register covers the principal student sheets, but the board and the carried **Which is farther?** teacher page have no applicable material rows. The retained starred practice sheets also have only their original use day recorded. These pieces exist and the day headers identify the necessary earlier guide, so the lessons remain runnable. | Register the shared board and earlier teacher guide. Extend the use dates of the practice sheets that carry private stars through the corresponding second attempts. |
| `u07-3.md:98`, `opener.md:12-20` | SOFT | timing | Three minutes for the opening and desk preparation leaves six seconds per student before board writing. Allowing 30 seconds to write the opening leaves 150 ÷ 30 = 5 seconds each to file a return and place the prepared materials. This is possible with seat-ordered stacks and folders already at desks, but those conditions are unstated. | Specify that slips are sorted in seat order during marking, folders stay at desks and the new materials are stacked in distribution order during copying. Otherwise increase preparation by two minutes on days 127 to 129. |

Counts: 1 FIRM, 2 SOFT.

Data fixes for the lead:

- In `materials.csv`, add `Unit 7 display board,127,127 128 129 130,front table,room,Use a covered board or large paper for prompts and checks.,no`.
- Add `Which is farther?,127,127 128,teacher file,room,Keep the earlier opener with the starred prompts and keys.,no`.
- Change `used_days` for `Try again 126` to `126 127`, `Try again 127` to `127 128` and `Try again 128` to `128 129`. Retain the student's starred work with each sheet.

For the layer above: `s07.md:182` needs an owner decision on the day 130 marking allowance. Replace its two-minute allowance for day 130 with four minutes per packet, three 40-minute batches before day 131. Preserve the existing day 140 and product allowances. The initial reading total would become 240 minutes instead of 180. The component record and marking arithmetic above support the change.

For the layers below: Day 128's individual check and day 130's opening scans and no-copy feedback preparation need correction. The assessment marking fault is counted here once.

Checked / not checked:

- Checked the 50-minute and 45-minute schedules, the home schedules, desk preparation, paper movement, concurrent repair routes, starred retries and assessment marking for 30 students.
- Checked the feedback masters against the two five-minute packet openings and the separate day 129 repair.
- Verified that the numbered practice, retry, insert, assessment, record and feedback masters exist.
- Ran `python -X utf8 scripts/dayshape.py shape --course math-grade-6`. The course specifies a 50-minute block and at least 13 independent minutes on ordinary days.
- No once-a-week version is specified. The frame provides five meetings per week.
- Mechanical reports, question quality and broader hand-off review were left to the other readers as instructed. No outside source was needed for this timing review. Timing estimates use the brief's rates and untested scheduling estimates, without reliance on prior review records.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all twelve pieces, the unit plan and the relevant course and item records. I solved the questions, including the later retries printed on the feedback sheets, and checked the drawings and answer keys. One shared marking rule requires evidence that two exit tickets never request. The mathematical answers themselves are correct.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-3.md:108,170` | FIRM | key | The shared rule requires a complete reason and answer for “has it” and assigns “not yet” for missing reasoning. Day 129 explicitly includes checking “the reason.” E127 and E129 request no separate reason. A student who supplies the correct definition, inequality and ray on E127, or the correct inequality, three decisions and closed segment on E129, has met every requirement in `items.csv:1327,1329` and `s07.md:239,241`. The marking rule can reject that complete work. This breaks `lessons.txt:62,70`. | Specify that E127 earns “has it” for the defined variable with units, strict inequality and correct ray. E129 earns it for the upper inequality, three correct decisions and contextual graph. Require the infinitude reason on E128. Replace “both representations and the reason” on line 170 with “the inequality, three decisions and graph.” Apply the same correction to `d127.md:94` and `d129.md:12,95`. |
| `u07-3.md:152-153` | SOFT | content | After modeling 6.5 and 6.25, the plan says to repeat the split before asking for a rational point between 6 and 6.25. Continuing down the left-hand gap produces 6.125, the example answer to the next question. The plan does not specify which gap to repeat, so exposure is possible rather than certain. | Specify that the repeated split uses the gap from 6.5 to 7, producing 6.75. Reserve the interval from 6 to 6.25 for Together. Mirror this in `d128.md:45`. |
| `u07-3.md:138,232` | SOFT | content | The student goal and discussion question omit “finite” when describing a list that cannot contain every solution. The mathematical argument on lines 152 and 156 correctly concerns a finite list. | Write “I can test values and explain why no finite list contains every solution.” Ask how to disprove a claim that a finite list is complete. Mirror the goal on `d128.md:114`. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: For `s07-P128-10` in `items.csv:1463`, change the opening sentence to “Someone makes a finite list of solutions from least to greatest and says the list is complete.” Retain the existing mathematical key. Raise the item version.

For the layer above: none.

For the layers below: Apply the shared exit marking correction and day 128 clarifications above. The day 127 endpoint question has a separate finding in the days report.

Checked / not checked:

- Checked all 75 referenced item rows, including three earlier follow-ups and 24 questions on the two later feedback sheets. Checked corresponding wrong-answer records and the day 130 component record.
- Checked the SVG coordinates, intervals, endpoints and labels in the practice sheets and exit insert. The supplied drawings support the intended answers without printing the missing marks.
- Verified the teaching sources against [Writing and Graphing Inequalities](https://im.kendallhunt.com/MS/teachers/1/7/8/preparation.html), [Solutions of Inequalities](https://im.kendallhunt.com/MS/teachers/1/7/9/preparation.html) and [Interpreting Inequalities](https://im.kendallhunt.com/MS/teachers/1/7/10/preparation.html). Source rows 127A, 128A and 129A support the respective mathematical work.
- Verified source 120B and the M1 freezing reference against [NIST, SI Units: Temperature](https://www.nist.gov/pml/owm/si-units-temperature).
- The error predictions are marked from memory in the unit register. I independently solved the mathematics. No factual finding relies on memory.
- Mechanical checks, timing and handoff review were outside this reader's assigned scope. No unsafe question found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 12 supporting pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining sections’ handoffs. The instructional sequence and all three exit goals are present. The section needs corrections to its marking instructions and two repair routines before the final read. The receiving section also has conflicting directions that its writer needs to resolve.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-3.md:198,208`, `opener.md:24` | FIRM | handoff | `s07.md:182` assigns two minutes per packet, two 30-minute batches and one cue. The section assigns 210 seconds per packet, three 35-minute batches and two cues. For 30 students these are 60 and 105 minutes respectively. The difference affects the work due before day 131. The section's 37 judgments agree with `u07-1/record.md:18-24`. | Resolve the unit-level allocation described below. Preserve all 37 judgments and both response openings. Make the unit, section, opener and day 130 give the same marking and cue instructions. |
| `u07-3.md:108,170`, `opener.md:20` | FIRM | key | The general sorting rule requires a complete reason, and day 129 expressly budgets marking for a reason. `items.csv:1327,1329` require a definition, inequality and graph for E127, and an inequality, three decisions and graph for E129. Neither asks for a separate reason. Following the sorting rule literally can send a complete response to repair. E128 does ask for a reason. | Define *has it* by each exit's `steps` cell. Require the infinitude explanation on E128. For E129 replace “both representations and the reason” with “the inequality, three decisions and both included endpoints on the graph.” Carry the same distinction into days 127 and 129. |
| `u07-3.md:57,75`, `route-127.md:16`, `feedback-132.md:16` | FIRM | lost | The unit's error E repair at `s07.md:157` and `errors.csv:100` separates signed position from magnitude in columns. Both section repair promises retain that move. The printed routes give a prose comparison followed by a distance-only or debt-only retry. Neither directs the student working independently to separate the signed values and magnitudes into columns. | Put labeled position and distance columns on Try again 127, showing −22 and +17 with distances 22 and 17. Have students use them for −32 and +30. On Opening 132 give corresponding balance and debt columns for −42 and −16, then have students complete them for −41 and −39. Match the embedded day 127 route and board substitute. |
| `u07-3.md:76-77`, `feedback-132.md:18-20`, `opener.md:29` | FIRM | handoff | The day 132 F repair promises an open mark at 16.2 and G promises shading toward −14. The actual changed prompts and keys at `items.csv:1517-1518` stop at testing equality or the two candidate values. A student can pass either printed repair without correcting the graph feature that triggered it. | Add the endpoint mark to F and the shading direction to G in the two item rows and their look-fors. In the opener's minute-five check explicitly verify an open 16.2 and a ray extending right from open −14.1. |
| `u07-3.md:13`, `opener.md:10` | SOFT | content | The teacher explanation distinguishes refuting a graph from proving its whole solution set. Day 127 uses a failing test and then argues from position, but the opener leaves the limitation of one successful test implicit. | Add “One failed test can rule out a graph. One successful test cannot establish the whole ray. Use order to explain why every point on that side works.” |

Counts: 4 FIRM, 1 SOFT.

Data fixes for the lead:

- `items.csv`, `s07-P132-33` — Change the stem to “Test equality for x < 16.2. Mark the endpoint.” Require the false equality test and an open point at 16.2 in `answer`, `steps` and the matching sample.
- `items.csv`, `s07-P132-34` — Change the stem to “Test -15 and -14 for y > -14.1. Draw the solution ray.” Require the two decisions and rightward shading from open −14.1 in `answer`, `steps` and the matching sample.
- Preserve both item IDs and increment their versions. The E-route column directions can sit on the sheets around the existing questions.

For the layer above:

- `s07.md:182` — Reconcile the marking budget with the documented work. The section accounts for 135 seconds judging, 40 recording, 20 cueing and 15 handling, totaling 210 seconds per packet. If that allocation stands, specify 105 minutes in three 35-minute batches for day 130, one cue or new case per opening, and change the three assessments' initial reading total from 180 to 225 minutes. Preserve the existing allocations for days 139 and 140. Name P alongside A, B and C in the first opening, consistent with `s07.md:168` and `wrongs.csv:1338`.

For the layers below:

- Days 127 and 129 need the corrected sorting instructions, and day 127 needs the error E column repair. These are counted above.
- Days 128 and 129 need the home endpoint explanation. Day 130 needs a no-copy feedback route. See the days report.
- `u07-4.md:62,72` conflicts with the outgoing response promises at `u07-3.md:64-66,74`. Replace the secure student's justification of an earlier mark with `s07-P131-35` or `s07-P132-36` on the appropriate opening. Replace the day 132 distance retry of −36 with −38.5, matching `feedback-132.md:14` and `items.csv:1515`.
- `u07-4.md:111,136,161,198` needs to reserve the final two Teach minutes for the respective starred retries from E128, E129, M1-M4 and M5-M7. Preserve the five unmarked coordinate-retrieval minutes on day 131. The outgoing section supplies the prompts and keys, but the receiving day pages do not yet exist.

Checked / not checked:

- Checked all 72 section item rows against their references, the three exit stems, the seven packet tasks, F8 ownership, the feedback sheets, inserts, practice and retry masters, and the material and handback records.
- Checked the opening, solo and second-attempt assignments against all applicable error letters. Verified the separate day 131 packet and corridor response slots.
- Both `dayshape.py report` commands passed with zero days or plans off their engine. `frame.py check math-grade-6` passed.
- The full `lesson.py check` stopped because the sandbox had no usable temporary directory. Direct read-only calls to its day and piece checks and additional gates returned no FAIL for this section. Printed fit was not checked.
- This was the assigned promises and mechanical read. Independent timing and blind question solving were outside this assignment. No outside-source verification was required for these findings. The curriculum identifies its error predictions as from memory. No finding rests on my memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:7.3": {"courses/math-grade-6/u07-3/feedback-131.md": "27cf4e17811d6ed4", "courses/math-grade-6/u07-3/feedback-132.md": "9bb5df1fe34b929b", "courses/math-grade-6/u07-3/insert-127.md": "c110086c1cbc9e58", "courses/math-grade-6/u07-3/insert-128.md": "eb0710be9a5e0e03", "courses/math-grade-6/u07-3/key-130.md": "8f3bee3c7d47874d", "courses/math-grade-6/u07-3/opener.md": "f1ea5ad9cf964907", "courses/math-grade-6/u07-3/practice-127.md": "e3928fcfbd9a781f", "courses/math-grade-6/u07-3/practice-128.md": "b35a0b37749dcd0a", "courses/math-grade-6/u07-3/practice-129.md": "0ab29d17220fa290", "courses/math-grade-6/u07-3/route-127.md": "6cac112f4c3bd87d", "courses/math-grade-6/u07-3/route-128.md": "e4509aa5f200ee7f", "courses/math-grade-6/u07-3/route-129.md": "17158e6274a5cbfa", "docs/courses/math-grade-6/u07-3.md": "9c2f2f157908d24c"}} -->
