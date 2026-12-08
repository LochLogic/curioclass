STATUS: PASS
Line: unit math-grade-1 08 (trusted final read)

Read docs/courses/math-grade-1/s08.md in full against the frame (unit 8 row, source-map row for 1.8, course-level checks), the scope and sequence (unit 8 section, practices table, focus table), days.csv rows 147 to 160, the progression rows the review touches (m1-fluency-within-10, m1-add-sub-within-20, m1-properties-strategies, m1-all-problem-types, m1-count-to-120, m1-two-digit-place-value, m1-ten-as-unit), DEFAULTS.md, the lens and the rubric. Day span, sections, kinds (1/4/5), minutes per part, the focus figure (540 of 540, day 160 excluded), the embedded closure, response in day 160's final ten minutes and the reuse of the day 148 and days 149 to 150 records all match. R1's 47 shown two ways matches the frame's lesson 8 adaptation. Every key is correct. As found, the read was FAIL on one FIRM. Field 5 had no item row naming 1.NBT.B.2 and 1.NBT.B.2c for observe days 158 and 159, which days.csv codes that way, so unitplan.py check failed four times. This is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:46-49 | FIRM | field does not match data (unitplan.py, 4 failures) | days.csv marks 158 and 159 observe with codes 1.NBT.B.2; 1.NBT.B.2c, but field 5's day table was empty, and R1 and R2 name only 1.NBT.B.2 | Added rows 158 and 159 with code cell "1.NBT.B.2; 1.NBT.B.2c". Each points to R1 or R2 (and exit 159's 70 for the zero-ones case) as practice reasoning, with the score staying with day 92 P and not rescored (done) |
| s08.md:38 | SOFT | prompt and key | The day 154 retrieval prompt "picture one change story" does not give 7 + ? = 12, but the key assumes it | "A picture shows a change story for 7 + ? = 12; name the before, change and after. Key: 7, 5, 12." |
| s08.md:77 | SOFT | goal map against exit | The goal map's 151 exit shape is "Says a new addition fact to 10 aloud"; the U3 exit has children show 7 + 2 on a frame and mark a helping fact | Align the goal map text with U3 |
| s08.md:92-98 | SOFT | sources | Every error letter is "From memory" | Replace with teacher records, as field 6 already says |
| s08.md:20 | SOFT | wording | "Ten of ten lessons chiefly address major work" counts day 160, which has no codes in days.csv | Say nine coded lessons plus the riddle closure |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: none found. Section 8.3's item rows were not opened.

Checked:
- Day span 151 to 160, sections 8.1 to 8.3, kinds, goals, codes, assessed days (observe 158 to 160) and retrievals (151, 154, 158) against days.csv
- check_min against every U6 row (5 + 50 + 5); internal practice splits (10 + 15 + 10, 15 + 10 + 10)
- Response on day 160: 4 + 4 + 2 minutes, last in the day
- All keys: 6 + 3, 8 - 3, 82, 7 + 2, 10 - 7, 8 + 7, 13 - 6, 9 + ? = 15, 17 - ? = 8, 18 - 7, 16 - 9, 98 to 103, 108, 74, 70, 36, 47, 69, 53; the error letters and their examples
- Limits (within 20, counting to 120, riddles within 99, no new ownership); twelve story cells across 154 to 156
- MP.1 and MP.3 tasks against the frame and the scope practices table
- Sources: the Progressions 2023 page ranges agree with the progression rows; EngageNY G1 M6, CC BY-NC-SA 3.0, used for sequence only
- Safety and paper path; sensitivity (shared class items)
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s08.md field 5: added the day 158 and 159 item rows naming 1.NBT.B.2 and 1.NBT.B.2c, as practice reasoning only with no rescore.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-1:8": {"docs/courses/math-grade-1/s08.md": "d4787a62798e956c"}} -->
