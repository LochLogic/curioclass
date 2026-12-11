STATUS: PASS
Line: unit computer-science-grade-9 1

The contributor read covered the rendered Unit 1 plan, its frame, scope and sequence, all 13 day rows, the grade 9 owner rows and adjacent progression handoffs, and the computer science unit-plan rules. The written plan passes after the shorter-period assessment timing was brought into line with the scope and sequence. The progression, frame and scope were green and the unit was open when work began.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-9/s01.md:98 | FIRM | Timing | The draft assigned the full 40-minute sitting in a 40-minute class. The scope reserves a 35-minute sitting for that period length. | Print directions and use 7 minutes for trace, 4 for writing, 14 for structures and design, 9 for debug and 1 for collection. The remaining five minutes settle the class and distribute pages. |

Counts: 1 FIRM, 0 SOFT.

For the layer above:

- The grade 8 text-project row was last used the year before (grade 8, day 26), so the shared rule 2 specifies retrieval. Grade 9's frame (Unit 1 and Seams) places readiness for students who did not take the elective. Its scope (Earlier-grade rows) and days.csv (days 1 and 13) seat everyone and interpret the same work as retrieval for students who took it. The unit follows that schedule. State the dual purpose explicitly in the frame's Unit 1 row and document the elective treatment under rule 2.
- In the scope's 40-minute path, name day 6's planted-bug task and day 11's test and revision as protected, with shorter build blocks. The generic instruction to move the last worked example on other device days has no separate example to move on these two Application days. The plan keeps those tasks within 40 minutes.
- The frame's For the lead item 3 calls for a course TOOL-ASKS.md. There is no course file yet. The plan uses the registered `code-editor` and prints the paper path. When the course file is opened, record the text view, step-through trace and stated tests for days 2, 4, 6 and 11.
- The mechanically rendered field 2 prints the standards verbatim. The stored plan uses its own words as STANDARD.md requires. Apply the subject quoting rule to the generated view as well.

For the layers below: No section files were read. Carry the numbered repair cards, finished code and paper traces, independent exit evidence, and room-specific steps into section and day materials.

Checked:

- The 13 Day list rows match days.csv word for word. The plan is UTF-8 with LF and contains no writer placeholders or stored skeleton blocks.
- The day 1 readiness trace and day 12 storage, access, change, debug and design samples produce the keyed outputs. Each standard part has assessment evidence. The multi-day design receives written feedback before revision and scoring.
- The timing for the two assessment period lengths and the readiness, build and respond blocks adds up. Device and paper procedures include setup, cleanup, local files and invented data. English and Spanish family notes are present.
- Opened the 2026 standards at the publisher and the language's official Data Structures and license pages. No browser checks remain. The common errors are marked from memory and the invented examples are identified as original.
- `python -X utf8 scripts/check_safety.py` reported all tools clean. The course-wide `unitplan.py check` passed s01.md and reported starter content in s02.md. The runner owns the course gate.

Not checked: section plans, lesson files, the item ledger, or a working editor.

The read found 1 FIRM. Fixed in the unit plan and re-checked: (1) the day 12 time budget now preserves every item in the 35-minute sitting, with directions on paper. `unitplan.py check`: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:computer-science-grade-9:1":{"docs/courses/computer-science-grade-9/s01.md":"a8b52633cfbb8a57"}} -->
