STATUS: FAIL
Line: section math-grade-6 6.6

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 49 non-day pieces, the unit plan, the applicable course rules and the relevant data rows. I traced the full and shorter schedules for one teacher and 30 students. The section is not ready for final read. The shorter schedules remove protected assessment and response time, and the final scoring allowance cannot cover the component record.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-6.md:113,121,132,140,151,162 | FIRM | timing | `scope-and-sequence.md:139,143` reserves the entire 45-minute assessment or response core in a shorter period. All three planned cuts retain five minutes of unrelated retrieval. Day 115 consequently gives P1 40 instead of 45 minutes. Day 116 loses the five-minute missing-component and checking period. Day 117 gives 5 + 5 + 20 + 10 = 40 response minutes instead of 45. The corresponding instructions are at `d115.md:60`, `d116.md:63` and `d117.md:80`. | Distinguish a scheduled 45-minute period from an unexpected delay. On the scheduled short path omit mixed practice. Retain 40 + 5 on days 115 and 116, and 5 + 5 + 5 + 20 + 10 on day 117. State this in all three plan blocks and day pages. Keep collection and every required check inside those budgets. |
| u06-6.md:148-149,164; opener.md:10; u06-1/record.md:26-52 | FIRM | timing | The record requires separate judgments on nine P1 and eighteen S components. `d117.md:88` requires checking the other entries against earlier evidence, reading changed explanations closely and entering M or R on each completed component. Even one three-second glance per component costs 27 × 3 × 30 = 2,430 seconds, or 40.5 minutes, before entering marks or reading explanations. The plan allows 30 minutes. The separate ten-minute retry sort cannot absorb that deficit. | Rebudget the final scoring with the lead. Allow four minutes per complete record, including checking earlier flags, reading revisions and entering component judgments. That gives 120 minutes for 30 records plus ten for retries. Spread the work over named sessions before the evidence is needed. Update the opener, section metadata, day pages and cumulative totals together. |
| opener.md:12; u06-6.md:119,138,159,174 | SOFT | timing | The repeated two-second scan assumes 60 seconds per class. At three seconds per single mark, each pass takes 90 seconds. Two passes leave 300 − 180 = 120 seconds for both calculations, directions, feedback and clearing. This is possible only with a very narrow visual check. Reading each complete written answer at five seconds would consume all 300 seconds. | Have students show one large result code or one identified place-value mark after computing. Budget 90 seconds per pass. Explicitly reserve the remaining 30 seconds of the first question and 90 seconds of the second for solving, feedback and clearing. |

Counts: 2 FIRM, 1 SOFT.

Data fixes for the lead: none. The existing full-period `days.csv` allocations can stay. The scheduled short-period instructions need correction in the plan and pages.

For the layer above: `s06.md:144` budgets 30 minutes for final scoring. Replace that allowance with an honest component-based budget. The proposed 120 minutes covers 30 records at four minutes each. Also reconcile the day 116 marking budget with the finding below. `scope-and-sequence.md:143` already supplies the correct shorter route.

For the layers below: Day 116 needs a revised marking calculation. Day 117 needs workable deadlines for checking routes, scanning repair sheets, checking independent changes, occupying early finishers and filing retries before the shorter audit. The shared short-period and final scoring faults are counted above only.

Checked / not checked:

- Checked the plan, opener, comparison grid, both short-paper masters, short key, all 22 repair sheets and all 22 retry sheets.
- Checked the component record, retained day 114 materials, applicable materials and handback rows, assessment allocations, preparation, marking, simultaneous work and paper movement.
- Checked the 50-minute and 45-minute routes and the one-child adaptations. The frame specifies five meetings a week. There is no separate once-a-week route.
- Ran the read-only `dayshape.py shape --course math-grade-6` reference command. Mechanical reports, question quality and general handoff review belong to the other readers under the narrowed brief.
- Timing figures are desk estimates using the brief's allowances. No classroom trial, rendered-page inspection or outside source verification was performed. No finding rests on a remembered external fact.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 49 non-day pieces, the unit plan, the relevant course rules and data, and the earlier teaching needed for the questions. The comparison and short assessment have substantial mathematical coverage. The section needs corrections before the final read, particularly where the graph key goes beyond the earlier teaching and where the response work repeats an existing solution.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-6.md:120`, `items.csv:980-981` | FIRM | ladder | P1f and P1g require straight, continuous graphs. Day 113, lines 41-45, teaches scales and individual points. Day 114, lines 41-53, teaches starts and changes using individual points. Day 33, line 62, tests alignment with a straightedge. None teaches why a constant rate applying to fractional inputs warrants drawing the intervening line. The assessment requires that distinction for the first time. | In section 6.5, teach the distinction using one constant-speed example with a fractional time between two plotted times. Demonstrate why points between the readings belong on the straight graph. Preserve the independent pay comparison. |
| `u06-6.md:163`, `ENGINES.md:108` | FIRM | content | The Respond engine specifies a parallel case during On your own. The section assigns only revisions of the returned assessment and additional explanations of existing work. Students have already seen the short key. The fresh independent case occurs only in the exit ticket. | Retain the required revisions and include a distinct, unworked parallel question for the assigned error during On your own. Give secure students a new case too. Keep the existing E117 case separate for the exit. Coordinate the allocation with unit field 7. |
| `u06-6.md:72`, `repair-e.md:12` | FIRM | content | The repair changes the original mathematical situation. Unit field 6, `s06.md:120`, says half of a length is 7. The sheet instead says adding half to a length to get 7 suggests 6.5. Adding one half to an unknown really does give 7 when the unknown is 6.5. The sheet omits the premise that makes this an incorrect model. | Begin with “Half of a length is 7 units. Writing x + 1/2 = 7 gives 6.5, but that adds half a unit. Half of 14 is 7.” Retain the partitioning instruction and tape. Make the same correction in field 4. |
| `u06-6.md:57,86`, `repair-s.md:12`, `retry-s.md:12-14` | FIRM | content | The decimal fraction-bar retry gives exactly the same quotient, 3, as its worked contrast. The same quotient was also modeled for a decimal fraction bar in `d100.md:41`. UNIT-PLAN rule 4, lines 98-106, requires both a new given pair and a new answer for fractions. Here the student can repeat the corrected quotient and division direction without evaluating the changed fraction. The unit plan itself specifies this retry. | Replace the retry with 4.14 over 0.9, giving 4.6. The reversed division gives 5/23. Change the unit and section entries, the item and wrong-answer rows, and the two printed SVG numbers. |
| `u06-6.md:41` | SOFT | key | Route C tells students that both inputs work before asking them to show why. The outputs remain independent calculations, but the wording supplies the domain decision that error C concerns. | Ask “For n in {0, 2}, which inputs can you use in 9n? Show the output for each input you accept.” Keep both outputs and the explanation in the key. |

Counts: 4 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`, `s06-X117s`: change the numerator to `4.14`, retain denominator `0.9`, set `compute` to `F(414;90)` and `value` to `23/5`. Update the answer and meeting sample to accept 4.6 or its equivalent.
- `wrongs.csv`, `s06-X117s`: change the reversed quotient to `5/23`, `compute` to `F(90;414)` and `value` to `5/23`. Retain error S.
- `items.csv`, `s06-X117c`: use the revised stem above.
- Add separate practice rows and keys for the new independent parallel cases. Preserve the existing assessment and exit IDs.

For the layer above:

- `s06.md:145,212` needs a response allocation that preserves revision and provides independent parallel practice, followed by the separate exit. Replace the route S numerical case as specified above.
- Section 6.5 needs the fractional-input graph teaching identified in finding 1. Its existing point and scale work establishes the prerequisites.

For the layers below:

- Day 115 has an ambiguous unit-rate question and an unasked scoring requirement.
- Day 116 gives away the requested domain list and has an extra S5 scoring requirement.
- Day 117 has a copyable explanation and an unnecessarily restrictive warm-up key. The section-level findings also affect the corresponding day pages.

Checked / not checked:

- Read all assessment, repair, retry and home questions. Inspected the comparison grid, tapes, area models, coordinate drawings and stacked fraction directly in their SVG code.
- Checked the day 115 adaptation against source `115A`, [Illustrative Mathematics, grade 6, unit 6, lesson 19](https://im.kendallhunt.com/MS/teachers/1/6/19/preparation.html). The source supports connecting representations. The fictional pay amounts are original givens.
- Days 116 and 117 are identified as original work in `source-map.csv:166-167`. The mathematical results were independently calculated. The predicted student errors are identified as from memory in `errors.csv:67-88`.
- Mechanical checks, timing and handoff review were left to the other readers as instructed. No rendered output was opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

Read the complete section plan, all 49 non-day pieces, the unit plan, the applicable course rules and ledger rows, and the incoming and outgoing handoffs. All 22 repair letters have matching retry masters, and the assessment items are accounted for. The section needs corrections before the final read. The shorter calendar loses required work, some repair instructions differ from the unit's promised actions, and the scoring instructions disagree with the record teachers actually use.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-6.md:113,121,132,140,151,162 | FIRM | lost | `scope-and-sequence.md:143` expressly retains the 45-minute assessment or response core and omits unrelated opening practice. The section instead drops Share on days 115 and 116 and Groups: second look on day 117. Each therefore retains only 40 core minutes. This loses five of P1's 45 independent minutes, the five-minute short-answer check and five of the ten repair minutes promised in `s06.md:60,67,145`. | Distinguish a scheduled 45-minute period from an unexpected interruption. On the scheduled shorter path omit Warm-up on all three days. Keep 40 + 5 on days 115 and 116 and 5 + 5 + 5 + 20 + 10 on day 117. Update the three `drop_first` entries and corresponding day instructions together. |
| u06-6.md:64,70,85-86,88; repair-c.md:12; repair-r.md:12; repair-s.md:12-16; repair-u.md:12-16 | FIRM | lost | `s06.md:118,133-134,136,145` promises each child the matching field 6 action. C supplies all three outputs to link instead of having students evaluate the labeled inputs. R asks students to match a substitution that the sheet never displays or asks them to perform. S prints the completed missing-factor equation to mark. U omits labeling the remaining length. The teacher models only the largest group's most frequent move, so other students cannot rely on that model to restore the missing actions. | Keep the contrasts. Have C evaluate the three labeled inputs, R write the zero substitution and mark the point, S complete the missing-factor equation, and U cover the known segment and label the remainder. Put those actions in field 4 and the corresponding student sheets. Preserve the independent retry cases. |
| u06-6.md:99; u06-1/record.md:14-16,26-56 | FIRM | handoff | The section directs teachers to use a three-level component record with a separate retry column. The existing record requires M or R for completed components and supplies one separate changed-trial and reason field. `d117.md:88-90` follows the existing record. A teacher following the section will record the final judgment differently. | Specify M or R for each completed revised component, pending for incomplete work, and the three descriptive levels for the separate retry only. Name the existing Priority, Changed trial and Reason fields. Keep the initial work and revision separate. |
| u06-6.md:64,68-89; repair-a.md through repair-v.md:12 | FIRM | content | Field 4 explicitly reserves its final column for the teacher. All 22 student repair sheets reproduce that column's direction. In several cases it supplies the result or operation the teacher was supposed to elicit, including the three outputs in C and the complete multiplication statement in S. | Keep the teacher's final column in the plan. Write student directions that require the corresponding annotation or calculation, leaving the part students must generate open. Keep the printed wrong and right contrasts required by `s06.md:145`. |
| u06-6.md:30; paper-116-2.md:62-68 | FIRM | lost | The section specifically promises a separate formula table for S6 and an order line. The master supplies two unstructured answer spaces. The actual Side 2 also has no formula table. | Provide a compact two-row formula table with space for each substitution, result and unit, followed by a separate S6b working line. Use the same arrangement on the master and the student-page version actually distributed. |
| u06-6.md:35,60; items.csv:1023 | SOFT | other | The plan asks for all listed codes in the item data. Route V lists 6.EE.A.1, 6.EE.A.3 and 6.EE.A.4, while its item row carries only 6.EE.A.1. The mathematical task and retry survive. The item schema accepts one primary code. | Keep 6.EE.A.1 as the primary code and record the two supporting connections in the item's practice note. Clarify that distinction in field 3. |

Counts: 5 FIRM, 1 SOFT

Data fixes for the lead: In `items.csv`, `s06-X117v`, retain `code=6.EE.A.1` and append `Also connects 6.EE.A.3 and 6.EE.A.4 through factoring and equivalence.` to `practice`. No change to the stem or answer.

For the layer above:

- `s06.md:144-145` says teacher-judged items are answered in the next day's first five minutes, then allocates day 117's first five minutes to mixed practice and its next five to written feedback. Specify that day 116 feedback lands in day 117's Return and repair block, minutes 6-10 on the full calendar and 1-5 on the shorter calendar.
- `s06.md:145` says N joins from exits only, while `wrongs.csv:1008` identifies the coefficient-squaring error N on S6a. Allow N from either the earlier exits or S6a. Retain its existing structure-group repair.

For the layers below: Apply the shorter-calendar correction to all three day pages and the S6 layout correction to day 116. The days report lists the independent handoff faults.

Checked / not checked:

- Checked the assessment component map, all 22 contrasts and retry stems, item references, material names, return records, earlier exit commitments and course-calendar rules.
- Both requested `dayshape.py report` runs found zero off-engine entries. The fallback `frame.py check math-grade-6` returned zero failures.
- The original filtered lesson check stopped because the sandbox supplied no writable temporary directory. The filtered rerun without browser printing exited 1 overall, with zero FAIL lines for this section. All 49 pieces reported zero failures.
- No rendered print inspection or independent timing and question review. No outside research was required for this handoff assignment. The error predictions are identified as from memory in `errors.csv:67-88` and `u06-6.md:190`.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.6": {"courses/math-grade-6/u06-6/comparison.md": "0f9f8d480f2a8796", "courses/math-grade-6/u06-6/key-116.md": "10e9ec33ba1f98de", "courses/math-grade-6/u06-6/opener.md": "bbeeacc17935142a", "courses/math-grade-6/u06-6/paper-116-1.md": "639c9533bc9ef7be", "courses/math-grade-6/u06-6/paper-116-2.md": "46d04f8ef786076b", "courses/math-grade-6/u06-6/repair-a.md": "e8c8bb5c459bf7f3", "courses/math-grade-6/u06-6/repair-b.md": "3474cb88afeae987", "courses/math-grade-6/u06-6/repair-c.md": "95b379899b77b389", "courses/math-grade-6/u06-6/repair-d.md": "14c1c6d9f13da0aa", "courses/math-grade-6/u06-6/repair-e.md": "e22c5db4617ab7dc", "courses/math-grade-6/u06-6/repair-f.md": "f8a1ce6de4afc955", "courses/math-grade-6/u06-6/repair-g.md": "bc72a0d71ef1a8eb", "courses/math-grade-6/u06-6/repair-h.md": "97dcc2c4afd5211e", "courses/math-grade-6/u06-6/repair-i.md": "c06b00f8c53caa4b", "courses/math-grade-6/u06-6/repair-j.md": "018fd61af4320f01", "courses/math-grade-6/u06-6/repair-k.md": "761a44d511f77763", "courses/math-grade-6/u06-6/repair-l.md": "d6bd87d19fcc4746", "courses/math-grade-6/u06-6/repair-m.md": "6c75bd7ef35f5453", "courses/math-grade-6/u06-6/repair-n.md": "9d9b8cdccbfb6361", "courses/math-grade-6/u06-6/repair-o.md": "b31ce52dbc1324df", "courses/math-grade-6/u06-6/repair-p.md": "1a63e21a1a73854e", "courses/math-grade-6/u06-6/repair-q.md": "a5202dd758e445cb", "courses/math-grade-6/u06-6/repair-r.md": "8bd2ec79000c14be", "courses/math-grade-6/u06-6/repair-s.md": "32ca89ef2188685c", "courses/math-grade-6/u06-6/repair-t.md": "a476507a2fe147bc", "courses/math-grade-6/u06-6/repair-u.md": "dbf9be87024a2f49", "courses/math-grade-6/u06-6/repair-v.md": "edc82ac98cb0477b", "courses/math-grade-6/u06-6/retry-a.md": "fcd5f125f48f7801", "courses/math-grade-6/u06-6/retry-b.md": "3c268783c07c8b97", "courses/math-grade-6/u06-6/retry-c.md": "7f2db289ac80663e", "courses/math-grade-6/u06-6/retry-d.md": "d236e713b39b3621", "courses/math-grade-6/u06-6/retry-e.md": "315b7414e03fc561", "courses/math-grade-6/u06-6/retry-f.md": "361f7c715f32a8bf", "courses/math-grade-6/u06-6/retry-g.md": "139d445b52364039", "courses/math-grade-6/u06-6/retry-h.md": "e7283533150d7b5e", "courses/math-grade-6/u06-6/retry-i.md": "5fa09d0b4ade58ab", "courses/math-grade-6/u06-6/retry-j.md": "b23ad363bc527d89", "courses/math-grade-6/u06-6/retry-k.md": "522d0eee26be48e7", "courses/math-grade-6/u06-6/retry-l.md": "502dd33c3c2969af", "courses/math-grade-6/u06-6/retry-m.md": "1d39548135b3a14f", "courses/math-grade-6/u06-6/retry-n.md": "df0be2835844d92a", "courses/math-grade-6/u06-6/retry-o.md": "672c55d4dc4ce19d", "courses/math-grade-6/u06-6/retry-p.md": "260122c150979fec", "courses/math-grade-6/u06-6/retry-q.md": "82bef49d42b082d8", "courses/math-grade-6/u06-6/retry-r.md": "fcd13625d0d02b93", "courses/math-grade-6/u06-6/retry-s.md": "deeeafbb0a6d901c", "courses/math-grade-6/u06-6/retry-t.md": "2eb8044408ea76d2", "courses/math-grade-6/u06-6/retry-u.md": "375a8e7d43afc8bd", "courses/math-grade-6/u06-6/retry-v.md": "fe57d7c25122a86a", "docs/courses/math-grade-6/u06-6.md": "bce010980f5251ee"}} -->
