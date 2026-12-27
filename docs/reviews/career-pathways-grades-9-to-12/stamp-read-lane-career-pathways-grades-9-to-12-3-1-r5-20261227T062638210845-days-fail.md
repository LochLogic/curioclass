STATUS: FAIL  
Line: days career-pathways-grades-9-to-12 45-54

I read all ten day files in order, including their headers, teacher and student pages, home versions, shortened paths, questions, keys, materials and handbacks. The ordinary 45-minute lessons run their engines in substance. One required part of the location lesson disappears on the folded path. The remaining findings concern implementation clarity and do not independently block the read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d050.md:76 | FIRM | lost | `days.csv:51` explicitly requires family care, tribal ties and rural ties to be named as real reasons to stay. `u03-1.md:261` also requires existing work and nearby training. The regular day does this at line 51. The folded instructions replace the entire 19-minute location block with eight minutes of state calculation and decision. The full 14 minutes are allocated to 2 minutes of recall, conversion and signal, 8 of state work and 4 of ticket. The rural-town case and its required explanation disappear, and `region.md:21-23` supplies only proximity to training. | Keep the 14 minutes. Within the eight-minute state block, use the first minute to read a short invented case naming family care, rural and tribal ties, existing work and nearby training as reasons to stay. Have every learner mark one opportunity a move could cost. Use the remaining seven minutes for the equal-hours calculation and decision, retaining both outlooks, the move cost and the career trade-off. Keep the final four-minute ticket. Mirror this split in the folded schedule. |
| d047.md:34 | SOFT | other | The teacher is told to scan marks for the prerequisite line in a guide. The print line does not provide that guide, and `materials.csv:20` ends its listed use at day 11. The retrieval still works because `s03-P47-1` asks where to check and can be answered from memory. | Say “Have everyone jot the name of the guide entry they would check. Scan for prerequisite or entry requirement.” This preserves retrieval without requiring another handout. |
| d047.md:46 | SOFT | engine | The section's Groups block at `u03-1.md:193` specifies a second `Show: jot`. The day actually has every learner jot, and the teacher scans them, but the second label is absent. The required Teach signal at line 40 is intact. | Insert `Show: jot.` immediately before the minute for distinguishing practice from the unexpected opening. |
| d048.md:77 | SOFT | timing | The folded lesson gives 60 seconds each for the shuttle and payroll instruction, every-student signal and correction. Even a one-second scan of each of 30 sheets leaves 30 seconds for each model, marking and correction. The arithmetic leaves little margin for the payroll marks in particular. Simultaneous signals could make it feasible, so I have not counted an impossible duration. | Preprint the public rows with numbered alternatives. Require one simultaneous choice on need versus service and one on the complete signed interval. Have students point to the relevant marks and reshow after a common correction. Keep the two independent drafts and E48. |
| d052.md:40 | SOFT | timing | The code signal is carefully budgeted, but the 15-second correction period has to cover uncovering, redirecting and reshowing. A teacher who interprets this as individual coaching cannot do it for a common miss. The later individual verification provides a workable safeguard. | Specify one whole-class correction using the public cue, a simultaneous reshow and a flag for unresolved individual mismatches during circulation. |
| d054.md:54, retry.md:14-38 | SOFT | other | `s03-X9` contains the instruction to answer the assigned letter. The 13 substantive questions are supplied only on the master, while their combined key is in the row. The print directions make the assessment runnable, but `LESSON-DAY.md:54-58` calls for question text in the item records. | Retain `s03-X9` as the stable routing item. Record the 13 lettered variants and matching answers in the course's item data using the established variant convention, and use the assigned variant for the printed slip. Keep all other variants covered. |

**Counts:** 1 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 45 | 0 | 0 |
| 46 | 0 | 0 |
| 47 | 0 | 2 |
| 48 | 0 | 1 |
| 49 | 0 | 0 |
| 50 | 1 | 0 |
| 51 | 0 | 0 |
| 52 | 0 | 1 |
| 53 | 0 | 0 |
| 54 | 0 | 1 |

**Data fixes for the lead:** No CSV change is needed for the FIRM. The optional E46 wording change is specified in the section report. For the optional E54 record improvement, retain `s03-X9` and its handback, preserve letters A through M, and associate each question in `retry.md:14-38` with its corresponding answer in `items.csv:1032` and wrong answer in `wrongs.csv:1082-1094`. Do not create 13 required responses per student.

**For the layer above:** none. The day 50 requirement is feasible within the existing allocation. For the neighboring section, `handbacks.csv:957` and `d054.md:92` promise a one-minute private return of E54 before the display choice. `u04-1.md:168` currently assigns its three-minute opening entirely to the display retrieval. Reserve the first minute for opening the returned slip and checking the corrected line, followed by two minutes for the display retrieval and scan. Day 55 is unwritten, so this is a receiving-section action, not an additional failure charged to day 54.

**Checked / not checked:**

- Both named engine reports returned zero exceptions. The filtered lesson check stopped because no temporary directory was writable. The required fallback frame check passed. I separately ran the lesson module's read-only `check_day`, `new_day_gates` and `check_piece` functions for this section. They returned no failures. The full print checks, including exit-ticket fit, could not be completed.
- The day and section part roles and outer minutes agree on all ten days. The extra day 47 signal label is recorded above. Kit 21's implemented teacher-prose ceiling differs from the older ceiling printed in `DEFAULTS.md`. I applied the current kit check in `lesson.py:602-606`. The student reading limit remains 450 words.
- Checked student reading using `lesson.words`, expanded question stems and the assigned extracts. The longer paths rely on the expressly directed reading aloud, one selected account or field row, separate repair strips and the 300-word limit on day 52's marked material. I found no demonstrated overrun under those directions. The precise length of future teacher comments and student-written revisions cannot be measured from these drafts.
- The home blocks total 33, 33, 40, 33, 36, 38, 34, 40, 40 and 32 minutes respectively. All are within their applicable range. All ten home blocks are under 170 words.
- Every teacher page carries the disclosure response, private alternative, adult-student decision rule and paper safety routine. The field and regional tasks require no disclosure of a student's own group, income, work, health, home situation or willingness to move.
- Checked marking allocations against 30 students. Days 45 through 54 respectively provide 20, 25, 40, 40, 45, 30, 45, 10, 90 and 10 minutes after class. Day 48's specified work consumes 37.5 minutes before filing. Day 54 additionally uses 30 × 10 seconds for retry cues during the seven-minute rewrite, leaving two minutes for verification. These are planned allowances, not observed marking speeds.

**Engine and timing audit**

| Day | Parts in minutes | Retrieval, signal, independent work and handoff |
|---|---|---|
| 45 | 4 + 6 + 5 + 21 + 5 + 4 = 45 | Lines 36, 46, 50-54, 62 and 99. Task recall, two board checks, 8 + 3 protected solo minutes around the ten-minute readiness repair, E45 to 46. Fifteen pairs work concurrently, with 45 + 45 + 30 seconds per round. |
| 46 | 6 + 6 + 5 + 14 + 5 + 9 = 45 | Lines 34, 44-52, 60 and 91. Data year recalled, both comparisons checked, independent comparison and private tally, E46 to 47. |
| 47 | 5 + 6 + 5 + 10 + 14 + 5 = 45 | Lines 34, 40, 46, 50-56, 60 and 94. Prerequisite retrieval, action check before trios, two individual pieces and a decision, E47 to 48. Ten simultaneous trios use 3 × 1 minute plus two minutes for individual jots and checking. |
| 48 | 6 + 6 + 5 + 16 + 5 + 7 = 45 | Lines 34, 44, 48-50, 58 and 91. Work setting recalled, need and payroll signals checked, two individual plan responses, E48 to 49. |
| 49 | 8 + 6 + 5 + 19 + 7 = 45 | Lines 36-38, 42-46, 50-56, 60 and 91. Three-minute percentage retrieval, worked example for earlier placements, checked starting year, two individual drafts, E49 to 50. |
| 50 | 7 + 6 + 5 + 19 + 8 = 45 | Lines 35-43, 47, 51-57 and 88. Equal-span retrieval and signal, independent access and state decision, E50 to 51. Folded content omission recorded above. |
| 51 | 5 + 5 + 5 + 19 + 11 = 45 | Lines 35-43, 47-61 and 98. Duty retrieval, checked work verbs, private case and recruiting revision, individual transfer and five-minute collection. E51 to 52. |
| 52 | 3 + 2 + 25 + 5 + 5 + 5 = 45 | Lines 34-46, 50-58 and 90. Revision evidence recalled, cue checked against the seat list, immediate ad edit, focal revision and nine further passes. Five rows × 3 minutes + 3 minutes for rechecks fits the 18 minutes of passes. E52 held through 53 for 54. |
| 53 | 5 + 20 + 5 + 10 + 5 = 45 | Lines 33-51 and 80. Check-day exceptions apply. A, B and C receive 4 + 4 + 12 minutes. Earlier materials are closed and the short key is withheld. Revised packet and readings route to 54. |
| 54 | 5 + 5 + 5 + 5 + 12 + 13 = 45 | Lines 33-62 and 92. Check-date retrieval, private priority check, two repair rounds, five-minute assigned retry and seven-minute rewrite. Readiness receives 1 + 4 × 2 + 1 minutes. E54 goes to 55 and readiness to 56. |

The project run on days 49-52 contains 19 + 19 + 19 + 30 = 87 scheduled independent minutes in 180 minutes. It clears the 20% run floor even after removing the named small-group minutes. Day 47 separately clears its project floor. The explicit days preserve their independent-work minimum.

**Question-by-question teaching and answer exposure**

References below identify day-file lines. I checked the matching student text, spoken models, source sheets, retained materials, repair prompts and keys for the answer to each actual question.

| Item | Where taught or established | Where checked for the answer and result |
|---|---|---|
| E45, X1 | 45:34-46, 50-54 | `study.md`, field strips and `practice.md`. The kite roster is new. The student must associate the lower share with the speaker's task. |
| E46, X2 | 45:50, 46:38-52 | `earnings.md`, `range.md`, earlier detached notes and the district comparison. No worked festival judgment. The competing tally reference is the section SOFT. |
| E47, X3 | 47:38-42, 52-56 | `access.md`, `decision.md` and retained account. The tide desk and course conflict are new. Both supported decisions receive credit. |
| E48, X4 | 48:38-50 | `needs.md`, `fallback.md`, `downturn.md` and the field inserts. No completed parcel fallback combining both signals. |
| E49, X5 | 49:36, 42-46, 54-56 | `counts.md`, `outlook.md`, `team.md` and the single rising example. The archive pair requires fresh calculations of +15% and −4% and a skill link. |
| E50, X6 | 50:37-53 | `wage.md`, `region.md` and the single-fee model. The reimbursement is new. Moving leaves $31,000, which is $240 below staying. |
| E51, X7 | 51:41-55 | `studio.md`, the dispatcher model, `recruiting.md` and all field variants. The museum's restriction on acceptable proof is new. No replacement line or defense was supplied. |
| E52, X8 | 49:42, 52:34-54 | Crew comment, returned drafts, portfolio comparison and feedback slip. The ferry forecast and its revision are new. |
| Q1 | 45:50-54, 46:46-52, 52:44-46 | `range.md` requires a fresh count from clean evidence. Classified practice notes are covered. The sample tally is teacher-only. |
| Q2 | 47:38-46, 50 | `timing.md` gives dates and events. The learner must connect the cancellation with the deadline and changed start. |
| Q3 | 47:38-40, 50 | The same calendar leaves the weight of chance and remaining choice for the learner. |
| Q4 | 47:40-42, 52 | `experience.md` supplies the experience and choice. The causal feature must be explained. |
| Q5 | 47:40-42, 52 | The inventory case gives no completed judgment of weight. The key accepts supported absolute or relative weight. |
| Q6 | 45:50-54, 47:42, 56 | `decision.md`, the dated account and access notes supply evidence. No decision is preselected. |
| Q7 | 48:38, 44, 48 | `fallback.md` and field change strips give the need and change. The work-demand connection and revised fallback remain open. |
| Q8 | 48:40-50 | `downturn.md` supplies the signed construction changes. The earlier example uses different figures. The key accepts an individual dated loss or the combined decline. |
| Q9 | 49:36, 42-54 | `outlook.md` gives levels only. The worked rise has different numbers. The displayed levels yield approximately 9.2% and 0.6%. |
| Q10 | 49:44, 56 | The dated remote-work or solar evidence in `team.md` supplies a change. The learner supplies the present-learning connection. |
| Q11 | 49:44, 56 | The exchange gives observable behavior. It does not provide the learner's readiness judgment or next skill. |
| Q12 | 50:37-53 | `region.md` supplies raw wages, outlooks, hours and cost. The calculated earnings are $59,840 and $73,180, with a $9,340 difference after moving. |
| Q13 | 50:41, 51-53 | Neither the public example nor the state panel selects a region or weighs the learner's goal. Both directions can earn credit. |
| Q14 | 45:42, 51:41-53 | The applicant's action is evidence in the case. The learner still has to trace the exclusion, retain qualifications and defend an inclusive rewrite. No finished defense is given. |
| Q15 | 51:41-43, 55-59 | The next decision and evidence check are the learner's own. The dispatcher example does not supply them. |
| Q16, unseen A | 45:40-46, 48:50 | `unseen.md:16-20`. The national nursing share is reserved. The student must correct the workplace inference. |
| Q17, unseen B | 48:40-50 | `unseen.md:22-28`. The manufacturing losses are reserved. Their combined change is −1,363,000 jobs. |
| Q18, unseen C | 49:42-54 | `unseen.md:30-37`. Both repair occupations are reserved. The displayed counts yield 10.9% and 2.0%. The instruction to calculate from printed counts resolves the difference from the agency's separately rounded appliance rate. |
| E54 A | 45:42-46, 54:41-43 | `repair-a.md` and `retry.md:14`. Fresh geography decision. |
| E54 B | 50:41-53, 54:45 | `repair-b.md` and `retry.md:16`. New net disadvantage of $15. |
| E54 C | 47:42, 48:34, 54:45 | `repair-c.md` and `retry.md:18`. The student must reject an unsupported degree condition. |
| E54 D | 45:42, 51:41-53, 54:44 | `repair-d.md` and `retry.md:20`. A suitable demonstration of sorting remains for the learner. |
| E54 E | 45:50, 46:46-52, 54:44 | `repair-e.md` and `retry.md:22`. The new boundary excludes 25% and includes 19%. |
| E54 F | 47:38-40, 54:46 | `repair-f.md` and `retry.md:24`. The random selection does not settle acceptance. |
| E54 G | 47:40, 52, 54:46 | `repair-g.md` and `retry.md:26`. The student infers the relevant feature from Lee's behavior. |
| E54 H | 48:38-48, 54:45 | `repair-h.md` and `retry.md:28`. The new service change requires identifying which work should increase. |
| E54 I | 49:42-54, 50:35, 54:43 | `repair-i.md` and `retry.md:30`. Fresh starting base and increase, 9/45. |
| E54 J | 49:44-56, 54:46 | `repair-j.md` and `retry.md:32`. The learner supplies a test of understanding. |
| E54 K | 48:40-44, 54:43 | `repair-k.md` and `retry.md:34`. Fresh running balance of 135. |
| E54 L | 46:38-50, 54:43 | `repair-l.md` and `retry.md:36`. The student identifies the missing occupation match. |
| E54 M | 49:42, 50:35, 54:43 | `repair-m.md` and `retry.md:38`. The student distinguishes a forecast from evidence of an individual offer. |
| B1 | 45:52-54, 49:36-42 | `readiness.md:12` matches `s04.md:32`. Fresh completion fraction, 9/36 = 25%. |
| B2 | 45:40-46, 46:34-38 | `readiness.md:16` matches `s04.md:33`. The student constructs a portable caption from the heading and number. |
| B3 | 32:60, 50:41-47 | `readiness.md:20` matches `s04.md:34`. Two consecutive terms total eight months and $700. |
| B4 | 2:93-99, 32:60 | `readiness.md:24` matches `s04.md:35`. Earlier work establishes a program of study. No mapping-program example is visible before the readiness response. |

The incoming four readiness questions are fully specified in `s03.md:37-46`. Day 44's file was absent during this read, so I verified the incoming requirement against its `days.csv` row and the receiving day 45 procedure. Day 56's section-plan blocks at `u04-1.md:187-188` preserve the four-minute model, four-minute retry and two-minute check. No finding above depends on an earlier review, a remembered verdict or an unverified classroom trial.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:career-pathways-grades-9-to-12:45": {"courses/career-pathways-grades-9-to-12/u03-1/d045.md": "6b597925bba40b98"}, "day:career-pathways-grades-9-to-12:46": {"courses/career-pathways-grades-9-to-12/u03-1/d046.md": "28f6637ed2157d74"}, "day:career-pathways-grades-9-to-12:47": {"courses/career-pathways-grades-9-to-12/u03-1/d047.md": "19d9002c435138f5"}, "day:career-pathways-grades-9-to-12:48": {"courses/career-pathways-grades-9-to-12/u03-1/d048.md": "45ca39c6cfa6beb9"}, "day:career-pathways-grades-9-to-12:49": {"courses/career-pathways-grades-9-to-12/u03-1/d049.md": "99398ff0303bc0e2"}, "day:career-pathways-grades-9-to-12:50": {"courses/career-pathways-grades-9-to-12/u03-1/d050.md": "186dc25b0df44bc7"}, "day:career-pathways-grades-9-to-12:51": {"courses/career-pathways-grades-9-to-12/u03-1/d051.md": "a7e282ce1f0708db"}, "day:career-pathways-grades-9-to-12:52": {"courses/career-pathways-grades-9-to-12/u03-1/d052.md": "a2cbd22520b5b332"}, "day:career-pathways-grades-9-to-12:53": {"courses/career-pathways-grades-9-to-12/u03-1/d053.md": "4f2b7d569e1bb269"}, "day:career-pathways-grades-9-to-12:54": {"courses/career-pathways-grades-9-to-12/u03-1/d054.md": "68af3b2aad68c536"}} -->
