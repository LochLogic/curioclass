STATUS: FAIL  
Line: days computer-science-kindergarten 7-11

I read days 7 through 11 in full and in order, including the teacher pages, home versions, student pages, all 24 practice rows and 23 exit rows. All five days match their scheduled parts and minutes. Every day has observable retrieval, an approved Show response with a teacher move, independent work and an exit for every child. Day 7 has conflicting instructions that exceed the exit allocation if followed literally. Day 9 loses one required independent retry. These two faults prevent a pass.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d007.md:15,57-75 and u01-1/cart.md:7 | FIRM | timing | The generated teacher page imports the cart instruction to have every child explain the sketch in pairs at the exit. The scheduled moon exit already uses 60 seconds for orientation, 3 × 30 seconds for actions, 3 × 2 × 45 seconds for naming and 60 seconds for notes and collection, totaling 480 seconds. A separate cart explanation in 15 parallel pairs adds at least 2 × 45 seconds, making 570 seconds against 480 available. It also conflicts with the private cart follow-up. | In Before class, explicitly limit the imported cart note to its original scene. State that its pair-explanation direction belongs to day 6. On day 7 use only the two private turns and the parallel drawings during On your own. Keep the full moon exit. |
| d007.md:63 | SOFT | handoff | “Replay privacy sort for two” could mean two children or two minutes. The imported board note supplies the help prompt, but the timed prose does not distinguish the help action from sorting. | Use “For two minutes, retry missed privacy moves, including showing a trusted adult the request with the password covered.” |
| d009.md:63-65 | FIRM | handoff | `s02-X8e` asks who can change the rule. Handbacks.csv:44 says all retry. “We chose that change” supplies the answer before children independently replay the strip. Their prediction and movement cannot show whether they still attribute the decision to the computer. | Replace the teacher's supplied answer with a private indication of the chooser by every child during the changed run. Confirm the human choice afterward. Preserve the one-minute model, two-minute independent changed run and three-minute basket task. |
| d010.md:71,110 | SOFT | other | The conditional vase prompt renders as “ask item P10-4” because its item reference follows prose on the same line. The teacher must find the actual question elsewhere during the existing response turn. | End the instruction after “point to that pair.” Put `[[s02-P10-4]]` on its own line so the teacher page prints the question and answer. |
| d011.md:49,53 | SOFT | other | The goal goes in the student plan box while the Change pictures note directs it to the back of another sheet. | Keep the student plan box as the single goal record and attach it to the original strip. Align the piece note and its materials row. |
| d011.md:59-69 | SOFT | handoff | Each driver reports, but the instructions leave the recipient implicit. With three pairs exchanging clockwise, the original makers need the result before revising. | Say that each driver reports the actual tap and comparison to the makers when returning the strip. Include that exchange within the existing four-minute test period. |

Counts: 2 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 7 | 1 | 1 |
| 8 | 0 | 0 |
| 9 | 1 | 0 |
| 10 | 0 | 1 |
| 11 | 0 | 2 |

Data fixes for the lead:

- `items.csv:75` and `wrongs.csv:81`, `s02-X11a`, replace the impossible removal of the fixed tap with the observable overlay error specified in the section report.
- `materials.csv:32`, `change pictures`, use the student page's goal drawing as the retained goal record.
- No day-minute, exit-ID or handback-minute changes.

For the layer above:

- Correct the cart question in `u02-1.md:102` to match the existing `s02-P7-4` row. Day 7 already uses that row.
- Restore the independent human-chooser retry in `u02-1.md:127`.
- Correct the fixed-strip error example above. Neither the intended harbor performance nor its correct answers need changing.

Checked / not checked:

- Both requested day-shape reports passed. The ordinary lesson check encountered the sandbox temporary-directory restriction. The no-browser rerun showed zero failures for every scoped day, and direct non-print checks independently returned no findings. The frame fallback passed. The day 12 NOTE is informational and outside this day verdict. Printed page counts remain unchecked.
- Verified all five 30-minute totals against days.csv, the section plan and the lesson headings. The home totals are 18, 19, 20, 16 and 19 minutes respectively.
- **Day 7.** 3 + 6 + 5 + 8 + 8 = 30. The independent block reserves 30 + 90 = 120 seconds for the initial return, leaving six minutes for routines with concurrent follow-up. The scheduled exit fits exactly before the conflicting cart instruction.
- **Day 8.** 3 + 4 + 4 + 8 + 4 + 7 = 30. The independent block contains six minutes of individual performance after two modeling minutes. The exit uses 60 + 240 + 90 + 30 = 420 seconds. Two spoken observations fit sequentially within parallel pair talk.
- **Day 9.** 3 + 4 + 4 + 8 + 11 = 30. Six independent minutes remain after modeling. The exit uses 5 × 2 × 45 + 60 + 150 = 660 seconds. Six individual spoken observations fit within the ten partner turns.
- **Day 10.** 3 + 4 + 4 + 8 + 11 = 30. Six independent minutes remain after modeling. The exit uses 5 × 2 × 45 + 2 × 30 + 150 = 660 seconds. Placements are simultaneous and the six close observations do not substitute for participation.
- **Day 11.** 5 + 3 + 8 + 9 + 5 = 30. Project work occupies 17 of 30 minutes. The flagged group retains seven individual minutes after its one-minute repair. Group work uses 120 + 240 + 60 + 90 + 30 = 540 seconds. The harbor exit uses 60 + 60 + 30 + 90 + 35 + 15 + 10 = 300 seconds.
- Checked reserved assessment cases, movement, precut materials, food pictures, fictional privacy details, teacher observation limits and alternative response modes. Checked the disclosure language against the health approach and the stated purposes of [Childhelp](https://childhelphotline.org/) and [SAMHSA's crisis-support guidance](https://www.samhsa.gov/mental-health/988).
- Checked day 7's [handwashing guidance](https://www.cdc.gov/clean-hands/about/index.html) and day 10's [archived grouping sequence](https://www.raspberrypi.org/curriculum/archived/key-stage-1/data-and-information-grouping-data). Examined suspect keys against the actual picture sets. No independent full blind key read or classroom trial was conducted.
- The supplied misconception examples rest on memory. Timing estimates and classroom transitions remain untested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:computer-science-kindergarten:10": {"courses/computer-science-kindergarten/u02-1/d010.md": "53fcab0f960997ea"}, "day:computer-science-kindergarten:11": {"courses/computer-science-kindergarten/u02-1/d011.md": "5b0edc93c48911c9"}, "day:computer-science-kindergarten:7": {"courses/computer-science-kindergarten/u02-1/d007.md": "d821d9c153843b58"}, "day:computer-science-kindergarten:8": {"courses/computer-science-kindergarten/u02-1/d008.md": "f67d908450de8be8"}, "day:computer-science-kindergarten:9": {"courses/computer-science-kindergarten/u02-1/d009.md": "689b1cf9de3e50a8"}} -->
