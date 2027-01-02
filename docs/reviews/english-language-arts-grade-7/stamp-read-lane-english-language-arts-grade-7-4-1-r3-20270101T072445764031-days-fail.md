STATUS: FAIL
Line: days english-language-arts-grade-7 87-92

I read all six day files in order, including teacher, student, home, shortened-day and Tomorrow instructions. I checked their items against the issued passages and their handoffs against day 86, the subsequent days and the receiving plans. The five text days and the seminar have substantive retrieval, individual checks, solo work and exits. The remaining hard fault is a missing pair of item references in the home version of day 92 that removes the parent's checking guidance for work later scored. The day 87 overrun is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d092.md:72-80`, `vote.md:14-24` | FIRM | lost | The home lesson directs the parent to give four minutes for “both comparison prompts” but never names `s04-P92-3` or `s04-P92-4`. Neither item is referenced on the student page either. The separate sheet contains the questions, so the student can attempt them, but `lesson.py:2556-2560,2601-2602` generates the parent answer table only from named items. The parent loses both look-fors and samples for the comparison that receives written feedback, revision and day 107 scoring. This breaks `LESSON-DAY.md:264-269,280-281` and the feedback requirement in `s04.md:124`. | Put `[[s04-P92-3]]` and `[[s04-P92-4]]` in order on the student page at line 115, directing readers to write on Day 92 comparison. Name both IDs in the four-minute home instruction at line 77. Keep the existing sheet's answer space and revision space. Check that both keys appear in the home view. |
| `d087.md:46,76`, `items.csv:527` | SOFT | content | The model uses the exact three sentences that contain both views and the turn students then bracket in P87-4b. This is guided practice, and the independent exit uses a different passage. The model nevertheless leaves little evidence of who can identify the turn independently. | Model the contrast between the crowd and the list in Ames 5. Then let readers mark paragraph 15 before showing the three intended phrases. Keep the existing minute. |
| `d088.md:44,77`, `items.csv:532` | SOFT | key | The printed question asks whose objection Moss considers. The home expectation permits identifying supporters of a drawing. The key also describes the popularity concern. The classroom bracket supplies that information, but the independent wording does not clearly request it. | In `s04-P88-2`, ask “Whose objection does Moss take seriously? What risk do they see?” Keep the current answer and require identifying the proponents and the risk. Align the home expectation. |
| `d088.md:50-54` | SOFT | other | Students assigned the residence repair work on Ames 4 and 8. The next instruction assumes everyone already has both invitation marks to check. A reader following only the assigned residence task may have neither mark. | Give the residence group three minutes for Ames and one minute to mark Pike 6 to 7 before the minute-five check. Retain the separate minute-six retry. |
| `d090.md:31`, `items.csv:540` | SOFT | key | The poverty paraphrase is supported by Jowett 2.37 and by Ames 13. The page directs students to write beside the speech, but the standalone prompt does not specify which source to identify. | Change `s04-P90-1` to “A lack of wealth need not block service. Locate the original line in the speech.” Retain the Jowett locator and accept an equivalent precise location. |
| `d092.md:93-95`, `u04-2/d093.md:48-50` | SOFT | handoff | Day 92 sends V, C, S, T and U repairs with an Ames 11 retry. The receiving day explicitly teaches V and C and allocates minutes six and seven to choosing a media mark. The correct alternative is present in `record.md:23-37`, which day 93 lists among its materials. The repair therefore has an available slot, but the receiving prose does not direct the teacher to use it. | At day 93 line 48 refer explicitly to the Day 93 table in the unit record for S, T and U. At line 50 give a reader who missed the first repair the preselected media mark and the two-minute Ames 11 retry. Preserve the five-minute media explanation. |

Counts: 1 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 87 | 0 | 1 |
| 88 | 0 | 2 |
| 89 | 0 | 0 |
| 90 | 0 | 1 |
| 91 | 0 | 0 |
| 92 | 1 | 1 |
| **Total** | **1** | **5** |

**Data fixes for the lead:** No CSV change is needed for the FIRM. For the optional wording corrections, change only the `stem` cells of `items.csv` rows `s04-P88-2` and `s04-P90-1` to the wording in the table. Preserve their IDs, targets and existing supported answers.

**For the layer above:** Apply the day 87 timing correction and resolve the original-card and Kenyon selection conflicts recorded in the section report. No additional change to `days.csv` is indicated.

**Checked / not checked:**

- All six regular schedules total 50 minutes by heading. The 40-minute schedules total 40 minutes by their stated allocations. Home schedules total 40, 40, 32, 38, 39 and 40 minutes respectively. Day 87's internal overrun is reported above at its origin.
- The day 87 individual voting check takes 30 × 3 seconds plus 30 seconds of redirection. Day 88's check takes 15 + 90 + 15 seconds. Days 89 and 90 each use 30 × 5 seconds plus 30 seconds of redirection. Day 91 uses 15 + 90 + 15 seconds. Day 92 uses 30 × 5 seconds plus 30 seconds during the opening independent reading. Each supplies work for the readers during the scan.
- The text engine requires ten individual minutes. The seminar requires thirteen across its two solo parts. The stated repair routes preserve those floors, with the day 87 research retry separate from the civic repair. The seminar uses written preparation, an individual claim scan, rotating discussion jobs, reconsideration and an unseen comment.
- Marking totals reconcile with the stated rates for 30 readers. Days 87 through 92 require 20, 10, 10, 15, 25 and 40 minutes respectively. Day 92 splits 30 minutes that evening and ten on day 94. The planned day 96 return is present in `u04-3.md:98-99`. Its day file was unavailable.
- Checked student-page counts and accompanying sheets using `lesson.words()`. The six student pages contain 243, 157, 102, 168, 134 and 160 words. Long class texts were checked against reading minutes under `LESSON-DAY.md:21`. No timed classroom trial or rendered print inspection was possible.
- Checked the content warnings, pass and written-response routes, absence of reenactment, and separation of invented dialogue from historical evidence. No additional safety finding. There are no factual diagrams to adjudicate in these pieces.

**Exit and retained evidence audit**

| Item | Where the required work is taught | Where the answer was sought and result |
|---|---|---|
| `s04-X87` | `d087.md:32-50` and Ames 5, 14-16 introduce purpose, competing readings and the writer's turn. | Checked E87, Ames, the council card, displayed directions and glosses. The exhibit writer's relationship between disagreement and the editorial request is a new application. No complete answer supplied. Practice-only restriction remains. |
| `s04-X88` | `d088.md:30-54` teaches the root clue, context, concession, response and claim mapping. | Checked E88, both opinions, prior word notes and the dictionary-release instructions. The age comparison and editors' note are withheld until collection. Pike's training example supports transfer without supplying the complete new inference. Practice-only restriction remains. |
| `s04-X89` | `d089.md:32-56` teaches funeral purpose, contrasts, paraphrase and the relationship between the praise and its original wording. | Checked E89, Jowett 2.37, the reading notes and Ames 13-14. The military ranking first appears on the ticket. The earlier explanation of civic praise does not supply its particular comparison. |
| `s04-X90` | `d090.md:33-51` teaches source periods, enrollment tests, distinct citations and an inference limited by the evidence. | Checked E90, the released Kenyon opening, clean Ames, clean 2.37 and the glosses. Ames 11 mentions military choices, but the Council's age review, fines and named administrative exceptions remain reserved. Several original details and an additional source are still necessary. |
| `s04-X91` | `d091.md:31-49` teaches the difference between documented institutions and fictional choices, including the effect of an imagined sensation. | Checked E91, Ames 4-11, the full story and its historical note. The story note identifies inventions in the anchor, but never supplies the effect of shrinking this new Council. The actual day directions reserve the distribution sentence. Practice-only restriction remains. |
| `s04-X92` | `d089.md:36-56`, `d090.md:39-45` and `d092.md:36-60` teach civic praise, participation limits, cited responses and reconsideration. | Checked E92, clean Ames, earlier speech sections, the chart and the partner comment. The comment supplies an objection. Students must still interpret the new metaphor and substantiate a qualification. No complete answer supplied. |
| `s04-P87-7`, `s04-A10` | `d087.md:38-56` connects parentage, eligibility and voting. | Checked Ames 6 and 8, Reading log and the day 88 return and revision at `d088.md:30,54`. The evidence is obtained from rereading and revised before scoring. |
| `s04-P91-4`, `s04-A11` | `d091.md:31-49` establishes the narrative setting, initial aim and distinction between narration and historical evidence. | Checked story 6, 11 and 76, the historical note and the reading log. The reader must connect the two ends of the change. Feedback and revision appear at `d091.md:86` and `d092.md:32,44`. |
| `s04-P92-3`, `s04-P92-4`, `s04-A12` | `d091.md:39-49` teaches retained facts, invented choices and their effect. | Checked Ames 10, story 43-56, the historical note and `vote.md`. The new voting comparison and effect are not modeled. Day 93 supplies revision. The home key omission is the FIRM above. |
| `s04-P92-2`, `s04-P92-5` through `s04-P92-7`, `s04-A15` through `s04-A18` | `d086.md:36-40` and `d092.md:36-60` establish prepared claims, linked questioning, roles, progress checks and reconsideration. | Checked the discussion chart, unit record and actual source passages. The chart offers prompts without an answered exchange. Unheard turns remain open. Later revised discussion evidence awaits the planned receiving lessons. |

- Both verbose day-shape checks were clear for these days. The scoped lesson text checks returned zero failures, with informational notes only. The standard print check could not run in the read-only sandbox. The structural frame check passed.
- Historical verification and inaccessible scan pages are identified in the section report. Misconceptions are anticipated from memory. No finding depends on an earlier reader's verdict.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:87": {"courses/english-language-arts-grade-7/u04-1/d087.md": "ffa2ce88a0315f6d"}, "day:english-language-arts-grade-7:88": {"courses/english-language-arts-grade-7/u04-1/d088.md": "5b9086c545d6c56b"}, "day:english-language-arts-grade-7:89": {"courses/english-language-arts-grade-7/u04-1/d089.md": "05bec36add242b35"}, "day:english-language-arts-grade-7:90": {"courses/english-language-arts-grade-7/u04-1/d090.md": "e4ebbc2114386f89"}, "day:english-language-arts-grade-7:91": {"courses/english-language-arts-grade-7/u04-1/d091.md": "5a0c3385cda01809"}, "day:english-language-arts-grade-7:92": {"courses/english-language-arts-grade-7/u04-1/d092.md": "a88949df66a932d8"}} -->
