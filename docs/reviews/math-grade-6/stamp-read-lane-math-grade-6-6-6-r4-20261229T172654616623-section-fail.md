STATUS: FAIL
Line: section math-grade-6 6.6

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 49 supporting pieces, the unit plan and the relevant course rules and data. I walked the full and shortened schedules for one adult and 30 students. Three timing faults need repair before the final read. The scheduled reductions themselves preserve the assessment and response blocks.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-6/u06-6/opener.md:12`, `d115.md:34`, `d116.md:32`, `d117.md:34` | FIRM | timing | All three openings allow two seconds per student per result. The brief's minimum for even one mark is three seconds. Each scan therefore needs 30 × 3 = 90 seconds against 60 supplied. Reading both written results at five seconds each consumes 30 × 2 × 5 = 300 seconds, the entire opening before calculation or feedback. This affects all three full days. | Replace the two-second instruction throughout. Have students calculate first, then reveal answer choices and raise one large selection mark. For the first question allow 20 seconds to calculate, 5 to select, 90 to scan and 5 to confirm. For the algorithm allow 70 seconds to calculate, 5 to select, 90 to scan and 15 to confirm and clear. Have students check backward while the teacher scans. |
| `docs/courses/math-grade-6/u06-6.md:142`, `d116.md:40,46,61` | FIRM | one-adult | When S2b must remain hidden, a student who has completed everything else already knows the sole gap. The first 60 seconds flag it. During the subsequent 180-second key comparison, the only assigned work for that student is locating unfinished steps again. Even allowing another 30 seconds to locate the gap leaves 150 seconds without work. The full, short, board and pending home paths share this problem. | Give students without keys three minutes of silent checking against their own work. Allocate one minute to trace both length substitutions, one to verify the three property transformations and one to recompute the cube results. Keep pencils down and S2b hidden. Retain the separate supervised completion and later Share. |
| `docs/courses/math-grade-6/u06-6.md:163`, `d117.md:48` | FIRM | timing | The repair scan starts at 3:30. Its remaining 90 seconds equal 30 × 3 seconds for looking alone. Students remain seated and finish written reasons on the sheets being inspected. Even one second between adjacent papers adds 29 seconds, making the block 329 seconds. This fails on both schedules, including when all 30 belong to the teacher's group. | Keep the two-minute model. Have the teacher group make the target mark during minute three and continue writing its explanation during minutes four and five. Start the scan at 3:00, allowing 30 × (3 seconds looking + 1 second moving) = 120 seconds. Other pairs retain their two one-minute turns and finish reasons during the scan. |
| `docs/courses/math-grade-6/u06-6.md:141`, `d116.md:36` | SOFT | timing | Students have five seconds to check three separate folder numbers before writing. That gives 1.67 seconds per comparison. At three seconds per separate look, the exchange needs nine seconds here, bringing the first ten-minute sequence to 604 seconds. Simultaneous comparison of aligned numbers could fit. | Place the three numbers at exposed, aligned corners. Give ten seconds to compare them and fifteen for the simultaneous row collection. Retain the 35-second S2b release. |
| `docs/courses/math-grade-6/u06-6.md:159,162`, `d116.md:75`, `d117.md:17,42` | SOFT | other | The teacher scans against a seating list. The day materials and materials ledger supply individual records, with no separate seating list. The individual records contain a Priority field and could serve this purpose in seating order. | Specify that the teacher stacks the existing Unit 6 records in seating order during day 116 marking and uses their Priority entries for the day 117 scan. Remove the reference to a separate seating list. |

Counts: 3 FIRM, 2 SOFT

Data fixes for the lead: none for the section findings. The proposed timing changes preserve the existing part totals and handback minutes.

For the layer above: `docs/courses/math-grade-6/s06.md:144` budgets 60 teacher minutes after each sitting and 30 after revisions. The section already requires 90 after day 116 and 120 for scoring after day 117, plus 12 for retry sorting and filing. The component record contains 27 scored rows per student. Even one three-second look per component costs 27 × 30 × 3 = 2,430 seconds, or 40.5 minutes, before reading revisions or recording judgments. Replace the upper-layer marking allowance for this window with the honest schedule recommended in the days report. Preserve all components.

For the layers below: Day 116's detailed marking allocation and folder-paper quantities, and day 117's no-copy provision, are addressed in the days report. Apply the three section-level timing fixes to their corresponding day pages.

Checked / not checked:

- Read the section plan, opener, comparison grid, both short-paper masters, short key, 22 Repair sheets and 22 Retry sheets.
- Checked the unit's timing and response allocations, relevant frame and scope rules, day rows, item demands, error routes, materials, handbacks and the earlier record and grid.
- Ran `python -X utf8 scripts/dayshape.py shape --course math-grade-6` successfully. The course has 50-minute blocks and a 13-minute independent-work floor for response.
- Checked full and 45-minute schedules, delayed completion, individual access, board and home paths. The course has five meetings weekly and no once-a-week version of this section.
- Mechanical gates, question validity and cross-page instructional promises belong to the other assigned readers. No outside sources or memory-derived claims were needed for this timing read. Classroom timings remain estimates.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 49 non-day pieces, the unit plan and the relevant course and assessment records. The comparison and short assessment have mathematically sound solutions. Several Day 117 repair sheets disclose answers to the questions students are supposed to answer, and the fraction retry differs from the unit plan. The section needs correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `repair-a.md:12`, `repair-i.md:12`, `repair-k.md:12`, `repair-n.md:12`, `repair-u.md:12` | FIRM | key | The worked contrasts disclose the requested answers. A supplies the three results and announces that only 3 works before students mark the trials. I supplies both region areas, `4w` and `32`. K identifies the five fixed units. N says only 2 repeats before students identify the repeated base. U says the remainder is 12 immediately before asking students to label it. These are the answers required by `items.csv:1248,1256,1258,1261,1268`. The separate explanation does not make the disclosed answers independent evidence. This breaks `lessons.txt` rules 1, 29 and 38 and the section's requirement at `u06-6.md:64` for an open calculation or annotation. | Keep a worked contrast on each sheet, then give a different, uncompleted example for the keyed annotation. For A use candidates 2, 4 and 7 in `x + 3 = 7`. For I use a rectangle of height 5 with widths `w` and 9. For K use `3z + 8`. For N use `4 × 3² = 4 × 3 × 3` without naming the base. For U use a tape totaling 23 with a known part of 9. Update the matching questions, diagrams and keys. |
| `u06-6.md:57`, `retry-s.md:12-14` | FIRM | content | The assigned E117 S question and key disagree with `s06.md:212`. The unit specifies `2.7 ÷ 0.9 = 3`, with reversal `1/3`. The section, drawing and item record specify `4.14 ÷ 0.9 = 4.6`, with reversal `5/23`. Both calculations are correct, but the two layers prescribe different questions and answers. The unit's version also repeats a previously taught fraction answer. | Resolve the unit-level conflict described below. Retain one authorized fraction, quotient and reversed quotient consistently in the unit plan, section plan, item record, wrong-answer record and drawing. |

Counts: 2 FIRM, 0 SOFT.

Data fixes for the lead:

- `items.csv`, `s06-P117-3a`: specify the fresh trials. Key the left sides 5, 7 and 10 against 7, giving false, true, false. Set `compute` to `2+3==7|4+3==7|7+3==7`.
- `s06-P117-3i`: key `5w` and `45`. Set `compute` to `5*9` and `value` to `45`.
- `s06-P117-3k`: key `3z` as varying and `8` as fixed.
- `s06-P117-3n`: key the base 3 and both copies of 3.
- `s06-P117-3u`: specify the known part 9 and key the remainder 14. Set `compute` to `23-9` and `value` to `14`.
- Update `steps`, `samples`, corresponding `wrongs.csv` examples and versions for those changed items. Preserve their existing error letters.
- Hold `s06-X117s` and its wrong-answer row for the unit-level decision.

For the layer above:

- `s06.md:212`, E117 S. The prescribed quotient 3 already appears in the fraction-bar model at `d100.md:41` and the worked contrast at `u06-2/contrasts.md:22`. `UNIT-PLAN.md:98-102` requires both the given fraction pair and its answer to be fresh. Recommend authorizing `4.14` over `0.9`, quotient `4.6` or `23/5`, reversed quotient `5/23`, in the unit plan. This retains the intended decimal fraction-bar evaluation and resolves the conflict without restoring a practiced answer.

For the layers below:

- Day 117 has additional question and key faults detailed in the days report. The repair-sheet disclosures and fraction discrepancy are counted above only.

Checked / not checked:

- Read all section pieces, including the SVG code for the blank comparison grid, repair diagrams and retry figures. The comparison grid has 40 vertical spaces. Retry Q accommodates `(4,26)` without marking it.
- Checked the relevant item, wrong-answer, error, standard, materials and source records against the student-facing questions.
- Verified source row `115A` against [Illustrative Mathematics, Grade 6, Unit 6, Lesson 19](https://im.kendallhunt.com/MS/teachers/1/6/19/preparation.html). It supports connecting representations. The pay amounts are fictional assessment givens.
- Error predictions are labeled from memory in the repository. The mathematical judgments here were independently calculated.
- Mechanical checks, timing and general handoffs were left to the other readers as assigned. No rendered pages were opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 49 pieces, the unit plan and the relevant course and ledger records. The section preserves the single comparison, the short assessment and all 22 repair routes. Five conflicts remain between the section and its governing plans. The section needs correction before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-6.md:57`, `retry-s.md:12-14` | FIRM | content | `s06.md:212` and `ledger.csv:1314` reserve 2.7 over 0.9, answer 3, reversed answer 1/3. The section, printed fraction, `items.csv:1020` and `wrongs.csv:1045` instead give 4.14 over 0.9, answer 23/5, reversed answer 5/23. A teacher using the unit key would reject the printed task's correct answer. | Resolve the reserved numbers at the unit layer first, as detailed below. Make the section, ledger, item, wrong response and printed fraction use the resulting single case. Preserve the requirement to explain the repair. |
| `u06-6.md:165` | FIRM | handoff | `s06.md:145` allocates twenty minutes to revising missed components. The section allocates seven to original work and thirteen to new cases. Additionally, `d114.md:92` promises eight comparison revision minutes. Even with no R, P or Q flags, the section gives the comparison at most five designated minutes before the two short-paper minutes. The three specified corrections survive, but the promised allocation does not. | Reconcile the response allocation with the unit and day 114 before issuing the days. Preserve the thirteen independent parallel minutes required by the Respond engine, specify the original-work allocation explicitly and make the day 114 instructions agree. |
| `u06-6.md:101,131-132,150-151,166` | FIRM | handoff | `s06.md:144` budgets sixty teacher minutes after each sitting and thirty after revision. The section instead commits to 60 + 90 + 132 = 282 minutes, against 60 + 60 + 30 = 150. This changes the teacher's workload by 132 minutes before the separate E114 batch. | Obtain a consistent marking allocation at the unit layer. Retain the actual component checks, batch schedule and honest totals. Carry the agreed allocation through the opener and all three day headers and Tomorrow blocks. |
| `u06-6.md:159,163` | FIRM | handoff | `s06.md:145` explicitly places N among letters entering from exits only. The section routes N from S6a as well, consistent with `wrongs.csv:1008` but contradictory to the unit's grouping instruction. The conflict determines whether a student whose only N miss was on S6a gets that repair. | Resolve the conflicting unit instruction and wrong-answer row. Preserve a repair for applying the exponent to the coefficient in S6a. Use the same eligibility statement in the section and days 116 and 117. |
| `u06-6.md:188` | FIRM | lost | `s06.md:60,64,265` retains the assessment budgets at home, including the 45-minute independent comparison. The section reduces P1 to 40 minutes and offers checking only to early finishers. Its classroom plan at line 123 counts the final five minutes as part of the product. | Give the home comparison 40 minutes for the nine prompts followed by five minutes for every child to trace a point privately and surrender the paper unchanged. Carry this into `d115.md:56`. |
| `u06-6.md:163` | SOFT | other | “Use section 5.4’s Four repair routes” can be read as a direction to retrieve the old sheet. `u05-4/routes.md:14-24` contains decimal repairs with different letter meanings. `ledger.csv:1242` identifies the intended carryover as a routine. | Say to reuse the four-group routine from section 5.4 with this section's assigned Repair sheets. |

Counts: 5 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv:1020`, `wrongs.csv:1045`, `ledger.csv:1314`, route S. Resolve the unit reservation first. If the existing unit case stands, change the item numerator to 2.7, computation to `F(27;9)`, value to `3`, and answer and samples accordingly. Change the wrong response to `1/3`, computation to `F(9;27)` and value to `1/3`. Retain the stable item ID and increment its version. If the replacement case is authorized upstream, update the ledger reservation to match it instead.
- `wrongs.csv:1008` correctly identifies the S6a error as N. Preserve that evidence pending resolution of the unit's eligibility instruction.

For the layer above:

- `s06.md:134,212` reserves a repair quotient of 3 and a retry quotient of 3. `UNIT-PLAN.md:98-106` requires a fresh given pair and answer for fraction items. The lead should resolve that conflict explicitly. The existing replacement of 4.14 over 0.9 supplies a distinct quotient, but its reservation has not been aligned upstream.
- `s06.md:145` needs an allocation that accommodates both original revisions and independent parallel work. The section's seven plus thirteen is a possible allocation if authorized. `ENGINES.md:108` and the course shape require at least thirteen independent minutes. Resolve `d114.md:92` against the resulting allocation as well.
- `s06.md:144` needs a feasible marking budget. The section documents ninety minutes after day 116 and 132 after day 117. Reconcile those totals with the unit's sixty and thirty without dropping feedback or scoring components.
- `s06.md:145` should permit N from S6a as well as exits if the existing S6a wrong-answer row stands. The specified wrong answer, 81 square centimeters, demonstrates precisely the registered N misconception.

For the layers below:

- Carry the resolved assessment, revision, marking and repair decisions into days 115 to 117.
- Address the separate day-level handoff findings in the days report.

Checked / not checked:

- Read the full unit and section plans, all section pieces, the governing course rules and the applicable records for standards, materials, items, errors, wrong answers, sources, routines and handbacks.
- Traced all nine P1 components, eighteen short responses, twenty-two contrasts, twenty-two parallel tasks and twenty-two changed retries. The section's retry prompts agree with their current item rows.
- Both day-shape reports returned zero deviations. The structural frame check returned zero failures.
- The original lesson check stopped with a traceback. The rerun without browser rendering reported no section failures, although the repository-wide command exited 1. The scoped check reported zero failures.
- Printed page counts and rendered artwork were not checked. Independent timing and blind question solving belong to the other readers. No outside-source claims or memory-derived findings were needed for this handoff read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.6": {"courses/math-grade-6/u06-6/comparison.md": "0f9f8d480f2a8796", "courses/math-grade-6/u06-6/key-116.md": "96f571b9e8d39878", "courses/math-grade-6/u06-6/opener.md": "ca1c2d9f9573274a", "courses/math-grade-6/u06-6/paper-116-1.md": "639c9533bc9ef7be", "courses/math-grade-6/u06-6/paper-116-2.md": "b50c45e801350074", "courses/math-grade-6/u06-6/repair-a.md": "ef18013d5f3f7efa", "courses/math-grade-6/u06-6/repair-b.md": "1fe3fd0964618ab9", "courses/math-grade-6/u06-6/repair-c.md": "750ce729997603bd", "courses/math-grade-6/u06-6/repair-d.md": "88582bc348c50876", "courses/math-grade-6/u06-6/repair-e.md": "4d71c5bc116db073", "courses/math-grade-6/u06-6/repair-f.md": "a026d12890501e68", "courses/math-grade-6/u06-6/repair-g.md": "6bed1d30ca3a983c", "courses/math-grade-6/u06-6/repair-h.md": "d376aed1f0c36f25", "courses/math-grade-6/u06-6/repair-i.md": "ea851010bf9fb25a", "courses/math-grade-6/u06-6/repair-j.md": "6487f3e0af74a551", "courses/math-grade-6/u06-6/repair-k.md": "86431ea13f13572b", "courses/math-grade-6/u06-6/repair-l.md": "2b7b0fe943763eaa", "courses/math-grade-6/u06-6/repair-m.md": "d359c1373a7ed386", "courses/math-grade-6/u06-6/repair-n.md": "a3c91d9d1795bb83", "courses/math-grade-6/u06-6/repair-o.md": "7fceab4cf1d3b66e", "courses/math-grade-6/u06-6/repair-p.md": "eaaf901d7e31239d", "courses/math-grade-6/u06-6/repair-q.md": "0801d6d6613a6a84", "courses/math-grade-6/u06-6/repair-r.md": "548f236cb6cef670", "courses/math-grade-6/u06-6/repair-s.md": "963f6a895c2419e6", "courses/math-grade-6/u06-6/repair-t.md": "193de258c5a8f78c", "courses/math-grade-6/u06-6/repair-u.md": "f02786a5ff5abddd", "courses/math-grade-6/u06-6/repair-v.md": "089b9fa531af2cd0", "courses/math-grade-6/u06-6/retry-a.md": "fcd5f125f48f7801", "courses/math-grade-6/u06-6/retry-b.md": "3c268783c07c8b97", "courses/math-grade-6/u06-6/retry-c.md": "7f2db289ac80663e", "courses/math-grade-6/u06-6/retry-d.md": "d236e713b39b3621", "courses/math-grade-6/u06-6/retry-e.md": "315b7414e03fc561", "courses/math-grade-6/u06-6/retry-f.md": "361f7c715f32a8bf", "courses/math-grade-6/u06-6/retry-g.md": "139d445b52364039", "courses/math-grade-6/u06-6/retry-h.md": "e7283533150d7b5e", "courses/math-grade-6/u06-6/retry-i.md": "5fa09d0b4ade58ab", "courses/math-grade-6/u06-6/retry-j.md": "b23ad363bc527d89", "courses/math-grade-6/u06-6/retry-k.md": "522d0eee26be48e7", "courses/math-grade-6/u06-6/retry-l.md": "502dd33c3c2969af", "courses/math-grade-6/u06-6/retry-m.md": "1d39548135b3a14f", "courses/math-grade-6/u06-6/retry-n.md": "df0be2835844d92a", "courses/math-grade-6/u06-6/retry-o.md": "672c55d4dc4ce19d", "courses/math-grade-6/u06-6/retry-p.md": "260122c150979fec", "courses/math-grade-6/u06-6/retry-q.md": "82bef49d42b082d8", "courses/math-grade-6/u06-6/retry-r.md": "fcd13625d0d02b93", "courses/math-grade-6/u06-6/retry-s.md": "dd6591fed2bac0ae", "courses/math-grade-6/u06-6/retry-t.md": "2eb8044408ea76d2", "courses/math-grade-6/u06-6/retry-u.md": "375a8e7d43afc8bd", "courses/math-grade-6/u06-6/retry-v.md": "fe57d7c25122a86a", "docs/courses/math-grade-6/u06-6.md": "32715fa405306758"}} -->
