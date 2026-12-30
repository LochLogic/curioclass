STATUS: FAIL
Line: section computer-science-grade-4 3.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 28 non-day pieces, the unit plan and the relevant course rules and ledger rows. I walked the full and shortened schedules for one teacher and 30 students, including the station rotations, repairs, paper alternatives and returns. The scheduled blocks total correctly, but three timing faults remain inside those blocks or outside the scheduled week. The section needs a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-1.md:263-264,273 | FIRM | one-adult | Day 18 requires the teacher to scan individual responses while directing a different exercise. On the full path the remaining 20 marks cost 20 × 3 = 60 seconds, exactly the minute also assigned to guiding two 30-second leaf traces. On the short path the teacher needs 30 + 90 + 90 + 60 + 45 + 75 = 390 seconds for the mark, scan, guided reversal and rescaling, correction, method and case. The block holds 300 seconds. The 90-second overrun remains even with only ten marks rechecked. | Put the two trace directions on My repair trail with arrows and numbered starting points. Explain them before the signal. Have students follow them independently during the scan. Reserve the teacher's full 60 or 90 seconds for checking marks. Keep the correction minute and subsequent repairs. Change d018.md:48,89 consistently. |
| u03-1.md:275 | FIRM | timing | The once-a-week schedule provides no meeting between days 18 and 19. The required supervised return takes two minutes, the delayed-case branch another 5 + 6 = 11, and unfinished work another 5 + 7 = 12. A student needing both requires 25 supervised minutes. handbacks.csv:75 allocates zero minutes and explicitly places the return before class. This breaks lessons.txt:84, which rules out before-class and after-class repair sessions. The two day 18 schedules already use 40 and 30 minutes respectively. | Put the two-minute folder return inside day 19's scheduled practice. Give the delayed-case and unfinished-work branches separate, protected instructional slots with independent work for classmates. Have the lead settle the additional allocation before retaining the promise that both can be completed before day 19. Update d018.md:101 and the handback row together. |
| u03-1.md:154,163,184,193 | FIRM | timing | Two miss branches have no seconds left after scanning. On short day 14 the return, map and deferred match take 180 seconds. The chime response and scan take 30 + 90 = 120, filling the 300-second opening before the required follow-through to eight on a miss. On day 15 the model, response and scan take 60 + 30 + 90 = 180 seconds. The plan borrows time only for widespread misses. A few misses still require private redirection, even when the last student scanned misses. | On short day 14 use the first 15 seconds of the prepared cap model to trace the chime correction when needed, then 45 seconds for the prepared red example. On day 15 authorize borrowing the same minute for either miss branch. Use up to 30 seconds for ten private pointers and the balance for students to verify. Preserve the separate row recheck. Mirror these changes on both day pages. |
| u03-1.md:98,271 | SOFT | timing | The no-copy day 18 preparation estimate is especially tight. Five minutes to stage the three board sources leaves no separately counted time for preparing individual grids, maps and completed private charts. Even ten words-only charts at 20 seconds each would consume another 200 seconds. The actual preparation time is untested. | Give the no-copy path a separate preparation estimate based on the number of private charts. Prepare reusable covered chart masters and notebook layouts in advance, and specify how words-only writers receive the correct version privately. |
| u03-1.md:130,136 | SOFT | timing | The one-minute posting round is feasible with prepared cards, but fragile with actual books. Each checking student must verify two books, giving at most 30 seconds per book before allowing for posting and access to the shared table. | Preassign book numbers and checking partners, place books beside their corresponding row positions and have each checker verify the first available row while the second is being posted. |

Counts: 3 FIRM, 2 SOFT

Data fixes for the lead: In `handbacks.csv:75`, change the day 18 to 19 return from `where=Warm-up, minutes=0` to `where=own, minutes=2`, with the note “Return marked retries and any delayed case privately in folders during the first two practice minutes. Correct or verify one cue.” Record the additional supervised repair and retry slots once their instructional allocation is settled.

For the layer above: `scope-and-sequence.md:9-12` establishes one weekly meeting. `s04.md:89` already allocates all 40 or 30 minutes of day 19. Explicitly reserve two of its 20 or 15 practice minutes for the return. Provide scheduled instructional time for the separate 11-minute delayed-case and 12-minute unfinished-work branches, or revise the response allocation so those branches fit existing meetings. The current timetable cannot supply the promised 25 minutes between meetings.

For the layers below: Carry the three section findings into days 14, 15 and 18. Day 14 also has a separate widespread-error timing fault below.

Checked / not checked:
- Checked full and short schedules, 15 pairs, four stations, one screen, paper alternatives, home schedules, material quantities, returns, marking and repair branches.
- Checked the section's day 16 and 17 schedules against their allocated minutes. Their day files were outside this read.
- Ran the read-only course shape command. Mechanical reports, question quality, answer keys and instructional handoffs belong to the other readers under the narrowed brief.
- No unsafe handling or disclosure requirement found.
- Timing is a desk simulation using the stated costs. No classroom trial, rendered-page inspection or outside research was performed. No finding rests on remembered curriculum evidence.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, all 26 non-day pieces, the unit plan and the relevant course and ledger rows. The assessment pictures agree with their intended counts. Two faults remain in the practice evidence. A retrieval sheet supplies the answer, and several repairs reuse results students have already worked out. The section needs another contributor read after correction.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `chimes.md:15-19`, `u03-1.md:154` | FIRM | key | The answer to `s03-P14-1` is printed in the station map. The row for the new entrance gives both “Riders” and “Short walk.” Those two phrases supply everything required by `items.csv:159`. A child can copy them without comparing the routes. This breaks `lessons.txt:37,46`. | Replace the descriptions of the walks with two routes from the same starting point to the platform, using six equal path segments for the old entrance and three for the new one. Keep the rider and entrance labels. Ask the existing question before revealing the comparison. |
| `u03-1.md:80,187,269`, `repair.md:20-27` | FIRM | key | The changed inputs used to check repairs repeat earlier solutions. Day 15's five spaces of two already gave ten on `d014.md:43`. Its supposedly changed pair of stories 12 and 4 was already sorted on day 13 and retained. Day 18 uses the exact leaf records 41 and 43 whose ascending and reverse orders students established on day 13. The home directions explicitly bring back that completed Print rack sheet. This breaks the fresh repair rule in `lessons.txt:44` and the section's own changed-input direction at line 74. | Keep the old work for coaching. For the day 15 scale check, finish with nine spaces of two, giving 18. For the row recheck, give changed editions of books 12 and 4 with 68 and 62 pages respectively, asking students to determine the order before showing 4 then 12. Give day 18 fresh leaf cards `43 leaf 37` and `41 leaf 33`, with no completed rack in view. Expect 41 then 43, then the reverse. Update the corresponding teacher directions, practice key and rows below. |
| `u03-1.md:271`, `d018.md:74` | SOFT | key | The no-copy directions call for prepared notebook headings. They do not distinguish a task heading from the two column headings a student may need to supply for R1. A student retrying missing headings could receive that part already complete. | Specify that the notebook may have the task title and work code, but the strip table space remains blank whenever headings or structure are being retried. |

Counts: 2 FIRM, 1 SOFT.

Data fixes for the lead:

- `items.csv`, `s03-P15-4`, change the last instruction to “Try nine spaces.” Change the answer and meeting sample to “Six and then eighteen.” Change the required counts in `steps` accordingly. Change the incorrect sample and `wrongs.csv` entry to “Three and then nine.”
- `handbacks.csv:76-77`, retain the shared recheck of stories 12 and 4 and specify changed page counts of 68 and 62.
- `items.csv`, `s03-P18-2`, change the answer, required evidence and meeting sample to “41 leaf 33, then 43 leaf 37. Reverse to 43 leaf 37, then 41 leaf 33.” Change the incorrect sample and `wrongs.csv` entry to “41 leaf 37, then 43 leaf 33.”
- `materials.csv:40`, specify that the saved rack is for coaching and the new leaf records are on My repair trail. Raise the versions of changed items and days.

For the layer above: none. The unit plan allows fresh repair inputs without changing its goals or assessment cases.

For the layers below: The day 14 station question and day 15 and 18 repairs inherit the faults above. The separate day-level key findings appear in the days report.

Checked / not checked:

- Checked the readiness, practice, exit, assessment and retry evidence against the supplied cards, tables, diagrams, SVG code and teacher keys. Confirmed the original book ordering and category totals, lantern tallies, boat and brush inventories, tile counts and decision-map quantities.
- Checked source rows 13A to 13C against the [archived database unit](https://www.raspberrypi.org/curriculum/archived/key-stage-2/data-and-information-flat-file-databases), [resource terms, section 4](https://teachcomputing.org/terms-conditions) and [Independent Content Review](https://media.teachcomputing.org/Extracts_from_the_Independent_Content_Review_for_the_NCCE_9206cf513c.pdf#page=8). The sources support the instructional sequence and Year 5 placement. The classroom data are original inventions.
- The expected errors A to H are explicitly from memory in `errors.csv` and `s03.md:89-98`. No finding depends on assuming their frequency.
- Checked question content for unsafe requests and personal disclosure. Found none.
- Mechanical checks, timing and hand-off audits were excluded by the assigned reader split. I inspected drawing code without judging rendered appearance.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 27 non-day pieces, the unit plan, the applicable course rules and the relevant ledger rows. I traced the promised activities, materials, returns and repairs through the assigned days and their neighboring pages. The assessment and retry evidence agree across the section plan and item rows. Three discrepancies remain in the planned sequence and the record carried forward.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-1.md:262-269` | FIRM | handoff | `s03.md:104` assigns day 18 three opening minutes, five feedback minutes, ten repair minutes and fourteen independent retry minutes, in that order. The section gives one feedback minute before repair and puts the other four into an optional comparison after repair. A teacher following the section releases students into repair before completing the feedback allocation promised by the unit. | Keep three return minutes. Give three minutes to the feedback signal, scan and correction, then two to comparing the cue with a corrected example. Follow with ten minutes of actual repair, fourteen of retries and eight of collection and closing. Update the day 18 block, its day page and `check_min` together. Preserve the separate 30-minute route. |
| `u03-1.md:132-136` | FIRM | handoff | `s03.md:76` requires station pairs to enter three rows and **then** check the whole table on paper. The short station route checks the entire sorted paper table before the four entry turns. That check cannot catch a mismatch introduced during those turns. The regular route also allows checking while the last pair is still entering records. | On the short route move the one-minute whole-table comparison to immediately after the four rotations, retaining the final solo minute. On the regular route require each pair to compare its entered rows with its originals before leaving the device and reserve the completed-table check for the end of the rotation sequence. State the corresponding order in `d013.md:81,99`. |
| `materials.csv:36` | FIRM | handoff | The `data record` row says to carry results privately to day 24, but `used_days` stops at 18. `s03.md:26`, `record.md:16` and `s04.md:59` explicitly require the original record to be read beside the day 24 sitting, unscored. The future materials list loses a required record. | Add `24` to the `data record` row's `used_days`. Have the day 24 writer name that record in the teacher's materials and retain its unscored status. |
| `u03-1.md:187-193` | SOFT | handoff | The future report-view route gives entry only the remaining four layout minutes, or three after a signal repeat. `s03.md:76` specifies five minutes, split equally. The current handwritten route remains available and carries the complete revised product. | Before activating the report view, reserve five entry minutes with equal turns and locate the separate row recheck explicitly without reducing either writer's entry time. Keep the present paper route meanwhile. |
| `u03-1.md:291` | SOFT | other | The section describes sections 1.1 and 2.1 as planned only. Their day files now exist, including the receiving references to the club door, device life, numbered steps and previous retries. The supplied review materials still make the activities possible. | Remove the obsolete status sentence. Retain the specific reminders and supplied examples. |

Counts: 3 FIRM, 2 SOFT

Data fixes for the lead:

- `materials.csv:36`, `material=data record`, change `used_days` from `13 14 15 16 17 18` to `13 14 15 16 17 18 24`.
- `days.csv:19`, `day=18`, change `check_min` to `Groups return 3; Groups feedback signal 3; Groups extra comparison 2; Groups repair 10; On your own 14; Exit ticket close 8` alongside the first finding. Keep the error-specific handbacks in the repair part.

For the layer above: none.

For the layers below: Apply the two section-level sequence fixes to days 13 and 18. The independently identified day faults appear in the days report.

Checked / not checked:

- Checked the unit's three standards and owned assessment items, four daily evidence forms, three retry forms, error register A through H, carried models, materials, practice sheets, family note and private record.
- Checked the day 12 return, days 13 through 18 return chain, day 19 receiving plan and day 24 record requirement. Days 19 and 24 have no written lesson pages yet.
- Both requested `dayshape.py report` runs reported zero exceptions. `frame.py check computer-science-grade-4` reported zero failures.
- The full filtered `lesson.py check` stopped because the sandbox has no usable temporary directory. The course-filtered checker with printing disabled reported zero failures across all six section days and 27 pieces. Printed fit was not checked.
- This was the assigned promises-between-pages read. Independent timing and question-quality judgments belong to the other readers. No outside research was required for these findings. The plan identifies its expected errors as from memory. No finding relies on outside memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:computer-science-grade-4:3.1": {"courses/computer-science-grade-4/u03-1/boats.md": "4201be8cd77a9215", "courses/computer-science-grade-4/u03-1/books.md": "27437678f68cef1b", "courses/computer-science-grade-4/u03-1/brushes.md": "000f760fb31c3f02", "courses/computer-science-grade-4/u03-1/buttons.md": "b1783ef070eb6bd9", "courses/computer-science-grade-4/u03-1/cases.md": "2de43f1f6a1aff55", "courses/computer-science-grade-4/u03-1/chart.md": "89a3c9780cd46a36", "courses/computer-science-grade-4/u03-1/chimes.md": "d5a519f4e99debc9", "courses/computer-science-grade-4/u03-1/comparison.md": "871375272d229f24", "courses/computer-science-grade-4/u03-1/crew.md": "84666e013ddfbb58", "courses/computer-science-grade-4/u03-1/envelopes.md": "521a421387198303", "courses/computer-science-grade-4/u03-1/fair.md": "8eeffe48e250cb84", "courses/computer-science-grade-4/u03-1/family.md": "d5bd6e68e2850f36", "courses/computer-science-grade-4/u03-1/fans.md": "73689d838738ab7c", "courses/computer-science-grade-4/u03-1/key-practice.md": "9ef24706f1fd9297", "courses/computer-science-grade-4/u03-1/lanterns.md": "af8bce2b2490761d", "courses/computer-science-grade-4/u03-1/models.md": "3065d74d4b704edf", "courses/computer-science-grade-4/u03-1/opener.md": "cfb644e022c26c6b", "courses/computer-science-grade-4/u03-1/pool.md": "c3ae35b32d5bb79b", "courses/computer-science-grade-4/u03-1/rack.md": "3f1048de01a5a12e", "courses/computer-science-grade-4/u03-1/record.md": "9c7a5bafd21d3520", "courses/computer-science-grade-4/u03-1/repair.md": "5d7474d3b0be52b0", "courses/computer-science-grade-4/u03-1/report.md": "7a955273d54d1efc", "courses/computer-science-grade-4/u03-1/rulers.md": "40e6568590d577d9", "courses/computer-science-grade-4/u03-1/stamp.md": "7b7938a4dc6a4756", "courses/computer-science-grade-4/u03-1/strips.md": "e4877c3d5c301380", "courses/computer-science-grade-4/u03-1/tiles.md": "703e1a585b337591", "courses/computer-science-grade-4/u03-1/zippers.md": "f817c52863858cf0", "docs/courses/computer-science-grade-4/u03-1.md": "e62dd2b37fbf219a"}} -->
