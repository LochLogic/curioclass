STATUS: FAIL  
Line: days world-history-i 151-153,155

I read the four complete day files in order, expanded their referenced questions from the ledger, and checked the teacher, student and home routes against the section and unit requirements. The four days have substantive retrieval, an all-student check with a teacher response, sufficient independent work and individual exits. The unsupported repair handoffs and the day 155 priority instructions prevent a pass. The reflection-space, response-sheet separation and timeline faults are counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d152.md:50-56`, `d153.md:48-52`, `d155.md:52` | FIRM | handoff | `handbacks.csv:355-356` explicitly requires marking remaining K after the day 152 repair and remaining I after the day 153 repair. Day 155 calls for those flags on the written move. Neither sending day tells the teacher to check and record the remaining miss. The day 152 scan checks an evidence link and leaves **only** a locator cue. Day 153 checks the supporting question and evidence link. Neither check establishes whether the named repair succeeded. Counted once at the first missing handoff. | On 152 require a visible intention/result distinction and check it alongside the evidence link, recording remaining K. On 153 require the strongest rival reason and the writer’s response to remain visible beside the supporting question. Check and record remaining I. Carry both flags to the private move for 155. If ten seconds per writer cannot cover the combined check, reserve another 30 × 5 seconds = 150 seconds within the remaining independent drafting or reference work, while everyone continues writing. |
| `d155.md:25-31,41-48,74-77` | FIRM | handoff | The teacher sets out a response variant already chosen by priority, keeps the private criterion record separate, then asks students to mark a zero cell or strength. The day never tells the teacher to identify the matching zero and row for the student before that choice. A writer with zeros in two different groups can select a zero for which the assigned sheet has no repair. `u10-6.md:249-254` and `handbacks.csv:359` require the marked priority and matching row. The home list also omits constitutional dates from the first variant’s instructions. | During assessment marking select one priority, copy its criterion, error letter and exact row onto the returned private cue, and mark the matching front and reverse. For secure writers specify the writing comparison. In the opening ask students to locate that designated criterion on their own returned work and confirm the row. Add constitutional dates to the home directions for Order and authority. |
| `d151.md:16,32-44,106-110` | SOFT | engine | The teacher tells students to circle and underline the displayed invitation and observations. The print line provides a display and notebook route. The page leaves the mechanics of marking a shared display implicit. | Have students write the maker and intended readers in the notebook, then mark one of two short record labels and copy the deciding phrase. Scan that individual mark. |
| `d152.md:18,60,115` | SOFT | content | The reply-line practice asks students to cross out details on a page that is displayed. The notebook route is available, but the necessary transcription is unstated. | Ask students to copy the two short labels into notebooks and strike out the details they would omit before comparing. |
| `d153.md:38-42,54-60` | SOFT | engine | The guided check is sound. The following ten-minute reflection is headed Partners even though its stated work is individual throughout. This makes the actual division between independent reflection and optional discussion less clear. | Keep the reflection individually authored. State that partners may take one brief turn to test whether the proposed reader can follow a reference, with the private written equivalent. Preserve the full reflection task. |
| `d155.md:39,48,52,58,92` | SOFT | timing | The day gives separate marking directions for reception and influence, outstanding K and I, and the final repair. It times the first-reason scan but leaves the other recording moments unclear. The after-class allowance is already 30 × 20 seconds = 600 seconds for the exit slips alone. | Specify brief visible response marks and when the teacher records them during work already underway. For example, use 30 × 3 seconds = 90 seconds of the delayed diary retest for two compact marks, and a separate 90 seconds of Extra comparison for flagged students. If full written answers must be read afterward, increase the marking estimate instead. |

**Counts:** 2 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 151 | 0 | 1 |
| 152 | 1 | 1 |
| 153 | 0 | 1 |
| 155 | 1 | 1 |

The continuing K and I handoff fault is counted on 152. Its correction also requires the named changes on 153 and 155.

**Data fixes for the lead:** None additional to the section report. The existing `handbacks.csv` rows already specify the K and I flags. The sending pages must implement them. If the teacher needs additional after-class marking time on 155, update the day and section `mark_min` and justification together.

**For the layer above:** None additional. The section report identifies the changes to the shared pieces and timeline return.

**Checked / not checked:**

- `dayshape.py shape --course world-history-i` specifies 50-minute blocks and a 13-minute independent minimum. Both verbose reports completed without a finding for the assigned days.
- The filtered `lesson.py check` could not finish because the sandbox had no usable temporary directory. The fallback frame check returned zero failures. Direct read-only `check_day` and `new_day_gates` calls returned notes only, including unwritten receiving days. No assigned-day FAIL was found in those checks.
- Teacher prose counts were 691, 738, 719 and 728 words. Home prose counts were 91, 91, 114 and 142. The student frames and question counts were 110, 109, 108 and 240. Adding the four exits, the 144-word bank and the 121-word account sheet where used gives 427, 419 and 421 words on 151 to 153. Day 155 remains within 450 on the assigned-row route. These are source-text counts using `lesson.words()`, without rendered-page verification.
- All four exits are separately folded, opened after closing work, answered individually and collected. Each uses 20 + 240 + 40 = 300 seconds. No same-question answer was found in the student materials or immediately preceding teaching.
- The use of numbered folders, optional private sharing, adult-only contact and private recording is consistent with the course’s disclosure restrictions. No unsafe movement, food, student cutting or small-piece task was present.

### Engine and timing audit

| Day | Opening and guided check | Independent work and remaining parts | Short and home paths |
|---|---|---|---|
| 151 | Warm-up 30 + 60 + 30 × 3 = 180 seconds. Together 90 + 60 + 90 + 60 + 120 = 420 seconds. The teacher scans the entry evidence and responds to widespread or individual confusion. | Independent 5 + 15 + 10 = 30 minutes. The prior exit group receives five minutes. The 30 × 10-second evidence scan occupies five further minutes while others compare. Partners 6 × 45 + 30 = 300 seconds. Exit five. Total 50. | Drop Partners for 45. The individual judgment and limit remain. Home 5 + 20 + 10 + 5 = 40. |
| 152 | Warm-up 30 + 120 + 90 = 240 seconds. Together 90 + 60 + 150 + 60 = 360 seconds. The teacher reads each reason and directs a retry using the performance evidence. | Independent 5 + 20 + 5 = 30 minutes. The 30 × 10-second scan fits inside drafting. At the unit’s planning rate of 10 words per minute, 150 to 200 words require 15 to 20 minutes. Partners 270 + 30 seconds. Exit five. Total 50. | Drop Partners for 45. The private audience selection remains in independent work. Home 5 + 30 + 5 = 40. |
| 153 | Opening 60 + 60 = 120 seconds. Together 30 + 30 + 90 + 30 = 180 seconds. All writers mark a detail or gap before release. | Independent 5 + 5 + 5 + 10 = 25 minutes. The question scan costs 30 × 10 = 300 seconds and the subsequent routing costs 30 × 20 = 600 seconds. Other writers have reference reconstruction and uncertainty testing. Second reading five, reflection ten, exit five. Total 50. | Drop the five-minute second reading for 45. Private handover and reflection remain. Home 5 + 5 + 15 + 10 + 5 = 40. |
| 155 | Opening 45 + 45 + 60 + 90 + 60 = 300 seconds. The teacher checks the inherited-authority claim and directs a retry. The sort needs the priority correction above. | Delayed repair 3 + 2 = 5 minutes. Assessment front 4 + 5 + 1 = 10, with three coaching minutes before the 30 × 5-second scan. Extra comparison 3 + 2 = 5. Independent 9 + 3 + 8 = 20. Exit five. Total 50. | The 45-minute calendar reserves five adjoining supervised minutes. The interruption rule restores Extra comparison before independent work. Home 3 + 4 + 9 + 4 + 15 + 5 = 40. |

### Exit teaching and answer-exposure audit

| Item | Where each demand was taught | Where the answer was checked |
|---|---|---|
| `s10-X151` | `d151.md:38-46` teaches intended audience, purpose and observed entry. Lines 50-56 require separate records, an independence check and an evidence limit. Earlier `d147.md:50-52` teaches source position and corroboration. | Checked the garden invitation, planting and entry records, both bank options, account organizer, oral modeling and home prompts. The donor’s intended message and a suitable independent record for the bath remain to be inferred. The glosses do not supply either answer. |
| `s10-X152` | `d152.md:40-46` distinguishes correction, context and confirmation. Lines 50-56 require a warranted choice and a fair alternative. `d147.md:54` and `d148.md:53` teach answering the strongest objection. | Checked the theater program, shortened performance, bank, personal annotations, sentence frame, address exercise and adult prompt. The harbor’s confirmed date and disputed unanimity form a fresh decision. The general preservation example does not settle the harbor case. |
| `s10-X153` | `d153.md:50-60` distinguishes what readers learn from historical support. `d139.md:64` explicitly teaches that a date alone cannot establish cause. `u10-5.md:162-164` plans the causal-link model and explanation practice. | Checked the public account, reflection directions, reader notes, teacher’s reaction statement and home prompt. The display is fresh. Students must still explain why the dates cannot establish that later designers encountered the first invention. The general distinction immediately before the exit is a daily teaching reminder. |
| `s10-X155` | `d141.md:42-54` teaches a beneficial reform alongside binding approval. `d142.md:40-52` distinguishes requests, final authority and accountability. `d155.md:31-48` retrieves legitimacy and applies assigned contrasts. | Checked all four response variants, the song and march, fair and vendor, depot, island succession and retained assessment materials. None supplies the workshop decision. The student must concede a benefit and judge control over closure. |

### Preparation, marking and handoffs

- Day 151 preparation is 4 + 2 + 3 = 9 minutes. Marking is 30 × 20 seconds = 10 minutes.
- Day 152 maximum preparation is 3 + 30 × 24 seconds = 15 minutes, with folders included in the recording-kit round. Marking is 30 × 2 minutes + 10 minutes for exits + up to 60 minutes playback = 130 minutes.
- Day 153 preparation is 3 + 5 + 5 = 13 minutes. Portfolio marking is 30 × 8 = 240 minutes plus ten for slips and up to 60 for playback, totaling 310. The two maximum evenings are 160 and 270 minutes when the second evening includes the separate 120 minutes for the sitting. The arithmetic agrees across the plan, opener and day.
- Day 155 preparation is 4 + 2 + 3 = 9 minutes. Its ten minutes after class cover the exit slips. The other recording moments need clarification as reported.
- Verified the incoming day 150 cue against its item and section plan, submission of sealed W and X, separate account feedback and exit correction, delayed E153 repair, and the outgoing E155 return and day 159 retry against the handback ledger. Days 154, 156, 159 and 160 were unavailable as completed pages. Their actual receipt of the promised work remains unverified.
- No independent blind key read, printed-page rendering, classroom trial or observed timing was performed. Historical source verification and the limits of that verification are recorded in the section report. No additional historical claim rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-i:151": {"courses/world-history-i/u10-6/d151.md": "f33d79cf2503ccc0"}, "day:world-history-i:152": {"courses/world-history-i/u10-6/d152.md": "6965fe85b01ee84a"}, "day:world-history-i:153": {"courses/world-history-i/u10-6/d153.md": "e0a1ce816fbe0498"}, "day:world-history-i:155": {"courses/world-history-i/u10-6/d155.md": "79ffd94628f498e3"}} -->
