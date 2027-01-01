STATUS: FAIL
Line: days math-grade-6 155-157

## Reader: clock (its own verdict: fail)

I read days 155, 156 and 157 in full and in order, including the classroom, shorter, home, access and no-printer directions. I traced the papers and teacher actions through preparation, individual checks, repair, collection and marking. Five additional FIRM findings stand. The four faults originating in the section plan are counted there only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d155.md:34`, `d156.md:34`, `d157.md:35` | FIRM | timing | Each opening gives 60 and 90 seconds to answer, two 60-second scans and 30 seconds to clear or fold. Each scan of 30 answers needs at least 30 × 3 = 90 seconds. The actual minimum is 60 + 90 + 90 + 90 + 30 = 360 seconds, six minutes in five. Each written scan reaches only 20 students in its allotted minute. This repeats on all three full days and all three shorter versions as printed. | Use 30 seconds for the first response, 90 for its scan and reverse check, 75 for the algorithm, 90 for its scan and reverse check, and 15 to clear. Total 300 seconds. Pre-fold the retries and preplace the covered sets. On the 45-minute path omit mixed practice as specified in the section finding. |
| `d155.md:81`, `d156.md:72` | FIRM | timing | The preliminary marking subdivisions are too short. On 155, P1a, P1b, P1g, P1e-2 and P1d alone require 5 × 5 = 25 seconds of written reading. The count, two calculated values and pair choice add at least 4 × 3 = 12 seconds, giving 37 against 25. On 156, the two classification explanations and four calculations already require 2 × 5 + 4 × 3 = 22 seconds against 15, before checking the center tags and interpretation. | Preserve the combined 90 minutes by budgeting 55 minutes on 155 and 35 on 156. On 155 use 55 seconds for the display and defenses, 40 for remaining work and 15 for cue and filing. On 156 use 22 seconds for interval evidence, drawings and caption, 33 for classifications, calculations, tags and interpretation, and 15 for cue and filing. Update both `mark_min` and `mark_why` lines, the section and opener. |
| `d157.md:37–41` | FIRM | one-adult | The three returns consume 60 + 120 + 120 = 300 seconds. The teacher overlaps the last 90 seconds with checking all 30 route marks. At 30 × 3 = 90 seconds that leaves no time to correct a mismatch privately. With ten mismatches, even one additional three-second look or redirect each requires 120 seconds in the last 90. The miss branch overruns by at least 30 seconds. | Have students locate and jot their route at the start of the final two-minute return. Begin the teacher's scan as soon as the first marks are ready, using the preceding return for students whose priority is already identified. Reserve 90 seconds for the first scan and 30 for ten redirects. Keep all three private returns and their cue-reading time. |
| `d157.md:10,19,29,67` | FIRM | timing | The no-printer route says to copy the assigned practice onto scrap and provide the corresponding question separately. The ten preparation minutes give one teacher only 600 ÷ 30 = 20 seconds per student before layout. Even the shortest practice face contains 45 words after removal of the practice label. At a generous one second per handwritten word, 30 × 45 = 1,350 seconds, or 22.5 minutes, for the practices alone. Even one shared copy for each of the 14 routes directly represented in the assessment wrong-answer rows totals 751 practice words, exceeding ten minutes before retries or diagrams. | Give the no-printer route its own preparation budget and method. Prepare reusable handwritten practice masters and separate concealed question masters in advance, including the O and Q figures and the H summary. State the copy counts for simultaneous use and include the time to duplicate high-demand routes. Alternatively, supply a timed board-and-scrap procedure that lets students copy their assigned practice while preserving the unseen retry. |
| `d157.md:59–63`, `retry-l.md:22`, `items.csv:1714` | FIRM | timing | The independent retry gives every route 300 + 270 = 570 working seconds before collection. L asks only for the median of four already ordered values. Even allowing 60 seconds to read and identify the middle pair, 60 to compute and write, and 60 to verify leaves 390 seconds without another named action. The extension is explicitly after collection and only for extra time. The same problem affects other short routes, including C and J. It remains on the shortened version. | Keep the full ten-minute opportunity for the longer retries. Permit early face-down submission into a separate row stack and provide a visible quiet task on fresh scrap for students who finish and check. Use an unrelated earlier arithmetic task or the existing quiet-drawing routine so no retry answers become visible. Keep the final 30-second collection. |
| `d155.md:48–50,142–144` | SOFT | timing | The five-minute display-reason and pair-choice block can hold 30 × 2 × 3 = 180 seconds of presence checks if they are staggered. Both checks are currently requested as students finish, and the student page says to wait. A late cluster of completions could delay the calculation panel. | Check display-choice entries during the drawing block. Ask students to enter the pair before writing their display reason and scan those entries while they write. Name the private label check for students who finish early. |
| `d157.md:18,29,39`, `materials.csv:334,351,365` | SOFT | other | The prefiled day 154 Band folder page exists and its return is in `handbacks.csv:182`, but the day materials and its own materials row omit its day 157 use. The report's display panel also returns with the original although the panels row ends at 156. Existing folders make the return possible. | Name the Band folder page and retained report grid in the materials and return directions. Keep the Band page immediately beneath the slip with its feedback visible. Add 157 to the two materials rows. |
| `d157.md:18,45–49`, `retry-a.md:12`, `retry-c.md:12`, `retry-k.md:12` | SOFT | other | The independent directions call for paper shapes, glossy and matte scraps and five shuffled cards. The listed scrap supports drawn replacements, but only counters, spans and missing ticks receive explicit substitutions. A student outside the teacher group may need help preparing the intended materials. | Direct students to draw the shapes, write finish labels on ordinary scraps and write the five numbers on scrap rectangles. Include these substitutes in the Statistics folder note and use the starting-case minutes to prepare them. |

Counts: 5 FIRM, 3 SOFT. Repeated findings are counted once at their first occurrence.

- Day 155: 2 FIRM, 1 SOFT.
- Day 156: 0 additional FIRM, 0 SOFT. Both day 155 FIRM patterns recur.
- Day 157: 3 additional FIRM, 2 SOFT. The opening FIRM recurs.

Data fixes for the lead: In `materials.csv:334`, change `Band folder page.used_days` from `143 154` to `143 154 157`. In `materials.csv:351`, change `Statistics panels.used_days` from `155 156` to `155 156 157` and specify that the first grid returns with the report. In `materials.csv:328`, append the day 157 scrap substitutes for shapes, finish labels and number cards. No handback-minute changes are needed.

For the layer above: Apply the section report's four fixes. Synchronize the revised initial marking budgets across `u08-5.md:97–99,126–128` and `opener.md:18`. The proposed 55 + 35 + 135 minutes total 225 minutes.

Checked / not checked:
- Walked preparation, opening, every timed part, movement, collection, marking, the many-miss and few-miss branches, secure-student work and all 18 retry alternatives.
- Checked the 45-minute cuts, the unfinished-assessment branch, home schedules of 40, 45 and 40 minutes, and the no-printer alternatives. No separate weekly path is specified.
- Verified the retained record, report grid, embedded short-paper panels, feedback form, folded masters and earlier formative papers against their source pages and relevant ledger rows.
- The timing calculations use the brief's three-second glance and five-second written-response minimum. Handwriting and independent-work estimates are untested. No classroom observation, rendering or physical printing was performed.
- Mechanical gates and unrelated question, key and handoff judgments were excluded by the reader assignment. No external research or memory-derived evidence was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I solved all 66 item rows for these days, including the six opening questions, 23 assessment questions, 18 repair activities, 18 independent retries and the extension. I also checked the home questions and unnumbered feedback requests. The numerical results, histogram heights, quartiles and plotted observations agree with the data. Day 157 needs corrections to several scoring requirements and to the information supplied on the no-printer path. The faults originating in section pieces or the section plan are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d157.md:67,71,79`; `retry-h.md:22–26`; `retry-q.md:22–24` | FIRM | content | The no-printer route says to copy the assigned practice and give the corresponding question separately. The home route likewise says to copy only the assigned practice. `s08-X157h` refers to a summary that exists only on the folded master. `s08-X157q` refers to a plot that exists only there. The question text alone contains neither H's 8 and 2 centimeters nor Q's dot frequencies. The home question list pulls the stems and answers, without the separate master drawings (`lesson.py:2600–2602`). These two alternatives cannot be answered from the separately supplied stems. | In both directions require copying the entire assigned question face, including its givens, onto a separate covered sheet. Specify H's two-column summary and Q's unannotated dot plot with two dots at 4, four at 5 and two at 6. Keep them hidden until the retry starts. |
| `d157.md:172,176,182,190,192`; `items.csv:1928,1930,1933,1937,1938` | FIRM | key | The repair keys make conclusions compulsory that the student rows do not request. H requires the unchanged center and new distances. J requires the mean and changing distances. M requires both widths after each move. R requires the unchanged divisor. Q requires the shared span. A student can correctly complete the requested moves and sketches without reporting those conclusions. In particular, R asks only for a transfer and its reversal, while the key explicitly requires the divisor. This violates `lessons.txt:73,82`, rules 41 and 57. | Add explicit requests to record the relevant features after each move. H asks for center and distances, J for mean and distances, M for full and middle-half widths, R for the divisor and its reason, and Q for the span and changed stacks. Accept accurate labeled sketches as evidence. |
| `retry-i.md:22`; `retry-l.md:22`; `items.csv:1711,1714` | FIRM | key | `s08-X157i` asks students to find and interpret MAD. “The lengths are an average of 3 centimeters from their mean” answers both requests. Its `Needed for has it` also specifies the numerical mean and both individual distances. `s08-X157l` asks only for the median, but its required line includes the midpoint calculation. “8 centimeters” is a complete answer. Rule 57 permits only requested evidence in the required portion of the key. | For I require a MAD of 3 centimeters and its meaning as average distance from the mean. For L require a median of 8 centimeters. Move the mean, individual distances and midpoint workings into `Extra, never required` in the respective keys. |
| `d157.md:162`; `retry-c.md:12`; `items.csv:1923` | SOFT | key | The second C instruction explicitly says to change matte to glossy without moving the widths. The keyed conclusion repeats those directions. The actual sorting and sketch still require a student action, so I have not treated the direction alone as a proved answer giveaway. | Ask “Change one matte scrap to glossy. What changes in your two displays?” Require the changed category placement and unchanged width position. |
| `d157.md:186`; `retry-o.md:12,18`; `items.csv:1935` | SOFT | key | Both endpoint destinations and the unchanged box limits are supplied between the master and student row. The task still requires moving the whiskers on a drawing, but the required key describes just the supplied values. | Require the revised drawing with the two correctly extended whiskers, the unchanged box and the median maintained at 16. Accept a precisely dictated drawing. |

Counts: 3 FIRM, 2 SOFT

- Day 155: 0 FIRM, 0 SOFT
- Day 156: 0 FIRM, 0 SOFT
- Day 157: 3 FIRM, 2 SOFT

Data fixes for the lead:

| `items.csv` item | Exact change |
|---|---|
| `s08-P157-10` | Append to `stem` “After each move, mark the center and both distances.” |
| `s08-P157-12` | Append to `stem` “After each move, record the mean and both distances.” |
| `s08-P157-15` | Append to `stem` “Record the full width and the middle-half width after each move.” |
| `s08-P157-19` | Append to `stem` “After each move, give the divisor for the mean and explain why.” Include the four original sharing places in the answer and meeting sample. |
| `s08-P157-20` | Append to `stem` “After each move, compare the stacks and span with the upper plot.” |
| `s08-X157i` | Begin `steps` with “Needed for has it: 3 centimeters, interpreted as the average distance from the mean.” Put the numerical mean of 4 and both distances of 3 under `Extra, never required`. |
| `s08-X157l` | Begin `steps` with “Needed for has it: Median 8 centimeters.” Put the midpoint calculation under `Extra, never required`. |
| `s08-P157-5` | Advisory change to `stem` “Sort by finish. Then change one matte scrap to glossy. What changes in your two displays?” |
| `s08-P157-17` | Advisory change to `steps` requiring the revised drawing or equivalent dictated instructions. Include the median at 16 and the correct whisker connections in the meeting sample. |

Retain the existing item IDs and raise the versions of changed items and their day.

For the layer above: none beyond the section report.

Checked / not checked:

- **Day 155.** Checked both openings against `d021.md:40–42` and `d087.md:40–42`. Traced P1a through P1h to `d142.md:34–42`, `d143.md:39–51`, `d144.md:38–40`, `d151.md:38–40`, `d152.md:39–57`, `d153.md:38–40,52` and `d154.md:45–57`. Checked the title, goal, spoken directions, both report sides, grid, labels and home sequence. The report has eight observations, median 6, IQR 2, mean 8 and MAD 4 centimeters.
- **Day 156.** Checked the openings against `d063.md:38–42` and `d092.md:40–42`. Traced F1 to `d142.md:42–56`, F2 to `d145.md:44` and `d146.md:42–48`, F3 to `d145.md:44`, `d153.md:38–40,52` and `d154.md:45`, and F4 to `d147.md:42`, `d149.md:38–40`, `d151.md:38–40` and `d153.md:38–40,52`. Checked both sides, the duplicate display master, captions, labels, home directions and key reveal. F2 shows heights 1, 5, 5, 1. F3 gives heights 1, 3, 3, 1 and five-number summary 2, 4, 7, 10, 12. F4 gives 6, 2, 6 and 4 centimeters in printed order.
- **Day 157.** Checked openings against `d026.md:40–42` and `d089.md:41–45`. Checked all repair faces, both changes, revision directions, all retry faces and the extension against their earlier teaching on days 142–154. Inspected the blank grids, O's five landmarks, H's summary and Q's eight dots. The independent N retry correctly gives median 3.5 and IQR 1.5 centimeters.
- Checked the relevant source, ledger, item, wrong-answer, materials, standards-part and scoring-record rows. The [day 155 base lesson](https://im.kendallhunt.com/MS/teachers/1/8/18/preparation.html) supports the display and measure-choice task. No outside factual claims about the invented measurements required additional sources.
- Mechanical gates, minutes and interday promises were left to the other readers as assigned. No safety issue surfaced in the questions.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 155, 156 and 157 in order, including their student pages, alternative rooms, home versions, shorter paths and Tomorrow sections. All 66 item rows have corresponding day references. The assessment and exit IDs also match the goal traces and handback inventories. Day 157 has five additional broken promises. The shorter-calendar and missing Band folder faults are counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d157.md:45-47 | FIRM | handoff | `u08-5.md:59,158` says to lead the largest need while other routes continue from their own cues. Line 45 instead tells the teacher to teach that contrast to everyone when more than a third share it. Line 47 then reserves spoken prompts for the teacher group. These directions give different assignments to students on other routes. | Lead the shared contrast for the affected group for five minutes when more than a third share it. Keep everyone else on their own written contrast throughout. State that the teacher leads the largest route when no route crosses the threshold. |
| d157.md:49,57,63,91,116-148 | FIRM | handoff | `u08-5.md:169` requires the teacher to read each student's evidence mark and remaining question with the revisions. Those entries are on the Feedback form. Line 63 collects retries separately from revised originals but never collects or files the form. Line 91 nevertheless budgets reading it. | Have students place the named Feedback form with both revised originals before closing their work. Collect that bundle separately from the retry. Read the form during the existing marking session, then return it with the marked originals in the private folder. |
| d157.md:87,132-146 | FIRM | lost | `u08-5.md:183` promises the repair frame “I changed ___ because ___.” The day reviews the vocabulary but omits the frame from both teacher and student instructions. The separate Feedback form omits it too. | Offer the exact frame during the evidence-writing portion of Groups. Print it under the evidence heading on the student page and `feedback.md:22-24`. Keep it out of the independent retry. |
| d157.md:65-79 | FIRM | lost | The no-printer and home instructions give the matching question separately without requiring its accompanying information. `items.csv:1710` refers to the summary on Folded retry H, and `items.csv:1720` refers to the plot on Folded retry Q. Only `retry-h.md:22-26` and `retry-q.md:22-24` supply those givens. Route O also requires the existing practice drawing at `retry-o.md:18`. Copying the question alone loses the task. | Name the assigned Folded retry master in both versions. Copy its complete practice face, including O's drawing where applicable, and separately copy the complete hidden question face, including H's summary, Q's plot or the required blank grid. Reveal that face only after revision. |
| d157.md:75-79 | FIRM | handoff | `s08.md:143,267` and `u08-5.md:187` promise that the parent and child work through missed components together before the independent retry. The home version works the practice example together, then instructs the parent to let the child revise both papers without the promised joint review of the missed components. | In the ten revision minutes, have the parent and child review the written cues and missed components together. Have the child enter the corrections, close both records and complete the matching changed retry alone. |
| d155.md:81 and d156.md:72 | SOFT | handoff | Both Tomorrow sections name day 157 but leave the return minutes implicit. The receiving page and `handbacks.csv:183-184` do agree on two minutes per record. | Add “Return in day 157 Groups, two minutes for this record” to each sending page. |
| d156.md:51,55 | SOFT | handoff | The alternative instructions mention displays and axes without explicitly naming the raw F3 and F4 lists. The printed student page supplies both lists, so the ordinary version retains them. | Name Short paper displays, including List F3, its bin boundaries and List F4, in the copying directions. |
| d157.md:47-53,154 | SOFT | other | “Stop before the first change” and “save the second” can be read differently on routes E, F, J and N, whose folded practice faces already contain a sequence of changes before the student row's additional “Then” instruction. | Specify that the first application completes the changes on the folded practice face and that only the student row's “Then” instruction waits for Groups: second look. |

**Counts:** 5 FIRM, 3 SOFT.

- Day 155: 0 FIRM, 1 SOFT shared with day 156.
- Day 156: 0 FIRM, 1 additional SOFT.
- Day 157: 5 FIRM, 1 SOFT.

**Data fixes for the lead:** Add the Feedback form to the return bundle described in `handbacks.csv:185` and change `materials.csv:350` to `used_days = 157 158` if it is returned as specified above. The remaining cross-page CSV repairs are listed in the section report.

**For the layer above:** The section report identifies the protected shorter paths and the missing subsequent repair allocation. No additional higher-layer change is needed for the five day-level findings.

**Checked / not checked:**

- Checked the 155 report's 11 assessment rows, the 156 short paper's 12 assessment rows, and every 157 practice and retry reference against the corresponding data.
- Confirmed the three embedded display figures on day 156 match Short paper displays. Checked the H summary, O practice drawing and Q plot against their corresponding routes.
- Confirmed the two-minute report return, two-minute short-paper return and one-minute E154 return on day 157. Checked the planned day 159 reuse without rescoring and day 160 transfer of remaining needs.
- Both day-shape reports and the frame check passed. The full filtered lesson check could not obtain a temporary directory. The targeted read-only lesson check returned zero failures and informational notes about the unwritten receiving days and day 156's error groups.
- The receiving pages for 158-160 do not yet exist. Their absence alone was not counted as a fault. Detailed timing, independent question solving and rendered print inspection were left to their assigned readers.
- No findings depend on outside sources or unverified recollection.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:155": {"courses/math-grade-6/u08-5/d155.md": "c75fcf5231c73e3d"}, "day:math-grade-6:156": {"courses/math-grade-6/u08-5/d156.md": "215e94c098753907"}, "day:math-grade-6:157": {"courses/math-grade-6/u08-5/d157.md": "d2ee9d60fb021d80"}} -->
