STATUS: FAIL
Line: days world-history-ii 16-18

I read days 16, 17 and 18 in full and in order, including the teacher, student and home paths, their practice and exit rows, and the receiving and sending instructions on days 15 and 19. All three use the correct sources engine and meet its nominal individual-work floor. Day 17 has one FIRM timing fault in the guided work. The two section-level faults affecting these days are counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/world-history-ii/u02-1/d017.md:47-53` | FIRM | timing | The eight-minute Together block requires co-writing the question, reviewing land use, tracing two branches and rereading Britain before the delivery and costly-credit tasks. The subsequent allocations already consume all 480 seconds. Drawing and explaining takes 180 seconds, the credit response 120, the first scan 30 × 3 = 90, revision 30 and recheck 60. That leaves zero seconds for the opening instruction and source reading. Dropping Partners leaves this same eight-minute block unchanged. This breaks LESSON-DAY.md:125-129 and the section plan's required guided sequence at `u02-1.md:116`. | Give the opening question, two guided branches and selected rereading 90 seconds. Allow 120 seconds for the delivery arrow and consequence, 90 for the costly-credit action and reason, 90 for the first scan, 30 for a cue and simultaneous revision, and 60 for a focused recheck. Total 480 seconds. Retain both student responses and both teacher checks on each path. |
| `courses/world-history-ii/u02-1/d016.md:33-35,113` | SOFT | other | The classroom hook says to read both parts of P16-e, but only explicitly assigns and scans the three following retrieval responses. The opening judgment and checking voice are easier to miss than on the home path. The two-minute hook has room for a brief reply. | Within the hook, read the account and question for about 70 seconds. Give everyone 35 seconds to write a judgment and a possible witness, then 15 seconds to inspect the pattern of responses. Keep the separate three-part retrieval scan. |
| `courses/world-history-ii/u02-1/d016.md:39,49-51` | SOFT | other | The petition is read at the hook and again in Teach. The full production account has only one explicit complete reading, despite the section direction at `u02-1.md:69` to read each short source twice. The sheet remains available, and the individual task still uses it. | In the first five minutes of Together, have students reread the production account while locating the land and machinery evidence. Have the guided group reread the relevant lines with the teacher before building the wheat chain. |
| `courses/world-history-ii/u02-1/d017.md:57-59` | SOFT | other | Writers outside the repair group are told to test their initial ranking before the page explicitly asks them to make it. The branch sheet and practice stem make the intended work recoverable. | After opening the private cue, tell those writers to pencil a provisional order and test it against the Britain account. Keep the following twelve minutes for the third branch, defended order, removal test and revision. |

Counts: 1 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 16 | 0 | 2 |
| 17 | 1 | 1 |
| 18 | 0 | 0 |

**Data fixes for the lead:** none for the day-level findings. The section report identifies the optional practice-row revision and the discrepancies in the layers above.

**For the layer above:** none additional. The day 18 copyable limitation and the short-path inquiry omissions originate in the section materials and plan and are counted there.

**Checked / not checked:**

- Both requested engine reports found zero faults for these days. The filtered lesson check encountered the temporary-directory restriction described above. Direct `check_day` and `new_day_gates` calls returned zero local failures. The only notes concerned plan numbers, including kit 21 and the date 1832, which is present in the source piece. The fallback frame check passed.
- Read the applicable kit 21 voice rule governing teacher length. Its 24-word-per-minute ceiling overrides the older 750-word default. Counts excluding the home block were 1,178, 953 and 835, all below 1,200.
- Used `lesson.words()` with expanded stems. The new student page, source sheet, exit evidence and exit question together counted 438, 310 and 407 words respectively, before read-aloud exclusions. The assigned readings aloud and reuse of the marked portions of earlier sheets keep the classroom paths within the independent-reading allowance. This assumes the teacher actually reads the specified passages and directs students to the relevant retained evidence.
- Checked private returns, absence arrangements, the right to pass in discussion, alternatives to handwriting, treatment of forced labor and land loss, and the absence of required personal disclosure. No physical safety fault found. Preparation, marking and accessibility arrangements have not been tested in a classroom.

**Engine and time audit**

| Day | Retrieval and guided check | Individual work and handoff | Minute arithmetic |
|---|---|---|---|
| 16 | Lines 33-35 retrieve access, farming, cloth production and testing. Lines 53-57 require two visible responses and a revision check. | Lines 61-63 give 13 minutes of individual source writing and identify the day 15 group. Lines 69-71 and 101 collect and route E16. | 8 + 7 + 10 + 13 + 5 + 7 = 50. Opening 1 + 1 + 2 + 2 + 2 = 8. Guided work 5 minutes, then 90 + 90 + 30 + 90 = 300 seconds. Each scan allows 30 × 3 seconds. Solo work 5 + 8. Partners 1 + 1 + 3. Exit 6 including distribution + 1 collection. |
| 17 | Lines 33-35 retrieve French pressures after the E16 repair. Lines 49-53 require delivery and financing responses, scanning and correction. The timing fault is above. | Lines 57-59 give 17 minutes and identify the E16 group. Lines 65-67 and 95 route E17 to day 18. | 7 + 7 + 8 + 17 + 5 + 6 = 50. Opening 5 including return + 2 retrieval. Solo work 1 + 4 + 12. Partners 1 + 1 + 3. Exit 5 including distribution + 1 collection. |
| 18 | Lines 33-35 retrieve relative capacity. Lines 45-49 require separate marks for sponsorship and learning, with a response for many or few misses. | Lines 53-55 give 15 minutes with the E17 group and named timeline work for everyone else. Lines 61-63 and 91 route E18 to day 19. | 7 + 9 + 8 + 15 + 5 + 6 = 50. Opening 5 + 2. Together 3 + 2 + 1 + 2, with 30 × 4 = 120 seconds for the first check. Solo work 5 + 2 + 8. Partners 1 + 1 + 3. Exit 5 including distribution + 1 collection. |

- Each shorter path totals 45 minutes after removing Partners. The day 17 guided-work overrun remains. The section report covers the inquiry revisions lost on days 16 and 18. The home blocks total 37, 37 and 36 minutes.
- Each marking allocation is 30 × 20 seconds = 600 seconds, or ten minutes. The plans use individual writing during coaching and simultaneous partner work at seats. No sequential classwide oral scoring is required.
- `u01-5/d015.md:107-109` and `handbacks.csv:15` match the day 16 private return and inference flag. `handbacks.csv:27-29,40-42` match the successive exit and organizer returns. `u02-2/d019.md:33,57` receives E18, the organizer cue, the relative-capacity correction and errors F and L.

**Question-by-question teaching and answer check**

| Item | Where taught or retrieved | Where the answer was checked |
|---|---|---|
| s02-P16-a | `u01-1/d001.md:42-48,56` distinguishes a stated right from evidence of use. `d016.md:33` retrieves it. | The invented workshop rule, E15 and the opening teacher directions do not supply the selected group and its unanswered access question. |
| s02-P16-b | World History I `u05-3/d069.md:40,46,56` supplies irrigation, surplus and additional harvests. `d016.md:51,95` supplies the repair and definitions. | Checked the student opening, face-down reading and hook. The surplus explanation follows retrieval. |
| s02-P16-c | World History I `u05-3/d070.md:40,152` supplies cotton processing, spinning and weaving. `d016.md:51` reviews the sequence. | The stem gives the processes out of order. The ordered sequence comes after the opening response. |
| s02-P16-d | World History I `u09-2.md:67-69` plans observation and testing. `d016.md:53-57` supplies the controlled trial. | The grade 9 lesson itself was unavailable. The opening is explicitly diagnostic, and the trial remains face down during retrieval. No earlier completed lesson is assumed. |
| s02-P16-e (a) | `d016.md:35` supplies reported hours and the production claim. Earlier source-limit reasoning appears in `d001.md:42-44`. | Checked `sources-16.md:14,20`, the hook and teacher model. The evidence supplies the hours. The student must judge whether output establishes welfare. |
| s02-P16-e (b) | `d001.md:42-44` teaches checking a source against another account. `d016.md:39` subsequently identifies the missing children's voices. | The petition summary asks for a checking account without supplying one. The explicit discussion comes after the hook. |
| s02-P16 | `d016.md:39-45,49-53,61-63` supplies sourcing, land access, production, steam, forced cotton cultivation and sales. | Checked the entire Britain sheet and teacher model. The wheat model differs from the bean chain. The comparison weakness is recorded in the section report. The connected land-and-power inference is not supplied as a completed answer. |
| **s02-X16** | `d016.md:43-45,51,61-63` teaches farming, legal control of land, constrained choices, investment, steam and both sides of the cotton trade. | Checked the student page, both accounts, trial, individual notes, partner directions, `exit-16.md:10` and the stem. The district is fresh. Students still have to connect its conditions. No completed district chain is supplied. |
| s02-P17-a | `u01-3/d004.md:42,46,52` previously links fiscal pressure, poor harvests and causal verbs. `d017.md:39` repairs the link. | Checked `sources-17.md:12-16` and the invented province. The French note supplies background without completing the province's tax explanation. |
| s02-P17-b | `d016.md:45,95` teaches credit. `d017.md:41-43` models financing and investment. | Checked the branch sheet and modeled investment case. Students select an action and explain the effect of more expensive credit. |
| s02-P17 | `d017.md:41-49,57-63` teaches the graph, delivery dependency, causal priority and challenge. | Checked `sources-17.md:16-45` and the home directions. The model plots one token. At two tokens the data yield four sought and three offered. No complete three-cause ranking is printed. |
| **s02-X17 (a)** | `d017.md:41-49,59` develops dependencies and tests what happens when a link is removed. | Checked both retained readings, the graph, branch work, partner challenge and `exit-17.md:10`. The paired coal districts are reserved. The student must explain why the common resource cannot account for the difference. |
| **s02-X17 (b)** | `d017.md:41-45,57-63` teaches defending a priority, transport and demand. | The same materials and exit stem do not supply a defended ranking of these two conditions. The key accepts either priority. The evidence wording concern is recorded above. |
| s02-P18-a | `u01-3/d006.md:47-49` teaches comparative power. `d018.md:35` retrieves it with fleets. | The numbers establish a lead changing from six to three ships. Neither the student page nor the preceding market repair states the result. |
| s02-P18-b | `d018.md:41,45,87` supplies the account, rereading and meaning of commissioning. | `sources-18.md:25` provides the historical evidence. Identifying the actions and their actors is the source-reading task. The teacher's contrast follows the marks. |
| s02-P18 | `d018.md:35,39-49,53-55` teaches routes, chronology, sponsorship, training and relative capacity. | Checked the locator, timeline, dated notes, retained Rochester account and teacher directions. The dates and map provide evidence. The Japanese schedule limitation is explicitly supplied and is counted once in the section report. |
| **s02-X18** | `d018.md:39-49,53-59` teaches movement of designs and expertise, government commissioning, learning and the consequences of greater productive capacity. | Checked the entire map sheet, the Japanese account, the retained sources, the fleet example, `exit-18.md:10` and the stem. The Pawtucket individual, restriction and training evidence are reserved. Students must infer transfer through a trained person, contrast sponsorship and explain the effect on Britain's advantage. |

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-ii:16": {"courses/world-history-ii/u02-1/d016.md": "6dd555213f75b5e5"}, "day:world-history-ii:17": {"courses/world-history-ii/u02-1/d017.md": "093615b16e4cda4a"}, "day:world-history-ii:18": {"courses/world-history-ii/u02-1/d018.md": "90beec03a78217bc"}} -->
