STATUS: FAIL
Line: section social-and-emotional-learning-grades-k-to-2 12.2

## Reader: clock (its own verdict: fail)

I read the section plan, all eight supporting pieces, the unit plan, the relevant course rules and ledger rows, and the neighboring schedules needed to trace returns. The section has three timing faults for one adult with 30 children. Two whole-class checks exceed their assigned time, and the opening on day 121 permits more private rechecks than it can hold. The weekly schedule totals 20 minutes. The shortened twice-weekly route preserves the book exchanges and exit.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u12-2.md:61, d121.md:37 | FIRM | timing | The first minute permits six private rechecks at ten seconds each. `handbacks.csv:120` reserves 20 seconds to open folders and permits four rechecks. The printed maximum costs 20 + 6 × 10 = 80 seconds. With the 60-second tower repair and 180-second retrieval, the opening takes 320 of 300 seconds. Dropping the optional partner replay leaves this unchanged. | Change six to four in both files. Give 20 seconds to the reminder, count and opening folders, then four ten-second looks while everyone traces. Keep extra looks at supervised work time on day 120 as already scheduled. |
| u12-2.md:62, d121.md:43-51 | FIRM | timing | The last minute of Together must introduce the home scene, ask the question, check every point and replay the order. The scan alone costs 30 × 3 = 90 seconds. The first two minutes are already assigned. Even without giving the home scene or replay any time, the part costs 60 + 60 + 90 = 210 of 180 seconds. Both classroom paths retain it. | Repartition Together into 40 seconds for the bin model, 30 for Jo and the supply contrast, and 110 for the home case. Use ten seconds to introduce and ask, 90 to scan and ten to replay. Have both supply piles and the drawn goal outline ready. Update both files. |
| u12-2.md:93, d123.md:37-41 | FIRM | timing | The 90-second practice-bin interval includes scanning all first moves and modeling both actions, the helper and the comparison. The scan costs 30 × 3 = 90 seconds. The opening already uses 30 + 90 + 180 = 300 seconds before the question and model. Even ten seconds to ask and 20 to model make 330 seconds. The ordinary shortened lesson retains this opening. | Keep the five-minute return. Give 30 seconds to opening feedback, 130 to the practice bin (ten to ask, 90 to scan, 30 to model), and 140 to the saved bin (40 for partners to trace and prepare their comparisons, 90 to check them, ten to close). Stage the sketch before class if needed. |
| u12-2.md:78,94,100 | SOFT | timing | The two-minute Together checks on days 122 and 123, including the substitute mat check, leave 120 − 30 × 3 = 30 seconds for presenting, prompting and replaying. A short collective replay fits. A separate second scan of ten misses would consume all 30 seconds. | Specify 15 seconds to demonstrate and ask, 90 to scan and 15 for a collective replay. Route any individual follow-up to the named practice group. |

Counts: 3 FIRM, 1 SOFT.

Data fixes for the lead: none for these section findings. The existing day totals and the four-recheck handback row can stand.

For the layer above: none.

For the layers below: Apply the three timing changes to the corresponding day instructions. The days report identifies an additional independent-work gap and materials issues.

Checked / not checked:
- Checked full and shortened classroom schedules, once-weekly session two and the receiving session and application allocations in 12.3.
- Checked the 15 simultaneous pairs, 45-second turns, private rechecks, return arrangements, practice materials and alternatives.
- The weekly second session totals 4 + 5 + 4 + 4 + 3 = 20 minutes. Its inherited E118 return totals 60 + 20 + 120 + 100 = 300 seconds.
- No unsafe activity identified in this section. Timing estimates are desk calculations using the brief's rates and the printed schedules, without a classroom trial.
- Mechanical checks, question validity and general handoff review were left to the other readers as assigned. No outside factual claim required a source search.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all eight pieces, the three day pages, the unit plan, the relevant course rules and data rows. I traced the questions through the teacher models, partner work, student pages, picture code and keys. The three exits and the two unit assessment items have distinct situations and workable answers. Three earlier tasks give children the answer or reuse the guided case for independent work.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u12-2.md:62, table.md:7, d121.md:47, items.csv:646 | FIRM | content | The scene immediately before `s12-P121-3` says wiping first wets napkins. The question asks what to clear before wiping. The only object named is the complete keyed answer, “The napkins.” A child can repeat that noun without deciding what needs protecting. This breaks lessons.txt rules 1 and 29. | Show the dry napkin and another object that can get wet. Say “A helper is about to wipe this table with a wet cloth.” Ask the existing question before showing the wet result. Reveal the wet and dry comparison after everyone responds. Change the plan, day, picture sequence and teacher note together. |
| u12-2.md:62-65, d121.md:43,55,65,111-113 | FIRM | content | The teacher gathers strips, tucks them into pockets and checks for strays. Partners draw that same sequence. The independent task repeats it with the same material and target, and the student page supplies “Gather. Tuck. Check.” This breaks lessons.txt rule 46, which requires a new independent case. | Keep the shared bin plan. For solo work give each child a practice pocket with one strip inside and another beside it. Say “Two readers want all the strips out and flat on the desk. Show two moves and how to check.” Replace the printed sequence with “Ready to read.” Accept taking out the remaining strip, laying both flat and checking the pocket and desk. |
| u12-2.md:94-97, d123.md:45-61,80,107-113 | FIRM | content | The class compares returning the same book piles together or separately. Partners carry out the choice, explain the result and gesture it again. The independent drawing then reproduces that result. The home version repeats the same sequence. Remembering the dry napkins adds retrieval, but leaves the independent decision on the just-guided case. This breaks lessons.txt rule 46. | Keep the real book task and its partner explanation. Give an unseen solo problem such as “Two helpers sealed an envelope. Their note is still on the desk. Show what they could decide before closing the next envelope and how it would help.” Accept putting the note inside before sealing so it goes with the envelope. Use the new case at home too. Retain the separate napkin recall. |

Counts: 3 FIRM, 0 SOFT

Data fixes for the lead:

- `materials.csv:560` and `sources.csv:450`, update the story-table note so the dry objects come first and the wet result is revealed after responses. Keep `s12-P121-3` and its existing answer.
- Add `s12-P121-4` to `items.csv`, day 121, practice, `~CASEL.Self-Management.4`, part `goal`, skill `g1-sm-set-goal`, with the new reading-pocket prompt and look-fors above. Add the corresponding `wrongs.csv` example “Tuck the strips back in.”
- Add `s12-P123-4` to `items.csv`, day 123, practice, `~CASEL.Responsible Decision-Making.5`, part `careful`, skill `g1-rds-careful-thinking`, with the new envelope prompt and look-fors above. Add the corresponding `wrongs.csv` example “Close it faster.” Record the new case in `ledger.csv`.
- Keep the existing exit and end-of-unit keys.

For the layer above: none

For the layers below: Carry the three changes above through the named day pages and student directions. The days report lists additional faults originating on those pages.

Checked / not checked:

- Checked all section pieces, including the SVG code, the reused goal and decision cards, the exit views and the pictured unit items 4 and 5.
- Checked the section's questions against `s12.md:16-19,37,59-60,74-76,81`, the relevant progression rows, `parts.csv:77-78`, and the item, wrong-answer, material and source rows.
- The original scenes are supported by `sources.csv:410-412,435,448-451` and `source-map.csv:114-116`. The unit calls its expected errors A, B, E and F “From memory” in `errors.csv:144-145,148-149`. No outside factual claim in these questions required web verification.
- Mechanical gates, timing and handoffs were excluded by the assigned question-only scope. No unsafe question was found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all eight pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining handoffs. The ordinary sequence carries the shared goal through its week and preserves the three exit goals. Four FIRM findings remain in the promises between pages. The section is not ready for final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u12-2.md:61 | FIRM | handoff | The incoming E120 return allows six uncertain plans. `u12-1.md:108`, `d120.md:22` and `handbacks.csv:120` reserve at most four after 20 seconds to open. `d121.md:37` repeats six. The promised minute is 20 + 4 × 10 = 60 seconds. Six with opening takes 80 seconds. | Change both receiving lines to 20 seconds for opening and the routine, then at most four ten-second rechecks. Keep additional looks at supervised work time on 120 as already promised. |
| u12-2.md:100 | FIRM | handoff | The once-weekly session gives five minutes to E118 and the cup replay but loses the checked photo start and the partner plan promised in `u12-1.md:118` and `handbacks.csv:118`. Those are the receiving practice for the previous section. The opener and day 121 supply no alternate directions that restore them. | Specify 60 seconds to open and recheck, 20 seconds for both cup rows and the builder, 120 seconds for the checked photo start and 100 seconds for directions and partner turns. Name *A photo and a frame*, the folded E118 plan and the goal card. Put this route on the opener or day 121. Keep the three-minute E121 exit. |
| u12-2.md:100; jobs.md:7 | FIRM | handoff | The shortened year moves the mat rehearsal to 123, as required by `s12.md:106` and `scope-and-sequence.md:125`. The actual piece directs the teacher to use only books and tray on 123. `d123.md:22,37-49,61` likewise hides the mats, returns a nonexistent snack plan, runs the ordinary book comparison and pulls the snack group. `d121.md:97` still sends E121 to the omitted day. The clay substitution does arrive on 124. | Add the shortened-year branch to the opener and both affected day pages. Send E121 directly to 123, use its five-minute return with the saved goal, retain the mat pictures for the two-minute alignment check, preserve the three book exchanges, and coach the easel group during solo work. Amend the piece note to distinguish the two calendars. |
| u12-2.md:61,77,93,108 | FIRM | lost | `s12.md:31` requires the opening “stop, breathe” routine and count to five. `scope-and-sequence.md:11,16` identifies the shared routine and its words. The first two openings say pause and count, the third only pause. The receiving pages omit the breath throughout and the count on 122 and 123. The opener does not supply the missing routine. | Give every opening the same explicit cue, “Stop, breathe and count to five, or watch.” Include it in the existing opening allowance on both calendars. Carry it into `d121.md:37`, `d122.md:38` and `d123.md:37`. |
| opener.md:10-16 | SOFT | handoff | `LESSON-DAY.md:32-33` assigns the section opener the error register in plain words and the supply list. The opener gives useful modeling and privacy directions but leaves the supplies and the A, B, E and F distinctions scattered across other files. The ordinary day headers and practice directions recover much of this information. | Add a compact supply list with the 15 pair sets and 30 individual exits, followed by the four missed-step signs and their receiving days. Distinguish the saved pocket from the practice pocket. |
| u12-2.md:26,28 | SOFT | other | The section repeats the complete assessment items even though `UNIT-PLAN.md:249-252` assigns their full text to the unit plan. The prompts differ slightly from `s12.md:59-60`, although the actual ledger, assessment page and look-fors preserve the same decisions. | Keep the ownership numbers and practice exclusions here. Use the existing item IDs for the full prompts wherever they are needed. |

Counts: 4 FIRM, 2 SOFT.

Data fixes for the lead:

- `materials.csv:561`, material `Two jobs`, and `sources.csv:451`, source `s12-2-jobs`. Replace the final sentence of the note with “On ordinary day 123 use only books and tray. If day 122 was omitted, use the mat views for Together, then the books and tray.”
- `handbacks.csv:121`, `s12-X121`. Retain the ordinary route to 122 and add to the note “Without 122, return on 123 in its five-minute Warm-up and use the easel group during On your own. Once weekly, return in session three with the saved goal.”
- `handbacks.csv:123`, `s12-X123`. Add the weekly exception from `u12-3.md:166` to the note. On that calendar the drawing is answered in the first Application and feedback waits for the combined response.
- Retain the existing four-recheck limit in `handbacks.csv:120` and the detailed weekly allocation in `handbacks.csv:118`.

For the layer above: none. The upper plans already provide the required routines, calendar changes and receiving allocations.

For the layers below: Restore the missing discussion prompts, sentence frames, differentiated snack-plan repair, home materials and exit handoffs described in the days report. Carry the four section corrections into the corresponding day pages without counting them again.

Checked / not checked:

- Read `lessons.txt` first, then the section plan, all eight pieces, `s12.md`, `DEFAULTS.md`, the applicable frame and scope lines, the specified engine and lesson rules, and the relevant data rows.
- Traced E120 through E123, all lettered exit errors, the saved goal, the assessment items 4 and 5 through their response day, and both alternate calendars.
- Both verbose day-shape reports returned no finding for section 12.2 or days 121-123. The reported day 27 issue is outside this read.
- The full lesson check stopped because the sandbox had no usable temporary directory. The scoped nonprinting lesson check returned zero failures for all three days and eight pieces. The fallback frame check returned zero failures.
- Printed pagination was not checked. Independent timing and blind question solving belong to the other readers. No outside factual source was required for this handoff read. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:12.2": {"courses/social-and-emotional-learning-grades-k-to-2/u12-2/choice.md": "3984693977b46463", "courses/social-and-emotional-learning-grades-k-to-2/u12-2/jobs.md": "df4212472aeb3b8e", "courses/social-and-emotional-learning-grades-k-to-2/u12-2/opener.md": "acedaba2d9740892", "courses/social-and-emotional-learning-grades-k-to-2/u12-2/pockets.md": "fc17fb78b6cb6c2a", "courses/social-and-emotional-learning-grades-k-to-2/u12-2/table.md": "c3577adaa3d9742d", "courses/social-and-emotional-learning-grades-k-to-2/u12-2/viewx121.md": "e677f386918b981a", "courses/social-and-emotional-learning-grades-k-to-2/u12-2/viewx122.md": "438af02484642be9", "courses/social-and-emotional-learning-grades-k-to-2/u12-2/viewx123.md": "79cb47dc02553b0b", "docs/courses/social-and-emotional-learning-grades-k-to-2/u12-2.md": "024606eed0062c9d"}} -->
