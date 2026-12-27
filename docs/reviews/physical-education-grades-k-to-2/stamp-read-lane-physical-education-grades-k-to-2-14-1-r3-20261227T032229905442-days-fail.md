STATUS: FAIL  
Line: days physical-education-grades-k-to-2 151-160

I read all ten days in order, the complete unit and section plans, all 15 section pieces, the relevant course rules and ledger rows, and the adjoining handoffs. The movement lessons teach the intended skills, and the assessment preserves separate evidence for movement, knowledge and conduct. Two FIRM findings remain in the return of assessment results on days 159 and 160. The pages need a fix round before the final read.

| file:line | FIRM or SOFT | kind (engine, content, key, timing, one-adult, handoff, safety, ladder, mechanical, lost, other) | what is wrong | the exact fix |
|---|---|---|---|---|
| d159.md:97, d160.md:46,62 | FIRM | handoff | `handbacks.csv:275` requires the circle movement and conduct results separately on folded feedback. Section plan line 86 requires all check features returned on 160. Day 159 prepares only one strength and one priority. A child whose strength is a speed change and whose priority is a crossed game and place can receive neither circle result. Day 160 says to return the two separately but supplies no corresponding marks on the folded paper. The teacher's separate columns in `record.md:29` remain private. | On 159 transfer the circle movement and welcome results to two distinct picture-marked spaces on the reverse of every movement slip. Include the other completed check features in a compact private record, retaining the strength and priority pictures. On 160 have children locate the two circle marks separately before round two. Count the additional marking time. |
| d160.md:30,38-46, d159.md:97 | FIRM | timing | The unfinished-work branch cannot deliver the required feedback in its minutes. Day 159 says to write and illustrate the feedback **once the child finishes**. Day 160 has the slips already in folders before class. Five unfinished responses consume 5 × 45 = 225 of the first 240 seconds. Only 15 seconds remain before minute five, when every child needs the completed priority picture. Even using day 159's allowance of 20 seconds per slip, five newly completed slips need 100 seconds. That is 325 seconds against 240, before exchanging papers. The three-minute optional round comes later and cannot solve this. | Keep the six-minute opening. In its first four minutes allow up to three unfinished responses at 45 seconds each, with 20 seconds apiece to finish the feedback and 45 seconds total for exchanges. Arrange separate private completion and marking before the opening for any excess. Keep unfinished slips with the teacher until completed. Update day 159's Tomorrow to promise the same capacity. Preserve minute five's retrieval and priority demonstration and minute six's six private cues. |
| d152.md:31,49,53 | SOFT | one-adult | The setup names fifteen paired lanes and separate watching spots. Caller teams subsequently require six groups with four concurrent travelers each, or 24 travel positions. The page gives a workable restricted-space alternative, but the change from pairs to caller teams is unclear in the larger room. | Specify six sets of four travel lanes for caller teams, using fifteen of those lanes for the preceding paired practice. Where those clearances are unavailable, explicitly switch to the existing one-route rotation. |
| d156.md:81-87 | SOFT | ladder | The home practice elicits a success and a next practice without attaching the new words *star* and *wish* to them. The exit then uses those words. The adult can infer their meanings from the goal and answer notes, but the child has no explicit introduction in the home sequence. | During the supported reach, have the adult say, “A star is something your move did well. A wish is a move you want to practice.” Use the fresh side-touch try for the exit as written. |
| d159.md:49-53, items.csv:546 | SOFT | key | Item 1c accepts a relevant travel or game cue. Immediately before recall the teacher says “Change” and “Turn.” The unit's example and the keyed sample point toward a movement reminder such as eyes up. The broad look-for leaves uncertain whether merely echoing a live command earns the recall mark. The performance itself still supplies independent evidence. | Clarify the look-for to accept a relevant movement reminder or a demonstration of what the signal tells the player to do. Distinguish an isolated echo of the caller's word from showing the cue's meaning. Keep the live signals and accessible response choices. |

**Counts: 2 FIRM, 3 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 151 | 0 | 0 |
| 152 | 0 | 1 |
| 153 | 0 | 0 |
| 154 | 0 | 0 |
| 155 | 0 | 0 |
| 156 | 0 | 1 |
| 157 | 0 | 0 |
| 158 | 0 | 0 |
| 159 | 1 | 1 |
| 160 | 1 | 0 |

**Data fixes for the lead:** No CSV change is required for the two FIRMs. Preserve `handbacks.csv:274-278`. If adopting the SOFT key clarification, update the `answer` and corresponding look-for in `steps` for `s14-E1c` to “Recall a movement reminder or show what a game signal tells you to do. An isolated repetition of a command needs clarification.” Update its version and matching wrong-answer note.

**For the layer above:** In `u14-1.md:308`, revise the five-response opening allowance to include finishing the feedback before children use it. The arithmetic in the second finding applies to the maximum unfinished-work branch. At line 288, specify the separate folded movement and conduct marks already required by `handbacks.csv:275`, and account for their preparation. Preserve the unit's assessment demands and all response groups.

**Checked / not checked:**

- **Mechanical checks.** Both requested `dayshape.py report` runs completed with no findings in section 14.1. The day report flagged days 73, 75 and 76 elsewhere. `frame.py check` returned zero failures.
- **Lesson check.** `lesson.py check` stopped with `FileNotFoundError` because the read-only sandbox provided no usable temporary directory. I ran its in-memory `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` checks directly on the ten days and 15 pieces. They returned no findings. Printed page counts and ticket fit remain unverified.
- **Engines.** All ten schedules total 30 minutes. The teaching-day part names, minutes, `Show:` locations and drop-first parts match the section plan. Each teaching day includes observable retrieval and a teacher response to the class's demonstration. The movement engine permits independent or partner station work. Day 159 uses the Check exception. Day 160 has its observable sort, three required repair rounds and independent retry.
- **Timing.** The day 151 restricted-space baseline fits six 40-second visits in four minutes, with practice continuing on spots. Day 153's five leadership changes take 100 seconds plus 20 seconds to regroup. The two private sign rounds on days 154 and 156 take 180 seconds, with six seven-second scans fitting each 45-second showing interval. Day 157's card exit takes 110 + 2 × (5 + 90) + 60 = 360 seconds. Day 158's circle watch takes 6 × (100 + 20) = 720 seconds. Its shortened lane exit takes 6 × 25 + 30 = 180 seconds. Day 159's six rotations take 6 × (35 + 5 × 25 + 6 + 14) = 1,080 seconds, with cue signs and drawing responses overlapping the private confirmations as specified. Day 160's unfinished-work exception is recorded above.
- **Shorter year and handoffs.** Day 154 sends its repair to 156 when 155 drops. Day 156 receives it, and 158 restores the two calm resets. Day 150's travel handoff reaches 151. Day 161, lines 31 and 37, prepares for and gives the six reminders promised by day 160. The card is created on 157, revised on 158 and scored once on 159. Later retrieval on 173 and 235 is named, but those future lessons were outside this read.
- **Reading and materials.** All 39 item rows have day references. The student-page counts range from 12 to 54 words before the read-aloud exemption. The cards and slips are picture-led, and the teacher pages direct the adult to read the print aloud. All named dependencies exist. I checked the diagram content and map marker positions, without judging art quality. I found no required disclosure of family circumstances or compulsory family contribution.
- **Safety and care.** Checked stopping room, spacing, separated returns, weather alternatives, water, medical limits, noncontact play, the day 160 soft-surface restriction, access alternatives, disclosure wording and the sensitivity-read condition. The original classroom changes are distinguished from the cultural games. This contributor read does not establish that the separate sensitivity read has occurred.

**Exit and assessment evidence**

I checked the following against the teacher's preceding words and demonstrations, student pages, item stems, pictures, response papers and home instructions. No definite copyable answer to the same scored question was found. The cue-recall wording merits the clarification above.

| Item | Where taught | Where I checked for an answer |
|---|---|---|
| X151 | d151:39,43,49,53 | Centered practice, lane card, caller picture and student goal. The exit moves the caller left and requires a live stop. |
| X152 | d151:43,49 and d152:37,45,49,53 | Long calls, partner reminder and travel picture. The shortened single-switch call is reserved for the exit. |
| X153 | d153:43,49,53-55 | Ring picture and chaser portrait. The exit picture omits the return path. |
| X154a | d154:45,55 | Balance, mirror examples and choice card. The new rhythm preference belongs to the child. |
| X154b | d154:45,55 | Mode gestures and sentence frame. Neither determines how the child prefers the new move. |
| X154c | d154:39 | Calm-down card and modeled restart. Pictures are covered before the new extra-round signal. |
| X155 | d153:43,49,55, d154:39 and d155:37,45,49,53 | Rule pictures, reset practice and spoken catches. The double knock is reserved for the exit. |
| X156a | d156:43,51,55,59 | Supported reach example and goal card. The child identifies a success from a different side-touch try. |
| X156b | d156:45,55,59 | Practice wish and object contrast. No completed wish for the new try is supplied. |
| X157a | d156:43,51 and d157:39,51,63 | Earlier oral practice and blank reflection card. The final chosen turn supplies the evidence. |
| X157b | d156:45,55 and d157:39,63 | Empty wish panel and neutral clarification question. No sample panel is supplied. |
| E1a | d153:43,49,55 and d157:20,51 | Day 158's relocated mark and live circle prompt, with rule pictures hidden. |
| E6 | d153:49,95 and d157:41 | Day 158's incoming-leader watch, without a spoken invitation or gesture model. |
| X158 | d151:43,49 and d152:45,49 | Predictable full calls and the live sign. The early ending varies by wave. |
| E1b | d151:39,43,49 and d152:45,49,53 | Day 159's right-side caller, counted call, two switches and late turn. Practice aids are hidden. |
| E1c | d151:39,43 and d152:37,91 | Day 159's spoken commands and caller gestures. See the SOFT clarification. |
| E2a | d151:43, d153:39 and d157:41 | Day 159's private preparation, student page and counted call. No game name is supplied during the check. |
| E2b | d151:39,43, d153:39 and d157:41 | Hidden map, unpaired communication choices and private game-first confirmation. |
| E3 | d154:45,55,59 and d157:53 | Blank slip and shared-activity prompt. No completed drawing or activity menu is present. |
| E4a | d154:45,55 and d157:41,63 | Free-break prompt and empty second panel. No preferred activity is supplied. |
| E4b | d154:45,55 and d158:45,67 | Blank mode space and the child's own favorite drawing. The mode signs are absent from the check. |
| E5a | d156:43,51, d157:63-69 and d158:37-49 | Original and revised star panel. Feedback locates the panel without supplying its movement detail. |
| E5b | d156:45,55, d157:63,71-75 and d158:37-49 | Original and revised wish panel. Day 159 requests no replacement answer. |
| X160 | d160:46,50-66 | Returned feedback and rehearsal pictures. Reminders are removed and the starting spot changes before the independent retry. |

**Outside sources checked**

- The [National Folk Museum of Korea's game account](https://folkency.nfm.go.kr/en/topic/detail/11956) supports the Korean name, movement during the call and freezing at the turn. The three-step return is a classroom variation.
- The indexed text of the [Mexican primary physical education guide, page 75](https://www.gob.mx/cms/uploads/attachment/file/106812/guia-edu-primaria.pdf#page=76) and the [Mexican school songbook, page 39](https://libros.conaliteg.gob.mx/2024/P001054.pdf#page=39) supports the circle, pursuit and changing roles. Direct PDF opening failed. The walking pace and marked catch are classroom variations.
- The [2024 National Physical Education Standards](https://shapeamerica.org/standards/pe/new-pe-standards/) support the indicator assignments and the separation of movement, shared activities, preferences, reflection and conduct.
- The [country outline dataset](https://www.naturalearthdata.com/downloads/110m-cultural-vectors/110m-admin-0-countries/) and [public-domain terms](https://www.naturalearthdata.com/about/terms-of-use/) support the map's stated source and reuse.
- The [Nova Scotia physical education safety guidance](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=60), including [activity-room guidance](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=308), and [CDC heat guidance](https://www.cdc.gov/heat-health/risk-factors/heat-and-athletes.html) support the relevant space, contact, exertion and water precautions.
- **From memory:** The plans identify their anticipated errors as memory-based. I did not treat those predictions as measured student behavior. Timing judgments use the written schedules and stated allowances. No classroom trial was observed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:physical-education-grades-k-to-2:151": {"courses/physical-education-grades-k-to-2/u14-1/d151.md": "c3df6daf17f911c4"}, "day:physical-education-grades-k-to-2:152": {"courses/physical-education-grades-k-to-2/u14-1/d152.md": "eb0abdef375c7c93"}, "day:physical-education-grades-k-to-2:153": {"courses/physical-education-grades-k-to-2/u14-1/d153.md": "4b3a5eb0ad54851d"}, "day:physical-education-grades-k-to-2:154": {"courses/physical-education-grades-k-to-2/u14-1/d154.md": "4cd2bc1fe3c4a7a1"}, "day:physical-education-grades-k-to-2:155": {"courses/physical-education-grades-k-to-2/u14-1/d155.md": "cad7c5d566b5830f"}, "day:physical-education-grades-k-to-2:156": {"courses/physical-education-grades-k-to-2/u14-1/d156.md": "400fe33bc4fe0c5a"}, "day:physical-education-grades-k-to-2:157": {"courses/physical-education-grades-k-to-2/u14-1/d157.md": "110d3f4e3e7ffd3b"}, "day:physical-education-grades-k-to-2:158": {"courses/physical-education-grades-k-to-2/u14-1/d158.md": "94958c1553edf1f2"}, "day:physical-education-grades-k-to-2:159": {"courses/physical-education-grades-k-to-2/u14-1/d159.md": "9884d43fdcbdb014"}, "day:physical-education-grades-k-to-2:160": {"courses/physical-education-grades-k-to-2/u14-1/d160.md": "b4eb91e4e316c3da"}} -->
