STATUS: FAIL
Line: days physical-education-grades-k-to-2 151,153,155,157

I read all four days in order, the complete unit and section plans, all 15 supporting pieces, the relevant course rules and ledger rows, and the neighboring lessons needed to verify handoffs. The four days teach their intended movement skills and preserve fresh exit tasks. Day 157 exceeds the current teacher-page word limit. The remaining concerns involve timing and implementation details. The four-day set needs a fix before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d157.md:33 | FIRM | mechanical | The lesson checker reports 729 teacher-prose words against the kit 21 ceiling of 720. `voice.txt:1-4` and `lesson.py:602-606` establish the applicable limit of 24 words per minute. | Replace line 33 with “Privately pair opposite children in rows 1 and 2, 3 and 4, 5 and 6.” An in-memory count using the checker’s own functions gives 719 words. Preserve the private pairing and all six rows. |
| d151.md:20,61-65 | SOFT | timing | In the cleared room, the six-minute exit allocates 2 × 45 seconds for partner talk, 6 × 30 seconds for lane visits and 90 seconds for recording and clearing. That consumes all 360 seconds. The page leaves the teacher to work out when to ask the question, hide the aids and relocate the caller. These actions can overlap the simultaneous partner work, but the sequence needs stating. | Give the question as easy walking starts. Put away the pictures and move the caller during partner talk. Specify that the first lane wave starts at 1:30 and the last ends at 4:30. |
| d153.md:75-79 | SOFT | content | The home adult is told to point to Mexico. The home preparation line identifies the ring sketch but leaves the map implicit. The classroom materials do include it. | Add “Use the place map to point to Mexico” to the home Swap line. |
| d155.md:77-79 | SOFT | content | The home practice explicitly settles the player after the circle catch. The freeze-game return leaves the calming action implicit, although the classroom round practices it in both games. | Change the freeze-game direction to “Stop everyone. Pause to breathe, face the start and walk back up to three steps.” |
| d157.md:16,41 | SOFT | ladder | The retrieval identifies day 142, which the 64-session path drops. Day 144:37 explicitly preserves the exchange on that path, so the skill remains available. The teacher has no pointer to that replacement here. | Refer to “day 142’s exchange, day 144 on the short path.” Offset the added words by removing the repeated instruction to keep the first five ready at line 59. |

**Counts: 1 FIRM, 4 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 151 | 0 | 1 |
| 153 | 0 | 1 |
| 155 | 0 | 1 |
| 157 | 1 | 1 |

**Data fixes for the lead:** none. The day goals, supplies, safety text, exit references, practice items, error letters and handbacks support the four lessons.

**For the layer above**

- `u14-1.md:239` allows two children private dictation during the three-minute drawing period. Two children × two panels × 45 seconds = 180 seconds. That leaves no time to read the two prompts or clarify responses. Day 157:67-75 provides a workable arrangement. Change the section line to allow one child during the three minutes, with 45 seconds per panel for prompts and clarification and 45 seconds per panel for dictation. Retain separate 90-second sittings for additional children before feedback.
- `u14-1.md:122` says “No cutting.” `caller.md:7`, `materials.csv:154` and `d151.md:31` require a two-sided mounted sign. Change the preparation rule to “Prepare the reusable caller sign once. No cutting of individual student sheets.”
- `scope-and-sequence.md:331-332` requires two-minute warm-ups in 20-to-25-minute periods. On days 153, 155 and 157 the six private cues and moving repair alone require 6 × 10 + 300 = 360 seconds, exceeding that warm-up by 240 seconds before retrieval. On those days preserve the seven-minute opening and provide a separately timed short-period schedule that retains the five-minute independent practice and the complete exit. The existing 64-session omission of day 155 addresses a different scheduling problem.

**Checked / not checked**

- **Mechanical checks.** Both `dayshape.py report` commands returned zero findings for section 14.1. The three unrelated day findings were in section 7.1. `frame.py check` reported zero failures.
- **Sandbox limit.** The full filtered `lesson.py check` stopped because no writable temporary directory was available. The read-only `lesson_course.py` equivalent for days 151 through 160, with Chrome printing disabled, found the single day 157 failure above. Printed side counts and physical slip fit remain unchecked.
- **Engines.** All four use the movement engine in the planned order. Every Together part carries `Show: try it on the signal` and names an observation and response. Retrieval is visible, practice is simultaneous, and the movement engine permits individual or partner station work. The first five minutes of practice give the teacher a named opportunity to coach children needing help. Each child supplies exit evidence.
- **Classroom time.** The full schedules total 30 minutes each. Day 151 uses 7 + 2 + 4 + 8 + 3 + 6. Day 153 uses the same allocation. Day 155 uses 7 + 2 + 6 + 6 + 3 + 6. Day 157 uses 7 + 1 + 9 + 3 + 4 + 6. Removing the named optional three-minute part leaves 27 minutes on each day.
- **Rotations.** Day 151’s cleared-room baseline takes 6 × 40 = 240 seconds during continuing practice. Day 153’s rotating lead takes 5 × 20 + 20 = 120 seconds. Its cleared-room individual practice takes 6 × 50 = 300 seconds. Day 155’s five caller rounds and five circle rounds each take five minutes, with a separate minute for changes or water. Day 157’s final watch takes 2 × 3 × 40 = 240 seconds while all children play or support partners. The simultaneous practice continues beyond each individual observation window.
- **Marking and access.** Days 151, 153 and 155 allow 30 × 10 seconds, or five minutes. Day 157 allows 30 × 20 seconds, or ten minutes. Further private dictation adds 90 seconds per additional child before feedback. These are planned estimates without classroom trials.
- **Handbacks.** Verified day 150 into 151, the late-stop return on 152, both pace and stop repairs on 153, the return to play on 154, play mode and calm-step repairs on 155, and the corresponding alternate route on 156. Day 158 explicitly returns and revises the original day 157 card. Day 159 scores it once. The relevant `handbacks.csv:266-277` rows agree.
- **Reading and safety.** Student-page counts are 12, 13, 12 and 15 words respectively. The teacher reads print aloud. The reflection card adds only four words. The optional adult invitation requires consent and permits an invented game. Checked spacing, stopping, separate returns, weather, access, privacy and disclosure directions. No compulsory personal disclosure found.

**Exit and check evidence**

| Item | Where taught | Answer exposure and judgment |
|---|---|---|
| `s14-X151` | d151:39,43,49,53 | The lane picture and centered caller teach the movement. The picture and map go away at line 61. The offset caller supplies a fresh live condition. The child must execute the stop. |
| `s14-X153` | d153:43,49,53-55 | The modeled return and live exchanges teach continued play. `chaser.md:10` shows one figure beside an empty ring without a return arrow. The child supplies the next action. |
| `s14-X155` | d155:37,45,49,53,57 | Both games rehearse settling and resuming. The pictures go away at line 63. The two knocks replace the practiced signal. The key distinguishes an omitted pause from failure to rejoin. |
| `s14-X157a` / item 5a | d156:43,51,55 and d157:39,51-63 | The earlier reach teaches a movement success. The child supplies a detail from a personally chosen final turn. The blank left panel contains no sample answer. |
| `s14-X157b` / item 5b | d156:45,55,67-71 and d157:39,51-63 | The earlier lesson distinguishes practice from a desired object. The blank right panel requires the child’s own next practice. The clarification question supplies no content. |

I also checked the nine unscored practice prompts against their item rows, including the private clarification prompt on day 157. No same-question answer giveaway or key that rejects a valid response was found.

**Outside sources**

- The [National Folk Museum of Korea’s game account](https://folkency.nfm.go.kr/en/topic/detail/11956) supports the Korean name, movement during the call, changing call speed and stopping at the turn. The short return is identified as a classroom change.
- The [Mexican education ministry’s songbook, page 39](https://bdchamakes.sep.gob.mx/dgme/vigente/preescolar/PREE-CANTOS-JUEGOS-CANCIONERO-P-001-054%20BAJA%20SG.pdf#page=39) corroborates the circle and pursuit. I could not independently verify the specific [primary PE guide](https://www.gob.mx/cms/uploads/attachment/file/106812/guia-edu-primaria.pdf#page=76) cited in row 14C.
- Checked the [2024 physical education indicators](https://shapeamerica.org/standards/pe/new-pe-standards/), [map dataset](https://www.naturalearthdata.com/downloads/110m-cultural-vectors/110m-admin-0-countries/), [map reuse terms](https://www.naturalearthdata.com/about/terms-of-use/), [Nova Scotia safety guidance, PDF pages 60 and 308](https://curriculum.novascotia.ca/sites/default/files/documents/resource-files/Physical%20Education%20Safety%20Guidelines%20%282021%29%20EN.pdf#page=60) and [heat guidance](https://www.cdc.gov/heat-health/risk-factors/heat-and-athletes.html).
- The anticipated errors are explicitly marked from memory in the course register. The timing estimates and classroom adaptations are original and untested. This contributor read does not establish the separate sensitivity clearance required before naming the games to children. I inspected picture content without evaluating rendered art quality.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:physical-education-grades-k-to-2:151": {"courses/physical-education-grades-k-to-2/u14-1/d151.md": "c3df6daf17f911c4"}, "day:physical-education-grades-k-to-2:153": {"courses/physical-education-grades-k-to-2/u14-1/d153.md": "4b3a5eb0ad54851d"}, "day:physical-education-grades-k-to-2:155": {"courses/physical-education-grades-k-to-2/u14-1/d155.md": "cad7c5d566b5830f"}, "day:physical-education-grades-k-to-2:157": {"courses/physical-education-grades-k-to-2/u14-1/d157.md": "b0ed73ae20599c91"}} -->
