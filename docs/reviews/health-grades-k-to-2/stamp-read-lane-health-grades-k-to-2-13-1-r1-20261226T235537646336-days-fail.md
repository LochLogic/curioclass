STATUS: FAIL  
Line: days health-grades-k-to-2 62-66

I read days 62 through 66 in order, including the teacher, home and student paths, all referenced pieces, the 52 item rows and their wrong-answer records. The classroom sequence generally teaches the intended skills, uses genuine retrieval and responsive whole-class checks, and separates practice from assessment. The home versions omit instruction needed for later checks, one market retry repeats its modeled answer, and day 66 has a confirmed mechanical failure. Findings originating in the section report are counted there once.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d063.md:78–80` | FIRM | ladder | The home lesson models severe breathing difficulty as the emergency. Its exit changes to a runner who fell and will not respond. The home path never teaches that unresponsiveness also requires immediate emergency help. The classroom path explicitly supplies that rule at line 44. `LESSON-DAY.md:250–254` requires the home version to teach the same goal, and `items.csv:640` requires the child to originate the call. | Add before the practice exchange “Someone who won't respond also needs emergency help right away.” Keep the field, fallen runner and independent call absent from rehearsal. |
| `d064.md:85`, `d065.md:82` | FIRM | ladder | The home trip has the child trace an exit and show the clothing-fire actions. It omits staying outside and the reasons that staying outside avoids smoke or flames and rolling puts out flames. The next home lesson asks both reasons independently in E12 and E13. The missing teaching is required by `s13.md:18,68–69` and supplied in class at `d064.md:47–48`. | In the nine-minute home trip, say “Take a safe way out and stay outside, away from smoke and fire. If clothes catch fire, stop, drop, cover your face and roll back and forth until the flames go out.” Keep all actions on paper. |
| `d066.md:118–165` | FIRM | mechanical | The filtered check reports `FAIL courses/health-grades-k-to-2/u13-1/d066.md: student page is 179 words a student reads (frame and questions); the cap is 60`. It counts 49 frame words and 130 question words. Line 19 assigns the prompt display to the adult, but the assessment stems remain on the student page. The brief requires every matching FAIL to count. | Keep the pictured response sheets and the 49-word student frame. Move the 18 end-item references off the student page, retain their complete spoken questions on the existing adult readings, and set the end rows to `path=spoken`. Reference E12 through E17 in the teacher's revision directions. Update the print and home directions to name the adult readings instead of the prompt display. Preserve every assessed question. |
| `d066.md:75,79,85`, `items.csv:689` | FIRM | key | In the C branch the teacher models “My finger got pinched. Please help.” The class copies it. The individual retry moves the **same pinched finger** to another stall and requires the same message. The changed stall is absent from the scored response. A child can repeat exactly what was just said to answer the same question, contrary to `AGENTS.md:110–115` and the separate individual retry promised at `u13-1.md:80–81`. | Keep the pinched finger for coaching. At the flower stall, show a child who bumped an elbow. Ask the existing P66-3 question. Credit naming the bumped elbow and requesting help. Change the row's look-for and examples to match. |
| `d062.md:54,58` | SOFT | timing | The final two minutes give one adult at most 120 ÷ 30 = 4 seconds per map to check two people, two settings and two jobs, signal a gap privately and permit revision. A rapid visual scan is possible, but little revision time remains for the last row. | Begin the row scan during the second two-minute drawing interval. Reserve the final minute for simultaneous review and revision against the person, place and job cues. |
| `d063.md:60` | SOFT | engine | The four-minute independent task is followed by a minute combining the teacher's check, a private face choice, drawing a next step and filing materials. The individual self-check can count as solo work. The allocation gives little protection against losing that last minute to the teacher's checks or filing. | Have children make the face mark and next-step drawing independently while the teacher scans their work. Move filing to the ticket transition and say explicitly that the teacher checks the nearby group's matches during the drawing period. |
| `d064.md:63–67` | SOFT | engine | The five-minute solo heading contains four 15-second read-aloud intervals and 15 seconds of cleanup. The explicitly allotted independent response and review time is 4 × 45 + 45 = 225 seconds, or 3 minutes 45 seconds. This is 12.5% of the block against the 15% floor, within the five-point SOFT tolerance in `ENGINES.md:81`. The shorter path leaves this unchanged. | Introduce the risk symbols during the existing partner correction period. Give four uninterrupted one-minute matching intervals, allow the last minute for independent checking or the call retry, and clear materials during the transition to the ticket. |
| `d065.md:61–63` | SOFT | engine | The exit-selected group is seated nearby, but checking whether children can shield a blank response checks privacy rather than their missing safety reason. The classwide Tess repair at line 39 does give these children a repair opportunity. | During the first minute, have the group indicate privately which harm Tess avoids while the rest practice shielding and draw their own Tess reason. Clear that separate practice before revealing the kept assessment items. |
| `d066.md:67` | SOFT | one-adult | The item 4 response window assigns 15 × 3 = 45 seconds to scanning and 45 seconds to a private hearing, using all 90 seconds. Items 7 through 11 assign 6 × 7 + 45 = 87 of 90 seconds. There is virtually no allowance for moving between desks or recording the six names. The tasks can run sequentially with carefully arranged seating. | Preselect and seat the six near the teacher, premark the roster, and sample 12 preceding moves during item 4 instead of 15. Use the resulting nine seconds for positioning and recording. Finish the sample during collection. |
| `d066.md:71,104` | SOFT | one-adult | The unfinished-work route gives extra supervised time and repeats the response, but does not specify how one teacher keeps an unfinished child from hearing the class model. The normal assessment route has no such conflict. | If anyone still owes a linked answer, defer the spoken market model until those answers are secured. Name a supervised completion period and give finished children a quiet unrelated drawing task. Preserve the full five-minute response afterward. |

**Counts: 4 FIRM, 6 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 62 | 0 | 1 |
| 63 | 1 | 1 |
| 64 | 1 | 1 |
| 65 | 0 | 1 |
| 66 | 2 | 2 |

The section-origin scoring restriction, presentation timing and day 65 exit timing are not counted again.

**Data fixes for the lead:**

- `items.csv:645–662`, IDs `s13-E1` through `s13-E10`, `s13-E11a`, `s13-E11b` and `s13-E12` through `s13-E17`. Set `path` to `spoken`. Preserve the assessment day, codes, stems, look-fors, samples and paper response evidence.
- `items.csv:689`, `s13-P66-3`. Set `answer` and `steps` to “Name the bumped elbow and ask for help.” Set `samples` to “Shown. I bumped my elbow. Please help. | Not yet seen. Help!” Retain error C, the existing stem and the assessment skill. Advance the changed item's version under the repository rule.
- `wrongs.csv:585`, `s13-P66-3`. Retain the incomplete request and error C. Change `note` to “Name the bumped elbow and ask for help.”

**For the layer above:** The day 64 and 65 allocation conflict is recorded in the section report. The section's scoring wording and timed assessment scripts also require the corrections specified there. No change to the progression, learning goals or assessment standard is needed.

**Checked / not checked:**

- Both requested day-shape reports returned zero deviations. The ordinary lesson check stopped because the sandbox had no writable temporary directory. The filtered rerun with browser printing disabled completed with one in-scope FAIL, on day 66. `python -X utf8 scripts/frame.py check health-grades-k-to-2` returned zero failures. Printed page fit was not checked.
- I tested the proposed day 66 student-frame and spoken-path adjustment on in-memory copies with `lesson.check_day` and `lesson.new_day_gates`. The student count became 49 and those checks returned no FAIL. No repository file was changed.
- The five classroom totals are respectively 5 + 5 + 2 + 8 + 6 + 4, 5 + 6 + 2 + 8 + 5 + 4, 5 + 8 + 2 + 8 + 5 + 2, 5 + 3 + 2 + 8 + 8 + 4, and 4 + 18 + 3 + 3 + 2. Each totals 30 minutes. Fifteen simultaneous pairs take 90 seconds per round. Removing two optional rounds saves three minutes on teaching days. The home totals are 19, 20, 20, 22 and 27 minutes.
- The four teaching days have visible retrieval at `d062:36–38`, `d063:36–38`, `d064:36–38` and `d065:37–39`. The Together checks at `d062:50`, `d063:52`, `d064:57` and `d065:51` each use `Show: cards`, name what the teacher scans and give a response to widespread misses. The solo blocks name exit-selected groups. Day 66 uses the Check engine's exemptions in `ENGINES.md:107`.
- Checked the day 61 return against `d061.md:102` and `handbacks.csv:278–288`. Checked the day 62 through 66 returns and retries against rows 289–320. The remaining day 67 and 68 obligations are recorded. Those receiving pages are unwritten, so actual pickup cannot yet be verified. Their lesson-check NOTEs were not treated as failures.
- Checked the paper-only emergency practice, seated offer responses, fictional scenarios, private self-checks, disclosure instructions, bilingual family task, hazard exclusions and script withdrawal. The external factual checks and links are in the section report. The timing judgments are desk calculations. No prior review, rendered build or classroom observation was used.

**Scored-question trace**

The following checks compare each ask with its teaching and with the material available when the child answers. The protected question sequence matters particularly for items 3–4, 5–6, 9–10 and the two-part exits.

| Item | Teaching line | Where I looked for the answer and result |
|---|---|---|
| X62 | `d062.md:42–50` | `walk.md:13–17`, `steps.md:13–21`, `concert.md:13–17`, `key-scenes.md:19`. Practice is put away. The directory identifies available people without selecting the listener. |
| X63 | `d063.md:42–56` | `phone.md:13–27`, `play.md:13–15`, `field.md:13`, `key-scenes.md:25`. The ticket supplies the event and place, with a blank number display. The classroom teaches the emergency decision. The home gap is reported above. |
| X64a | `d064.md:49,61–65` | `trip.md:17`, `match.md:13–21`, `party.md:13–17`, `key-scenes.md:31`. The moving-pot case supplies no advice. |
| X64b | `d064.md:49,61–65` | `party.md:13–17`, `key-scenes.md:33`. The child supplies the heat or burn link after the first mark is secured. |
| X65a | `d065.md:43–57` | `offers.md:13–21`, `lines.md:13–19`, `bus.md:13–17`, `key-scenes.md:55`. Practice lines are withdrawn. The bus scene does not supply the sequence. |
| X65b | `d065.md:43–45` | `bus.md:15–17`, `key-scenes.md:57`, `d065.md:67,95`. The leaving cue follows the secured response. A reason already given is credited. |
| E1 | `d062.md:42–58` | `directory.md:13`, `help.md:13`, `key-check.md:23`. Roles are supplied, suitability is the child's decision. |
| E2 | `d062.md:42–58`, `d063.md:36–38` | `directory.md:15`, `help.md:15`, `key-check.md:25`. The child must combine availability and job fit. |
| E3 | `d063.md:42–44,56` | `help.md:17`, `key-check.md:27`, `d066.md:52–55`. The nearby adult is visible. The first action is secured before the message prompt. |
| E4 | `d062.md:38,44,48`, `d063.md:42` | `help.md:19`, `key-check.md:29`. The injury is repeated, but the child must signal the need for help. |
| E5 | `d063.md:44–46` | `help.md:21`, `key-check.md:31`. Neither the emergency number nor a completed call is supplied. |
| E6 | `d063.md:46,50–56,64` | `help.md:23`, `key-check.md:33`. Giving the event and location is the communication skill. The two-part location preparation is noted in the section report. |
| E7 | `d064.md:45,61` | `protect.md:13`, `key-check.md:39`. Swimming ability and the absent watcher are given. The reason is withheld. |
| E8 | `d064.md:46,61` | `protect.md:15`, `key-check.md:41`. No answer about falling or head protection is printed. |
| E9 | `d065.md:43–57` | `protect.md:17–19`, `key-check.md:43`. The routes are alternatives. No refusal or report is supplied. |
| E10 | `d065.md:45` | `protect.md:21`, `key-check.md:45`. The pressure claim is repeated without the correction. |
| E11a | `d064.md:49,61–65` | `protect.md:23`, `key-check.md:47`. The grass is a possible setting. The later reason determines the single valuing judgment. |
| E11b | `d064.md:49,95`, `d065.md:39` | `key-check.md:49`, `d066.md:65,112`. The mark is covered before the reason. The key scores the combined link once. |
| E12 | `d064.md:47` | `reasons.md:13`, `key-scenes.md:39`. The picture does not supply the harm avoided. The home omission is reported above. |
| E13 | `d064.md:48` | `reasons.md:15`, `key-scenes.md:41`. The prompt names actions but asks for their effect. The home omission is reported above. |
| E14 | `d064.md:49` | `reasons.md:17`, `key-scenes.md:43`. The child supplies the burn risk. |
| E15 | `d064.md:50` | `reasons.md:19`, `key-scenes.md:45`. The bottle and table do not supply the illness consequence. |
| E16 | `d064.md:51` | `reasons.md:21`, `key-scenes.md:47`. The child must connect swallowing cleaner to illness. |
| E17 | `d064.md:44,57` | `reasons.md:23`, `key-scenes.md:49`. The short ride is given. Crash protection is withheld. |
| X66 and alternate retries | `d062.md:42`, `d063.md:42–46`, `d066.md:75–81` | `market.md:13–17`, `key-check.md:53–55`, `d066.md:85`, `items.csv:663,687–690`. The location retry requires the changed stall. The C branch repeats its complete modeled answer, as reported above. |

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:health-grades-k-to-2:62": {"courses/health-grades-k-to-2/u13-1/d062.md": "7715721bc2fcde99"}, "day:health-grades-k-to-2:63": {"courses/health-grades-k-to-2/u13-1/d063.md": "466ca49e2250f674"}, "day:health-grades-k-to-2:64": {"courses/health-grades-k-to-2/u13-1/d064.md": "b2c6c0af0744ce85"}, "day:health-grades-k-to-2:65": {"courses/health-grades-k-to-2/u13-1/d065.md": "ade862c82f0a37ce"}, "day:health-grades-k-to-2:66": {"courses/health-grades-k-to-2/u13-1/d066.md": "04b95477ceb3016a"}} -->
