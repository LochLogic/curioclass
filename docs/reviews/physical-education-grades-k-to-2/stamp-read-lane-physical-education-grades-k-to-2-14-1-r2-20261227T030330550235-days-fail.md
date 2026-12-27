STATUS: FAIL
Line: days physical-education-grades-k-to-2 151-160

I read all ten days in order, the section and unit plans, all 15 supporting pieces, the relevant course rules and ledger rows, and the adjoining handoffs. The movement sequence teaches both games, preserves participation and separates movement from conduct. Three FIRM findings remain, concerning the promised dictation capacity, an answer available during the assessment and the private feedback children receive before responding. The days need a fix round before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d157.md:67-75 | FIRM | timing | Section plan `u14-1.md:239` provides private dictation for up to two children at 45 seconds per panel. The day reserves 45 seconds per panel for prompts and clarification and another 45 for **one** child's dictation. Two children require 2 × 2 × 45 = 180 seconds of dictation. Adding the stated 90 seconds of prompts and clarification gives 270 seconds against 180 available. The second child has been moved out of the promised in-class slot. | Retain both in-class dictation turns. Give 110 seconds to settle, 5 seconds to read each panel prompt, 90 seconds per panel for two consecutive dictations and 60 seconds to fold and collect. Total 110 + 10 + 180 + 60 = 360 seconds. Other children draw independently. Use the named separate sittings for additional dictation and unresolved clarification. |
| d159.md:20,31,51,107-109 | FIRM | key | `items.csv:546`, s14-E1c, accepts one relevant travel or game cue by words, sign or action. The student page supplies “Keep your own space.” This is an applicable travel reminder taught on d151.md:37 and d152.md:39. The teacher is directed to read all print aloud, and the home version supplies the student page. A child can repeat that reminder for this very recall question. Section plan `u14-1.md:56-58` requires unaided recall. | Remove the space reminder from the day 159 student page. Keep the safety boundaries and live stop signals in the teacher instructions. Use the neutral goal already at line 107 and the blank drawing slip. Preserve the existing E1c key and accept independently recalled spacing cues. |
| d159.md:97; d160.md:38-46 | FIRM | handoff | `materials.csv:163` specifies private **picture** feedback on the reverse of the movement slip. Day 159 directs the teacher to write a strength and priority, with no picture instruction. Day 160 then expects children to indicate that priority in minute five. `frame.md:112-114` says no child reads alone. Even devoting the entire minute to private reading gives 60 ÷ 30 = 2 seconds per child, before opening folders, retrieving the shape, showing the priority and sorting. The six private cues in minute six concern the earlier freeze watch. | On day 159 draw a recognizable movement cue beside the strength and a second cue beside the priority on the reverse of each slip. Use the familiar pictures from the unit. Keep the two marks distinguishable by position or symbol. On day 160 have everyone open the preplaced folder in minute five, point to the priority picture and demonstrate it after the shape retrieval. Clarify individual uncertainties during the matching coached round. |
| d151.md:31,101-103; d152.md:99-101; d153.md:103-105 | SOFT | content | The credit blocks identify the original classroom activities but omit the game references and public-domain map source. `LESSON-DAY.md:298-312` asks for sources read for information under Credit. The source ledger and opener supply the distinction between traditional play and classroom changes. | Keep the original-activity credit. Add concise “Informed by” references to the relevant Korean or Mexican account and credit the public-domain outlines on the map-use days. Apply the same convention on subsequent days using those references. |
| d154.md:65-77 | SOFT | timing | “Use one private sign round per question” can be read as including the third question. Three 90-second rounds plus the 120-second rhythm trial and 15-second cleanup would take 405 seconds against 360. The later 45-second instruction and `u14-1.md:188` establish a workable intended schedule. | Say explicitly that the first two questions each receive a 90-second private sign round. Give the third a simultaneous 45-second demonstration. The resulting 120 + 180 + 45 + 15 = 360 seconds fits. |
| d157.md:16,41 | SOFT | ladder | The retrieval names day 142 alone. The 64-session path drops that day, although d144.md:37 supplies the equivalent invitation and yielding practice. The skill remains taught. | Add “On the shorter path, recall the shared lead from day 144” to the warm-up. |
| d158.md:83-91; d159.md:73-81 | SOFT | handoff | The home sequence assumes yesterday's card exists even though individual home days are skippable under `DEFAULTS.md:13`. The assessment also assumes the earlier circle observation. No recovery instruction distinguishes missing evidence from an unsuccessful performance. | Tell the adult to complete the chosen turn and blank card from day 157 before revision if needed, and to complete the day 158 circle watch before judging that feature. Leave unavailable evidence open. |

**Counts: 3 FIRM, 4 SOFT.** Repeated faults are counted only where they begin.

| Day | FIRM | SOFT |
|---|---:|---:|
| 151 | 0 | 1 |
| 152 | 0 | 0 |
| 153 | 0 | 0 |
| 154 | 0 | 1 |
| 155 | 0 | 0 |
| 156 | 0 | 0 |
| 157 | 1 | 1 |
| 158 | 0 | 1 |
| 159 | 2 | 0 |
| 160 | 0 | 0 |

**Data fixes for the lead:** None. Preserve the existing item IDs, assessment demands, picture-feedback requirement and handback destinations.

**For the layer above:**

- `scope-and-sequence.md:331-332` promises a 20-to-25-minute period by shortening warm-up and cool-down to two minutes each. This cannot accommodate the day 159 assessment in `s14.md:47`. Even with those reductions, setup 2 + prompts 2 + watch 18 + water and access 2 + cool-down 2 + closure 2 = **28 minutes**. The watch alone requires six rotations of 180 seconds. Specify a protected 30-minute assessment meeting or a separately scheduled continuation with the same private responses and observation requirements. The 64-session path is a different accommodation and does preserve this check.
- `u14-1.md:239` should carry the revised internal allocation for the two dictation turns if the day 157 fix above is adopted. Preserve the six-minute exit and the two-child capacity.

**Checked / not checked:**

- Both requested `dayshape.py report` runs completed. No findings named section 14.1 or its days. The three existing day findings concern days 73, 75 and 76.
- The filtered `lesson.py check` could not finish because the sandbox had no usable temporary directory. `frame.py check physical-education-grades-k-to-2` returned zero failures.
- The read-only `lesson.py` day, piece and additional text-check functions returned no failures for the ten days and 15 pieces. `kit21.py check` returned zero failures. Printed page fit and slip dimensions were not verified.
- All ten daily totals are 30 minutes. The part names, order, minutes, supplies, safety fields, school days and kinds agree with the corresponding plan and data. Teaching-day retrieval and teacher responses to the simultaneous demonstrations are present. The movement engine permits individual or partner station work. The check and respond exceptions were applied. Kit 21's teacher-length rule supersedes the older default.
- The six-group baseline, alternating caller practice, stationary demonstrations, card return, circle watch and response rounds were checked against the available minutes. Day 158 allows six × 120 seconds for the circle watch, with five × 20 seconds of play and 20 seconds of changeover per group. Day 159's rotation accounts for 35 + 5 × 25 + 2 × 3 + 14 = 180 seconds. Its private signs overlap confirmations as specified. These are planned timings, untested with children.
- The shorter sequence correctly sends day 154's feedback to day 156 and folds day 155's calm resets into day 158. The day 160 handoff is received at d161.md:31,37.
- The teacher pages carry disclosure instructions, private grouping, medical accommodations and non-elimination rules. The family invitation provides affirmative consent and permits invented examples. No personal disclosure is required.
- Picture content was checked against the activities and keys. Drawing quality was outside this read.

**Exit and assessment evidence**

| Item | Where taught | Answer search and result |
|---|---|---|
| X151 | d151:39,43,49,53 | Centered demonstration and lane card teach the response. The left-position trip requires an independent performance. |
| X152 | d151:43,49; d152:37,45,49,53 | Long calls teach switching and stopping. The short, single-switch call is fresh. |
| X153 | d153:43,49,53-55 | The role exchange is taught. The isolated chaser picture has no return arrow or completed action. |
| X154a | d154:41,45,55 | The rhythm corner is new. No preferred movement is supplied. |
| X154b | d154:45,55 | Both arrangements are taught. The child chooses the mode of their own preference. |
| X154c | d154:39 | The settling alternatives are taught earlier. The pictures are covered for the new restart. |
| X155 | d153:43,55; d154:39; d155:45,49,53 | The double knock changes the trigger. No return sequence is displayed. |
| X156a | d156:43,51,55,59 | The model concerns a forward reach. The exit requires a success from the new side-touch trial. |
| X156b | d156:45,55,59 | The next-practice demonstration concerns a different movement. The goal card is hidden. |
| X157a | d156:43,51,59; d157:39,63 | The reflection card is blank. The child supplies a success from the chosen turn. |
| X157b | d156:45,59; d157:39,63 | No completed wish is displayed. The dictation timing finding applies to both panels. |
| E1a | d153:43,49,53-55; d155:53 | The relocated mark and independent role exchange on d158:55-61 supply fresh evidence. |
| E6 | d153:49,95; d155:53 | The welcome is observed separately without a greeting prompt at d158:61. |
| X158 | d151:43,49; d152:45,49; d158:51 | Full predictable practice calls precede the early, unexpected ending. |
| E1b | d151:43,49; d152:45,53; d158:51 | The right-side caller, counted call and changed speed order require fresh movement. |
| E1c | d151:39,43; d152:37,91 | The student-page spacing reminder supplies an acceptable cue. FIRM above. |
| E2a | d151:43; d153:39; d157:41 | The game names are taught. No map, matched list or spoken game name accompanies the check. |
| E2b | d151:39-43; d153:39; d157:41 | The child must match their own recalled game to its place. Both taught pairings are accepted. |
| E3 | d154:45,55,59; d155:61,93; d157:53 | Shared activity is taught separately. The slip provides no illustrated answer. |
| E4a | d154:45,63-69; d157:41,63 | An unrestricted free-break preference is requested. No ballot or sample is supplied. |
| E4b | d154:45,71; d155:37 | The mode marks are taught. The blank space requires the child's own choice. |
| E5a | d156:43,51; d157:39,69; d158:37-49 | The revised original star is scored once. Feedback identifies the panel without supplying a success. |
| E5b | d156:45,59; d157:39,73; d158:37-49 | The revised original wish is scored once. No additional answer is supplied on day 159. |
| X160 | d160:50-66 | The child retries a chosen movement detail from a fresh starting spot after reminders are removed. |

**Outside sources**

- The [National Folk Museum of Korea's game account](https://folkency.nfm.go.kr/en/topic/detail/11956) supports the Korean name, moving during the call, freezing at the turn and variable timing. The three-step return and noncontact format are classroom changes.
- The [Mexican school songbook](https://libros.conaliteg.gob.mx/2024/P001054.pdf#page=39) supports the circle, pursuit and changing roles. The marked walking catch is a classroom change. **Browser check** for the direct [Mexican primary PE guide](https://www.gob.mx/cms/uploads/attachment/file/106812/guia-edu-primaria.pdf#page=76), source 14C, whose direct open failed. The independent school source supports the relevant game description.
- The [2024 physical education standards](https://shapeamerica.org/standards/pe/new-pe-standards/) support the assessed cultural participation, shared activity, preference and reflection demands.
- [Natural Earth country outlines](https://www.naturalearthdata.com/downloads/110m-cultural-vectors/110m-admin-0-countries/) and [terms of use](https://www.naturalearthdata.com/about/terms-of-use/) support the map data and its public-domain status.
- The [Nova Scotia physical education safety guidelines](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=308) and [CDC heat guidance](https://www.cdc.gov/heat-health/risk-factors/heat-and-athletes.html) support the controlled indoor movement, clearance and heat precautions.
- The separate sensitivity read and classroom trials were not verified. Anticipated errors are identified as from memory in the supplied register. No outside factual finding in this report rests solely on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:physical-education-grades-k-to-2:151": {"courses/physical-education-grades-k-to-2/u14-1/d151.md": "c3df6daf17f911c4"}, "day:physical-education-grades-k-to-2:152": {"courses/physical-education-grades-k-to-2/u14-1/d152.md": "eb0abdef375c7c93"}, "day:physical-education-grades-k-to-2:153": {"courses/physical-education-grades-k-to-2/u14-1/d153.md": "4b3a5eb0ad54851d"}, "day:physical-education-grades-k-to-2:154": {"courses/physical-education-grades-k-to-2/u14-1/d154.md": "4cd2bc1fe3c4a7a1"}, "day:physical-education-grades-k-to-2:155": {"courses/physical-education-grades-k-to-2/u14-1/d155.md": "cad7c5d566b5830f"}, "day:physical-education-grades-k-to-2:156": {"courses/physical-education-grades-k-to-2/u14-1/d156.md": "400fe33bc4fe0c5a"}, "day:physical-education-grades-k-to-2:157": {"courses/physical-education-grades-k-to-2/u14-1/d157.md": "40ea3123c4201c00"}, "day:physical-education-grades-k-to-2:158": {"courses/physical-education-grades-k-to-2/u14-1/d158.md": "94958c1553edf1f2"}, "day:physical-education-grades-k-to-2:159": {"courses/physical-education-grades-k-to-2/u14-1/d159.md": "52ee78fac06e60cc"}, "day:physical-education-grades-k-to-2:160": {"courses/physical-education-grades-k-to-2/u14-1/d160.md": "13561c029628b53f"}} -->
