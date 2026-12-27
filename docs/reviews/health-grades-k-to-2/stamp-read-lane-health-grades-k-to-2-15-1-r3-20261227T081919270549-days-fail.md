STATUS: FAIL  
Line: days health-grades-k-to-2 75-77

I read days 75, 76 and 77 in order, including their teacher and student pages, home paths, exits, supporting pieces and applicable data. All three run the people-skill engine in substance. The daily exits use fresh situations and provide individual evidence. Four goal-to-item trace failures share one classification defect. The compressed-calendar notice delivery and the day 77 helper key also require correction. The shifted observation dates are counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `days.csv:76-78`, `items.csv:799-810` | FIRM | mechanical | The course check underlying `lesson.py` returns four failures. The `shows` cells name `s15-X75c`, `s15-X76c`, `s15-X76e` and `s15-X77c`, all classified as practice. `scripts/plan.py:521-524` requires a same-day exit or an end-of-unit item. These questions genuinely carry the cheer, helper, marking and next-step goals. The path filter hides these failures because their labels begin with the day number. | Keep the goals and item IDs. Classify the seven Exit box prompts as spoken exits, move their references from the student pages into the corresponding timed teacher exit parts, and retain the blank drawing spaces, chart, note and home references. Keep the two existing paper prompts per day. |
| `d076.md:17-20,96-102`, `d077.md:19,67` | FIRM | handoff | On the twice-weekly path, `scope-and-sequence.md:273` and `u15-1.md:168` require unit 16 notices four meetings ahead. Unit 16 opens at the second meeting of week 28. Counting back through day 78, day 77 and the extra rehearsal reaches day 76 in week 26. Neither day 75 nor day 76 prepares or sends the notices. The instruction and delivery check first appear on day 77, after the deadline. | Add a day 75 Tomorrow instruction to prepare the two separately completed bilingual notices for the compressed schedule. On day 76 require delivery in the adjoining classroom routine by the second meeting of week 26, with the local dates and participation procedures. Retain day 77's verification and ordinary-calendar delivery. |
| `items.csv:840`, `wrongs.csv:711`, `d077.md:59-61` | FIRM | key | `s15-P77-5` requires an available **adult**. The question asks who is present to give a signal. `s15-X76c`, `s15-P77-6`, `s15-P77-7` and `u15-1.md:33,144` accept an available helper. A present classmate who can give the agreed signal satisfies that criterion but fails the narrower key. | Change both key fields and the wrong-answer note to “Choose a helper who is present and able to give the signal after the musician leaves.” Retain the teacher as the example and the departed musician as the miss. |
| `d075.md:64` | SOFT | timing | The three-minute independent middle asks children to place Kai and adjust the viewing spot. One placement and one adjustment offer little sustained work for classmates while the teacher coaches the flagged group. The task is possible, but its duration is weakly supported. | Use the existing scrap and player for three one-minute variations. Move the playing area, find a clear viewing place, then change the arrangement and check the space again. Keep the final independent retry. |
| `d076.md:68-70` | SOFT | timing | The exit allocates 3 minutes to planning, 2 to space and signals, 1 to marking and 1 to the reason. That totals all 7 minutes. The section plan permits collection as children finish, but the day page places collection after the last response without stating the overlap. | Say to collect closed charts by row as children complete the final picture, keeping the numbers visible. Allow a private completion minute for anyone still drawing, as the header already provides. |
| `d077.md:59` | SOFT | engine | Three minutes of privately varying a single request for a signal may end early for children outside the coaching group. | Give three one-minute versions on the existing scrap, requesting a visible signal, requesting a signal at a different time, and checking that the chosen helper remains available. Preserve the final chart retry. |

Counts: 3 FIRM, 3 SOFT

- Day 75: 1 FIRM, 1 SOFT. The shared classification defect is counted here at its first occurrence.
- Day 76: 1 FIRM, 1 SOFT. Two additional trace failures belong to the shared defect.
- Day 77: 1 FIRM, 1 SOFT. One additional trace failure belongs to the shared defect.

**Data fixes for the lead:**

- `items.csv` rows 799, 800, 803, 805, 806, 809 and 810, IDs `s15-X75c`, `s15-X75d`, `s15-X76c`, `s15-X76e`, `s15-X76f`, `s15-X77c` and `s15-X77d`. Set `check=exit` and `path=spoken`. Preserve the stems, answers, goal links and response requirements. Remove the corresponding student-page references at `d075.md:121,125`, `d076.md:125-129` and `d077.md:122-124`, placing each spoken reference in order in the teacher's exit part.
- `items.csv:840`, `s15-P77-5`, set `answer` and `steps` to “Choose a helper who is present and able to give the signal after the musician leaves.” Make `wrongs.csv:711` use that same `note`.
- `materials.csv:372`, `Separate preview notices`, include the compressed-schedule delivery on day 76 and the ordinary delivery on day 77. Specify advance preparation for the earlier delivery.
- Preserve the existing `days.csv` goals and `shows` links. An in-memory trial of the seven proposed exit classifications cleared all four course trace failures. Removing the corresponding student-page references in memory produced no new day-check failures.

**For the layer above:** The shifted observation and revision dates are reported in the section report. No unit-plan, frame or progression change is needed.

**Checked / not checked:**

- All three ordinary days total 5 + 5 + 5 + 3 + 5 + 7 = 30 minutes. The shortened path retains 3 + 5 + 5 + 7 = 20 minutes and moves 2 opening minutes and 8 partner minutes into adjoining routines. Dropping only the extra rounds saves 3 minutes. Each home path totals 5 + 9 + 5 + 7 = 26 minutes.
- Fifteen pairs work simultaneously. Two required rounds cost 2 × 2 × 45 seconds = 180 seconds. Day 75 adds 120 seconds of play. Day 76 adds 30 seconds of preparation, 30 seconds of feedback and 60 seconds of self-check. Day 77 adds 60 seconds of arrangement and 60 seconds of feedback. Each totals 300 seconds. Four sampled partner turns fit the two required rounds.
- Day 75 marking and day 76 marking each take 30 × 20 seconds = 10 minutes. Day 77 feedback takes 30 × 1 minute = 30 minutes, expressly justified. Each daily observation routine takes 90 + 6 × 45 = 360 seconds. Five such routines cover 30 children when the calendar is aligned.

| Day | I1 retrieval | I2 all-student check and teacher move | I3 individual work | I4 exit and handoff |
|---|---|---|---|---|
| 75 | Lines 36-38, spacing, turns and stopping | Lines 46-48, cards scanned for a role, missing step modeled and checked again | Line 64, five minutes, previous boundary misses and current insistence | Lines 68-70,98, returned dance work, scarf and rug repairs |
| 76 | Lines 36-42, goal, available help and ordered steps | Lines 46-50, cards scanned for the reach, early marking corrected and rechecked | Line 64, five minutes, previous orders repaired | Lines 68-70,98-102, dated attempts, windmill, helper and separate rug repairs |
| 77 | Lines 37-39, check time and action before marking | Lines 43-47, cards scanned for the interruption, explanation replayed and rechecked | Lines 59-61, five minutes, unavailable helpers repaired | Lines 65-67,95-99, private note, revision, dated observations and missing-action retry |

- Checked every exit component against its teaching and the material available to the child.

| Exit item | Teaching line | Answer exposure checked |
|---|---|---|
| X75a, invite | `d075.md:44-56` | Kai's model is withdrawn. Sol's scene supplies no invitation. |
| X75b, offer a stationary part | `d075.md:44-56` | The game teaches adaptable roles. Sol's desired position is a constraint, with no role supplied. |
| X75c, cheer | `d075.md:44,48,56` | The attempt is revealed separately. No response is printed. |
| X75d, explain active participation | `d075.md:42,44-56` | The child explains their own proposed role. The earlier definition does not answer this case. |
| X76a, movement | `d076.md:46-50` | The modeled math reach is a different example. The chart is blank. |
| X76b, cue | `d076.md:46-54` | The two cleanup cues are revealed only at the exit. The child chooses. |
| X76c, helper | `d076.md:36-46` | The earlier teacher example is permissible on this fresh daily application. No completed helper box is provided. |
| X76d, actual attempt | `d076.md:46-54` | The teacher observes an action. Intention cannot substitute. |
| X76e, mark | `d076.md:46-54,94` | The rehearsal slip is hidden. Today's space requires an actual attempt. |
| X76f, reason | `d076.md:46` | The cleanup opportunity is new. No completed reason appears on the chart. |
| X77a, helpful feature | `d077.md:43-51` | Noor's pictures and feedback are covered. Only the child's first-week marks remain. |
| X77b, difficulty | `d077.md:43-47` | The model distinguishes a mark from an explanation. The child's cause is unsupplied. |
| X77c, next try | `d077.md:43-51` | The child selects a feasible step for their own record. The note is blank. |
| X77d, movement opportunity | `d077.md:43,51` | Noor's reason concerns a different schedule. No personal reason is supplied. |

- Checked movement clearance, seated alternatives, mobility aids, public passing, privacy, fictional cases, the bilingual home task and both leave-out sheets. No required personal disclosure or unsafe movement was found.
- Student-page counts were 32, 28 and 28 words. Paper-slip prompts add 11, 10 and 10 respectively. The teacher reads or signs the prompts and scenes. Kit 21 permits 720 teacher words for 30 minutes, superseding the older default. The measured counts were 708, 718 and 719.
- Both verbose engine reports and the structural frame check passed. The path-filtered lesson check reported zero failures on all three days and all 19 pieces. Its underlying course check returned the four day-numbered errors reported above. The repository-wide process had not finished beyond the requested paths. Printed side and slip fit were not tested.
- Day 78 is unwritten. The lesson check's six notes about its incoming work are informational. Its writer must retain the day 77 note and helper retry, honor the prior feedback return, and cover feedback and halfway answers during assessment.
- Outside sources were checked as linked in the section report. Timing feasibility is a desk calculation. The anticipated misconceptions are the plan's memory-based examples.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:health-grades-k-to-2:75": {"courses/health-grades-k-to-2/u15-1/d075.md": "d304349dff2e103e"}, "day:health-grades-k-to-2:76": {"courses/health-grades-k-to-2/u15-1/d076.md": "a9174a1e6003788a"}, "day:health-grades-k-to-2:77": {"courses/health-grades-k-to-2/u15-1/d077.md": "185c86051b991506"}} -->
