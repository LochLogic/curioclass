STATUS: FAIL
Line: section social-and-emotional-learning-grades-k-to-2 14.3

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 23 supporting pieces, the unit plan, the applicable course rules and the relevant ledger rows. I walked the full, shortened and once-weekly schedules for one adult and 30 children. Two timing faults originate in the section plan. Both affect day 145. The section needs revision before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u14-3.md:126,164 | FIRM | timing | The many-misses branch rechecks all 30 children in 30 seconds. The brief allows three seconds per individual glance. The recheck needs 30 × 3 = 90 seconds. Together therefore needs 50 + 10 + 90 + 30 = 180 seconds in a 120-second block. Weekly, the listening and sequence block needs 20 + 90 + 10 + 90 + 30 = 240 seconds in 180. Both overrun by one minute. The 17- and 18-minute versions retain this branch. | Keep the first 90-second individual scan. After a whole-class replay, have everyone show again and compare with the teacher's indicated event. Individually recheck up to ten remaining uncertain responses in 30 seconds. Preserve the final 30 seconds for comparison and screening. Change the corresponding directions in d145.md:22,45. |
| u14-3.md:130 | FIRM | one-adult | The full and 18-minute routes assign the last 180 seconds to gathering slips, securing pictures and recording cuts. After finishing the decision, students have no named work beyond surrendering their two slips. Even allowing 30 seconds for children to cover and stack them, as the weekly collection on line 166 allows for a page and tent, leaves 180 − 30 = 150 seconds without a student task. The teacher's record keeping cannot occupy the class. | Give children 30 seconds to stack both slips, 60 seconds to sort and return their loose marks and figures, 45 seconds to close and reset their folders and 45 seconds to clear and check their table places. The teacher gathers the covered stacks, secures pictures and logs cuts during those jobs. Specify the shorter cleanup sequence separately on the 17-minute route. Mirror this in d145.md:63,82. |
| u14-3.md:141 | SOFT | timing | The 24 previously observed children repeat a materials check for four minutes. A quick pass through eight spaces at three seconds each, with 20 seconds for locating supplies, turning and resetting, takes 44 seconds. Two passes and a 20-second calm routine occupy 108 of 240 seconds. The spare time is divided between the two observation windows, so a continuous two-minute gap is uncertain. | Give the 24 a paced second task during the final 105 seconds. Have them locate each blank space in reverse order, check the correct side and cover, then verify the separate tent scrap and reset for the first response. Keep all assessment scenes hidden. |
| u14-3.md:157 | SOFT | timing | At the maximum of 30 live disk attempts, 30 × (3 seconds watching + 2 seconds recording) = 150 seconds. The remaining 30 seconds must absorb movement between screened places as well as finishing. There is virtually no margin at one second per change of position. | Seat disk performers in roster order along a clear viewing route. State that the final 30 seconds include movement between places while children keep trying. Use the fourth independent minute for the final position check before covering. |
| u14-3.md:82; opener.md:16 | SOFT | timing | The general preparation allowances obscure the longer setups. Day 143 explicitly requires 3 + 4 + 3 = 10 minutes against the opener's eight. Weekly 146 requires 15 minutes before class and another ten after marking to set out supervised retries. | Give the opener and section preparation paragraph the day-specific totals, including the separate ten-minute preparation period for weekly follow-ups. |
| u14-3.md:160,168–176 | SOFT | one-adult | The separate supervised turns are individually timed, but their combined demand on the same school day is easy to underestimate. Ten additional individual steps require 10 × (60 + 180 + 20 + 60) = 3,200 seconds, or 53 minutes 20 seconds, before further misses and setup. Weekly 146 already has 55 marking minutes. No duration for the outside work periods is specified, so an actual overrun cannot be established. | Specify how children with the same open step share the guided minute and work independently in parallel. Give the teacher a calculation for the remaining individual checks and second misses, with a timetable for the separate supervised periods. Retain the distinct Min, spill and signal routes. |

Counts: 2 FIRM, 4 SOFT

Data fixes for the lead: none. The two FIRM fixes can preserve the existing day and part totals.

For the layer above: none. The unit's day 145 allocation accommodates both corrections.

For the layers below: Carry both day 145 corrections into the day page. Day 144 has an additional individual-check timing fault described in the days report.

Checked / not checked:

- Read the section plan, opener, all supporting pieces, unit plan, relevant frame and scope lines, defaults, engine and lesson rules, and applicable data rows.
- Checked 15 simultaneous pairs, screened observations, hand-backs, repairs, marking, preparation, individual work, cleanup and the once-weekly combinations.
- Ran the read-only course shape query. Mechanical reports and lesson checks were excluded by this reader's narrowed assignment.
- Checked safety within the assigned activities. No separate safety fault found.
- Timing estimates are desk calculations using the brief's rates. No classroom trial or rendered-page inspection was performed. No outside source was required for these calculations.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all 23 accompanying pieces, the unit plan and the relevant course rules and data rows. Two question-design faults need correction before the final read. The day 144 independent puzzle repeats the coached cases, and the day 147 thought-change retry lacks the initial thought needed to judge a change.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u14-3.md:42,157; d147-read-aloud.md:47 | FIRM | key | `s14-X147b` is assigned to children who missed a changed thought, including error H. Nia wants company and sees another pair of boots. Neither the setup nor `retry2.md:11` establishes what she believed before seeing them. Yet `items.csv:773` requires a revised thought, and `errors.csv:175` defines H as repeating the old thought. A child could already expect company before seeing the boots. The teacher cannot establish whether the answer changes that expectation. | Give the initial belief in both setups. “Nia wants company on a walk. She thinks nobody can come. Then she sees another pair of boots. Include a new thought, feeling and move.” Retain the existing question and accept any plausible revision supported by the boots. |
| u14-3.md:113-115; puzzle.md:7,11 | FIRM | content | Both available puzzle cuts are rehearsed with partners before independent work. The optional replay also returns to the first gap. The solo direction reuses a turned half and asks the child to try another angle. Neither of the two supplied cuts is fresh. This breaks `lessons.txt` rule 46, which specifically excludes the same guided drawing from independent work. The problem carries into `d144.md:51-59`. | Supply a third, differently notched rectangle or a separately torn irregular puzzle. Reserve it unseen for day 144 independent work. Keep the two coached gaps and both independent attempts. Update the puzzle master, preparation directions and home setup together. |
| u14-3.md:40; d147-read-aloud.md:45 | SOFT | key | `s14-X147a` asks which different feelings the clues could fit. The key requires two readings tied to the clues. The plural wording suggests that connection, but a child could give two feeling names without making the individual links visible. | Ask “Show a different feeling for each clue. Which clue goes with each feeling?” Accept pointing or drawn connections. |
| view143.md:7,11; view144.md:7,11 | SOFT | other | Both teacher notes refer to copying a blank bubble outline. Neither drawing contains one. The day preparation directions provide drawing space, so the questions remain answerable. | Replace the bubble instruction with “Leave open drawing space beside the picture on the back of the slip.” |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead:

- `sources.csv`, `s14-3-puzzle`, `why` — specify two coached cuts and a third, separately reserved day 144 solo cut.
- `materials.csv`, `Steady Me puzzle`, `note` — make the same reservation explicit.
- `ledger.csv:1721`, `Nia and the second boots`, `note` — replace with “R147 B/H only. Nia thinks nobody can come before seeing the second pair of boots.”
- `items.csv:772`, `s14-X147a`, `stem` — use the clarified wording above if adopting the SOFT recommendation.
- `sources.csv:525-526`, `why`, and the corresponding `materials.csv` notes — replace the nonexistent bubble reference with the open-space instruction.

For the layer above: none

For the layers below: Carry the fresh puzzle correction into day 144, including home preparation. Carry the revised Nia setup into the day 147 adult reading sheet used on both calendars. The separate day 143 prompt fault is detailed below.

Checked / not checked:

- Checked all exit, assessment and retry designs against `s14.md:41-97`, the question rows, wrong-answer rows and code parts.
- Read the SVG source for the puzzle, practice pictures, check scenes, response spaces, loose symbols and all seven fresh views. Checked for missing evidence and answer-bearing labels.
- Checked the original-scene records in `source-map.csv:136-140`, `sources.csv:515-544` and the corresponding case ledger entries. The stories are invented. The signal decision properly depends on actual classroom observations. No outside factual source was needed.
- The error register labels its examples as from memory. I did not independently establish their frequency.
- Mechanical checks, timing and cross-page scheduling were outside this reader's assigned scope. No rendered-page inspection was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 24 pieces, the unit plan, the applicable course rules and the relevant ledger rows. I traced the regular and weekly handoffs through the five day pages. One repair allocation needs correction before the final read. The weekly directions combine distinct signal errors despite promising separate follow-up for each outstanding step.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u14-3.md:164,174-176 and opener.md:28-30 | FIRM | handoff | Line 164 requires separate records for G and K. Line 174 then puts **any** open assessment-page signal step into the painter's single singers retry. A child can retain G from the painter and show K on `s14-E146p8`, or the reverse. G needs a reason about the work, while K needs the missing drawback. `handbacks.csv:148-150` promises separate guided practice and uncued retries for distinct outstanding steps. Only `s14-X147i` is supplied for both. | Merge repeated instances of the same gap only. Give distinct G and K misses their own contrasts, fresh questions and feedback turns. Keep the singers question for the first and supply a second unseen signal situation for the other. Use the existing allocation per additional step of one guided minute, three independent minutes, 20 seconds to check, one minute of feedback and another guided minute on a second miss. Update both weekly directions and the adult retry guide. |

Counts: 1 FIRM, 0 SOFT

Data fixes for the lead: Add `s14-X147j` to `items.csv` as a second signal retry, with the same code, part, skill and judgment requirements as `s14-X147i`. Give it a new situation, its own answer and G/K rows in `wrongs.csv`. Add the new ID to day 147's `exit` and `shows` cells and the 147-to-147 handback. Amend the weekly notes on the 143-to-144 and 146-to-147 handbacks to distinguish repeated gaps from different gaps. Register the additional fresh view for weekly 146 and regular 147 in the materials and source ledgers.

For the layer above: none

For the layers below: Day 143 preparation disagrees with the section instructions. Days 143 and 144 omit promised printed practice frames. The weekly day 146 calm-card directions conflict with the card's own note. Day 147's home print instructions request a nonexistent ticket. See the days report.

Checked / not checked:

- Traced the parts, prompts, contrasts, practice frames, materials, exit goals, cuts, returns and retry routes against the unit plan and ledgers.
- Checked all twelve error letters, including assisted responses, subsequent misses and the separate weekly Min and spill follow-ups.
- Both `dayshape.py` reports had no finding for section 14.3. The reported day 27 issue is outside this read.
- The full `lesson.py check` stopped because the sandbox had no writable temporary directory. The course-scoped equivalent with printing disabled returned zero failures for all five days and 24 pieces. `frame.py check` returned zero failures.
- Did not evaluate rendered print fit, independent timing feasibility or blind question quality. The assigned read concerned promises between pages.
- No outside source was required for these original scenes. The error register identifies its memory-based examples. No finding rests on external recollection.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:14.3": {"courses/social-and-emotional-learning-grades-k-to-2/u14-3/bank.md": "e56a189e73ab4c15", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/booth.md": "1400b07cc7e792bf", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/checkmap.md": "fdd0b044ea27972a", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/checkpage.md": "498c2223a0b46d93", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/checkpath.md": "7008e5c52a7a7858", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/d146-read-aloud.md": "d8e4601241937c09", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/d147-read-aloud.md": "443f8dbe646a904d", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/opener.md": "14131758c4dc153f", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/puzzle.md": "b61d9e349812fbf5", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/retry1.md": "30401dd4fb355b9f", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/retry2.md": "9d85e5fc16b2dd19", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/retry3.md": "9475f9bb2508962b", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/retry4.md": "ef19903ba338e845", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/retry5.md": "2cd4cfe7199af596", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/retry6.md": "7ca10eb9662b3b98", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/retry7.md": "a8e9dac1821456e8", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/self.md": "788c4f35825e3d49", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/spaces.md": "bf144266d6e39f79", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/trial.md": "e839805b77482539", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/view143.md": "3114b6f5a285e163", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/view144.md": "4562ce322bfcde81", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/vote.md": "ba1468d04d01fc64", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/watch145.md": "6f6cc198f902be00", "courses/social-and-emotional-learning-grades-k-to-2/u14-3/watch146.md": "67521c073e7bd7b7", "docs/courses/social-and-emotional-learning-grades-k-to-2/u14-3.md": "f36e1d15a97a80da"}} -->
