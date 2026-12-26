STATUS: FAIL  
Line: days social-and-emotional-learning-grades-k-to-2 76-80

I read all five days in order, including teacher, student, home, print, access and shortened routes. The regular blocks have the required roles, visible checks and closing evidence. One additional hard fault occurs in the opening coaching instructions on days 76 and 77. The four faults originating in the section plan are reported there once and remain applicable to the corresponding days.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d076.md:37–39; d077.md:37–39 | FIRM | one-adult | Both openings direct the teacher to coach the smaller group during the first minute without giving the other children work during that coaching. The everyone-together rehearsal begins afterward. With ten misses in a class of 30, the small-group branch leaves 20 children without a named task during the coaching portion of those 60 seconds. This breaks `lessons.txt` lesson 25. The same omission recurs on day 77. | Before class place the marked slips in individual folders. Give everyone 15 seconds to inspect their own slip and 45 seconds for the contrast. While the teacher coaches the smaller group, the others silently replay Kit and Jo on day 76 or clear and equip their space on day 77. Keep the subsequent guided work and final independent replay intact. |
| d078.md:58–64 | SOFT | handoff | “Watch the painter group switch without help” occurs during solitary sign work, after the friendly invitation exchanges have ended. There is no new chat in this part to make a return observable. The snow opening and the earlier partner turns already provide a repair opportunity. | Watch the E77 group during the two invitation turns at lines 48–50 and record whether each resumes. In the solo part watch continued sign work between calm observations. |
| d077.md:45,51,85 | SOFT | content | The day carries the spoken sentence frame, but its rehearsal is implicit. The only scripted return inside the timed partner work is conditional on children continuing to chat. A teacher can miss the intended fluent use of the phrase in `days.csv:78`. | Before the first snow exchange, have both partners rehearse the frame once. Accept equivalent polite wording in independent work and on E77. |
| d080.md:38–40 | SOFT | engine | The sort calls for each child to match a practice picture, but the page does not explicitly identify which displayed pictures represent the coaching groups. The six private retry views have a different purpose and must remain hidden. | Name the covered retry views separately from the practice display. Use the calm, mural and desk practice pictures for the sort, with a matching private cue for each coaching group. |

Counts: 1 FIRM, 3 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 76 | 1 | 0 |
| 77 | 0 | 1 |
| 78 | 0 | 1 |
| 79 | 0 | 0 |
| 80 | 0 | 1 |

The repeated opening fault is counted at day 76, where it first appears. The section-level findings are excluded from these counts.

Data fixes for the lead: none.

For the layer above: none.

Checked / not checked:

- The five `days.csv` rows were checked across all columns. Day materials, safety, dependencies, part headings and regular minutes agree with the section plan.
- Both verbose shape reports returned no finding for these days or section 8.2. The only reported plan fault concerned day 27. The frame check returned zero failures.
- The full filtered `lesson.py check` stopped with `FileNotFoundError` because no usable temporary directory was available. `lesson_course.py` for 76–80 with printing disabled returned zero failures. Printed side counts and exit-ticket fit remain unverified.
- The day 79 NOTE about response groups is informational. Day 80 supplies the groups and contrasts. Days 81 and 82 have ledger entries but no written receiving pages to verify.
- The access and safety read covered fictional roles, teacher-voiced distress, passing, private responses, disclosure instructions, anonymous ballots, ordinary paper supplies and the distinction between character evidence and personal conduct.

**Engine and timing checks**

| Day | Minutes and shorter path | Invariants and one-adult check |
|---|---|---|
| 76 | 5 + 4 + 3 + 2 + 3 + 3 = 20. Dropping the repeat leaves 18. The omitted-unit bridge gives 10 + 4 + 3 + 3 = 20. | Retrieval at 37–39. Fingers and corrective replay at 49. Independent work and relay group at 63. E76 and handoff at 67,93. Two simultaneous exchanges cost 2 × 90 = 180 seconds. Marking costs 30 × 20 = 600 seconds. Opening exception reported above. |
| 77 | 5 + 2 + 5 + 2 + 3 + 3 = 20. Shorter path 18. Weekly routes give 4 + 5 + 5 + 3 + 3 = 20 or 10 + 4 + 3 + 3 = 20. | Retrieval at 37–39. Card scan and replay at 45. Independent practice and E76 group at 59. E77 at 63 and handoff at 89. Three exchanges plus introduction cost 270 + 30 = 300 seconds. Exit costs 15 + 45 + 90 + 30 = 180 seconds. Fixed messages permit later individual checking, 30 × 15 + 30 = 480 seconds. |
| 78 | 3 + 1 + 4 + 2 + 7 + 3 = 20. Shorter path 18. Weekly route gives 3 + 1 + 4 + 10 + 2 = 20. | Retrieval at 38. Finger scan and correction at 44. Independent sign work at 60–64. E78 and handoff at 68,95. Setup, chat, feedback and vote cost 45 + 90 + 15 + 45 + 45 = 240 seconds. Two screened sets cost 20 + 2 × 200 = 420 seconds. Each set uses 2 × (5 + 45 + 30 + 10) + 20 = 200 seconds. Weekly observation uses 3 × 200 = 600 seconds. Marking and tally cost 600 + 120 = 720 seconds. |
| 79 | 4 + 3 + 11 + 2 = 20. Detailed schedule gives 240 + 200 + 600 + 160 = 1,200 seconds. Weekly shared session gives 4 + 10 + 5 + 1 = 20. | Check engine exceptions apply. Sight-line check at 38, remaining performances at 42–44, six independent responses at 48–58 and collection at 60–62. Each prompt uses 15 + 75 + 10 = 100 seconds. Marking costs 30 × 6 × 15 = 2,700 seconds, plus five minutes to combine records. The unfinished-item exception is in the section report. |
| 80 | 4 + 3 + 4 + 2 + 5 + 2 = 20. Shorter path 18. | Retrieval and sort at 36–40. Coaching at 44–52. Two independent rehearsal minutes plus two independent response minutes meet the four-minute course floor even excluding the reading minute. All seven possible readings total 8 + 9 + 12 + 10 + 7 + 7 + 7 = 60 seconds. Private closing evidence at 68–74 and record handoff at 100. Maximum paper marking costs 30 × 20 = 600 seconds. |

**Question-by-question teaching and answer check**

| Item | Where taught | Where the answer was checked |
|---|---|---|
| X76 | d076:45–55 | Desk picture, blank strip, goal card, cloud rehearsal and student mat. The new puppet setup is not completed for the child. |
| X77 | d076:43,55; d077:49–59 | Painter view, snow script, loose picture words and spoken frame. The new pet interruption requires a composed response. |
| E2 | d076:47–55; d077:43–51 | Sign check boxes and actual supplies. No ordered preparation pictures on the strip. |
| E1 | d076:43,55; d077:49–59 | Speaker picture and kite invitation. The worker supplies the reply and continuation. |
| E3 | d076:51–55 | Trial vote and sign ballot. The actual choice remains private. |
| E3b | d076:51–55 | Detachable use flap and spoken example. The example follows the child's sketch. |
| E4 | d073:43,53; d074:37–51; d075:39,43 | Both hidden-turn files, teacher lines and concealed calm card. The signal starts the performance. No worked performance appears on the mishap cards. |
| X78 | d076:47–55; d077:43–51; d078:48 | Map view, packed supplies, sign checklist and empty strip. The map maker's ordered directions are absent. |
| E5 | d073:45; d074:39–53; d075:37–39 | Flag panels and reading-order question 1. The clues are visible as required. The feeling interpretation is left open. |
| E6 | d073:53–57; d075:43–57; d076:37–39 | Flag story, unseen expression and reading-order question 2. No action or resulting feeling is supplied. |
| E7 | d073:43; d074:39–51; d077:39 | Flag panels, loose-symbol withdrawal, reading-order questions 3 and 4 and corner view. The ordinary sequence protects the answer. The extra-time route exposes it as reported above. |
| E8 | d076:51–55; d078:52 | Corner table, wall chart and question 4. The resource is named, but the child's reason is not supplied. |
| E9 | d076:47–55; d077:43–51; d078:48 | Crowded table, blank response area and question 5. The ordered preparation is absent. |
| E10 | d076:43,55; d077:49–59; d078:50 | Empty speech bubble, frog interruption and question 6. The reply is not printed. |
| X80a | d073:43; d080:36,50 | Clay bird, last performance cue and hidden teaching cards. Requires a performed tool. |
| X80b | d073:43; d080:36,50 | Clay bird and choice prompt. Requires a tool name or depiction. The routing fault is recorded in the section report. |
| X80c | d073:45; d074:45; d080:50 | Gardener and bare-soil view. The child supplies a feeling linked to both clues. |
| X80d | d075:49–57; d080:50 | Seat picture and waiting character. The decision and effect are open. |
| X80e | d077:51–59; d080:52 | Bead pattern and moon interruption. No completed reply or resumed pattern is supplied. |
| X80f | d076:47–55; d080:52 | Covered mat and separate supplies picture. Naming the supplies leaves the sequence for the child. |
| X80g | d076:51–55; d080:52 | Balloon view and newcomer prompt. The dots rehearsal supplies a different example. Preserve that separation when repairing the vote handoff. |

No additional wrong-key or factual picture fault was found. All five home schedules fit the course's stated range. The review used the current repository files and no memory-derived factual claims.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:76": {"courses/social-and-emotional-learning-grades-k-to-2/u08-2/d076.md": "5c9a5395ed85be73"}, "day:social-and-emotional-learning-grades-k-to-2:77": {"courses/social-and-emotional-learning-grades-k-to-2/u08-2/d077.md": "4a91e2aba005ebbb"}, "day:social-and-emotional-learning-grades-k-to-2:78": {"courses/social-and-emotional-learning-grades-k-to-2/u08-2/d078.md": "d0a5e412b022f862"}, "day:social-and-emotional-learning-grades-k-to-2:79": {"courses/social-and-emotional-learning-grades-k-to-2/u08-2/d079.md": "9d9bab3d908832b2"}, "day:social-and-emotional-learning-grades-k-to-2:80": {"courses/social-and-emotional-learning-grades-k-to-2/u08-2/d080.md": "f0f00ccc09e14d5a"}} -->
