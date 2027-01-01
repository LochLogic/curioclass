STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 92-94

## Reader: clock (its own verdict: fail)

I read days 92, 93 and 94 in full and in order, including their student pages, home instructions, preparation, exits and next-day directions. I walked each action against the clock, teacher availability, student work and paper supply. One additional FIRM stands on day 92. The shared section-level failures also affect delivery of these days and are counted in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d092.md:31-35 | FIRM | timing | The opening allocates two minutes to correcting yesterday's work, two minutes to P92-1 A or B, then one minute to verification. Secure writers have no correction to make. B replaces A in the second interval. Their first 120 seconds have no named work, meeting the brief's two-minute threshold. With a makeup writer present, the teacher cannot fill that gap with spoken review. The same schedule runs at 45 minutes. | Give secure writers A during the first two minutes and B during the next two. Have them compare which actor changes and which duty stays fixed. Include both cases and their concealed check on the private repair sheet. |
| d093.md:14-15,25,45 | SOFT | other | The check requires prepared vote/agreement by coordinator/class grids for all 30 students. Neither the student page nor a separate piece supplies one. Ordinary paper is available, so the activity remains possible, but the preparation line leaves the teacher making 30 grids alongside posting both proposals, readying ballots and copying. At even ten seconds per grid that is 300 of the available 360 copying seconds. | Print a large four-cell response grid on the day 93 student page. Name the grid on the materials line and in the paper materials row. For printerless classes, have students copy a displayed grid during the preceding five-minute map review. |
| d092.md:14,31; d093.md:14,31; d094.md:14,31 | SOFT | other | The numbered folders and the actual earlier case pages exist, but the materials ledger stops tracking the late returns before they reach their owners. Case 90 ends on 91, the day 91 bundle ends on 92 and Case 92 ends on 93. The respective late papers are returned on 92, 93 and 94. The ledger also leaves the marker, display covers, stack cutter and anonymous ballot supplies implicit. | Extend the affected `used_days` cells and explicitly list the reusable room supplies and blank ballot and idea scraps. Keep late returns inside the existing numbered folders so the one-minute row distribution remains feasible. |

Counts: 1 FIRM, 2 SOFT

- Day 92: 1 FIRM, 1 shared SOFT.
- Day 93: 0 additional FIRM, 1 individual SOFT and 1 shared SOFT.
- Day 94: 0 additional FIRM, 1 shared SOFT.
- The shared materials finding is counted once in the total.

Data fixes for the lead:
- `materials.csv` row 238, `Case 90`, change `used_days` to `90 91 92` and note the completed late strip return.
- Row 256, `Day 91 practice and slips`, change `used_days` to `91 92 93` and note the completed late Road office return.
- Row 242, `Case 92`, change `used_days` to `92 93 94` and note the completed late Route rules return.
- Row 244, `Case 93`, change `used_days` to `93 94 95` for the corresponding late inspection return.
- Row 223, `Unit 8 paper and pencils`, add anonymous voting and proposal scraps, row tally sheets and the day 93 four-cell response grid to `note`.
- Row 224, `Question board`, add the marker and opaque display covers to `note`. Add a room-level stack cutter row for days 92-94, kept with teacher printing supplies, `scored=no`.

For the layer above: Apply the three FIRM fixes in the section report. No change to the unit plan, course minutes or days.csv goals is needed.

Checked / not checked:
- Day 92 totals 8 + 5 + 11 + 16 + 5 + 5 = 50 minutes. Days 93 and 94 each total 8 + 14 + 18 + 5 + 5 = 50. Omitting Partners saves exactly five minutes each day.
- Checked the 30-student scans at 30 × 3 = 90 seconds and the ten-student rechecks at 10 × 3 = 30 seconds. Checked the separate retrieval logging and the 30 × 10-second practice checks.
- Checked the small-group and widespread-miss branches, the combined day 93 repair, both late-paper schedules, written participation, ordinary and runoff ballots, the classroom trial and the willing-staff alternative.
- Checked the exit allocation of 60 seconds for distribution and neutral reading, 210 seconds for independent answers and 30 seconds for collection. Row distribution and collection make this tight but possible. All three home routes total 40 minutes.
- Checked materials against the source pages and ledger. No additional unsafe action was identified. Rendered print output and actual classroom execution were not tested. Mechanical checks and independent question and handoff reviews were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 92 through 94 in order and solved all 35 item rows against the information available to students, including alternate repairs and the home routes. The three exit tickets use fresh cases and have defensible answers. Three practice keys require information beyond what their questions establish or request. One additional voting repair would benefit from a clearer premise. The two section findings above are counted only there.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d092.md:33`, `items.csv:1099` | FIRM | key | `s08-P92-1` assigns A to some students and B to secure writers. The question asks who files and who decides “for your record.” The `Needed for has it` text requires the decision makers in both versions and adds the visitors' recommendation role. A student assigned A who writes “Jo and Sal both file. The board decides” has completed the assigned question correctly. The required key exceeds that task, contrary to `lessons.txt:70,73,82`. | Make the required key conditional on the assigned version. Require both officers to file and either the board for A or the officers for B. Put the visitors' recommendation role under `Extra, never required`. |
| `d093.md:35`, `items.csv:1107` | FIRM | key | `s08-P93-1` permits a revision **or** an explanation of the unresolved objection. The required key adds that a majority alone cannot settle an objection under agreement. Its own positive sample, “Use a box with separate compartments for paints and pencils,” gives a valid revision without that additional explanation. The key therefore demands more than the question and its own successful sample, breaking `lessons.txt:73,82`. | Keep the two permitted response routes. Require a workable separation revision or an explanation of the unresolved mixing concern. Move the majority explanation to `Extra, never required` as a teaching note. |
| `d094.md:55`, `items.csv:1155` | FIRM | key | `s08-P94-8` says a messenger saw an office take a seed request and a gardener wrote “I can supply ten packets.” The key requires students to establish that the gardener **replied**. Nothing links the gardener's writing to that request. A student who reports receipt and a statement of availability, while withholding judgment about whether the gardener answered this request, is reasoning correctly from the records. The key also requires an unasked statement about what was never supplied or used. The section plan at `u08-2.md:118` calls for a genuine delivery and reply contrast. | Make the connection explicit without labeling the conclusion. Use “A messenger saw the office take a seed request. The gardener wrote to the class about that request, ‘I can supply ten packets.’ What does each record establish? What remains unproved about the seeds?” Keep the distinction among delivery, an offer and actual supply or use. |
| `d094.md:53`, `items.csv:1154` | SOFT | content | `s08-P94-7` asks for a voting repair comparing team membership with Athenian assembly eligibility. The invented rule establishes the team's authority to arrange supplies, but never specifies which team members vote. A general membership comparison is possible, although the institutional comparison remains underspecified. | Add “Every team member may vote on the arrangement” before the voting comparison. Ask who qualifies to vote in each setting. |

Counts: 3 FIRM, 1 SOFT

- Day 92: 1 FIRM, 0 SOFT
- Day 93: 1 FIRM, 0 SOFT
- Day 94: 1 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv`, `s08-P92-1`, `steps` → “Unscored practice. Needed for has it: Jo and Sal both file regardless of rank. For the assigned record, board members decide in A or officers decide directly in B. | Extra, never required: Visitors only recommend in either case.” Make `answer` and the positive sample explicitly conditional on the assigned record.
- `items.csv`, `s08-P93-1`, `steps` → “Unscored practice. Needed for has it: Offer a change that keeps the supplies separate or explain why mixing remains a concern. | Extra, never required: A majority alone cannot settle an objection under agreement.” Keep the existing positive sample.
- `items.csv`, `s08-P94-8`, `stem` → “Invented garden records. A messenger saw the office take a seed request. The gardener wrote to the class about that request, ‘I can supply ten packets.’ What does each record establish? What remains unproved about the seeds?” Retain the existing substantive answer and `wrongs.csv` explanation.
- `items.csv`, `s08-P94-7`, optional clarification → Add the team voting rule above and make the conditional comparison explicitly about voting eligibility.
- `sources.csv`, `GR8dem`, `days` → `89 90 91 92 93 94 95 98 99`. Day 94 explicitly credits and uses this source at `d094.md:33,41,104`. Its current row skips 94. This is a source-index correction. The underlying historical claim is supported.

For the layer above: none

Checked / not checked:

- **Day 92.** Checked the officer variants, missing voices, action recall, clerk and monitor cases, amendment offers, three procedures, heading revision, ballots, proposed changes, procedural limits and home questions. Prior teaching includes `d082.md:39,53`, `d091.md:43,47,57`, `work-89.md:15` and grade 6 `u03-3/d035.md:41,47` and `d036.md:37,43`.
- **E92.** Teaching appears at `d092.md:41,47-55` and `work-92.md:13,19,25`. Checked `case-92.md:19-29`, the goal, earlier examples, retained work and closure at `d092.md:71`. The cards supply the new procedures. Students must distinguish them and bring the Athenian comparison themselves.
- **Day 93.** Checked both tray responses, the title election, canal landing, editorial rule, filing delay, permission grid, caption vote, competing proposals, individual plan, objection and home application. The transport link is taught at `d080.md:48,90`. The earlier action record and day 92 comparison supply the other prerequisites.
- **E93.** Teaching appears at `d092.md:41,53-61` and `d093.md:35,41-55`. Checked `case-93.md:19-27`, the repair cases, class proposals, record fields and closure at `d093.md:65`. Students must connect the access problem to a feasible request and compare voting eligibility with Athens.
- **Day 94.** Checked the lettering cases, clocks, control of notes, unlabeled action and prediction, both action routes, ruler search, garden evidence, individual record, partner verification and home questions. The reference-clock method appears at `d083.md:39`. The distinction between prediction and observation appears in grade 6 `u03-3/d036.md:25,37,43` and `d093.md:55`.
- **E94.** Teaching appears at `d094.md:45-55`. Checked `case-94.md:19-27`, both record forms, the garden example, support frame and closure at `d094.md:65`. The receipt and empty reply entry require an inference about the limit of the evidence. No earlier example supplies the courtyard answer.
- Verified the historical claims against [Athenian Democracy](https://www.worldhistory.org/Athenian_Democracy/) and the clock principle against [Royal Museums Greenwich, What is longitude?](https://www.rmg.co.uk/stories/time/what-longitude). The `EU7river` report URL did not open. The [Central Commission for the Navigation of the Rhine's freight report](https://www.ccr-zkr.org/sites/default/files/2026-03/om25_II_en.pdf#page=28) independently supports inland waterway freight transport. The brick yard itself is invented.
- All 35 item rows have empty figure fields. Inspected the written cases and display instructions. No factual finding rests on memory.
- Mechanical checks, timing and handoffs were left to the assigned readers. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 92, 93 and 94 in full and in order, including their student and home directions, and traced the incoming day 91 promises and outgoing day 95 and 120 promises. All 35 item IDs resolve. The three exit stems match the section and unit plans exactly after their case labels. The scheduled ordinary returns and retry slots are present. Four day-level promises remain unfulfilled or inconsistent.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d093.md:49-55`, `decision.md:7,27-29`, `d094.md:25,45,55`, `u08-4.md:58-60` | FIRM | handoff | Day 94 requires the teacher to display the chosen step and prediction before class. Day 120 explicitly tests the class prediction. Day 93 directs the teacher to record the decision, concern and common conditions, while keeping individual predictions separate. It never establishes which prediction becomes the shared one. | During day 93's decision and recording turn, agree on one observable class prediction and enter it with the chosen step and conditions on the duplicate. Keep individual predictions separately. Retrieve the shared prediction for day 94 and retain it for 120. |
| `d092.md:88-91,116-122`, `work-92.md:29-31`, `LESSON-DAY.md:250-254,264-269` | FIRM | lost | The home directions assign the panel comparison, both amendment offers and all three obstacles. The generated home answer list contains only `s08-P92-2`, `s08-P92-7` and `s08-X92`. In particular, the parent receives no keyed explanation of the three obstacles. The home rule requires assigned questions to be named by ID on the student page or ticket. | Put `[[s08-P92-11]]`, `[[s08-P92-5]]` and `[[s08-P92]]` in the appropriate student-page sections and reference them in the home turns. Remove duplicate prompt prose from Work 92 where necessary, retain its credited panels and keep the solo obstacles covered until their turn. |
| `u08-2.md:136`, `d092.md:79`, `d093.md:73`, `d094.md:73` | FIRM | handoff | The section's one-screen route limits projection to the shared decision. All three days instead authorize projection of shared practice. A teacher following the day page receives a different instruction about what may be displayed. | On all three days specify that the screen shows only the shared decision. Use the physical board, individual sheets and covered written prompts for practice. Keep the screen covered during private work and exits. |
| `u08-2.md:132`, `d092.md:96`, `d093.md:90`, `d094.md:90` | FIRM | lost | The section promises an extension testing whether a different procedure changes whose concern survives. Day 92 merely tests another order. Days 93 and 94 test another explanation. None asks students to trace the effect on a particular concern. | Use day 92's five extra minutes to replay the same proposals under a different procedure and identify which concern survives, changes or disappears. Keep the original class decision in force. |
| `d094.md:47-49,53,61` | SOFT | handoff | The trial route explicitly posts its evidence. The proposal route records the witnessed handoff without specifying where, although the later independent and partner checks use the board. | In the proposal route's existing recording minute, post the date, witnessed delivery and source on the same board used for the trial route. |
| `d094.md:33,41,104`, `sources.csv:323` | SOFT | other | Day 94 retrieves Athenian eligibility and credits the Athenian democracy reference. Its source row omits day 94. The classroom fact is already available from earlier teaching. | Add day 94 to the existing `GR8dem` source row's `days` field. |

Counts: 4 FIRM, 2 SOFT

- Day 92: 3 FIRM, 0 SOFT, including the shared projector finding counted once.
- Day 93: 1 FIRM, 0 SOFT.
- Day 94: 0 FIRM, 2 SOFT.

Data fixes for the lead:

- `sources.csv:323`, `GR8dem`, change `days` to `89 90 91 92 93 94 95 98 99`.
- Apply the section report's material and error-letter changes once. The existing day 92 home questions already have item rows.

For the layer above: none.

Checked / not checked:

- Checked the incoming permit and voting repairs, completed late day 90 strips, Road office makeups and supply-count retry against `d091.md:98-102`.
- Checked all three daily exits, ordinary handbacks, written practice returns, small-group and widespread retry routes against `handbacks.csv:166-173`. The section-level repair discrepancies are counted above only once.
- Checked the day 94 outgoing instructions against section 8.3's planned warm-up, retry and coaching, and the retained evidence against section 8.4. Actual receipt on days 95, 96 and 120 awaits those unwritten pages.
- Checked the 45-minute cuts, home exits, no-printer directions and individual question references. All three home blocks retain their own exit and total 40 minutes.
- Both day-shape reports and the frame check passed. The targeted print-disabled lesson check reported zero failures across all three days. The full lesson check encountered the temporary-directory restriction described in the section report.
- No independent timing or blind-key verdict is included. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:92": {"courses/world-geography-and-ancient-civilizations-ii/u08-2/d092.md": "4d1eb95c58c6a0d9"}, "day:world-geography-and-ancient-civilizations-ii:93": {"courses/world-geography-and-ancient-civilizations-ii/u08-2/d093.md": "c20de5c663805874"}, "day:world-geography-and-ancient-civilizations-ii:94": {"courses/world-geography-and-ancient-civilizations-ii/u08-2/d094.md": "31ede1cbc764a737"}} -->
