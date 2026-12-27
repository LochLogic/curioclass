STATUS: FAIL  
Line: days physical-education-grades-k-to-2 151-160

I read all ten days in order, the section plan and its fifteen supporting files, the unit plan, the relevant course rules and data rows, and the day-engine requirements. The movement sequence, independent exit tasks and assessment coverage generally hold. Three FIRM findings remain. Day 157 needs a workable arrangement for unmatched players and time to organize its final observed turn. Day 160 needs to restore the specific movement cards promised by the section plan. The days are not ready for the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d157.md:45–51, 59 | FIRM | one-adult | The day promises free choice among four activities and tells the teacher to mirror or call for an unmatched player. Consider 27 children choosing balance, one choosing mirrors, one choosing the freeze game and one choosing the circle game. Three children need another player simultaneously. The single teacher also has the five-minute coaching group and the final six observation turns. This breaks the choice and participation requirement in `u14-1.md:48,236,238`. Duplicating busy stations does not supply missing partners at the other stations. | Before releasing the class, arrange reciprocal helper turns with children from other stations. Divide the initial five minutes into two two-minute turns and one minute for changes. Give each helper their own chosen turn as well. For the final watch, schedule helpers before their own observed turn where possible and identify each child's own chosen turn as the one the card describes. Keep the teacher available to coach and observe. |
| d157.md:57–59, 75, 93 | FIRM | timing | The four-minute final round requires the teacher to hide pictures, ask for fresh choices, wait, assign the resulting groups and then watch six fives for 40 seconds each. The observations alone take 6 × 40 = 240 seconds, the entire 240-second block. The cleared-room route likewise consumes 6 × 40 = 240 seconds before any stopped exchanges. Dropping the preceding three-minute extra start leaves the same overrun on the short lesson. The required final observation in `u14-1.md:238` cannot run as written. | Reserve the last minute of the nine-minute practice block for final choices, helper assignments, putting pictures away and positioning the first five. Keep the optional extra round independent of this preparation. Start the four-minute watch with everyone ready. Include each stopped exchange inside its 40-second visit, with continuous individual practice on spots before and after the visit. |
| d160.md:16–21, 30, 46–60 | FIRM | lost | `u14-1.md:338` explicitly brings back the shift, landing, toss, bounce and hand-strike cards. The corresponding models are recorded in `ledger.csv:1434–1435,1442,1447–1448`. The day supplies none of those cards. `year.md:11` has generic feet, a ball, a beat and a resting hand. It cannot show the specific earlier cues that the independent picture rehearsals at lines 48 and 56 promise. The teacher demonstration alone leaves the other groups without those picture reminders while the teacher coaches. | Restore the five existing cards listed under Data fixes below. Put shift and landing at the first review spots, and the sending, bounce and upward hand-strike pictures at the second. Demonstrate the relevant cue, leave the picture available during independent rehearsal and cover it before the fresh retry. Retain empty-hand practice and the hard-floor alternative. |
| d151.md:31, 49, 69 | SOFT | timing | The ordinary-space baseline leaves 60 seconds after 6 × 30 seconds of watching. The cleared-room version uses 6 × 40 = 240 seconds, including changes, leaving no separate time inside Together for the slower repeat at line 49. The following five-minute independent block already provides that opportunity. | Say explicitly that the slower repeat begins at the nearby spots in On your own when the single-route baseline uses all four minutes, as `u14-1.md:134` specifies. |
| d154.md:20, 63–77 and d156.md:20, 63–73 | SOFT | timing | Each private sign round allows 45 seconds to prepare and 45 to show. Six seven-second scans consume 42 of the 45 showing seconds. The pages ask for private clarification of uncertain signs without identifying where to finish more than a very brief clarification. The simultaneous sign response itself fits. | Mark uncertain responses open. Use day 156's final recall minute and a named private opportunity before feedback on day 155 or 157 for remaining clarifications. Keep the two questions separate and the initial responses unchanged. |
| d156.md:83–85 | SOFT | ladder | The home practice asks the child to notice a success and a next practice, but never explicitly attaches the new words *star* and *wish* to those observations before using them in the exit. The parent can recover the meanings from the generated key. | In the practice block add “Call the part that went well your star. Call the move you want to practice your wish.” Keep the changing-beat exit fresh. |
| d157.md:63–71 and d158.md:49 | SOFT | timing | On both days the maximum stated dictation load uses 2 children × 2 panels × 45 seconds = 180 seconds, the entire three-minute writing period. Both pages allow further access, but the teacher needs a clear place for additional clarification and transitions when both full dictations are needed. | State that the first prompt and positioning happen during settling, that children close and deposit their own cards, and that any remaining private clarification goes into the additional sitting before feedback or scoring. |
| d159.md:97 and d160.md:36 | SOFT | handoff | Day 159 says unfinished responses come before individual feedback. Day 160 schedules feedback on day 158's freeze first, then open answers. The instruction to keep reminders for unfinished work hidden protects the assessment, but the order is ambiguous for a child who still owes the overlapping travel or cue response. | Complete any outstanding travel or cue response before that child's freeze feedback. Use the separate sitting already allowed when necessary. Specify that the first-minute feedback goes only to children whose related evidence is complete. |
| d160.md:42–60 | SOFT | engine | The teacher is told to begin with the largest need, while the first round is fixed to travel and the other needs are assigned to later rounds. The page does not explain what happens when the largest group needs a place, play-mode or reflection repair. All named errors do have repair slots. | During the opening sort, give the largest group its first brief contrast and start its independent rehearsal. Keep the three scheduled repair rounds and their existing hand-back minutes, coaching the largest relevant need within each round. |

**Counts: 3 FIRM, 6 SOFT.** Repeated findings are counted once where they begin.

| Day | FIRM | SOFT |
|---|---:|---:|
| 151 | 0 | 1 |
| 152 | 0 | 0 |
| 153 | 0 | 0 |
| 154 | 0 | 1 |
| 155 | 0 | 0 |
| 156 | 0 | 1 |
| 157 | 2 | 1 |
| 158 | 0 | 0 |
| 159 | 0 | 1 |
| 160 | 1 | 1 |

**Data fixes for the lead:**

- In `materials.csv`, append `160` to `used_days` for `shift card` (row 101), `landing card` (104), `movement cards` (110), `bounce card` (118) and `tap card` (119). Retain their existing names and other fields.
- In `days.csv`, day 160, append `shift card, landing card, movement cards, bounce card, tap card` to `supplies`. Match the day header and materials line. Add `u09-1/shift.md`, `u09-1/landing.md`, `u10-1/movement.md`, `u11-1/bounce.md` and `u11-1/tap.md` to the day's `leans_on` using their full course paths.
- No item, answer, error-letter, standard or hand-back duration change is needed.

**For the layer above:**

- `u14-1.md:235–238` needs the same day 157 helper and advance preparation arrangements as the first two findings. The existing 40-second observations can remain. Preserve every child's choice, participation and private record.
- No change to the unit goals, assessment demands, progression or course calendar is indicated.

**Checked / not checked:**

- Read the required kit lessons first. Checked the unit and section plans, all ten day files, all fifteen supporting pieces, relevant frame and scope lines, course defaults, engine and lesson rules, and the applicable data rows.
- Both requested `dayshape.py` reports completed with zero findings in section 14.1. The ordinary report's three findings concern days 73, 75 and 76 elsewhere. `frame.py check` and `kit21.py check` both returned zero failures.
- The original filtered `lesson.py check` stopped because the sandbox provides no writable temporary directory. The rerun with printing disabled reported zero failures for all ten days and fifteen pieces. The separate range check also returned zero failures. Printed page fit was not checked.
- The sole relevant mechanical NOTE concerns the unwritten day 161 page. Its section plan already reserves the first minute for the six reminders from day 160 (`u15-1.md:125`).
- All ten regular schedules total 30 minutes and match their section-plan part headings and minutes. Home versions total 17 to 19 minutes. Checked the optional three-minute cuts and the 64-session path that omits day 155. Day 156 receives day 154's repair on that path, and day 158 carries both resets.
- The movement engine permits independent or partner station work. Checked actual participation, retrieval, teacher response to each `Show:`, nearby coaching, the closing response and the next receiving slot. The day 159 Check exception and day 160 Respond shape were applied.
- Day 158's circle watch fits 6 × (100 seconds of play + 20 seconds of change) = 720 seconds. Day 159's rotation fits 35 + (5 × 25) + 6 + 14 = 180 seconds per group, repeated six times. Its 45-second simultaneous cue response overlaps the private turns. The paper group's 60 + 50 + 50 seconds of work and two three-second prompts reach second 166, leaving 14 seconds to change. No additional serial 45-second turn was charged to that rotation.
- Checked the private observation sheets, access alternatives, role changes, cultural attribution, family consent, movement controls, equipment, disclosure wording and independent reading load. The maximum student page count was 58 words on day 159, with the prompts read aloud and the response slip blank. The current kit 21 ceiling applies to teacher prose (`voice.txt:4`, `lesson.py:602–605`).
- No classroom trial, rendered-art quality review or independent sensitivity clearance was performed.

**Exit and assessment evidence**

The following checks cover all 24 exit and end-item rows. I looked for copyable answers in the relevant teacher talk, student pages, shared pictures, private papers, home activities and item instructions. The performance tasks require the child to perform the movement. No same-question answer giveaway or demonstrably incorrect key was found.

| Item | Where taught | Answer exposure and evidence |
|---|---|---|
| X151 | d151:39–53 | The left-offset caller is new. The lane picture and map are removed at 61. The child must travel and stop. |
| X152 | d152:37–57 | Long calls teach changes and stopping. Lines 61–65 remove aids and use the shorter single-switch call. |
| X153 | d153:43–55 | The independent returns and role changes teach continued play. `chaser.md:10` shows the unfinished situation without a return arrow. |
| X154a | d154:45–59 | Children practice choosing after balance and mirrors. The new rhythm corner offers an individual preference without a supplied favorite. |
| X154b | d154:45, 55 | The two play arrangements and signs are taught. The child supplies the mode for their own new choice. |
| X154c | d154:39 | The calm choices are taught before the new exciting-round situation. Pictures are covered at 63. |
| X155 | d153:43–55, d154:39, d155:37–57 | The two game resets teach settling and reentry. The two-knock ending is reserved for the exit. |
| X156a | d156:43, 51–59 | The modeled reach teaches noticing a success. The changing side-touch task supplies the child's own evidence. |
| X156b | d156:45, 55–59 | The model distinguishes practice from wanting an object. The teacher removes the card before the new try. |
| X157a | d156:43–59, d157:37–59 | The child selects a turn and supplies the success on `reflection.md:11`. The panel contains no sample answer. The observation logistics need the fixes above. |
| X157b | d156:45–59, d157:37–59 | The child supplies the next practice for that turn. The other panel is blank and clarification does not supply content. |
| E1a | d153:43–59, d155:53 | Day 158 relocates the mark and watches the outside path, gap and continued participation without a route picture. |
| E6 | d153:49, 55, d157:39 | The earlier welcome contrast and yielding the lead teach conduct. Day 158:61 explicitly withholds greeting suggestions. |
| X158 | d151:43–53, d152:45–57, d158:51 | The early ending after acceleration is fresh. Only the live signal remains. |
| E1b | d151:43–53, d152:45–57, d158:51 | Day 159 changes the caller position and signal order. The count replaces the game name. Baseline comparison uses the same travel mode. |
| E1c | d151:39–49, d152:37, 91 | Cue words and gestures are taught earlier. No cue card or model is available during recall. |
| E2a | d151:39–43, d153:39–43, d157:49 | Both games have been named. Day 159 asks for retrieval without a name list or named call. |
| E2b | d151:39–43, d153:39, d157:49 | Both place connections have been taught. The map and paired credits are hidden. The key permits another substantiated pairing. |
| E3 | d154:45–59, d155:61, d157:51 | Shared activity is distinguished from solo activity. The first slip panel offers no activity menu. |
| E4a | d154:45–71, d157:49–59, d158:45–67 | Earlier choices prepare a free-break favorite. The second slip panel is blank. |
| E4b | d154:45, 69–71, d155:37, d158:67 | The mode convention is taught. The separate space on `slip.md:11` contains no preselected mode. |
| E5a | d156:43–59, d157:63–71, d158:37–49 | The same star panel returns with a location question. Day 159 scores it once without a new drawing. |
| E5b | d156:45–59, d157:63–71, d158:37–49 | The wish is privately revised without a suggested movement. Original marks and assistance remain identifiable. |
| X160 | d160:44–60 | The preceding rounds teach and repair movement details. Lines 64–68 remove reminders and change the starting spot for the independent retry. |

**Outside sources checked**

- The [National Folk Museum of Korea game account](https://folkency.nfm.go.kr/en/topic/detail/11956) supports the Korean game name, spoken call, movement and turn. The classroom's short return and universal participation are identified as adaptations.
- The [Mexican primary education guide](https://www.gob.mx/cms/uploads/attachment/file/106812/guia-edu-primaria.pdf#page=76) surfaced the circle and pursuit description in indexed search text. Direct PDF access was unavailable, so the full page remains a browser check. The [Mexican education ministry's classroom resource](https://aprendeencasa.sep.gob.mx/primaria/ya-lo-puedo-escribir-2/) also identifies the game as a children's circle activity.
- Checked the [2024 national PE standards](https://shapeamerica.org/standards/pe/new-pe-standards/) against the named indicator coverage.
- Checked [country boundary data](https://www.naturalearthdata.com/downloads/110m-cultural-vectors/110m-admin-0-countries/) and [map reuse terms](https://www.naturalearthdata.com/about/terms-of-use/). Both map pointers fall within their intended country outlines.
- Checked [Nova Scotia's physical education safety guidance](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=60), including its activity-room appendix, and [heat guidance](https://www.cdc.gov/heat-health/risk-factors/heat-and-athletes.html). The classroom adaptations retain controlled travel, separation, noncontact play and weather alternatives.
- **From memory:** The anticipated errors A through K are labeled that way in the course data. I treated them as teaching hypotheses. The timing and staffing findings above come from the supplied instructions and arithmetic.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:physical-education-grades-k-to-2:151": {"courses/physical-education-grades-k-to-2/u14-1/d151.md": "e9d615853a68f8d1"}, "day:physical-education-grades-k-to-2:152": {"courses/physical-education-grades-k-to-2/u14-1/d152.md": "eb0abdef375c7c93"}, "day:physical-education-grades-k-to-2:153": {"courses/physical-education-grades-k-to-2/u14-1/d153.md": "b33ae938cd7f5a45"}, "day:physical-education-grades-k-to-2:154": {"courses/physical-education-grades-k-to-2/u14-1/d154.md": "4cd2bc1fe3c4a7a1"}, "day:physical-education-grades-k-to-2:155": {"courses/physical-education-grades-k-to-2/u14-1/d155.md": "4347b98c40befb70"}, "day:physical-education-grades-k-to-2:156": {"courses/physical-education-grades-k-to-2/u14-1/d156.md": "400fe33bc4fe0c5a"}, "day:physical-education-grades-k-to-2:157": {"courses/physical-education-grades-k-to-2/u14-1/d157.md": "67c06b2cd37032c0"}, "day:physical-education-grades-k-to-2:158": {"courses/physical-education-grades-k-to-2/u14-1/d158.md": "3165243aef5afa69"}, "day:physical-education-grades-k-to-2:159": {"courses/physical-education-grades-k-to-2/u14-1/d159.md": "e5f51c8e68573f1b"}, "day:physical-education-grades-k-to-2:160": {"courses/physical-education-grades-k-to-2/u14-1/d160.md": "366b76634f560e12"}} -->
