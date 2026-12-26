STATUS: FAIL
Line: days world-history-i 50-52

I read days 50, 51 and 52 in full and in order, including their teacher, student, home, shorter-day and Tomorrow provisions. I checked their question rows, evidence cards, source pieces, materials, ledger, errors, handbacks and adjacent receiving instructions. All three days have viable classroom engine sequences and protected independent work. Two FIRM findings remain, counting the shared home-material omission once where it starts.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d050.md:72–83`, `d051.md:67–78`, `d052.md:73–84` | FIRM | lost | The home route requires a parent to give the child the slip, but never directs the parent to obtain the separate evidence card. `LESSON-DAY.md:250–256` requires the same lesson to run from the home view. I inspected the generated home and ticket text in memory. `lesson.py:2557–2560` calls for the student page and one ticket, and lines 2709–2710 generate question-only slips. None contains the reserved evidence. A family following those instructions lacks the merchant and farmer case, the Guo and Zhao record, or the four Kamakura notes. Classroom preparation correctly supplies the reverse. | Add an explicit home Swap instruction on each day to print or copy the matching evidence card onto the back of the ticket, or keep that card separately covered and issue it with the ticket. On day 52 retain the separate Exit box as well. Name E50, E51 and E52 on their respective home pages. |
| `d052.md:94–96` | FIRM | handoff | `LESSON-DAY.md:145–149` requires Tomorrow to name the sign of every exit error. `u04-1.md:46–49` and `wrongs.csv:215–218` require AI, P, R and U. Tomorrow mentions authority, outcomes and worship but omits the claim that all statues were Zen. It also chooses one group from the last two piles without directing separate counts. The receiving `d053.md:31,51` has an arts correction but only explicitly applies the threshold to AI. A mixed slip can therefore lose the prescribed R repair. | In Tomorrow, count AI, P, R and U separately, including multiple marks on one slip. Name R as attributing every devotional statue to Zen. Send the four counts with the paired responses. Coordinate `d053.md:31,51` so the five-minute contrast uses the corresponding prompts and threshold for each, including identifying the teacher whose Zen attribution is documented. |
| `d050.md:54–60` | SOFT | timing | The one-minute household check leaves at most 60 ÷ 30 = 2 seconds per student for scanning and correction. A simultaneous indication can fit, but walking to thirty individual pages and correcting responses in that minute is fragile. Both paths have the same pressure. | Have everyone hold up the marked sentence together. Scan by row, then give one whole-class correction if needed. Keep the six-minute caption contrast intact. |
| `d051.md:31–35,104` | SOFT | engine | The opening names a real retrieval question and gives everyone a minute, but the teacher direction does not explicitly require a visible response before supplying the filial-piety reminder. This makes implementation of I1 less reliable. | Have everyone jot the earlier teaching beside P51a, scan the responses, then give the reminder. Use the existing minute. |
| `d051.md:31–33` | SOFT | handoff | Students whose only difficulty was explaining the travel advantage of notes have a comparison activity but no explicit corrective check on that idea. They still have a repair slot, and the defined D and AH repairs are present. | During the coin-and-note comparison, ask those students to mark which payment is easier to carry and explain why. Check that mark before the class moves on. |
| `d052.md:65–67,147–153` | SOFT | timing | E52 has the tightest exit. The evidence and two stems total approximately 68 words. At the unit's planning rate of about one minute per phrase, four compressed phrases take four minutes, leaving one minute for reading, distribution, initialing, folding and collection. A fifth separate phrase would use all five minutes. A compact response can cover the components, so impossibility is not established. | Put the detached boxes inside their matching slips during preparation. Tell students they may combine restored worship, sculptors' work and devotional use in one supported phrase. Preserve separate judgments for every component. |

Counts: 2 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 50 | 1 | 1 |
| 51 | 0 | 2 |
| 52 | 1 | 1 |

The shared home-material finding is counted on day 50 and applies to all three days.

Data fixes for the lead: None required for these FIRMs. `handbacks.csv:136` already sends both E52 responses to day 53. `wrongs.csv:215–218` already supplies all four errors. Retain the detached `s04-X52b` practice row so its question remains on the detachable box and does not also print on the slip.

For the layer above: None beyond the section findings. The unit's day 50 repair allocation is feasible on the full path, and the scope's shorter route permits dropping the second worked example.

Checked / not checked:

- `dayshape.py shape` identifies the sources engine, a 13-minute individual floor and a Together check. Both verbose reports returned no finding for these days.
- The filtered `lesson.py check` and the scoped `lesson_course.py world-history-i 50 52` reported zero failures for the three days and ten pieces. The full check exited 1 outside the filter. The structural frame check passed. Browser-dependent print checks were skipped.
- Teacher prose counts were 865, 734 and 840. The kit 21 allowance of 24 words per minute in `voice.txt:4` and `lesson.py:602–604` permits 1,200 words at 50 minutes. The older 750-word line in DEFAULTS differs. Student-page counts were 272, 219 and 228, below 450. Home counts were 114, 109 and 143, below 170.
- No student is required to report family circumstances, personal resources or belief. The family example is invented. The teacher handles the cuts, and the lessons prohibit devotional enactment. No factual picture contradiction was found.
- No classroom trial, physical print test, timed marking trial or full blind key read was performed.

**Engine and timing checks**

| Day | Full and short paths | Invariants and one-adult operation |
|---|---|---|
| 50 | 10 + 10 + 5 + 7 + 13 + 5 = 50. Removing the second comparison leaves 45. Home 9 + 7 + 6 + 13 + 5 = 40. | I1 at lines 30–34 retrieves the source checks. I2 at 42–46 requires every payment mark and a correction. R1 uses 5 + 1 guided and 4 independent minutes. R2 uses 6 guided and 4 independent. The last 5 independent minutes remain separate, totaling 13. The teacher checks the previous group silently. I4 at 62–66 and 93–95 sends the work to day 51. |
| 51 | 6 + 9 + 7 + 18 + 5 + 5 = 50. Removing Partners leaves 45. Home 5 + 9 + 6 + 13 + 5 = 38. | I1 at 31–35 retrieves filial piety. I2 at 45–49 checks both credits and repairs dating errors. The first 5 independent-block minutes accommodate the earlier group while others annotate. All retain 13 minutes alone. Partners use 1 + 1 + 3 = 5. I4 at 59–61 and 88–90 sends O, J and T to day 52. |
| 52 | 6 + 10 + 6 + 18 + 5 + 5 = 50. Removing Partners leaves 45. Home 5 + 10 + 6 + 13 + 5 = 39. | I1 at 31–35 retrieves continuing rule. Teach uses 4 + 4 + 2 = 10. I2 at 47–51 uses 2 + 2 + 2 = 6, with 120 ÷ 30 = 4 seconds per sheet during the first scan and two minutes for correction. The group uses 5 minutes while others annotate, leaving 13 alone. Partners use 1 + 1 + 1 + 2 = 5. I4 closes with both responses, subject to the handoff finding. |

Preparation runs 5 + 3 = 8, 5 + 3 = 8 and 6 + 3 = 9 minutes. The day 52 extra cut accounts for its additional preparation minute. Ticket sorting is 30 × 20 seconds = 600 seconds, or 10 minutes each day. Day 50 adds another 30 × 20 seconds for the research decisions, giving the disclosed 20 minutes. These are estimates. The classroom tasks do not require the teacher to hear thirty individual oral responses in sequence.

**Exit and check evidence**

| Item | Where taught | Answer exposure and judgment |
|---|---|---|
| `s04-X50a` | `d050.md:42–50,123–125` teaches the payment mechanism and contrast with heavy coins. | Checked `sources-50.md:18`, the student reading, teacher model and `card-50.md:10`. The fresh merchant case asks for the travel consequence. The case does not state that consequence. Practice only. |
| `s04-X50b` | `d050.md:38–40,50,123` teaches preparation, uncertain appointment and the cost of time away from earnings. | The case supplies the farmer's circumstances. Students must connect them to study and appointment. Neither the card nor the question supplies that connection. |
| `s04-X51a` | `d051.md:39,45–49,53,106–108` teaches landscape interpretation, brush writing, credits and dating a later response. | Checked both practice works, the debate note, teacher language and `card-51.md:10`. The card supplies attribution and lifespan. Students must distinguish the later contribution and explain how the two arts express learning. The catalog does not establish an exact inscription year. |
| `s04-X51b` | `d051.md:41,110` teaches exchange, criticism and continuing distinct positions. | The debate note contains the historical substance. Practice readings are closed at line 61, after individual writing and partner work. No immediately supplied or retained same-question answer was found. The transfer weakness is recorded once in the section report. |
| `s04-X52a` | `d052.md:35,39,119–123` teaches authority, retainers and both failed invasions. | Checked the chronology, armor description, teacher explanation, authority question and `card-52.md:10`. The invented clues give observable actions and withdrawals. Students must infer the relationship and both outcomes. The live CSV stem expressly asks for these. |
| `s04-X52b` | `d052.md:41–43,47–57,125–135` teaches restoration, worship, sculptural activity and Zen instructional writing. | Checked the temple accounts, Kencho-ji description, reserved card and detached box. The card gives donations, replacement objects and counsel. Students must explain their uses. The practice texts are put away at line 67. The physical separation of the two responses is explicit. |

The day 49 source handoff is present at `d049.md:53,59,88` and `d050.md:32–34,54–60`. Day 51 returns the three research marks and E50 privately. Day 52 returns E51 and supplies all three registered corrections. Day 53 returns paired E52 responses. Day 56 retains the three East Asian source references. The lesson checks and historical source checks above support the judgments. No factual finding rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-i:50": {"courses/world-history-i/u04-1/d050.md": "e15decc0d2e03cf0"}, "day:world-history-i:51": {"courses/world-history-i/u04-1/d051.md": "76c26c65f65b8e5c"}, "day:world-history-i:52": {"courses/world-history-i/u04-1/d052.md": "be6d2cb866228039"}} -->
