STATUS: FAIL
Line: days computer-science-grade-4 1-6

I read all six days in order, including teacher, student, home and shorter routes, and checked their questions against the pieces, data and preceding teaching. The assessment and retry cases are generally well separated from instruction. Day 1 loses part of the required opening question, and day 4 tells children the answer to its board check immediately beforehand. The timing fault originating in the section plan is counted there only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d001.md:37 | FIRM | lost | `days.csv:2` requires the hook to include the compelling question. `s01.md:7` and `u01-1.md:139` require the unit question about both a failed device and failure to reach the internet. The only Ask here, `s01-P1-1`, asks how to find a fault and keep a device safe. The internet problem disappears from the spoken opening. The complete question is available at `opener.md:10`. | During the four-minute hook, explicitly read the question at the top of the section opener before taking predictions on `s01-P1-1`. Keep both failure situations in the opening. |
| d004.md:46,50 | FIRM | engine | The teacher moves the laptop from truck to waste site and states that it occupies space there. The next board check, `s01-P4-4`, asks where the same discarded laptop's metal goes next. Its keyed destination has just been supplied for that exact case. This breaks the same-question rule in `AGENTS.md:110-115` and defeats the check of whether children can follow waste beyond collection. | Retain the laptop model. Use a fresh disposal case for the board check, for example a broken classroom clock with a metal case collected for disposal. Ask children to draw its next location and indicate where the metal remains. Reveal a plausible disposal destination only after the vote. Update the item, key and corresponding plan references together. |
| d001.md:53 | SOFT | content | The station minute refers to a computer diagram linking speaker and headphones to the app instruction. `station.md:19-23` supplies calculator and bus diagrams, with the audio components pictured separately. The teacher must construct the intended connection during an already short role transition. | In Before class, direct the teacher to draw the player instruction, marked sound control and speaker or headphones as a simple path. Use that same path for the one-minute support. |
| d001.md:57 | SOFT | ladder | The airplane-mode trial is a new independent case. The practice panel names the setting, but the preceding teaching does not explain why that setting might affect a message. A child can choose it by eliminating the unrelated caption control. | During Teach, explain that some settings control whether a device can send a signal. Leave the specific setting and decision to the paper trial. |
| d002.md:10; d003.md:10; d004.md:10 | SOFT | mechanical | The `new_print` value includes an instruction about backing the repair panel. The numeric parser accepts the leading 2, but the rest is production guidance in a count field. The material rows and student pages preserve the intended paths. | Set each `new_print` field to `2` alone. Move the backing instruction to the corresponding `print` field and retain the existing grade 3 panel. Counted once on day 2. |
| d003.md:66 | SOFT | timing | “Spend a minute checking each change” can be read as two separate checks. Two two-minute turns plus two one-minute checks would take 6 minutes against 5. The section plan provides one shared checking minute. | Say “Use the last minute to check both changes against the room rules.” |
| d006.md:31,62,66,125 | SOFT | handoff | The student page directs children to complete marked parts. Before class names the covered sheets but never explicitly transfers the missed-component marks to them. The distinction matters when the original booklet is hidden and a child owes only part of a retry. | While marking the booklet, mark the corresponding fresh response cells or attach a neutral assignment strip. Put it in the covered retry pocket. Include any previously flagged practice component even when the day 5 response was correct. |

Counts: 2 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 1 | 2 |
| 2 | 0 | 1 |
| 3 | 0 | 1 |
| 4 | 1 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 1 |

Data fixes for the lead:

- `items.csv:48`, `s01-P4-4`. Replace the stem with “A truck collects a broken classroom clock for disposal. Where will its metal go next?” Replace the answer with “The metal stays in the discarded clock at the waste site.” Require a destination beyond pickup and continued presence of the metal. Accept equivalent drawings. Revise the meeting sample accordingly, retain the disappearance misconception and advance the item version.
- `ledger.csv` needs the new day 4 practice case recorded through its owning script. Keep the laptop as the worked model and the monitor reserved for X4.
- `days.csv:7`, `shows`, currently attributes answering missed items in new forms solely to `s01-R5`, which is the additional case for students without misses. R1 through R4 actually supply the missed-item evidence. The validator limitation below prevents a straightforward replacement.

For the layer above: `data/plans/README.md:30-32` recognizes judged Exit box items stored as practice. `scripts/plan.py:519-524` excludes those rows from the goal-to-item trace. Allow a same-day judged Exit box row in that trace, then change the second assignment in day 6's `shows` to `then each student answers the missed item again in a new form = s01-R1 s01-R2 s01-R3 s01-R4`. Preserve R5 as the separate extension ticket. Do not move four additional questions onto the half slip.

Checked / not checked:

- **Engines.** Days 1 to 4 use explicit instruction with visible retrieval, a named board or finger check, a teacher response, independent work, partner work and individual tickets. Days 2 to 4 identify the preceding exit groups. Day 5 uses the permitted assessment exception. Day 6 opens with the anonymous error, checks every child, uses parallel repair panels, revises and gathers individual fresh evidence.
- **Minutes.** Regular totals are 40 on every day. Short totals are 30. Day 1's four-device path provides four four-minute rounds for groups of 4, 4, 4 and 3 pairs. Each child receives 4 + 4 + 2 independent minutes. The regular board routine uses 30 + 90 + 30 + 30 = 180 seconds, including 30 × 3 seconds to scan. The separate turn-time fault is recorded in the section report.
- **Assessment and response.** Day 5 allocates 10 + 7 + 6 + 7 = 30 assessment minutes, or 8 + 6 + 5 + 7 = 26 on paper. Day 6 provides 5 + 4 + 3 + 3 = 15 independent minutes, or 4 + 3 + 2 + 2 = 11. The five private probes fit five minutes at one minute each. Marking budgets calculate to 30 × 20 seconds = 10 minutes for daily tickets and 30 × 2 minutes = 60 minutes for each heavy marking day.
- **Reading load.** Checked accumulated student pages, question stems, slips and pieces using `lesson.words()`. The raw printed totals exceed 350 on several days. The specified whole-class readings reduce the required independent reading below the cap, including day 6's oral card and source readings.
- **Safety and privacy.** Checked device handling, power and battery restrictions, the yarn route, paper accounts, private feedback and avoidance of home-device disclosures. The teacher disclosure wording agrees with `docs/courses/health/APPROACH.md:80-83`. Checked diagram content and symbols in the source files. No classroom equipment or rendered print trial was conducted.
- **Mechanical checks.** Both requested shape reports returned zero exceptions. The ordinary lesson check could not create temporary print files. The filtered read-only check returned zero failures for the six days and all 16 pieces, with notes about kit number 21 and the unwritten receiving days. The frame check returned zero failures.

**Individual exit and assessment checks**

| Item | Where the required work is taught | Where I checked for the answer |
|---|---|---|
| X1 | d001:39,43-47,51-57. Locate the relevant part, make a safe change and repeat the original task. | `station.md:15-52`, `pad.md:13-27`, d001:108-129 and the private lookup at `key-practice.md:41-45`. The switch state and successful slide are withheld until the recorded choices. |
| X2 | d002:42-52,58-66. Compare reach, elapsed time, movement and trust. | `studio.md:12-44`, `cart.md:12-14` and the student page. The parked-cart times are fresh. The map leaves the selected link unmarked. |
| X3 | d003:44-52,58-66. Separate identity checks from rights and explain a denial. | `club.md:18-54` and the student page. The art-room sequence and draft restriction are new. |
| X4 | d004:44-46,52,58-66. Order production, use and disposal, explain effects and connect an action to a benefit. | `life.md:19-49`, `monitor.md:12-14` and the student page. The screen case requires an independent drawing. The preceding board-check fault does not supply the completed monitor answer. |
| E1 | d001:43-57 and d002:56-62. Distinguish a setting fault from an accessory fault and verify both repairs. | `check.md:13-15,34-37`, `results.md:13-21` and d005:93-120. The size legend illustrates scale without showing the repaired drawing. The outcome lookup remains private. |
| E2 | d002:42-66 and d003:56-62. Choose using measured reach, local speed, movement and network confirmation. | `check.md:17,39-42` and the assessment stem. The exhibit plan supplies observations without selecting either link. |
| E3 | d003:44-66 and d004:56,62. Sort identity and access rules and explain why sign-in does not grant every action. | `check.md:19-26,44-48`. The viewer rule is the evidence to classify. The explanation and category assignments are absent. |
| E4 | d004:44-46,52-66. Trace stages, judge resource and waste effects, and justify an action. | `check.md:28-32,50-57` and d005:37-43. The returned monitor is put away. The tablet cards are shuffled and the judgments are blank. |
| R1 | d001:43-57, d005:45 and d006:45-47. Check, change and repeat on two faults. | `repair.md:15-19`, `retry-states.md:13-23`, `fresh.md:28-31` and the private lookup. Neither the microphone gap nor the page's initial orientation is printed as an answer. |
| R2 | d002:42-66 and d006:48. Compare coverage, time, movement and trust. | `repair.md:21-32`, `fresh.md:33-36` and the retry stem. The gym repair does not supply the cart and scanner decisions. |
| R3 | d003:44-66 and d006:49. Distinguish sign-in from limited rights. | `repair.md:34-36` and `fresh.md:13-20,38-42`. The lending sequence and restriction explanation remain unsolved. |
| R4 | d004:44-66 and d006:50. Infer both environmental consequences and justify an intervention. | `repair.md:38-44` and `fresh.md:22-26,44-51`. The printer cards require a fresh order and independent judgments. |
| R5 | d002:44-66 and d006:48,54. Compare local times and test a location against two coverage limits. | `repair.md:21-32`, `fresh.md:53-57` and the pottery prompt. The bench and wall observations require different choices. |

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:computer-science-grade-4:1": {"courses/computer-science-grade-4/u01-1/d001.md": "63f89f830b945589"}, "day:computer-science-grade-4:2": {"courses/computer-science-grade-4/u01-1/d002.md": "369c8292e142b798"}, "day:computer-science-grade-4:3": {"courses/computer-science-grade-4/u01-1/d003.md": "81394fb7a1ff2ef2"}, "day:computer-science-grade-4:4": {"courses/computer-science-grade-4/u01-1/d004.md": "18cfcfd2f8ad208c"}, "day:computer-science-grade-4:5": {"courses/computer-science-grade-4/u01-1/d005.md": "66af0302f4c61a50"}, "day:computer-science-grade-4:6": {"courses/computer-science-grade-4/u01-1/d006.md": "d733e8ad1ec36ea8"}} -->
