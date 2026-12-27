STATUS: FAIL
Line: days health-grades-k-to-2 62-66

I read days 62 through 66 in order, including the teacher, home and student paths, all referenced pieces and all 53 section item rows. The four teaching days have the required engine order, retrieval, whole-class checks and individual evidence. Days 62 through 64 have no additional hard faults beyond the section findings. Days 65 and 66 require corrections before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d065.md:39,61,82` | FIRM | key | The teacher supplies “Stepping away protects Tess from getting hurt.” Independent work then asks every child to mark how leaving protects that same Tess in that same game. The exact answer has been given. This also lacks its own question row under `LESSON-DAY.md:54-56,291`. Neither `s13-P65-1` nor `s13-P65-5` asks for the reason. | Keep the modeled rough-game repair. Use a fresh, pictured Tess situation for the individual reason, such as a ball rolling toward a moving swing. Ask why moving back helps. Add a practice row with its own look-for and wrong example. Use that question in the classroom and home paths. |
| `d065.md:37-57` | FIRM | lost | `ledger.csv:827` explicitly assigns the keep-telling routine to days 62 **and 65**, including reaching another trusted adult if help has not come. Day 65 stops at the first report throughout. The final rehearsal checks that the offer was reported, without the promised continuation. | In one park rehearsal, have the first trusted adult unable to help. Have the reporter identify another trusted adult and repeat the report. Include the same contingency in the home rehearsal. Keep the first independent bus-stop response and its existing scoring intact. |
| `d066.md:45-67,71,106` | FIRM | one-adult | Line 67 directs the teacher to “Tally each response.” Even restricting that to help items 3 through 6, the two scans of 15 first moves cover 30 of 60 responses. Five scans of six messages cover 30 of 60 messages. At the page's rates, all 60 moves and 60 messages require 60 × 3 + 60 × 7 = 600 seconds. Six private hearings add 270 seconds. That is 870 seconds against 4 × 45 + 7 × 90 = 810 seconds of independent answering, before any movement, logging or checking items 1 and 2. The short path moves the hearings but retains the incomplete scan instructions. | Implement the section plan's live sample explicitly. Select 15 responses for each of 3 and 5 and 15 for each of 4 and 6, distributing the latter across the five six-message scans. Add a balanced sample for the two maps while subsequent children work. State that the immediate response addresses the most frequent gap **observed in that sample**. Complete every child's component tally in the scheduled marking period. Apply the same sampling instructions on the short path. |
| `d062.md:58,90` | SOFT | handoff | The map check promises a private signal and revision for every missing link in the final two minutes. That leaves 120 ÷ 30 = 4 seconds per map for checking both settings and signaling. The practice group gets attention earlier, so this is tight rather than demonstrably impossible. | Begin scanning completed first settings during the second drawing interval. Reserve the final two minutes for checking the second setting and acting on flags. |
| `d063.md:56,64` | SOFT | safety | The section's day 63 block at `u13-1.md:169` explicitly requires immediate correction of unsafe suggestions. The page mentions correcting omissions and repeating the emergency rule after collection, but leaves that immediate intervention implicit. | Add “Stop and correct any suggestion to use a real phone, wait or search for an absent adult immediately” to the practice directions. |
| `d064.md:18,38` | SOFT | other | The preparation directions list mixed retrieval pictures and the trip panels. The opening also refers to the earlier spaced-player picture and Paz's labeled packet. The supplied trip picture shows pills, without the label or player-spacing scene. The teacher can reconstruct both on the listed scraps. | State in `print` that the teacher sketches spaced players and adds a label to Paz's packet before class, or identify the precise reusable pictures. |
| `d065.md:55-57` | SOFT | timing | Four rounds at 90 seconds each consume six minutes. The remaining two minutes fit one minute per distinct offer. Reading the instruction as one minute per round would require 6 + 4 = 10 minutes. | Specify one shared minute for the cigarette card and one for the vape card, including feedback, clearing and resetting. State that the repeated rounds reuse those setups. |
| `d066.md:77-87` | SOFT | content | The B and D retries change the stall but retain the modeled scrape or breathing emergency and essentially the same help decision. They are weak evidence of transfer. These are coached retries recorded separately, so I have not treated them as leaked unit-assessment answers. | For B, change the injury to a small finger pinch with an available flower seller. For D, use a different unresponsive person at the flower stall with no available adult. Keep the same first-action criterion. |

**Counts: 3 FIRM, 5 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 62 | 0 | 1 |
| 63 | 0 | 1 |
| 64 | 0 | 1 |
| 65 | 2 | 1 |
| 66 | 1 | 1 |

**Data fixes for the lead**

- Add `items.csv` row `s13-P65-6`, `check=practice`, `day=65`, `stretch=13`, `unit=13.1`, `n=6`, `code=~NHES.S1.2.3`, `part=a`, `judged=teacher`, `skill=g2-s-outdoor-and-home-safety`. Use the stem “How could moving back keep Tess safe?” and the look-for “Moving clear keeps the swing from hitting Tess.” Accept a protective drawing or equivalent explanation. Use a meeting sample showing separation from the swing and a missing sample giving an appearance reason.
- Add its `wrongs.csv` row with example “The swing looks ugly,” error J, and the note “Gives no link between moving clear and preventing injury.” Add the new practice picture to `offers.md` and identify it in the Park offer cards material note.
- For `s13-P65-4`, add the second-adult contingency to `answer` and `steps` for the designated practice round. Update its sample and version consistently. Preserve the existing refusal, movement and reporting requirements.
- If adopting the optional changed market situations, update `s13-P66-2` and `s13-P66-4` and their corresponding wrong-answer examples together.

**For the layer above**

The incompatible day 64 and 65 schedules and the missing preparation for item 6 are counted in the section report. No additional higher-layer change is required for the day findings.

**Checked / not checked**

- Both day-shape commands passed. The ordinary lesson check failed on temporary-directory access. The read-only fallback with browser printing disabled reported zero failures for each of the five days. The full repository fallback remained in progress at the last observation. The required frame fallback passed. Printed page and ticket fit remain unverified.
- All five standard paths total 30 minutes. The shorter paths total 20 minutes with the specified classroom-routine work outside the slot. Home totals are 19, 20, 21, 22 and 27 minutes. The 15 pairs work concurrently. Four 90-second rounds take six elapsed minutes. The remaining two partner minutes cover setup, feedback and clearing as specified, subject to the day 65 clarification.
- Day 62 has six independent minutes, day 63 five including the individual face check, day 64 five, and day 65 eight including the six separately presented responses. All four have a visible retrieval and a `Show: cards` check followed by a teacher scan and a corrective move. Day 66 uses the Check exception in `ENGINES.md:107`. Its blank cover check protects privacy and is not counted as pedagogical retrieval.
- The student-page counts from `lesson.words()` are 18, 20, 20, 18 and 49. The additional oral prompts, scripts and labels have explicit adult presentation. No required independent reading above the 60-word cap was established.
- Day 61's folded return and unresolved errors are received at `d062.md:30`. The subsequent concert, call, hot-pot and bus-stop routes were traced through the pages and handback rows. Days 67 and 68 are unwritten, so actual receipt there remains unverified. The section's planned groups cover the deferred components. The lesson check's corresponding NOTEs are informational.

**Question-by-question teaching and answer exposure**

The locations below identify the teaching evidence and the material examined for an exposed answer. All 25 exit and end-item stems match their corresponding adult reading text. Adult keys are excluded from student access by the print directions.

| Question | Where taught | Answer exposure checked |
|---|---|---|
| X62 | `d062.md:42-58` | `concert.md:13-17`, `key-scenes.md:19`, walk and help steps. The child must select an available listener and place. |
| X63 | `d063.md:42-56` | `field.md:13`, `key-scenes.md:25`, practice phone and play pictures. The blank display gives no dialing sequence or completed message. |
| X64a | `d064.md:42-51,61-67` | `party.md:13-17`, `key-scenes.md:31`. The moving pot presents a fresh hazard. |
| X64b | `d064.md:49,61-67` | `key-scenes.md:33` and the covered tip. The burn explanation is taught, without supplying the reason for this particular choice. |
| X65a | `d065.md:43-57` | `bus.md:13-17`, `key-scenes.md:55`, offer cards and refusal lines. No completed response remains visible. |
| X65b | `d065.md:43-45` | `key-scenes.md:57` and the covered response strip. The follow-up asks for the reason after securing the sequence. |
| E1 | `d062.md:42-58` | `help.md:13`, `directory.md:13`, `key-check.md:23`. Roles and places are supplied, with the care decision left open. |
| E2 | `d062.md:42-58`, `d063.md:36-38` | `help.md:15`, `directory.md:15`, `key-check.md:25`. Occupancy must be interpreted. See the section wording note. |
| E3 | `d063.md:42-44,56` | `help.md:17`, `key-check.md:27`. The adult is present. The first action is secured before item 4. |
| E4 | `d062.md:44-54`, `d063.md:42` | `help.md:19`, `key-check.md:29`. The injury is supplied as scene information. The child must compose the request. |
| E5 | `d063.md:44-46,56` | `help.md:21`, `key-check.md:31`. No keypad or number cue precedes the response. |
| E6 | `d063.md:44-56` teaches event and place only | `help.md:21-23`, `key-check.md:33-35`. Both gates are described evenly. The added location-precision demand is the section ladder finding. |
| E7 | `d064.md:45` | `protect.md:13`, `key-check.md:41`. Swimming ability and adult absence are supplied without the supervision rationale. |
| E8 | `d064.md:46` | `protect.md:15`, `key-check.md:43`. The quiet setting requires application of head protection. |
| E9 | `d065.md:43-57` | `protect.md:17-19`, `key-check.md:45`. The two routes are unmarked. The completed response is covered before item 10. |
| E10 | `d065.md:45` | `protect.md:21`, `key-check.md:47`. The pressure claim is repeated without its correction. |
| E11a | `d064.md:49,61-67` | `protect.md:23`, `key-check.md:49`. The possible sites are shown without a completed choice. |
| E11b | `d064.md:49,73,97` | `key-check.md:51`. The earlier placement is secured. The key judges the combined health link once. |
| E12 | `d064.md:47` | `reasons.md:13`, `key-scenes.md:39`. No exposure reason is supplied. |
| E13 | `d064.md:48` | `reasons.md:15`, `key-scenes.md:41`. The question names actions but leaves their effect open. |
| E14 | `d064.md:49` | `reasons.md:17`, `key-scenes.md:43`. The stove is hot. The child supplies the possible injury. |
| E15 | `d064.md:50` | `reasons.md:19`, `key-scenes.md:45`. The wrong-medicine consequence is absent from the prompt. |
| E16 | `d064.md:51` | `reasons.md:21`, `key-scenes.md:47`. Cups supply context without stating the consequence of swallowing cleaner. |
| E17 | `d064.md:44,55-57` | `reasons.md:23`, `key-scenes.md:49`. The short ride is new and the crash-protection reason is withheld. |
| X66 | `d066.md:77-83` | `market.md:13-17`, `key-check.md:55-59`. The modeled fruit stand is covered and the changed seller position must be interpreted. The alternative A through D retries were checked separately. |

The six kept reasons are initially completed on day 65 and revised independently on day 66. The private flags identify rows to revisit without supplying answers. I found no additional incorrect assessment key or factual picture contradiction. Safety and factual judgments use the linked external sources in the section report. No additional factual conclusion rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:health-grades-k-to-2:62": {"courses/health-grades-k-to-2/u13-1/d062.md": "01c0edf61cff0da1"}, "day:health-grades-k-to-2:63": {"courses/health-grades-k-to-2/u13-1/d063.md": "d340d3bd823cc9e7"}, "day:health-grades-k-to-2:64": {"courses/health-grades-k-to-2/u13-1/d064.md": "82e875d1f1b4b0ba"}, "day:health-grades-k-to-2:65": {"courses/health-grades-k-to-2/u13-1/d065.md": "8dc94fcf2a1cb74e"}, "day:health-grades-k-to-2:66": {"courses/health-grades-k-to-2/u13-1/d066.md": "08e121625e29d03c"}} -->
