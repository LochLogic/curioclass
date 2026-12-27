STATUS: FAIL
Line: days physical-education-grades-k-to-2 151-160

I read all ten day files in order, the section plan and its 15 supporting pieces, the unit plan, the relevant course rules and ledger rows, and the engine requirements. The teaching sequence builds toward the assessment, and all ten days have the planned headings and totals. Two FIRM findings remain concerning the capacity for private dictation and the return of individual assessment evidence. The days need a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d157.md:67-75 | FIRM | one-adult | `u14-1.md:239` provides private dictation for up to two children during the three-minute card task, at 45 seconds per panel. The day reserves 45 seconds for prompts and clarification and 45 for one child's dictation per panel. That accommodates one child. Following those instructions for two children takes 2 × (45 + 2 × 45) = 270 seconds against 180 available. Line 75 moves the second child into a separate sitting, losing the second in-class place the plan provided. Dropping the earlier three-minute round does not change this allocation. | Give each panel two consecutive 45-second dictation slots while everyone else draws. Read its prompt at the opening of the first slot. Use the settling time to explain the panel layout. Keep the final minute for collection and the separate sitting for further dictation or unresolved marks. |
| d159.md:97; d160.md:30-46,62 | FIRM | handoff | `u14-1.md:86` requires returning all check features. `handbacks.csv:275-277` specifically requires separate folded feedback for movement and conduct and the return of all completed results. Day 159 prepares one strength and one priority on each folded return. The separate live observations remain on the private games record. Day 160 returns the two papers and calls for separate circle feedback in round two, but neither page puts each child's separate circle and welcome results on the folded feedback. A child whose selected strength and priority concern other items can receive neither result. | On day 159 put individual picture marks for the completed features on the reverse of each child's slip, including separate marks for circle movement and welcome. Keep the one strength and one priority. On day 160 have children locate their own marks in the folder and use the two circle marks separately in round two. Keep unfinished features covered. Include the extra marking in the stated after-class allowance or revise that allowance honestly. |
| d151.md:37-39 | SOFT | handoff | `days.csv:152` names changing on the signal as the instant activity. The first three minutes instead rehearse the privately chosen day 150 change. The explicit unit 8 signal retrieval comes after six minutes. The intended retrieval and baseline are both present. | Circle the hand for a pace change during the first three minutes, alongside the empty-hand rehearsal. Keep the later lane question and unscored watch. |
| d154.md:20,37-41 | SOFT | handoff | The note in `days.csv:155` places choosing a station and noticing the feeling in the instant activity. The page's timing puts the older question in minute seven. Children still retrieve both ideas before the new teaching. | Have children choose the balance or reach spot on entry and privately signal the feeling while the teacher gives the six reminders. Revisit their choice with the existing question in minute seven. |
| d160.md:38-46 | SOFT | timing | The opening uses a different sequence from `u14-1.md:308`. On the fullest path, five responses take 5 × 45 = 225 seconds of the first 240. Folders and pictures stay covered throughout those four minutes. The planned four minutes of picture-led movement become stepping or heel taps. The day protects outstanding answers and still supplies the repair rounds, but the plan's rehearsal sequence is missing. | Use the separate pre-feedback sitting already provided on day 159 for any response that would be exposed by a picture. Restore pictures for completed work during the opening movement and specify which pictures remain covered. Retain the six private ten-second reminders. |

**Counts: 2 FIRM, 3 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 151 | 0 | 1 |
| 152 | 0 | 0 |
| 153 | 0 | 0 |
| 154 | 0 | 1 |
| 155 | 0 | 0 |
| 156 | 0 | 0 |
| 157 | 1 | 0 |
| 158 | 0 | 0 |
| 159 | 1 | 0 |
| 160 | 0 | 1 |

**Data fixes for the lead:** None. The existing handback and materials rows already specify the separate feedback. Preserve them in the fixes.

**For the layer above:** Resolve the shorter-period provision in `scope-and-sequence.md:331-332` for day 159. Even retaining just the two-minute instant activity, two-minute shortened warm-up, 18-minute watch, two-minute water and access period, two-minute shortened cool-down and two-minute closure requires 28 minutes. The watch itself takes 6 × (35 + 5 × 25 + 6 + 14) = 1,080 seconds, exactly 18 minutes. `s14.md:47` and `u14-1.md:276-286` allocate that whole watch. Specify an additional protected assessment sitting for a school with periods of 20 to 25 minutes, with the remaining groups assessed before feedback. The 64-session route that drops day 155 is a separate provision and does not solve this timing conflict.

**Checked / not checked:**

- Read `lessons.txt` first. Checked the movement, check and respond engines, their exceptions, the section plan's daily blocks, materials, privacy, disclosure wording, independent work, retrieval and exit handoffs. The current kit's teacher prose ceiling is 24 words per minute under `voice.txt:1-4`. The ten pages fit that ceiling. Student page counts range from 12 to 58 words, with print read aloud.
- Both `dayshape.py report` commands completed. No finding named section 14.1 or days 151 to 160. Three day findings concerned unit 7.
- The full `lesson.py check` encountered the sandbox's unavailable temporary directory. The text-only course check returned zero failures across the ten days and all 15 pieces. `frame.py check` returned zero failures. The full repository text-only rerun had not finished at reporting time. Printed sides and slip fit remain unverified.
- All ten timed sequences total 30 minutes and match their planned part headings, minutes and `Show:` entries. The day 158 circle watch fits six groups × (100 seconds playing + 20 seconds changing) = 720 seconds. The shortened closing waves fit 6 × 25 + 30 = 180 seconds. Day 159's paper prompts align with the live confirmations at seconds 60 and 113. The picture and sign responses can run simultaneously.
- The day 150 handoff is present. The short route moves day 154's feedback to day 156 and includes both resets on day 158. The day 161 page is unwritten, as the lesson check notes. Its section plan, `u15-1.md:125`, reserves the first minute for the six reminders from day 160.
- Checked each exit and assessment prompt against the following teaching and answer locations. The live signals needed to perform the task were treated as permitted stimuli. I found no separate FIRM answer giveaway or incorrect key.

| Item | Where taught | Where checked for a supplied answer |
|---|---|---|
| X151 | d151:39,43,49,53 | d151:61-65,107-109; lane and caller pictures. The caller moves left. |
| X152 | d151:43-53; d152:37-53 | d152:61-65,107-109; lane card removed before the shortened call. |
| X153 | d153:43,49,53-55 | d153:63-67,109-111; chaser portrait has no return arrow or completed action. |
| X154a | d154:45,55 | d154:63-69,119-121; choice pictures hidden and no preference supplied. |
| X154b | d154:45,55-59 | d154:63-71; the child supplies the arrangement for their own choice. |
| X154c | d154:39 | d154:63,73-77; calm card hidden before the new restart. |
| X155 | d153:43-55; d154:39; d155:37-53 | d155:61-67,109-111; new double knock, pictures hidden. |
| X156a | d156:43,51,55-59 | d156:63-69; goal card hidden, new side-touch try. |
| X156b | d156:45,55-59 | d156:63-73; no completed wish for that try. |
| X157a | d156:43,51; d157:39,51-63 | d157:55-75; blank left reflection panel and no sample drawing. |
| X157b | d156:45,59; d157:39,51-63 | d157:67-75; blank right panel and neutral clarification. |
| E1a | d153:43-55; d155:53 on the full route | d158:55-61; relocated mark and no rule picture. |
| E6 | d153:49; d157:41 | d158:59-61; teacher-only observation, no welcome prompt. |
| X158 | d151:43-53; d152:45-53; d158:51 | d158:71-75; unexpected early turn after predictable practice. |
| E1b | d151:43-53; d152:45-53; d158:51 | d159:31,41,49; new right-side caller, changed sequence, no travel card. |
| E1c | d151:39,43; d152:37 | d159:41,49-53,107-119; no cue model or illustrated answer during recall. |
| E2a | d151:39-43; d153:39; d157:41 | d159:31,41,49,53; map hidden, numbers replace the game name. |
| E2b | d151:39-43; d153:39; d157:41 | d159:31,41,53; no paired list or place options. |
| E3 | d154:45,55-59; d157:53 | d159:43,55,111; blank movement slip. |
| E4a | d154:45,63-69; d157:41,55 | d159:43,55,113; unrestricted favorite on the second blank panel. |
| E4b | d154:45,63-71; d158:45,67 | d159:43,55,115; empty mode space, no prefilled marks. |
| E5a | d156:43,51; d157:39,63-69 | d157:107; d158:37-49; d159:31,97,117. The same revised card is scored once. |
| E5b | d156:45,59; d157:39,63-75 | d157:107; d158:37-49; d159:31,97,119. Feedback locates the panel without supplying content. |
| X160 | d160:50-66 | d160:70-74,116-118; reminders removed before the fresh retry. |

- Checked the game descriptions against the [National Folk Museum of Korea's Korean-language entry](https://folkency.nfm.go.kr/topic/detail/11956), [Incheon's school play guide](https://www.ice.go.kr/upload/board/1198/2022/02/1644821364084.pdf#page=141), [Mexico's primary PE guide](https://www.gob.mx/cms/uploads/attachment/file/106812/guia-edu-primaria.pdf#page=76) and [Mexican school songbook](https://libros.conaliteg.gob.mx/2024/P001054.pdf#page=39). The accessible search extracts support the caller-and-stop and circle-and-pursuit descriptions. Direct opening of the cited English museum entry and Mexican PE PDF was unavailable. The classroom variations are identified as changes. The separate sensitivity decision remains outstanding for this read.
- Checked the [2024 PE standards](https://shapeamerica.org/standards/pe/new-pe-standards/), [Nova Scotia safety guidance](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=60), [activity-room guidance](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=308), [heat guidance](https://www.cdc.gov/heat-health/risk-factors/heat-and-athletes.html), [map dataset](https://www.naturalearthdata.com/downloads/110m-cultural-vectors/110m-admin-0-countries/) and [map terms](https://www.naturalearthdata.com/about/terms-of-use/). Both map pointers fall inside the corresponding highlighted outlines.
- The anticipated errors A through K are marked from memory in the course records. The timings are planning estimates, untested with children. This was a contributor read, without an independent classroom trial, full blind key read or rendered-image quality review.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:physical-education-grades-k-to-2:151": {"courses/physical-education-grades-k-to-2/u14-1/d151.md": "e9d615853a68f8d1"}, "day:physical-education-grades-k-to-2:152": {"courses/physical-education-grades-k-to-2/u14-1/d152.md": "eb0abdef375c7c93"}, "day:physical-education-grades-k-to-2:153": {"courses/physical-education-grades-k-to-2/u14-1/d153.md": "b33ae938cd7f5a45"}, "day:physical-education-grades-k-to-2:154": {"courses/physical-education-grades-k-to-2/u14-1/d154.md": "4cd2bc1fe3c4a7a1"}, "day:physical-education-grades-k-to-2:155": {"courses/physical-education-grades-k-to-2/u14-1/d155.md": "4347b98c40befb70"}, "day:physical-education-grades-k-to-2:156": {"courses/physical-education-grades-k-to-2/u14-1/d156.md": "400fe33bc4fe0c5a"}, "day:physical-education-grades-k-to-2:157": {"courses/physical-education-grades-k-to-2/u14-1/d157.md": "c79e6988c3483101"}, "day:physical-education-grades-k-to-2:158": {"courses/physical-education-grades-k-to-2/u14-1/d158.md": "94958c1553edf1f2"}, "day:physical-education-grades-k-to-2:159": {"courses/physical-education-grades-k-to-2/u14-1/d159.md": "52ee78fac06e60cc"}, "day:physical-education-grades-k-to-2:160": {"courses/physical-education-grades-k-to-2/u14-1/d160.md": "13561c029628b53f"}} -->
