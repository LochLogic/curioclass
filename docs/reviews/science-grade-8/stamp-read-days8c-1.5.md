STATUS: PASS
Line: days science-grade-8 23-26

This is my full read at 2b03d93cc plus a read of every change up to 6fc0a3b9c. The one FIRM fault is settled. All six SOFT findings are settled. Nothing new was found.

## Findings from the full read, as they now stand

| file:line | Was | Now | What the page says now |
|---|---|---|---|
| `data/plans/science-grade-8/items.csv:182` (s02-R2), printed at `courses/science-grade-8/u01-5/d026.md:133` | FIRM | settled | "Then someone holds a dark card between the mirror and the eye. Explain what the eye sees now." It no longer says that the light is stopped. The drawing box draws out the two straight lines, the stem draws out what the eye sees, and the printed line "What happens, and why:" draws out the reason. All three look-fors are still asked for, and the listed wrong answer (light bends around the card) can now show. |
| `courses/science-grade-8/u01-5/d025.md:110` (E3) | SOFT | settled | The constant is a table row (3, 3, 3 and 4, 4, 4). Students must find which row does not change. |
| `courses/science-grade-8/u01-5/d026.md:93` | SOFT | settled | The teacher glances at items 2 and 3, adds missed students to the day 27 list, and scores neither. |
| `courses/science-grade-8/u01-5/d026.md:56` | SOFT | settled | Names the screen, and what to do with no screen. |
| `courses/science-grade-8/u01-5/d023.md:64` | SOFT | settled | Uses the list from the day 22 page and anyone seen mending part (b). The teacher has both. |
| `data/plans/science-grade-8/handbacks.csv` | SOFT | settled | Five new rows return E1 on day 28, E2 on 29, E3 on 31, E4 and E5 on 32. They match d025, the section plan and the scoring days. |
| `PREP-TABLE-17-26.md:34` | SOFT | settled | The day 24 lane row now has one rice bag. |

New findings: none.

## Checks on the change

- `check_day` on the four days and `check_piece` on the ten pieces, run again: no failures, notes only.
- All student pages printed again with Chrome. Page counts are unchanged. Day 25 is still two sides: both tables, both grids and every line of item 3 fit on side 2. Day 26 side 2 was looked at too.
- The two readiness items are now filed under section 1.5, day 26, which is where they are given. They stay unit 2 items.

## What was read and checked at 2b03d93cc

- Read in full: days 23 to 26, the opener, every piece in `courses/science-grade-8/u01-5/`, the section plan, the unit plan, days 21 and 22 with their tickets, and the prep table. Read in part: days 8, 9, 10, 13, 14, 15, 17 and 20. Not opened: days 12, 16, 18 and 19; only a few lines of day 11.
- Every item solved from the student page before the key was used. All keys are right: lamp medians 6, 8, 9, 4; retest medians 2/4/7, 3/5/8, 3/5/8; E1 7 newtons on each, 12 down to 7; E3 36 and 32 joules; cards 6 newtons, 9 meters, 2 meters per second, 192 joules, insert C, 5 and 15.
- Points: E1 12 with its drawing, E2 15, E3 15, E4 4, E5 4 = 50.
- Preparation minutes: 10, 12, 6, 10. All four inside the limits. Marking: 10, 15, 15, 10.
- Every class part adds up to its stated minutes. Students not in a small group always have work.
- `check_day` on the four days and `check_piece` on the ten pieces: no failures. Notes only, because days 27 to 32 are not written yet. The whole-course gate was not run.
- Printed with Chrome and looked at, except one sheet (back of the forces card, front of the plans card), read as text only. No text is cut and no drawing misleads.
- Day 25 papers are collected before any answer is read. The day 26 answers stay in a closed folder until the last 4 minutes of Partners, and close before the exit.

## Where each exit and end question was taught, and the search for its answer

Lines are in `courses/science-grade-8/`. The search covered student pages, tickets and printed pieces.

| Question | Taught at | Answer in what students hold? |
|---|---|---|
| X23 (a) | u01-5/d023.md:45-54 | no |
| X23 (b) | u01-5/d023.md:60-62 | no |
| X24 (a) | u01-5/d023.md:49-58, d024.md:47-55 | no |
| X24 (b) | u01-5/d024.md:51, item E5 (d) | no |
| E1 (a) | u01-2/d010.md:54-60; u01-5/d024.md:52, 69 | no |
| E1 (b) | u01-4/d021.md:41; u01-5/d024.md:69 | no, the numbers are new |
| E2 | u01-2/d008.md (Teach, P8-4); d009.md (P9-2 to P9-5) | no |
| E3 | u01-3/d013.md (Together, On your own); d014.md (Teach) | no; the constant now has to be read from the table |
| X26 | u01-5/d024.md:63 (P24-3); d026.md Groups | no |
| s02-R1 | readiness from an earlier grade, not taught here | no; no page labels a wavelength or an amplitude |
| s02-R2 | readiness from an earlier grade, not taught here | no; the new stem does not say that the light is stopped |

## Could a substitute run it?

| Day | Answer | The line that decides it |
|---|---|---|
| 23 | yes | d023.md:25, what is in each kit |
| 24 | yes | d024.md:61-63, roll once each, then uncover one row at a time |
| 25 | yes | d025.md:42 and 44-48, what to hand out, and the times |
| 26 | yes | d026.md:25, which card goes with which letter |

## Browser checks

None needed. The cases and numbers are invented for practice. No source page was opened, and the credit links were not tested.

## Faults in the layer above

- Still open, not in this section: `docs/courses/science-grade-8/s02.md:38` words the light item as "if an opaque screen blocks the reflected path". The day no longer copies it. Fix when unit 2 is next opened: "Predict what the eye sees if an opaque screen is held in the reflected path."

<!-- read-hashes {"day:science-grade-8:23": {"courses/science-grade-8/u01-5/d023.md": "8a0c61e96d9ff1af"}, "day:science-grade-8:24": {"courses/science-grade-8/u01-5/d024.md": "aff2d66e22e856f6"}, "day:science-grade-8:25": {"courses/science-grade-8/u01-5/d025.md": "55978e52fd8713c4"}, "day:science-grade-8:26": {"courses/science-grade-8/u01-5/d026.md": "7ca86b8b05307149"}} -->
