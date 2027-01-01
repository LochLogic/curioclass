STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 120

## Reader: clock (its own verdict: fail)

I walked every part of day 120 against the available papers, including both record conditions, both period lengths, the copier alternatives, repair branches and the home lesson. The day depends on an unavailable correction for its five-minute opening repair. The two additional timing failures originating in the section plan are counted there once.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d120.md:14,31,37,57 | FIRM | lost | The opening requires the day 119 correction and its feedback in hand. There is no day 119 page in this checkout and no materials.csv row for that correction. The five-minute sequence requires 120 seconds finding the weak link, 120 rewriting and 60 checking. Without the original and cue, all 300 seconds lack the required paper. Secure writers also need the original. The same dependency affects the repair model. This breaks the paper requirement in the brief and LESSON-DAY.md:108–113. | Supply the retained correction and feedback in numbered folders, with a materials row. Until the earlier page exists, add a self-contained backup to Work 120 or its covered board equivalent with a flawed cause or market explanation, a correction task and a separately revealed check. Give both secure and repairing students the same five-minute sequence. Keep the reserved retry cases separate. |
| d120.md:14–15,25 | SOFT | other | The day names the marker, covers, stack cutter, teacher key and voting scraps, but the day 120 materials rows do not explicitly account for these supplies. The board and paper rows can cover most of them, and the key is generated. The missing inventory detail makes preparation less reliable. | Add the room supplies and generated key to the Question board row's note for day 120. Specify one blank voting scrap per student in the Unit 8 paper and pencils row. |
| d120.md:73–77 | SOFT | timing | The first exit minute includes closing all work, covering displays, issuing slips and reading the 34-word log and 30-word prompt. At 120 words per minute, reading takes 32 seconds, leaving 28 seconds for everything else. A practiced row distribution can fit, but there is little margin. | Stage five covered row packets of six before class. Allow 10 seconds to close and cover, 15 to release the packets and 35 for the neutral reading. Keep 210 seconds for writing and 30 for private collection. |

Counts: 1 FIRM, 2 SOFT

Day 120: 1 FIRM, 2 SOFT. Two shared FIRMs and one shared SOFT counted in the section report.

Data fixes for the lead:
- `materials.csv` add `Day 119 correction,119,119 120,Numbered Unit 8 folder,student,"Keep the corrected cause or market answer with its private feedback for the opening repair on 120. Keep Rome readiness separate.",no`.
- `materials.csv:224` append to the Question board note, “Day 120 includes marker, opaque covers, stack cutter for copied slips and the generated teacher key.”
- `materials.csv:223` append to the Unit 8 paper and pencils note, “On day 120 include one blank voting scrap per student.”

For the layer above: Apply the section report's staggered draft checks and revised 45-minute allocation to `u08-4.md:60,64` and the corresponding opener instructions. No unit-plan change is needed.

Checked / not checked:
- Checked each classroom part, including distribution, individual scans, written work, simultaneous partner turns, voting, closing materials and private collection.
- Checked both retry cases, the ten-student small-group allowance, whole-class repair and the lost-record fallback. The Greene scan fits at 30 × 3 = 90 seconds.
- Checked the available Class Decision Record, Work 92 panels, Unit 8 record, Work 120, Crossing log and linked materials rows.
- Checked the stated marking allowance of 30 × 20 = 600 seconds. Actual marking speed and copier throughput remain untested.
- Checked physical handling and participation for evident safety problems. None found. Mechanical checks and the other readers' content and handoff assignments were excluded as directed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I independently solved all nine day 120 item rows, including both conditional retries and both exit parts, and checked the classroom, lost-record and home versions against their keys. The exit passes the question read. Two practice keys require responses their questions do not expressly request. The Greene giveaway is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| items.csv:1225; d120.md:61,132 | FIRM | key | `s08-P120-6` asks what would count as evidence that the change lasted. Its required key additionally demands a relevant comparison condition. “A dated log showing the new rule was still in use six weeks later” answers the printed question correctly but can miss that requirement. The optional staff-proposal route at `s08.md:160` also permits a pending or refused proposal with no implemented change to test. The key expressly allows proposed checks only when records are missing. This breaks lessons.txt:70,73,82. | Ask “What later evidence would show that the change lasted? Name one condition you would keep comparable. If the change never started or its status is unknown, explain what you must establish first.” Accept a documented refusal or an evidence check for implementation on that route. Preserve the missing-record alternative. |
| items.csv:1183; d120.md:33,89,118 | FIRM | key | `s08-P120-1` asks only whether the inventory shows visitor use. “No” answers that question completely. The required key also demands an explanation distinguishing creation from observation. The classroom teacher calls for explanation, but the printed and home prompts omit it. This breaks lessons.txt:73,82 and loses the written evidence requested in `u08-4.md:57`. | Append “What does the inventory establish, and what evidence is missing?” to the stem. Keep the existing answer and the classroom yes/no signal. |
| items.csv:1226; d120.md:63,136 | SOFT | key | `s08-P120-7` assumes an outstanding concern, although its key properly allows none remaining or a missing record. The preceding “Explain” gives some guidance, but students with no outstanding concern have to infer which alternative response is wanted. | Ask “What concern, if any, still needs an answer? Describe it without naming anyone. If none remains, explain why. If the record is missing, say so.” |

Counts: 2 FIRM, 1 SOFT. Day 120: 2 FIRM, 1 SOFT.

Data fixes for the lead:

- `items.csv`, `s08-P120-6` — replace the stem as above. Update `answer`, `steps` and `samples` to accept the documented nonimplementation or unknown-status branch. Keep later evidence and comparable conditions on the implemented branch. Set version 1.
- `items.csv`, `s08-P120-1` — append the two-part explanation request above. Raise version from 1 to 2.
- `items.csv`, `s08-P120-7` — use the clarified stem above. Keep the existing acceptance criteria. Set version 1.
- `wrongs.csv`, `s08-P120-6` — extend `note` to “Check whether the change began. If it did, look for a later check under comparable conditions.”

For the layer above: In `u08-4.md:68`, synchronize the revised persistence and concern questions with the item stems. The unit plan already permits the relevant evidence paths and needs no change.

Checked / not checked:

- Checked the display retrieval against `d094.md:53-55`, market reasoning against `d045.md:40-44` and causal explanation against `d093.md:94`. The retry situations differ from the teaching examples.
- Checked independent work and Partners against `d092.md:41-67`, `d093.md:47-55`, `d094.md:47-57` and the retained Class Decision Record. The pencil and shelf models leave the students' actual project evidence for independent judgment.
- **Exit `s08-X120(a)`** was taught at `d094.md:53-55` and `d120.md:39-41,61`. Checked both Crossing log copies at `case-120.md:21,26`, the preceding models, student sheet and home directions. The log supplies the receipt and missing decision. Students must devise and justify the follow-up.
- **Exit `s08-X120(b)`** was taught at `d091.md:96`, `d092.md:41` and `d120.md:59`. The log supplies the elected vote. Students must supply the contrasting direct decision procedure. The key appropriately treats recounting the preliminary comments and advice as optional.
- Checked home prompts and alternate evidence routes. The actual day 119 correction and individual class records were unavailable in this checkout. I could verify the supplied retry questions, but not those particular prior responses.
- No question depends on a drawing. No factual conclusion above rests solely on memory. Mechanical checks, timing and handoffs were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read day 120 in full, including its teacher and student pages, home instructions, shortened route, materials, linked pieces and all nine item rows. The day preserves the look-back goal, dated evidence, independent exit and immediate draft feedback. Two specific promises remain unfulfilled on the day page. The section-level faults above are counted only in their originating report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d120.md:63,67-69` | FIRM | lost | `u08-4.md:61` promises a class decision between two evidence-based steps. Students first write individual steps, then `s08-P120-3` asks each student to compare two feasible steps. No direction establishes which same two alternatives everyone is choosing between before simultaneous choices are counted. On the lost-record and short routes the oral exchange is omitted entirely. Different students can therefore vote on different pairs of steps. | During the draft scan, select two distinct feasible steps supported by the class evidence or the documented gap. Put both anonymously on the Question board as A and B before the silent comparison. Direct everyone to compare and choose between those two, retaining objections and the existing no-decision rule. Apply this on all routes. |
| `d120.md:47-51,59` | FIRM | lost | `u08-4.md:29` expressly assigns separate rings around contributors and deciders as the error G correction. Together underlines who introduces an amendment and labels contributors. Its response traces the introducer's role, and the independent comparison mentions authority. Neither step carries out the promised separation of contributors from the final decision makers. | Keep the amendment-introducer underline. During the existing response, have students separately ring the people who can contribute a draft and the council that takes the final vote. Check that distinction before releasing students. |
| `d120.md:85-94` | SOFT | handoff | The home route names the Greene paragraph but leaves its sheet unidentified. The home print instructions generated by `lesson.py:2574-2577` name the student page and ticket. The supplied paragraph and Crossing log are separate piece files. A parent preparing the pages independently could miss the backing sheets. | Name *Return to the record* as the source of the Greene paragraph and *Crossing log* as the back of the exit ticket. Tell the parent to prepare both before starting and keep the ticket covered. |
| `d120.md:14,31,57` | SOFT | handoff | The teacher needs the student's day 119 correction and feedback to route the repair. The preceding `days.csv:120` row establishes the correction, but no corresponding material or handback row currently records how it reaches day 120. The day 119 page does not yet exist, so a failed return cannot be established. | When writing day 119, keep the corrected response and private cue by student number for day 120. Record the retained material and state where the receiving teacher finds it on either calendar. |
| `d120.md:106` | SOFT | handoff | Makeups receive a protected opening slot and later coaching, but the final disposition of a completed makeup is implicit. `u10-1.md:68` promises a private cue during the group slot without explicitly returning the checked makeup itself. | Specify that the teacher checks, cues and returns the completed makeup privately during the existing day 121 group slot, then leaves it in the student's folder. |

Counts: 2 FIRM, 3 SOFT  
Day 120: 2 FIRM, 3 SOFT

Data fixes for the lead:

- Add a `materials.csv` row with `material=Day 119 correction`, `made_day=119`, `used_days=119 120`, `kept_in=numbered student folder`, `per=student`, `note=Keep the corrected cause or market response and its private feedback for the day 120 opening. Keep Rome readiness separate.`, `scored=no`.
- The changes to the exit handback rows are listed in the section report. No item stem or answer changes are needed for these findings.

For the layer above: none beyond the section findings already reported.

Checked / not checked:

- Verified all nine item references against `items.csv` and the corresponding wrong-answer rows. The E120 stem matches the section plan word for word, and the repeated independent practice prompt matches its ledger row.
- Checked the day 94 and day 100 preservation instructions, the day 119 correction dependency and the planned day 121 reception.
- Checked all six parts against the section plan, including the 50-minute and 45-minute routes, the missing-record changes, the optional oral exchange as `drop_first`, the sentence frame, both planned questions, the extension and the five-minute exit.
- Confirmed students retain their revised practice drafts on day 120. The lesson checker issued informational notes about the unwritten receiving day. Those notes were not counted as failures.
- The course-specific non-print check reported 748 teacher words, 132 student-page words, 94 home words, 50 classroom minutes, 40 home minutes and zero failures. The ordinary print check was unavailable because the sandbox has no writable temporary directory.
- The adjacent day pages were unavailable. The other readers' independent timing and question reviews were outside this assignment. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:120": {"courses/world-geography-and-ancient-civilizations-ii/u08-4/d120.md": "133f090cb523ab6f"}} -->
