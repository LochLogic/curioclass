STATUS: FAIL
Line: unit social-and-emotional-learning-grades-3-to-5 18

I read s18.md in full alongside its plan_facts view, the frame row and the lines naming unit 18, the scope section and course-level checks, and days.csv rows 182 to 192. I also read the sel.csv rows for the eight g5 skills and their g4 assumes rows, the APPROACH, the lens and health APPROACH's disclosure steps. As found, the plan mostly agreed with the layers above. The day list matches days.csv word for word, the sections and kinds match, and the day 191 map matches the note: page items 1 to 4 cover RD4, RD7, SA2 and SA4, the rehearsal covers RD1, and revised products from 184, 187 and 190 cover RD6, RD3 and SA1. Retrieval prompts sit at the grade 4 depth, and the hand-ons to grade 6 match the frame. The timings add up (190: 5+16+5+3+1, with 30 webs at 10 seconds each; 187: 5+4+3+5+4+4+5; 191: 3+3+18+6, with 8+7 = 15 pairs; 192: 5+20+5). The once-weekly path runs 5 sessions, matching the frame, and the pick-up controls match the frame. Two FIRMs were found and both are fixed: a school-day span that contradicted the day list, and disclosure steps short of health's steps.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s18.md:3 | FIRM | contradicts itself and days.csv | The header gives "school days 134 to 159", but the day list and days.csv give 454 to 479. The header's numbers are grade-year days and are not labeled as such. | Now reads "grade 5 school days 134 to 159, band school days 454 to 479". (done) |
| s18.md:25 | FIRM | safety and disclosure | The frame and days.csv day 182 call for health's steps. The disclosure line left out naming the next adult to the child, and its home line did not name the national child abuse hotline and 988 by purpose, as health APPROACH requires. | Added "name the next adult to the child". The home line now names the National Child Abuse Hotline (1-800-422-4453) and 988, and says a disclosure is not handled alone. (done) |
| s18.md:61 | SOFT | item | Page 4's stem ("explaining her decision despite what it could cost") hints that the costly honest choice is expected. | Say "Give Paz one line saying what she does and why." |
| s18.md:71 | SOFT | time | The once-weekly Application gives 10 minutes for gloves, getting there, pick-up, return and washing, against 12 for the same steps on the full path. | State the shorter pick-up (about 3 minutes). |
| s18.md:130-134 | SOFT | APPROACH field 9 | The family note gives the cue and the activity but not each skill's steps. | Add the card words in both languages. |
| s18.md:136-142 | SOFT | APPROACH field 10 | There is no explicit "no claim of effect" line. | Add one sentence. |
| s18.md:92 | SOFT | case | The day 185 exit uses snow shoveling, and the unit runs in weeks 27 to 32 (spring). | Optional: use a season-neutral path task. |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (unitplan.py reports no u18 lines). Generator note: scripts/unit_skeleton.py (line about 1731) writes the span as grade-year "school days" without saying so, while days.csv `school_day` counts across the band. It should print both, as s13 to s16 do by hand.

Checked:
- The day list against days.csv (every cell), the header, the sections and the kinds
- The field 2 models, hold and withdraw days, and the cases against the frame row and sel.csv notes
- The retrieval rows against the g4 rows, plus the leave-out bridge for day 188
- The field 5 evidence map against the day 191 note, look-fors, sample answers and ownership by section
- The day exits as new cases
- The arithmetic for 187, 190, 191 and 192 and the once-weekly path
- Safety (gloves, checked ground, no glass, sharps or medical items, the trip policy), sensitivity (no own move, family or culture asked) and disclosure
- The places record
- unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s18.md header: the span now gives both grade 5 school days (134 to 159) and band school days (454 to 479).
2. s18.md field 2, disclosure paragraph: added "name the next adult to the child" and the hotline and 988 by purpose for a home teacher.
unitplan.py check: 0 failures on s18.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-3-to-5:18": {"docs/courses/social-and-emotional-learning-grades-3-to-5/s18.md": "395399fd8a2b8dd2"}} -->
