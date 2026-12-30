STATUS: FAIL
Line: days math-grade-6 115-117

## Reader: clock (its own verdict: fail)

I read days 115, 116 and 117 in full, in order, and traced the teacher's work, simultaneous student work and papers through each timed part. Day 116 has an additional hard marking-time fault. The recurring warm-up fault, the pending-work branch on day 116 and the repair scan on day 117 are counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-6/u06-6/d116.md:73-75` | FIRM | timing | The 100 seconds per student for S1 to S3, S5, S7 and S8 cannot hold the specified full reading. S1 has eight written substitutions, S2 has two responses, S3 has two operation explanations and two substitution checks, S5 has a grouping explanation, S7 has three explanations and S8 has two justifications. That is 20 × 5 = 100 seconds before S5's six separate labels. Even glancing at those costs 6 × 3 = 18 more seconds. Keeping the other 45 and 35 seconds makes at least 198 seconds per record, or 99 minutes for 30, against 90. This lower bound excludes additional reading of S1 conclusions and handling the earlier evidence. | Budget 135 seconds for the closely read responses, 45 for the seven other responses and 60 for matching, folding, reviewing earlier flags, writing cues and assigning groups. That is 240 seconds per student, 120 minutes total, split into two 60-minute batches. Update `mark_min`, `mark_why`, Tomorrow, the section plan, opener and repeated totals on days 115 and 117. The revised section total is 312 minutes, or 322 including the outstanding E114 batch. |
| `courses/math-grade-6/u06-6/d116.md:15-16,26,36`, `data/plans/math-grade-6/materials.csv:199,220` | SOFT | other | Each student needs a separately numbered slip, jot sheet and continuation, with opening work also kept on the full path. The ledger supplies one Unit 6 paper and one short paper per student. It does not explain how the folder paper becomes both the slip and the separate jot sheet. Preparation already allocates 240 + 180 + 180 = 600 seconds. There is no separate cutting or tearing allowance. | Supply two ready-to-use blank pieces per student for day 116 and keep opening work on existing practice paper. Identify the masked continuation as the Unit 6 short paper. Name those quantities in the materials row and day header. |
| `courses/math-grade-6/u06-6/d117.md:17-18,28,68` | SOFT | other | The ordinary copy path supplies 30 assigned pairs. The no-copy alternative calls for individual masters without saying how repeated letters are supplied. There are 22 different pairs. A class of 30 needs at least eight duplicate pairs even with every route represented, and a common miss can require 30 of one letter. | State that the no-copy room needs a previously prepared reusable set with enough assigned masters for every student. Students mark and solve on blank paper, and the teacher keeps each retry covered until its release. Include the available quantity when selecting this path. |
| `courses/math-grade-6/u06-6/d117.md:56-60` | SOFT | one-adult | The revision circuit occupies every second of minutes 3 through 17. Thirty checks at 20 seconds plus 5 seconds moving and 5 seconds writing equal 900 seconds. A separate teacher demonstration extending through minute five would overlap the first 180 seconds of that circuit. The block can run if the paper model is used within the individual feedback. | Say that any whole-group model ends by 2:00. During minutes 3 to 5 use the selected paper model only within the scheduled individual checks. Keep the remaining parallel practice unaided. |

Counts: 1 FIRM, 3 SOFT

- Day 115: 0 FIRM, 0 SOFT.
- Day 116: 1 FIRM, 1 SOFT.
- Day 117: 0 FIRM, 2 SOFT.
- Counts exclude the shared faults already charged to the section report.

Data fixes for the lead: In `data/plans/math-grade-6/materials.csv`, change the `note` for `Unit 6 paper` to specify that day 116 requires one separate blank slip and one blank jot sheet per student in addition to existing opening practice paper. Change the `note` for `Unit 6 short paper` to identify the numbered continuation with S2b masked and its back blank. For `Repair sheet` and `Retry sheet`, specify one assigned master per student, including sufficient repeated letters on the reusable path. No change to `days.csv` or `handbacks.csv` minutes.

For the layer above: Carry the revised day 116 marking allowance through `docs/courses/math-grade-6/u06-6.md:101,131-132` and reconcile `s06.md:144` as described in the section report. Keep day 115 at 60 minutes for P1, day 116 at 120 minutes for short responses and day 117 at 132 minutes for revision scoring, retry sorting and filing. Preserve the separate ten minutes owed to E114.

Checked / not checked:

- **Day 115.** The independent product uses 10 + 8 + 12 + 10 = 40 minutes. Private reading and collection use 4 + 1 = 5. The scheduled short path retains all 45 minutes. The home sitting totals 40. The 60-minute comparison reading and separate ten-minute E114 batch add to 70.
- **Day 116.** The first assessment sequence totals 5 + 180 + 60 + 20 + 300 + 35 = 600 seconds. Checking 30 expression attempts at five seconds each uses 150 of the 300 seconds assigned to S3. The remaining three ten-minute sets fit their printed allocations. Share totals 60 + 20 + 180 + 40 = 300 seconds. Checked the hidden-prompt, missing-expression, late Share and board branches.
- **Day 117.** Return uses 1 + 2 + 2 minutes. The initial seating scan takes 90 seconds within 120. A ten-student recheck takes 30 seconds. Checked all four groups and all 22 assigned contrast, independent-practice and retry routes, including secure students, individual writing, and simultaneous R, P and Q flags.
- **Day 117 continued.** Revision uses seven minutes followed by 2 + 4 + 3 + 4 = 13 minutes of parallel work. The exit retains nine answering minutes and one collection minute. The full path totals 50, the scheduled short path 45 and home 40. An unexpected delay can remove the second discussion while preserving the first repair and exit.
- Verified that the referenced source pages and item rows exist. Checked the returned Grid 114, component record and all assigned paper masters. No physical classroom trial or rendered-page inspection was performed.
- No unsafe handling or required personal financial disclosure was found. Mechanical checks and the other readers' content and handoff assignments were excluded as directed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read Days 115, 116 and 117 in order and independently solved the 100 referenced item rows, including all 22 repair and retry routes, their multipart practice questions and home uses. Days 115 and 116 have no demonstrated hard question fault. Day 117 asks students to generate an inequality outside the unit's limits, and two questions impose scoring requirements that their wording does not establish.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `items.csv:1227`, `repair-b.md:26`, `d117.md:58` | FIRM | content | `s06-P117-4b(d)` asks students to make an example like (b) with new numbers. The key explicitly models generating `n + 4 > 26`. Unit plan `s06.md:21` says supplied inequalities are tested, never generated or graphed. Part (a) also uses `17 > n`, a strict upper boundary equivalent to `n < 17`, despite the reservation at `u06-6.md:40` against rehearsing that direction. | Change (a) to “Is 17 a solution of n > 17? Explain.” Change (d) to “Test 21, 22 and 23 in n + 4 > 26. Show each comparison. Explain how you caught the boundary mistake.” Key the three comparisons as false, false, true. |
| `items.csv:1246`, `repair-u.md:28`, `d117.md:58` | FIRM | key | `s06-P117-4u(c)` says to keep the same known part “as the first.” The first tape in (a) has known part 19. The first tape in (b) has known part 26. Using the first tape in (a) correctly gives `108 − 19 = 89`, an increase of 61 from 28. The required key specifies 82 and an increase of 25. A student can follow the printed direction correctly and miss the keyed result. | Replace “the same known part as the first” with “the same known part as the first tape in (b).” Keep the existing key and calculations. |
| `items.csv:1264`, `repair-q.md:12-16`, `d117.md:48` | FIRM | key | `s06-P117-3q` asks for two labeled moves from the origin to the dot. The required scoring sequence is 3 seconds across, then 18 meters up. Moving up 18 meters and then across 3 seconds reaches the very same dot with correctly labeled moves. The question never specifies which move must come first. The section plan at `u06-6.md:84` explicitly wants horizontal movement first. | Print “Starting at the origin, draw the horizontal move first and then the vertical move to the dot. Label each move.” Retain the existing coordinates, drawing and key. |
| `d115.md:104-106`, `items.csv:980-981` | SOFT | key | The key requires straight graphs representing fractional hours. The earlier graphing work primarily asks for plotted points. Day 33 uses a straightedge through equivalent-ratio points, and the assessment gives fractional-hour pay, so there is a teaching basis. The graph directions could make the intended coverage clearer. | Add “Show what happens between the table hours too” to P1f and apply that direction to both graphs. Leave scales and construction to the student. |
| `key-116.md:20`, `d116.md:115-119` | SOFT | key | The private S5 self-check lists terms, factors, coefficient and quotient. It omits explicit labels for the outer sum and product, two of the six entries on the student's table. The full teacher key supplies them. | Add “Sum: 5(t + 13) + u/9. Product: 5(t + 13).” Keep the grouping explanation for teacher judgment. |
| `d117.md:56,122`, `items.csv:1002-1023` | SOFT | key | Secure students mark a risk, but the retry question assumes a step needs fixing and the finishing direction assumes the old method fails. A secure student's original method may be fully correct. The scoring directions already accept an explanation of avoiding the risk. | Add a shared direction on the retry masters for secure students to explain how their solution avoids the marked risk. Change the finishing direction to “Explain why the mistake would fail or how your method avoids it.” |

Counts: 3 FIRM, 3 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 115 | 0 | 1 |
| 116 | 0 | 1 |
| 117 | 3 | 1 |

Data fixes for the lead:

- `items.csv`, `s06-P117-4b`: replace parts (a) and (d) as specified above. Update `answer`, `steps` and the meeting sample to use `17 > 17` as false and the supplied final trials `25 > 26`, `26 > 26`, `27 > 26`. Append `21+4|22+4|23+4` to `compute` and `25|26|27` to `value`.
- `s06-P117-4u`: clarify the reference in part (c). Keep `compute` and `value` unchanged.
- `s06-P117-3q`: specify horizontal movement first. Keep the existing answer and scoring directions.
- `s06-P1f`: add the between-hours instruction if adopting the SOFT recommendation.
- Raise the changed item and day versions. No additional wrong-answer changes are needed for these day findings.

For the layer above: none beyond the E117 S conflict recorded in the section report.

Checked / not checked:

- **Day 115:** 11 rows. Checked the warm-up against `d046.md:40-44` and `d083.md:40-42`. Checked P1 against `d033.md:62`, `d112.md:41-49`, `d113.md:41-45` and `d114.md:41-47`. Independently obtained three-hour payments of $40.50 and $36, with Task A gaining $1.50 more each hour. Neither the grid nor the earlier single-rate example supplies the completed comparison.
- **Day 116:** 20 rows. Checked candidate testing and equation work against `d097.md:41-45`, `d098.md:47-53` and `d099.md:41-55`. Checked expression structure, properties, powers and formulas against `d100.md:41-43`, `d101.md:41-49`, `d104.md:45-51`, `d105.md:43-51`, `d107.md:41-43` and `d109.md:40-46`. Checked that the prescribed masking keeps S2b away until an expression attempt is collected. Recalculated the cube results, conventional-order expression, powers and all other keyed results.
- **Day 117:** 69 rows. Checked the warm-up, shared correction prompt, every lettered annotation, every four-part practice task and every independent retry. Compared the questions with the preceding worked contrasts, original teaching, earlier unit items, alternate answers, diagrams and the home instructions. The repair-sheet disclosures are counted in the section report.
- Checked the invented settings for unsupported real-world claims and personal disclosure. No unsafe question was found.
- Mechanical checks, timing, engine compliance and general handoffs were outside this reader's assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 115, 116 and 117 in order, checked the preceding exit and Tomorrow instructions, and traced the outgoing commitments through the available course records. The three incoming handbacks agree with their ledger minutes, and every priority letter has a matching repair and retry. The home instructions, individual feedback and outgoing paper trail still lose commitments. The section-level conflicts above are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d115.md:70`, `d116.md:73-75` | FIRM | handoff | `u06-1/record.md:14` says to write a cue for each missed step. Day 115 specifies one written cue and flags beside other gaps. Day 116 selects one priority cue and carries other needs by letter and item. A student with several misses can therefore receive a flag without the written correction needed to revise that component independently on day 117. | Write a brief actionable cue beside every independently missed step on both records. Keep one priority letter for the group and retry. Distinguish carried consequences from separate misses, and include the cue work in the marking allocation. |
| `d116.md:56-61`, `d117.md:72` | FIRM | handoff | The home adult must choose a letter “using the repair list.” The day 116 home block identifies no such list. Its generated question table supplies answers and samples without the error-letter mapping. Day 117 assumes the letter has already been assigned and requires matching sheets. A parent cannot reliably select the promised route from the supplied home directions. | Name and supply an adult-only A to V error-to-sheet list, covering earlier flags and both assessments. Direct the parent to it on day 116 before assigning the letter. Name the returned E114 slip and Grid 114, both assessment papers and the matching Repair and Retry sheets on day 117. |
| `d117.md:34` | FIRM | lost | `u06-6.md:161` explicitly requires the teacher to flag reversed division during the opening. The day says to scan, confirm 7 and 25.2 and file the work. It never records the reversal or says where the flag goes. | During the existing scan, record a reversed division separately on the student's private record for follow-up. Keep the already assigned assessment repair intact. |
| `d117.md:56,64,120-122` | FIRM | lost | `u06-6.md:35` requires a secure student to explain how the retry avoids the marked risk. Day 117 names a risk during revision, but every Retry sheet asks how the solution fixes a marked step. There is no exit direction translating that question for a student with no previous error. The item look-fors accept risk avoidance, but students do not receive that instruction. | Add a finishing direction on the classroom and home paths telling students with a marked risk to explain how their solution avoids it. Keep the same independent problem and reasoning requirement. |
| `d117.md:64,92-94` | FIRM | handoff | The teacher collects the numbered revisions with the retry and then scores both assessment records. `handbacks.csv:131` names only the twenty-two retry IDs for release after the day 118 audit. The day explicitly prefiles retries but never states where the newly scored P1 and S papers go for return. The initial handbacks at rows 129 and 130 occurred before this second collection. | After scoring, file the revised P1 and S papers with their initial work and comments in the numbered folders. Explicitly include them in the private post-audit release on day 118, keeping the teacher's component record. Record that second return in `handbacks.csv`. |
| `d115.md:78-86` | SOFT | lost | The student page begins with table directions. It omits the student-facing goal supplied in `u06-6.md:105` and required by `LESSON-DAY.md:206`. The assessment prompts still elicit the intended defense. | Add “I can defend my choice using equations, tables and graphs.” above the directions. |
| `d116.md:56-61` | SOFT | handoff | The home directions mention collection of a slip and comparison with a key without identifying the separate jot sheet or Short key 116. The classroom version uses the saved jottings because the original slip has already been collected. | Name the slip, separate jot paper and Short key 116 in Swap. Have the child save final conclusions and consult the folded key only after completing the whole sitting. |
| `d117.md:58,84,122` | SOFT | lost | `u06-6.md:184` specifies a second property argument as the extension for a secure revision. The day offers another method and another example without identifying that particular extension. | For a secure equivalence or property response, invite a second valid property argument during the existing early-finisher opportunity. |

Counts: 5 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 115 | 1 | 1 |
| 116 | 1 | 1 |
| 117 | 3 | 1 |

The repeated written-cue finding is counted once on day 115. The home letter-selection finding is counted once on day 116.

Data fixes for the lead:

- Add a `handbacks.csv` row from day 117 to day 118 for the revised assessment papers. Use `After audit` for `where`, `0` for classroom minutes under the existing prefiled-folder arrangement, and a blank error field. The `what` field should contain the nine P1 IDs from row 129 and eighteen S IDs from row 130. The note should specify private release of original work, written feedback and scored revisions together after the audit, with no new performance or score.
- Extend `materials.csv:225` comparison record `used_days` to `115 116 117 118` and `materials.csv:226` short record `used_days` to `116 117 118` for that release. Retain `yes 117` as the scoring designation.
- If a separate adult repair list is supplied, register it in `materials.csv` for days 116 and 117, one per teaching adult, unscored.

For the layer above: The section report identifies the unresolved unit and section conflicts affecting these days. No additional higher-layer change is needed for the five day findings.

Checked / not checked:

- Matched the day headings, engine exception, preparation and marking fields, scheduled shorter paths and `drop_first` choices to the section blocks and `days.csv:116-118`.
- Verified day 114's second marking batch on day 115, P1 retention through day 116, and day 117's separate return minutes of 1 + 2 + 2 against `handbacks.csv:128-130`.
- Verified the R, P and Q correction sequence, all four repair groups, all twenty-two lettered sheet pairs, the separate independent retry and the recorded follow-up for persistent misses. The mechanical note about missing day 116 groups is answered by the actual groups in `d117.md:46`.
- Verified the day 118 audit and day 119 response commitments against `days.csv:119-120`, `scope-and-sequence.md:114` and `handbacks.csv:131`. Neither receiving day page exists yet. Their actual release, cue reading and second-try instructions remain unverified.
- Checked the home question references and generated home labels in memory without creating files. Checked the alternative-room directions and material counts against the supplied masters.
- Both day-shape reports and the frame check passed. The original lesson check stopped with a traceback. The non-rendering scoped check returned zero failures for all three days and their pieces. The repository-wide non-rendering rerun exited 1 with no filtered section FAIL.
- No rendered print measurements, independent timing audit or blind key solve. No unsafe handoff was found. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:115": {"courses/math-grade-6/u06-6/d115.md": "eb927451da257451"}, "day:math-grade-6:116": {"courses/math-grade-6/u06-6/d116.md": "ee4a05cb90830433"}, "day:math-grade-6:117": {"courses/math-grade-6/u06-6/d117.md": "43ed7a11c66f8631"}} -->
