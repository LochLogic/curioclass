STATUS: FAIL
Line: days social-and-emotional-learning-grades-k-to-2 140-142

## Reader: clock (its own verdict: pass)

I read days 140, 141 and 142 in full and walked their classroom and home schedules, including the alternatives in Print. The ordinary classroom totals are 20 minutes each. Each ordinary short route saves two minutes. Both weekly versions of 140 and the version of 142 absorbing day 141 fit 20 minutes. The following points would make the directions easier for one adult to execute consistently. None establishes a mandatory overrun or an unoccupied interval of two minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d140.md:23 | SOFT | timing | Weekly preparation assigns 3 minutes to copying cards and endings, 2 to cutting, 3 to placement and 2 to folding, totaling all 10 minutes. The 30 numbered X142 half slips also need copying and cutting. These can share the existing print and cutting runs, but the instructions do not say so. | Include the 15 two-up X142 sheets in the three-minute copying run and their stack cut in the two-minute cutting run. Specify that the numbered slip backs are prepared in that run. Use the equivalent X140 arrangement on the ordinary route. |
| d140.md:23,38; d141.md:22,37; d142.md:23,38 | SOFT | other | The print directions and `handbacks.csv` identify the private returns, but the materials lists and the corresponding `materials.csv` entries do not identify their reuse on the receiving days. These include Sal and Ren, weekly Min, the puppet line and the microphone route. The papers exist and are expressly prefiled, so the return remains runnable. | Add the returned work to the individual materials lists and the desk-kit inventory as specified below. Keep the marked originals in the numbered folders. Do not print fresh replacements for feedback. |
| d141.md:37 | SOFT | timing | The first two minutes use 30 seconds for opening, asking and forming the gesture, then 30 × 3 = 90 seconds for the scan. That leaves no separate walking time to see behind 30 privacy screens. The check is possible with the folders facing the teacher and a planned viewing position. | Set the folders open toward the teacher before class. State that children hold the gesture above the teacher-facing edge while keeping it screened from neighbors. Scan in seating order and keep the endings covered until the scan finishes. |
| d142.md:62; moments.md:7,11 | SOFT | other | The second repair calls for a pictured elbow bump. The supplied moments page identifies and depicts the shoulder bump. The day allows a missing picture to be sketched, but the 30-second uncued retry leaves no useful time to create it then. | Add an elbow-bump view to the moments master and its teacher note, or explicitly prepare that sketch before class alongside the shoulder view. Keep the two pictures distinct and use the elbow view only for the retry. |

Counts: 0 FIRM, 4 SOFT

- Day 140: 0 FIRM, 2 SOFT, including the shared inventory finding.
- Day 141: 0 FIRM, 1 SOFT, plus the shared inventory finding counted on 140.
- Day 142: 0 FIRM, 1 SOFT, plus the shared inventory finding counted on 140.
- The two-step scan and weekly follow-up findings are counted once in the section report.

Data fixes for the lead:

- `materials.csv:625`, `Steady me desk kit`, append to `note` that numbered folders hold the marked X139 slip and Ren drawing on 140, X137 instead on weekly 140, X140 on 141 or on 142 when 141 is omitted, and X141 on ordinary 142.
- `materials.csv:648,650-652`, extend `used_days` for View X137 to `137 140`, View X139 to `139 140`, View X140 to `140 141 142`, and View X141 to `141 142`. Identify later uses as private returns subject to the applicable calendar.
- `days.csv:141-143`, append the applicable returned papers to `supplies` and match the day headers. Identify Ren's drawing as the completed day 139 student page.
- If adding the elbow view, update `materials.csv:641` and `sources.csv:513` to name the additional repair picture.

For the layer above: none.

Checked / not checked:

- **140:** Full path 4 + 5 + 3 + 2 + 3 + 3 = 20 minutes. Short path drops the two-minute replay. The ordinary bridge uses 10 + 2 + 2 + 3 + 3 = 20. Weekly without the bridge uses 4 + 1 + 3 + 5 + 3 + 4 = 20. Weekly with the bridge uses 10 + 1 + 2 + 3 + 4 = 20.
- **141:** Full path 5 + 3 + 5 + 1 + 3 + 3 = 20 minutes. Short path replaces six partner minutes with two rounds of 15 + 45 + 45 + 15 = 120 seconds each. The puppet repair and microphone exit remain.
- **142:** Full path 5 + 2 + 1 + 4 + 4 + 4 = 20 minutes. Short unaided turns take 15 + 45 + 15 + 45 = 120 seconds. With 141 omitted, the opening, roomy wait, spill check, combined turns, fold and exit take 5 + 2 + 3 + 2 + 4 + 4 = 20 minutes.
- Checked the larger and smaller error groups, the whole-class retry above ten misses, the separate first solo minute, the activity of children outside each group, the six rotating observations, and the table-pile collection arrangements.
- Checked marking at 30 × 20 seconds = 10 minutes per exit, plus 30 × 10 seconds = 5 minutes for the spill folds. Private clarification adds 45 seconds per unclear response at the separate supervised work period.
- Home paths total 17, 18 and 18 minutes respectively. Day 140 with the additional home bridge takes 27 minutes, within the course's 15-to-30-minute home allowance.
- Checked the physical masters and listed supplies, including the figure, talk card, calm card, endings, moments, folds, exit views, record and log. No actual printing, classroom trial, mechanical report or independent key review was performed. No outside source or memory-based factual claim was needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read all three days in order and worked through all 17 practice and exit item rows, the additional spoken tasks, the home versions and the alternate schedules. I checked what students encounter before answering against the keys and earlier teaching. The three daily exits pass. The weekly kite retry and the spill drawing require more than their directions ask children to provide. Day 141 has no independent question fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d140.md:95, opener.md:36, items.csv:820 | FIRM | key | `s14-P140-6` asks what the child could do to avoid trouble another choice might cause. “Ask a grown-up for help” answers that question. The key additionally requires the child to identify a specific consequence of a different choice. The instruction to check for that consequence is teacher-only. Unlike the marble exit at line 68, the retry never tells the child to include it. This breaks `lessons.txt:56,63`. | Change the stem to “A kite catches in a tree. What could the child do? Show what trouble a different choice could cause.” Keep the existing requirement and accept any fitting contrast. |
| d142.md:64,107–109, opener.md:30, items.csv:805 | FIRM | key | `s14-P142-3` directs the child to draw the ending the character chooses. Its key requires a constructive response and explicitly rejects walking away without warning anyone. A child can draw exactly that choice and its contrasting outcome on the reverse, following both printed directions. The weekly version presents the spill for the first time without qualifying which ending belongs on the front. This breaks `lessons.txt:56,63` and leaves the section's look-for at `u14-2.md:118` unstated. | Change the front prompt to “Draw what the character could do to help with the spill.” Use “Draw what could happen if the character made a different choice” on the back. Repeat both prompts in the weekly opener. Keep credit for any workable response and a concrete alternative consequence. |
| d140.md:80 | SOFT | content | The home return asks for Ren's thought and move. Its no-papers alternative supplies Sal's situation alone. A family that skipped day 139 has no dance scene from which to reconstruct Ren's response. | Add “Ren watches from the edge at a first dance meeting. What might Ren think and do next?” Accept a linked thought and move as in `s14-P139-4`. |
| d142.md:44, items.csv:804, wrongs.csv:963 | SOFT | key | “Where could the spill affect the next move?” is broader than the intended picture-location check. The key wants the wet patch specifically and rejects pointing to the cup. A child may interpret the question as asking where the character should act next. | Ask “Where is the spilled drink on the floor?” Keep the wet-patch look-for and the existing picture. |

Counts: 2 FIRM, 2 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 140 | 1 | 1 |
| 141 | 0 | 0 |
| 142 | 1 | 1 |

The two faults originating in the section plan are counted there only.

Data fixes for the lead:

- `items.csv`, `s14-P140-6`, change `stem` to “A kite catches in a tree. What could the child do? Show what trouble a different choice could cause.” Raise `version` from 1 to 2.
- `items.csv`, `s14-P142-3`, change `stem` to “Draw what the character could do to help with the spill.” Raise `version` from 1 to 2.
- `items.csv`, `s14-P142-4`, change `stem` to “Draw what could happen if the character made a different choice.” Raise `version` from 1 to 2.
- For the optional wording improvement, `items.csv`, `s14-P142-2`, change `stem` to “Where is the spilled drink on the floor?” Raise `version` from 1 to 2 and align `u14-2.md:102`.
- Preserve the item IDs, existing answer criteria and wrong-answer classifications. Update the corresponding day versions when implementing the changes.

For the layer above: none.

Checked / not checked:

- **Day 140.** The pause, tool and considerate reply have antecedents at `d073.md:39–57` and `d065.md:39–49`. The choice and consequence work at `d140.md:44–56` teaches the marble exit. The occupied-chair picture supplies the problem without supplying the puppet's response.
- **Day 141.** The prior game consequence at `d140.md:52–56` supports retrieval. The desk and partner work at `d141.md:43–57` teaches reconsidering a tool when space changes. The microphone exit supplies a fresh constraint. Its key accepts a fitting alternative tool and requires no repair of the microphone.
- **Day 142.** The earlier calm-plan work and `d142.md:38–56` support the bump and spill questions. The consequence work at `d140.md:52–56` and `d142.md:56–64` supports the sticker advice. The exit explicitly calls for the alternative's cost before asking for advice. Neither the sticker drawing nor the other student materials supplies that answer.
- Checked the student-facing text, home directions, picture code, earlier stories, original-source records, keys and wrong answers. No external factual claims required web verification. No finding rests on memory.
- Mechanical checks, timings, handoffs and rendered-page inspection were outside this assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 140, 141 and 142 in full and in order, including their print directions, student pages, home versions, shortened lessons and alternative calendars. I traced the incoming papers from days 137 and 139 and the outgoing promises through days 143, 146 and 147. The regular handbacks have named receiving slots. The weekly route loses its explicit receiving instructions, two prescribed error contrasts change in delivery, and all three student pages omit promised sentence frames. Three FIRM findings remain, counted once each where the pattern starts.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d140.md:23,95`, `opener.md:36`, `u14-3/d143.md:22,37`, `u14-3/d146.md:17-21` | FIRM | handoff | `u14-2.md:114` and `handbacks.csv:145` promise that weekly pupils privately add the missing alternative cost to their advice during minute one of combined 143/144. Day 143's weekly instructions allocate four minutes to Cal and its ordinary opening only traces the unused move and defers repairs to 147. That calendar has no separate 147. The promised post-marking kite retry is also absent from day 146's weekly directions and materials. The sending page and filed opener give the instructions, but neither receiving page carries the weekly action explicitly. | On weekly 143 replace the first of the four opening minutes with return of the prefiled weekly 140 fold and advice, use of the picture cue and addition of the missing cost. Keep the other three minutes for Cal. Record open costs separately. On weekly 146 name the filed *Steady me* follow-up and direct the teacher, after marking and apart from the observation retry, to give each outstanding cost its guided comparison minute, private `s14-P140-6` minute and another guided minute if missed. Check before discarding the entry. Preserve the separate B/H follow-up. |
| `d140.md:91,101-107`, `d141.md:90,100-108`, `d142.md:91,101-111` | FIRM | lost | `LESSON-DAY.md:207-208` requires a frame under Words and supports to appear on the student page too. `u14-2.md:118` specifies the practice frames. The three teacher pages supply them, but none of the student sides does. The student-page generator uses the written sides directly (`scripts/lesson.py:2526-2536`). | Add a clearly marked practice-only block to each student side. On 140 print “Here ___ can ___.” and “Try ___.” On 141 print “First ___ stops. Here ___ can ___.” and “Try ___.” On 142 print “Doing ___ might cost ___.” Read aloud, cover before unaided work and keep the frames away from the exits. |
| `d141.md:39`, `d142.md:38,62` | FIRM | handoff | The error contrasts promised in `u14-2.md:38-40` are not all delivered. For E, day 141 changes the corrected move to resetting, losing the planned comparison of the **same request for another game** with and without an alternative cost (`errors.csv:172`). For I, day 142 points to possible tools but never supplies the promised contrast of still hands alone with still hands followed by a request for a break. The error-specific examples are particularly important when the smaller group receives only the picture-supported first solo minute. | On 141 use the two exact E statements from `u14-2.md:38`, then trace reset and search as planned. On 142 explicitly demonstrate still hands alone beside still hands followed by asking for a break for I, and the immediate test reach beside resting hands and counting five for D. Use the matching contrast in whichever slot each group receives, then remove the cue for the existing retry. |
| `d140.md:76-80` | SOFT | handoff | The home return asks for both Sal's and Ren's links. Its no-paper fallback supplies Sal's story alone. A family skipping 139 has no supplied Ren example for that instruction. | Add “Ren thinks, ‘I can follow that step,’ and tries it at dance.” Or specify that without the papers the family traces Sal alone before Tia. |
| `d141.md:75-80` | SOFT | other | The home practice names a pictured bump, but the home preparation list omits that picture. A parent can narrate the moment, so the rehearsal remains possible. | Add “Sketch a shoulder bump in line” to Swap and keep the contact entirely on paper. |

Counts: 3 FIRM, 2 SOFT

- Day 140: 2 FIRM, 1 SOFT.
- Day 141: 1 FIRM, 1 SOFT.
- Day 142: 0 additional FIRM, 0 SOFT. The repeated frame and error-contrast findings include this day.

Data fixes for the lead:

- `handbacks.csv:145` already names the correct weekly return minute and later retry. In its note identify the weekly papers explicitly as the advice and fold made on combined day 140, retaining the ordinary 142-to-143 route.
- `materials.csv:627`, *Steady me*, change `used_days` from `140 141 142` to `140 141 142 143 146` and specify that the last two uses are the filed weekly follow-up.
- `days.csv:144,147`, days 143 and 146, add `Steady me` to `supplies` and `courses/social-and-emotional-learning-grades-k-to-2/u14-2/opener.md` to `leans_on`. Mirror those additions in the receiving day headers.
- Keep the existing item IDs, answers, error letters and ordinary handback minutes.

For the layer above: none

Checked / not checked:

- Checked every planned part, goal, role order, `Show:`, `drop_first`, look-back, exit and named practice reference against the three day files. Their ordinary part-minute sequences match `days.csv:141-143`.
- Checked the one-minute Sal and Ren return on 140, weekly Min retry, five-minute E return on 141 or its substitute on 142, separate D/I slots on 142, and ordinary fold and advice return on 143.
- Checked the day 147 choice-group contrasts, fresh elevator and stamp retries, and supervised follow-up for unresolved steps. The D/I split and the E repair have receiving opportunities on the ordinary calendar.
- Checked the home exits, alternative-room directions, bridge, shortened lessons, omitted-141 route and weekly route. All three ordinary home versions retain their respective exit item.
- Both verbose day-shape reports had no finding for 140-142 or section 14.2. The nonprinting lesson check and targeted course check reported zero failures for all three days and eight pieces. The fallback frame check reported zero failures.
- The original lesson check stopped because the sandbox had no usable temporary directory. The nonprinting repository-wide rerun exited 1 outside the filtered scope. Printed fit was not checked.
- No independent timing audit or blind key solve was performed. No outside research was required for this handoff read. No finding relies on recalled project history.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:140": {"courses/social-and-emotional-learning-grades-k-to-2/u14-2/d140.md": "e1e4c74067c7774a"}, "day:social-and-emotional-learning-grades-k-to-2:141": {"courses/social-and-emotional-learning-grades-k-to-2/u14-2/d141.md": "dba94bd6095a7740"}, "day:social-and-emotional-learning-grades-k-to-2:142": {"courses/social-and-emotional-learning-grades-k-to-2/u14-2/d142.md": "d5c033df8004f528"}} -->
