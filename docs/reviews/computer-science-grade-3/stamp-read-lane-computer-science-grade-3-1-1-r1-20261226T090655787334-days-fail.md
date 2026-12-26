STATUS: FAIL  
Line: days computer-science-grade-3 1-6

I read days 1 through 6 in full and in order, including teacher, student and home directions, and checked all 59 referenced item rows and their corresponding wrong answers. Every standard-length day totals 40 minutes. The daily responses and assessment generally follow the unit's intended progression, and the lettered repairs are routed coherently. Three additional FIRM findings remain on the day pages. Findings originating in the section plan and pieces are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d002.md:11,59–65,90` | FIRM | mechanical | The supplementary read-only Kit 21 check returned `FAIL computer-science-grade-3 day 2: drop_first "Partners" holds 3 of 40 minutes; it needs at least 10%`. Three minutes is 7.5%. The minimum is four minutes. | Give Teach three minutes and Partners four, with two two-minute turns. Keep the four-minute Warm-up, ten-minute Together, ten-minute On your own, five-minute exit and four-minute close. The total remains 4+3+10+10+4+5+4=40. Update the section block and `days.csv` together. |
| `d005.md:49–51`; `sort-key.md:7` | FIRM | key | The printed piece note tells the teacher to hold the sort key until **all** work is complete. The day allows finished students to receive it while others are still writing. These are incompatible directions for the same sitting. `opener.md:18` also requires withholding the key until work is complete. | Make the entire class finish before any key is distributed. If anyone still needs writing time, use Share for completion and omit the key comparison. Reserve the key until any private continuation is complete. Apply the same condition to the section's day 5 Share directions. |
| `d006.md:41–43,74` | FIRM | engine | The ordinary sort requires each child to hold up a station panel. On the letter-paper and no-copy paths, the stations are on the board and children receive response sheets or scrap. The step requiring everyone to show a station panel has no supplied panel on those paths. This loses the Respond engine's checked sort under `ENGINES.md:53,108`. | On the board-based paths, number the four stations. Say “Show: fingers. Hold up the number of the station that fits.” Scan every child, repeat the matching demonstration if many miss, and have everyone choose again before repair. |
| `d001.md:43–47`; `d005.md:41–43`; `d006.md:62–64` | SOFT | ladder | The instruction-to-output relationship is taught, but the controls Mute and Undo first appear in the fresh cases. Their meanings have to be understood to predict the particular result. The keys appropriately call for a language check, and the controls are ordinary words, so this is a vocabulary vulnerability rather than a demonstrated absence of the underlying computing skill. | Before assessment, establish the ordinary meanings of mute and undo through unrelated oral examples. Keep the player shutdown, drawing stripe and their results reserved. Add the two control words to the language-check directions without supplying the assessed traces. |
| `d002.md:23,102–106`; `d003.md:22,107–111` | SOFT | other | Both headers say `credit: ours` while the teacher credits and `days.csv` describe use of the archived base. The credit identifies lesson titles but omits the curriculum's name. `frame.md:61–76` and `scope-and-sequence.md:185–189` identify the source and the limited basis for adaptation. | Name the archived Teach Computing Curriculum once in each teacher credit, retaining the relevant year and lesson numbers, original-material statement and license qualification. Have the lead resolve the header convention for this base as described below. |
| `d004.md:111` | SOFT | content | The three source lines identify publishers and dates but omit the date opened, required by `frame.md:93–95`. The source ledger already records December 25, 2026. The factual claims themselves have support. | Add “Sources checked December 25, 2026” to the teacher source paragraph, retaining the distinction between documented facts and invented conditions. Confirm the precise military release separately. |
| `d006.md:41–43` | SOFT | one-adult | The five-minute return and sort also mentions recording original results but does not say when that recording finishes. Five items for 30 students means 150 entries. Even two seconds per entry uses all 300 seconds before the handout, feedback reading, folding and checked sort. The wording permits later recording, so the part need not fail. | Explicitly defer entry of the original results until after class, once feedback has been returned. Keep the five classroom minutes for feedback, material distribution and the checked sort. State the additional recording allowance separately from fresh marking. |

**Counts:** 3 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 0 | 1 |
| 2 | 1 | 1 |
| 3 | 0 | 0 |
| 4 | 0 | 1 |
| 5 | 1 | 0 |
| 6 | 1 | 1 |
| **Total** | **3** | **4** |

The shared control-vocabulary finding is counted on day 1, and the shared credit finding on day 2.

**Data fixes for the lead:** In `days.csv:3`, replace `check_min` with `Warm-up 4; Teach 3; Together 10; On your own 10; Partners 4; Exit ticket 5; Clean-up 4`. Retain the goal, standards, assessment evidence and the two-minute minimum for partner explanations when writing time is extended. No item ID or scoring criterion needs to change for the day-specific FIRMs.

**For the layer above:** Match `u01-1.md:167,170` to the revised day 2 timing and `u01-1.md:252` to the common key-release condition. Resolve the archived-base credit convention centrally. `LESSON-DAY.md:298–312` and `scripts/lesson.py:727–743` accept a limited set of adaptation licenses in the header, while `frame.md:61–76` specifies this archived base under Open Government Licence v3.0 with exceptions. State the permitted header and credit for original tasks informed by these overviews without mislabeling the license.

**Checked / not checked:**

- `dayshape.py shape` confirmed the 40-minute explicit and Respond floors of ten independent minutes. Both verbose reports found zero relevant engine lines. The only plan finding was day 23, outside the read. `frame.py check` returned zero failures.
- The requested filtered `lesson.py check` stopped at temporary-file creation. With printing disabled it reported zero failures on all six days. Direct read-only `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` checks also returned no failures. The repository-wide rerun had not completed at the last check. Physical print fit remains unchecked. The supplementary `kit21.py check` returned the day 2 failure above.
- All 59 item IDs used by the pages matched their day rows. The 14 assessment, exit and fresh stems matched the section wording. All six sets of timed headings matched their section blocks.
- The disclosure wording is present on all six teacher pages and agrees with `docs/courses/health/APPROACH.md:80–83`. The invented cases, adult-only search, device handling and private-response options avoid asking for personal information.
- Day 7's file is not yet written. Its section plan, `u02-1.md:15,104`, explicitly accepts the day 6 retries, consistent with `handbacks.csv:9`. Delivery on the eventual day page remains unverified.

**Engine and timing review**

| Day | Evidence and timing |
|---|---|
| 1 | `d001.md:35–73`. The one-minute hook leaves three minutes for visible retrieval. The class uses 15 simultaneous pairs. Two one-minute partner leads plus eight trial minutes fill Together. Eight stations accommodate eight pairs and then seven in two four-minute rotations. The checked trace needs to be inside that time. Ten minutes are assigned to independent work. The opening reversal identifies the first group. The exit precedes the four-minute close. Total 4+4+10+10+4+4=40. |
| 2 | `d002.md:35–69`. One minute for return and three for retrieval. Six simultaneous chains require 5×45+75=300 seconds. The two-minute scan and three-minute search make ten minutes. Two minutes provide four seconds per sketch if checked serially. The Replay repair and reply take five minutes each, independently. Total 4+4+10+10+3+5+4=40. The first-cut failure and section-level relay discrepancy remain. |
| 3 | `d003.md:34–74`. Retrieval and return occupy 1+3+1 minutes. The D/E repair uses one integrated trace, leaving three independent minutes. F leaves four. The final profile adds three. A student receiving both repairs therefore gets 3+4+3=10 independent minutes. Total 5+5+8+13+4+5=40. |
| 4 | `d004.md:34–74`. The game and connection retrieval is visible. Two 90-second partner turns and two minutes checking make five. A child receiving both G and H demonstrations still has 4+4+2=10 independent minutes. The exit uses 5+1+5=11, preserving original evidence before improvement. Total 3+5+5+12+4+11=40. |
| 5 | `d005.md:35–59`. Check is exempt from ordinary I1, I2 and a separate scored exit under `ENGINES.md:107`. The private signal is consistent with the unit. Reading is included in 5+5+7+4+4=25 working minutes. Total 5+25+5+2+3=40. The key-release conflict remains. |
| 6 | `d006.md:35–70`. Anonymous retrieval precedes receipt and sorting. The four stations occupy 5+4×2=13 minutes, with the teacher assigned to the largest group. The extra paired test adds four. Fresh prompts receive 3+3+2+2+2=12 minutes, including reading. Every student has assigned retry or alternative work and a closing flag. Total 3+5+13+4+12+3=40. The other-room sort needs the replacement response method above. |

The four daily marking estimates each equal 30×16=480 seconds, or eight minutes. The assessment estimate equals 30×90=2,700 seconds, or 45 minutes. Fresh marking equals 30×60=1,800 seconds, or 30 minutes. These estimates have not been classroom-tested. Home blocks total 36, 35, 35, 36, 40 and 40 minutes respectively.

**Question-by-question teaching and answer check**

| Item | Where taught | Where checked for the answer |
|---|---|---|
| `s01-X1` | `d001.md:43–61`, physical parts, app instructions and the MINT trace. | `click.md:20–42`, student frames and `writing.md:10–14`. The exit supplies the visible change. The child must explain the intervening instruction. |
| `s01-X2` | `d002.md:41–61`, linked networks, router, search versus contact and reply. | `relay.md:12–52`, class model and `museum.md:10–16`. The museum card supplies endpoints and field labels. The child supplies the helper, network meaning and communication purpose. |
| `s01-X3` | `d003.md:42–70`, public reach, combined clues, protection of others and retention of safe news. | `profile.md:10–56` and `puppet.md:10–16`. The child must choose what remains in the notice and picture. No completed safe notice is supplied. |
| `s01-X4` | `d004.md:40–66`, benefit, possible harm, sharing control and protective responses. | `views.md:16–41` and `hike.md:10–20`. The new conditions are given. The rule and consequence are not supplied. The risk signal follows the original response. |
| `s01-E1` | `d001.md:43–61`, `d002.md:37,55`, classification, browser purpose and software-mediated output. | `check.md:12–16`, `d005.md:104–116`, `sort-key.md:7–13`. The causal explanation remains to be supplied. The sort key requires the release correction. See the control-vocabulary finding. |
| `s01-E2` | `d002.md:41–61`, network path and different uses of connected devices. | `check.md:18–22`, `d005.md:118–130`. The tablet, box, cloud, phone and requested purposes are given. Their meanings, arrows and appropriate actions remain for the student. |
| `s01-E3` | `d003.md:42–70`, `d004.md:56–58`, public audience and identifying combinations. | `check.md:24–30`, `d005.md:134–148`. The name and street clues are present as evidence. Their combined significance, revision and possible readers are not answered. |
| `s01-E4` | `d003.md:42–46`, `d004.md:40–44,62–66`, privacy and weighing help against risk. | `check.md:32–38`, `d005.md:150–156`. Camera capabilities are stated. The family benefit and plausible harm require inference. |
| `s01-E5` | `d004.md:42–50,58–62`, moving from an individual effect to a community effect. | `check.md:40–44`, `d005.md:158–164`. Stale times are a given condition. The individual gain and community consequence remain open. |
| `s01-P1` | `d001.md:43–61`, `d006.md:47–49`, device classification and the missing instruction. | `stations.md:12–18`, `fresh.md:12–16`, `d006.md:115–127`. The worked link is withdrawn. The new stripe reversal is not shown. See the control-vocabulary finding. |
| `s01-P2` | `d002.md:41–61`, `d006.md:50`, network joining and lookup versus contact. | `stations.md:20–28`, `fresh.md:18–22`, `d006.md:129–139`. The repair model is withdrawn. The show-time lookup, reply and connections remain for the student. |
| `s01-P3` | `d003.md:42–70`, `d004.md:56–58`, `d006.md:51`, clue masking and audience. | `stations.md:30–36`, `fresh.md:24–30`, `d006.md:143–157`. The caption supplies the identifying inferences. FIRM counted in the section report. |
| `s01-P4` | `d004.md:40–44,62–66`, `d006.md:52`, pairing a useful feature with a plausible risk. | `stations.md:38–44`, `fresh.md:32–36`, `d006.md:159–163`. Repeated dispensing is described. The benefit and consequence require reasoning. |
| `s01-P5` | `d004.md:42–50`, `d006.md:52`, `stations.md:38–44`, wider consequences of old information. | `fresh.md:38–40`, the pool slip stem and `d006.md:62–70,165`. The repair uses parking. The pool decision and town consequence are new. |

The source checks and their limits are recorded in the section report. The computer-use examples, possible consequences and timing judgments are instructional judgments based on the supplied material. No independent classroom observations or empirical error-frequency claims underpin them.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:computer-science-grade-3:1": {"courses/computer-science-grade-3/u01-1/d001.md": "cadb6f3e359aa31b"}, "day:computer-science-grade-3:2": {"courses/computer-science-grade-3/u01-1/d002.md": "4959f16fc9506a7b"}, "day:computer-science-grade-3:3": {"courses/computer-science-grade-3/u01-1/d003.md": "dade25f46dacb1fb"}, "day:computer-science-grade-3:4": {"courses/computer-science-grade-3/u01-1/d004.md": "7b0ef59b6cc1d2fd"}, "day:computer-science-grade-3:5": {"courses/computer-science-grade-3/u01-1/d005.md": "bb4dfb864802ef1d"}, "day:computer-science-grade-3:6": {"courses/computer-science-grade-3/u01-1/d006.md": "e0168d45b1ef905b"}} -->
