STATUS: FAIL
Line: unit english-language-development-grades-3-to-5 12

Read cold: s12.md in full with its facts view (plan_facts.py), against the frame's unit 12 row, seams, course-level checks (grade 4 mid-year and year-end) and ELA grade 4 cross-subject rows; the scope's unit 12 section and grade 4 year map; days.csv days 214 to 231 (and 232 to 234); progression rows g4-la-narrate and g4-si-narrate with one hop to g3 and g5; the ELD approach, lens, rubric, UNIT-PLAN fields and the AGENTS.md read bullets; the host story "At the Tide-Pool Fork" (g4-u2-04) and the ELA unit 2 day list. The day list, kinds, codes, frames per entry point and withdrawal days, retrieval, assessment, respond day and seams all match the layers above. The end test fits its minutes, and every item has look-fors and two samples per entry point. One FIRM was found: the error register named the frame and the progression rows as the sources for four errors that those sources do not describe. It is fixed. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:131-134 | FIRM | unsupported claim | The error register's Source column cites "Unit 12 frame, theme task", "g4-la-narrate, pacing", "g4-la-narrate and g4-si-narrate, sequence" and "g4-si-narrate, follow-up" for errors A to D. None of those rows describes these errors. | Done: each source now reads "From memory (met on day 215 / 216 / 222 / 218)", and field 10 (line 158) adds "The error register (field 6) is from memory." |
| s12.md:11 | SOFT | host fact, source to check | Day 216 takes apart "one sentence at the host choice" and marks when the action happens, but section 1 of "At the Tide-Pool Fork" has no time clause. Its time clauses are later ("When the view cleared", "while we were looking at the ink"). The plan says the host was not inspected (field 10, "source to check"). | Name the sentence: use "A large fish moved into the channel." with "a pale, open patch" for the noun group, or move the dive to "When the view cleared, a single arm began to move again." (route 2A). |
| s12.md:11, 146 | SOFT | host timing | ELA reads the story whole first on host day 63 (band 223), so days 214 to 216 meet it about nine days ahead of ELA. It runs, since the teacher reads it aloud. | Add "ELD reads the opening aloud; ELA reads the whole story on host day 63." |
| s12.md:146 | SOFT | field 8 | The model text is not named by title (APPROACH field 8). | Name "At the Tide-Pool Fork" (Curio Class, g4-u2-04). |
| s12.md:38-40 | SOFT | wording | A leftover stub line ("Earlier rows this unit assumes ...:") is followed by nothing. | Delete the stub line. |
| s12.md:83 | SOFT | time | One minute a student covers the recount, the teacher's own recount and the student's follow-up question. That is tight but within the frame's "about a minute". | Give the teacher's recount once to each group of four before the turns, so each minute holds only the student's turn. |
| s12.md:49 | SOFT | wording | The field 5 opening repeats the days.csv goal ("Day 229 (End-of-unit assessment): End-of-unit assessment, day 1: ..."). | Shorten it to "Day 229." |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none required. Note for the frame owner: the unit 12 row says "Alongside the same ELA unit's story", but ELA first reads the story on host day 63 (band day 223), the tenth day of unit 12. Suggested wording: "Alongside the same ELA unit's story (read whole in ELA on host day 63; ELD reads its opening aloud first)".

For the layers below: none (no section plan for 12.1 was opened).

Generator notes: none for s12.

Late leans:
- g4-la-narrate leans on ela:e4-narrative (overlap, ELA week 13): (d) stands as written. ELD teaches its own scene form (216, 219, 220), and the lean is not required for any day to run. A just-in-time note on the story's ELA reading day is suggested above (SOFT).

Checked:
- Day list against days.csv (word for word, via unitplan.py), kinds 5/3/7/2/1, codes per day.
- Frames per entry point against the progression rows; withdrawal: levels 5 and 6 LA after 219 and SI after 222; levels 3 and 4 on 226; levels 1 and 2 cloze off on 228, before 229.
- Retrieval on 215 (3 + 3 + 4 = 10).
- End-of-unit assessment: "The Second Flag" is new and not found elsewhere in docs/ or data/; the key for items 1 to 6 against the passage (the three-action pause, the turn back); look-fors and meets/not-yet pairs at each entry point; accommodations; entry-point moves.
- Time: day 229 (4 + 3 + 3 + 18 + 2), day 230 (3 + 22 + 3 + 2, with 15 interviews inside the 22), day 231 (3 + 20 + 5 + 2), marking 90 minutes.
- Seams: days 232 to 234, 291, 303 to 305 and 322 against days.csv; the host-teacher note.
- Family note in English and Spanish; sensitivity (an invented episode always allowed, no personal danger story); APPROACH unit fields 1 to 10.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s12.md field 6 (lines 131 to 134): the four Source cells now read "From memory (met on day N)"; field 10 (line 158) states that the error register is from memory.
unitplan.py check: 0 failures on s12.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:12": {"docs/courses/english-language-development-grades-3-to-5/s12.md": "1601af108d4d5bd8"}} -->
