STATUS: FAIL
Line: days social-and-emotional-learning-grades-k-to-2 140-142

## Reader: clock (its own verdict: fail)

I read days 140, 141 and 142 in full and followed the teacher, partners, individual children and papers through each version. The section-level timing failures apply to these pages and are counted above. The day pages have an additional timing problem in the first partner block and incomplete preparation for the alternate schedules. The regular private returns and simultaneous paper exits are otherwise workable with preplaced folders and table piles.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d140.md:53-55` | FIRM | timing | The three-minute partner part requires a review of “Ask, then add,” two roles per child and a swap. Four 45-second contributions consume 180 of 180 seconds. Even three seconds for the review and two for the swap make 185 seconds. Dropping the later replay leaves this overrun intact. | Review the talk card before releasing pairs, inside the revised Together block. State that partners change roles on the teacher's signal at 90 seconds, with the incoming speaker using the opening seconds of the next turn to take the card. Preplace both endings. |
| `d140.md:18-22` | FIRM | lost | The weekly directions replace the regular exit with the solo spill and sticker advice. The materials and `leans_on` list supply `View X140` only. `materials.csv:643,653` puts the Spill fold and View X142 on 142 alone. The print instructions still prepare marble slips with space beside the chair. The weekly teacher therefore lacks the required two-sided drawing paper and pictured sticker ticket in the named set. The weekly marking allocation also remains 30 × 20 = 600 seconds, omitting 30 × 10 = 300 seconds for the folds. | Add conditional weekly references to `fold.md` and `view142.md`. On that path substitute 30 numbered, prefolded papers and 30 screened X142 slips for the marble slips. Name the X142 printed question and the two spill prompts. Allow ten minutes to mark advice and five more for the folds, as on 142. Include the weekly return of X137 in the folder instructions. |
| `d142.md:19-23,38,62` | SOFT | lost | The four-meeting reduction calls for the puppet slips and game contrast. The listed supplies still assume yesterday's figure routes. Movable game endings are assigned only to 140 and 141 in `materials.csv:642`. The adult can draw the paths or use the returned slip, so the contrast remains possible. The later instruction to replay yesterday's bump also gives the teacher no specific job with the actual puppet group on this path. | Add a conditional instruction to preplace X140 instead of X141, retain the game endings or draw the two paths, and use the first independent minute to connect the puppet group's alternative move to its cost while the rest start the fold. |
| `d140.md:63; d141.md:61` | SOFT | one-adult | After the one-minute group, the rest of the class receives 120 seconds for a single brief silent plan and move. A child completing that in the ordinary 45-second turn has about 75 seconds left. That is below the two-minute hard-fault threshold, but the pages give a fast finisher little reason to continue. | On 140 have early finishers move the figure through the other ending and trace the lost play time. On 141 have them repeat the plan with less space and select a different fitting tool. Keep both tasks silent and independent. |

**Counts: 2 FIRM, 2 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 140 | 2 | 1 |
| 141 | 0 | 0 |
| 142 | 0 | 1 |

The shared independent-work finding is counted once on 140. The section's five findings are not counted again.

**Data fixes for the lead:** In `materials.csv`, change Spill fold and View X142 `used_days` from `142` to `140 142`, with `140 weekly only` in each note. Change Movable game endings `used_days` from `140 141` to `140 141 142`, with `142 only when day 141 is omitted` in the note. Add the corresponding conditional materials and paths to day 140 and day 142 `supplies` and `leans_on` in `days.csv`. Keep the existing original masters. Record the weekly 15-minute marking exception on day 140.

**For the layer above:** None beyond the section corrections already reported.

**Checked / not checked:**

- **Day 140.** The normal headings total 20 minutes, or 18 without the replay. The prefiled Ren and Sal return can fit its minute. The three-minute Tia review can hold 90 seconds of first checks and 30 of retries. The bridge and weekly exceptions are covered above. The home activities total 17 minutes, or 27 with the additional bridge.
- **Day 141.** The normal headings total 20 minutes, or 18 without the second wait. Three simultaneous coached rounds take 3 × (10 + 45 + 45) = 300 seconds. The private return, figure route, table collection and ten-minute marking allocation are feasible. Home totals 18 minutes.
- **Day 142.** The normal headings total 20 minutes, or 18 without the extra trace. The unaided turns take 30 + 45 + 45 + 30 + 45 + 45 = 240 seconds. The three-minute drawing period, collection minute and 600 + 300 seconds of separate marking fit the regular path. Home totals 18 minutes.
- Checked the existing card, figure, record, log, game endings, scene pictures, fold and three exit views against the materials rows. The pictured bump and spill, seated alternatives, adult-voiced pressure and disclosure instructions present no additional safety finding in this read.
- Did not conduct the other readers' question, key, hand-off or mechanical reviews. No rendered output, prior reviews, history or external sources were consulted. Timing remains untested in a classroom.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

Read days 140 through 142 in order, including the alternate and home instructions, student pages, all 15 item rows and their keys. Checked the earlier teaching and everything available to students before each response. All three exits have taught content and fresh cases. Four practice questions require correction because their keys demand more than children were asked to show or exclude a valid answer.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d140.md:39,79`, `items.csv:795` | FIRM | key | `s14-P140-1` asks “What calm tool could Tia use?” A child answering “Count to five” gives a fitting tool, expressly accepted in `s14.md:38`. The key requires a demonstrated pause **and** tool. The home question is even broader. `lessons.txt:56,60` requires the look-for to match the ask. | Ask “Show Tia's calm plan before she builds again.” Use that wording in the section opening and at home. Keep the pause and fitting tool as the criteria. |
| `d141.md:39,77`, `items.csv:800`, `wrongs.csv:959` | FIRM | key | `s14-P141-1` asks what happens to play. Its key requires showing how **the search** takes play time. “The game has to stop because a piece is missing” is a correct consequence without mentioning a search. The key excludes it, contrary to `lessons.txt:56`. This is separate from giving away the answer before asking, counted in the section report. | Accept any plausible effect of scattering on play, including delay, interruption or inability to continue with missing pieces. Keep searching as an example. Broaden the home expectation accordingly. |
| `d141.md:61,79,104`, `items.csv:802`, `wrongs.csv:961` | FIRM | key | `s14-P141-3` asks how the player could wait when the corner fills. Standing still without a tool is a reasonable way to wait in a crowded space, yet the wrong-answer row explicitly rejects it. The prompt never asks for the calm plan that requires both steps. | Ask “Show the player's calm plan when the corner fills up.” Use the same task at home. Retain the existing pause and fitting-tool criteria. |
| `d142.md:40,78`, `items.csv:803` | FIRM | key | `s14-P142-1` asks “What could the player do after the bump?” A child could correctly suggest making room or checking whether the other player is all right. The key requires a pause followed by a tool, which the question does not request. The home version has the same gap. | Ask “Show the player's calm plan after the bump.” Use that wording in the section opening and at home. Keep the two-step key. |
| `d142.md:62,80,105`, `items.csv:805` | SOFT | key | `s14-P142-3` asks for the ending the character chooses. The key expects a constructive response. The preceding rehearsal establishes the intended task, but the drawing direction leaves that purpose implicit. | Use “Draw what the character chooses to do to help with the spill.” Keep the reverse-side question open to different consequences. |

Counts: 4 FIRM, 1 SOFT

- Day 140: 1 FIRM, 0 SOFT.
- Day 141: 2 FIRM, 0 SOFT.
- Day 142: 1 FIRM, 1 SOFT.
- The day 141 answer giveaway is counted once in the section report.

Data fixes for the lead:

| CSV row | Exact change |
|---|---|
| `items.csv:795`, `s14-P140-1` | Set `stem` to “Show Tia's calm plan before she builds again.” |
| `items.csv:800`, `s14-P141-1` | Set `steps` to “Needed for has it: Show a plausible way scattering the pieces delays, interrupts or prevents play. Accept any fitting consequence.” Keep the existing sample answer. |
| `wrongs.csv:959`, `s14-P141-1` | Set `note` to “Show a plausible way scattering the pieces delays, interrupts or prevents play. Accept any fitting consequence.” |
| `items.csv:802`, `s14-P141-3` | Set `stem` to “Show the player's calm plan when the corner fills up.” |
| `items.csv:803`, `s14-P142-1` | Set `stem` to “Show the player's calm plan after the bump.” |
| `items.csv:805`, `s14-P142-3` | Optional. Set `stem` to “Draw what the character chooses to do to help with the spill.” |

Keep the item IDs and advance the versions of changed items and days under `LESSON-DAY.md:320-321`.

For the layer above: none beyond the section findings already recorded.

Checked / not checked:

- Checked all five day 140 practice rows, three day 141 practice rows, four day 142 practice rows and all three exits. Also checked partner performances, comparisons, retries, independent work, the leave-out bridge and home prompts.
- Checked earlier teaching at `d065.md:33-49`, `d073.md:39-57`, `d108.md:48-50`, `d137.md:38-42` and `d139.md:56-68`.
- `s14-X140` draws on `d140.md:43-55`. The occupied-chair picture and puppet line supply the problem without providing a move or consequence.
- `s14-X141` draws on `d140.md:43` and `d141.md:43-61`. The microphone picture and unmarked figure leave both steps for the child. Any fitting tool earns credit.
- `s14-X142` draws on `d140.md:51-55` and `d142.md:52-62`. Both sticker halves are visible. Neither the picture nor the spoken scene supplies advice or its alternative's cost.
- Checked student-facing pictures, titles, goals, supports, drawing surfaces and source records. The scenes are original and invented. No outside research or memory-based factual judgment was needed.
- Mechanical checks, timing and hand-offs were outside this reader's assignment. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 140, 141 and 142 in full and in order, including their teacher, home, alternate-room and student directions. All three regular days carry their exit items, and the regular next-day paper returns have receiving lines. The day pages lose several specific promises from the section plan, particularly on the bridge and shortened calendars. Findings originating in the section report are counted there only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d140.md:22,18-20 | FIRM | lost | The weekly directions promise the unaided spill and advice ticket from u14-2.md:100. The day lists only View X140, omits the Spill fold and View X142, and supplies no reference to the actual sticker prompt or the spill drawing directions. A teacher preparing the weekly session from this page will prepare the marble ticket. The same omission affects the weekly bridge. | Add a weekly preparation branch naming the Spill fold, View X142 and the numbered sticker ticket instead of the marble ticket. Direct the teacher to the exact spill and advice directions on d142.md:62,66, including the alternative's cost, collection and marking. List the conditional materials and dependencies in the day and ledger. |
| d140.md:86,61-63 | FIRM | lost | The bridge in u14-2.md:66 promises three minutes of uncued work for **Tia and Kit**. The page says to keep both final parts, but the retained On your own part works only with Kit. Tia appears earlier with teaching and support. | In the bridge override, explicitly give the independent turn for Tia's fallen row and Kit's new game ending. Keep the cards hidden and preserve the marble exit. |
| d140.md:55,90; d141.md:51-53,88 | FIRM | lost | Section fields 7 and 8, u14-2.md:104,108, promise listening, asking about the reason and adding an idea in coached practice, including “Try ___.” The pages repeat the reminder but assign no actual question-and-add exchange. The day 141 coach is explicitly silent. The promised frame appears on neither day. | Put the exchange in day 140's coached turn. Have the listener ask why the move fits, then add a different suggestion using “Try ___.” Keep the day 141 silent pointing routine for the three coaching rounds. Print the missing frame in the practice supports. |
| d140.md:90; d141.md:88 | FIRM | lost | U14-2.md:112 promises a demonstration of returning after a rest and a comparison between a break in play and a broken piece. The pages define the word and tell the teacher to review it. Neither page supplies the promised contrast or return demonstration. | During day 140's long-wait model, have the figure request a break, rest and come back. Contrast that pause in play with a broken game piece. Keep the explanation in the opener or the day so the teacher has it. |
| d141.md:37-39,61 | FIRM | handoff | U14-2.md:38 and errors.csv:172 require the E repair to repeat with a **different move**. The page traces the search twice, varying its length. The later group again traces the unused game move without specifying a changed choice. A child can complete this repair without trying the promised second decision. | After the reset/scatter contrast, use the existing group minute for a different choice. For example, Kit could ask to join another game or walk off with the pieces, leaving the next players unable to start. Have the group connect the rejected move to its particular cost. |
| d141.md:35-39 | FIRM | lost | U14-2.md:77 explicitly gives three opening minutes with the card. Frame.md:9 and scope-and-sequence.md:11 require the familiar calm routine alongside retrieval. The printed opening gives a pause and a search for game pieces. The first actual use of the calm-down card is in Together at line 47. | In the three-minute review have everyone pause and perform or direct a familiar tool with the calm-down card before tracing the two endings. Keep the lost-play-time check and the private handback. |
| d142.md:23,38-40,62 | FIRM | handoff | In the four-meetings-short year, u14-2.md:100 sends X140 directly to 142. The print override changes the opening, but the later group still replays the bump, the repair for the omitted X141. The X140 student who still cannot give an alternative's cost receives the wrong small-group task. | On that calendar, replace the first solo minute's bump group with the X140 cost group. Trace the alternative's consequence on a different game move while others begin their folds. Keep the test, bump and wait rehearsal, then withdraw the card for the spill. State the alternate return on d140.md:94 as well. |
| d140.md:75-81; d141.md:73-79; d142.md:74-78 | FIRM | handoff | DEFAULTS.md:13 makes any home day skippable. The home returns require prior work without supplying substitutes. Day 140 assumes Ren's paper, day 141 assumes the puppet line, and day 142 assumes the figure route. The first two days also tell the parent to hide cards without specifying how to obtain or draw the calm card. The home view prints only its own directions, student page and ticket instructions, as `lesson.py:2572-2577` shows. | Give each Return a short substitute when the preceding day was skipped. Supply Sal's wish and changed ending, the marble puppet's choice and alternative, or a figure's pause-and-tool route respectively. On 140 and 141 name the Calm-down step card or have the parent draw the hand, balloon, five dots, stretch and break pictures. Retain all three existing home exit references. |
| d140.md:94; d141.md:92; d142.md:93 | SOFT | handoff | The Tomorrow lines mostly name the papers. LESSON-DAY.md:145-149 also calls for the signs of the errors and what changes next. The receiving pages supply enough information to find the regular repair routes, so the brevity alone does not lose those routes. | Name E on 140 and 142, and D and I separately on 141. State the corresponding next-day teacher move and the route for a continuing miss. |
| d140.md:71 | SOFT | other | U14-2.md:118 says to blank the projector for private work. Day 140 limits projection to volunteer practice but omits the explicit blank-screen instruction present on 141 and 142. The opener already limits projection to practice. | Add “Blank the screen before individual work.” |

Counts: 8 FIRM, 2 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 140 | 5 | 2 |
| 141 | 2 | 0 |
| 142 | 1 | 0 |
| Total | 8 | 2 |

Repeated findings are counted on the first affected day. The home finding covers all three days. The talk and vocabulary findings cover 140 and 141. The Tomorrow finding covers all three.

Data fixes for the lead:

- `days.csv:141` — add the conditional weekly Spill fold and View X142 to `supplies`, and their `u14-2/fold.md` and `u14-2/view142.md` paths to `leans_on`. Keep the ordinary `exit` as `s14-X140`. Name the weekly substitution of `s14-X142` in `note`.
- `materials.csv:643,653` — add 140 to `used_days` for the weekly session and describe the conditional use. Set `made_day` to 140 for the earliest preparation. Keep the regular use on 142.
- `sources.csv:515,525` — add 140 to `days` for the conditional weekly use.
- `handbacks.csv:143` — add the four-meetings-short exception routing X140 to the opening of 142 for one minute and the outstanding cost group to the first minute of On your own. Keep the regular five-minute return on 141.
- Apply the section report's handback corrections once. No changes to the assessed goals, item IDs or keys.

For the layer above: none beyond the section findings already recorded.

Checked / not checked:

- Traced every named part, regular `drop_first`, practice reference and exit from each section day block to its page. The ordinary part orders, minute labels, `Show:` words, material names, school days and day kinds agree.
- Matched the five practice items and exit on 140, three practice items and exit on 141, and four practice items and exit on 142 to their CSV rows. All referenced files exist.
- Traced the day 139 papers into 140, X140 into 141, X141 into 142, and the spill fold and X142 into the first minute of 143. Verified the held-feedback line on 147, its choice-group cases, the private retry, subsequent guided minute and calm-column retention.
- Checked the ordinary home exits, paper alternatives, teacher-held pressure roles, disclosure directions and private response options. No additional unsafe handoff found.
- `dayshape.py shape` identified the 20-minute people-skill engine. Both verbose reports had no finding for these days or their plan.
- The original `lesson.py check` encountered the sandbox's unavailable temporary directory. The browser-disabled filtered rerun reported zero failures on all three days. A separate section-only run of the same check functions completed with zero failures across all eleven files. The repository-wide rerun had not finished when this report was prepared.
- `frame.py check` passed. Browser print sizing was not checked. No outside sources or memory-based factual assertions were needed for this assigned read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:140": {"courses/social-and-emotional-learning-grades-k-to-2/u14-2/d140.md": "f115ec4cfe5ca23e"}, "day:social-and-emotional-learning-grades-k-to-2:141": {"courses/social-and-emotional-learning-grades-k-to-2/u14-2/d141.md": "4eb37494122eff2b"}, "day:social-and-emotional-learning-grades-k-to-2:142": {"courses/social-and-emotional-learning-grades-k-to-2/u14-2/d142.md": "5332064c3188eaef"}} -->
