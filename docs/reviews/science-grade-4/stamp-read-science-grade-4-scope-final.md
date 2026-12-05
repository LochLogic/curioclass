STATUS: PASS
Line: ss science-grade-4 (trusted final read)

I read docs/courses/science-grade-4/scope-and-sequence.md and data/plans/science-grade-4/days.csv (120 rows) in full. I judged them against frame.md, the course's rows in frames.csv and course-list.csv, the 14 grade 4 rows of data/progressions/science.csv, DEFAULTS.md, the science rubric and lens, ngss-pes.txt and calendar.csv. The units, day spans, school days, weeks, minute budgets, readiness and response days, and course-level check placement all agree with the frame. Every owned row and expectation is taught before it is assessed. The read found four FIRM faults. Three were places where the scope's wiring and check tasks contradicted the frame, and one was where days.csv and the scope disagreed on whether day 18 teaches or retrieves a grade 1 row. All four are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:146 | FIRM | contradicts frame and days.csv | The scope sets "30 two-minute wiring turns, ten per day" on days 20 to 22. The frame sets 20 minutes a day: 90 seconds per child plus five minutes of setup and resets. days.csv days 20 to 22 plan 15 minutes of turns plus 5 of setup. | Replaced with "reserve 20 minutes a day for a different group of ten: each child wires for 90 seconds, with five minutes a day for setup and resets, so all 30 get a turn" |
| scope-and-sequence.md:135; days.csv day 74 | FIRM | contradicts frame (check 2) | In the frame, each child creates two distinct codes for one message, shows how each decodes and compares them. The scope and day 74 had the child write one code and compare it with two given codes. | Scope: "two distinct codes of the child's own for one new message, each decoded and compared against criteria and limits using given two-condition data". Day 74 goal, note and shows changed to "create two distinct codes for one new message and compare them using given test data" (shows phrase keys kept on the same items) |
| scope-and-sequence.md:136; days.csv day 118 | FIRM | contradicts frame (check 3) | In the frame, each child sketches or describes two different designs and compares them under two given conditions. The scope said "add/compare several solutions" and the day 118 note said "Add a solution to two given ones". | Scope: "sketch or describe two different designs and compare them against goals and limits under two given conditions". Day 118 note: "Sketch or describe two different designs, explain how each reduces harm and compare them against goals and limits under the small/large conditions using site evidence" |
| days.csv days 18 and 94 | FIRM | scope vs days.csv; readiness rule | The scope and progression say day 18 explicitly teaches the materials-light part of s1-light-materials, and day 94 is its current-year retrieval. days.csv instead put the row in day 18's `retrieves` column (with a "Refresh" note), which treats a grade 1 row as a retrieval, and left day 94's column empty. | Day 18 `retrieves` emptied; its note now reads "Teach the materials-light part of s1-light-materials explicitly". Day 94 `retrieves` set to s1-light-materials (its note already says this) |
| days.csv day 58 | SOFT | candidate wording | The scope puts the photographed local landform on day 58. The day 58 note says "teacher photographs replace a trip", but the goal and items name only invented records. | None here; listed for the layers below. A goal change fails the shows/items gate until an item exists. |
| days.csv day 15 | SOFT | column use | Day 15 holds the frame's sunlight-warming readiness in its note, but `assess` is `observe`, while days 41, 56, 76 and 93 use `readiness`. sequence.py recognizes the note. | Accepted |
| days.csv days 57, 62, 65, 67, 83, 99, 104 | SOFT | column use | Retrievals the scope names are in each day's note but not in the `retrieves` column | Accepted |
| scope-and-sequence.md:58 vs days.csv day 36 | SOFT | organization | The scope says six groups rotate through four observation stations. days.csv runs four adult demonstrations in two half-class views. The minutes (45) are the same and the safety is stronger. | Accepted |
| scope-and-sequence.md:80 | SOFT | spelling | "centimetres" (UK spelling), already in the lint baseline | Accepted (line not otherwise edited) |

Counts: 4 FIRM, 5 SOFT.

For the layer above: none.

For the layers below:
- Day 74 items (C-E74-create and C-E74-compare) and the u04 check pages still need to ask for two codes of the child's own, not one code beside two given ones.
- Day 118 items (C-E118-add and C-E118-compare) still need to ask for two designs of the child's own, not one added to two given ones.
- Day 58's page and items use only invented records. The scope's photographed local landform needs a real place in the day.
- Day 105's note adds "Light supplies energy for making food". That is grade 5 content (5-PS3-1) and outside s4-structures-function's stated scope; the day's reader should check it.

Checked:
- Units: 15 + 23 + 15 + 17 + 17 + 24 = 111 unit days. Add 6 check days and 3 respond days for 120. Names and order match the frame.
- Every unit's internal day-block split matches its span: 6+6+3, 8+6+5+4, 6+6+3, 10+3+4, 6+8+3 and 5+5+9+5.
- school_day = ceil(day x 5/4) on all 120 rows (checked by script). The claims about weeks 1 to 4, 4 to 10, 11 to 14, 15 to 19, 20 to 24, 24 to 30, the checks in weeks 10, 19 and 30, and the day 41 response in week 11 are all right.
- calendar.csv grade 4 checks: ELA weeks 16 and 32, math weeks 12, 23 and 31, social studies weeks 8, 21 and 27. The scope's stagger claim holds.
- Readiness is in the last ten minutes of days 15, 41, 56, 76 and 93, with responses inside days 18, 43, 59, 78 and 95, matching the frame and progression rows. Day 41 splits 2+2+4+2 = 10; day 43 splits 3 x 5 = 15.
- Minute budgets all total 45 minutes. Unit end days: 14, 36, 55, 71, 92, 115 and 116. Course-level checks: 39, 40, 74, 75, 118 and 119. Days 20 to 22: 20 + 25.
- Materials: 18 + 28 + 24 + 21 + 7 + 23 = 121 dollars. Each unit's line items add up, and every unit is under the 30-dollar ceiling.
- Shorter path: the ten fold days are all unassessed, and 5,400 - 4,950 = 450 minutes.
- Codes: all 15 codes exist in ngss-pes.txt (14 grade 4 codes plus 3-5-ETS1-2). There are no `~` codes. Each of the 14 owned skills is taught before its end slot and sampled in a course-level check. No other grade's code is claimed. The `assumes` orders hold.
- Every same-year cross-subject school-day window matches the frame's Cross-subject table.
- Safety controls in the scope and the checked days.csv rows match the frame and progression rows: guarded lane and impact eye protection, low-voltage circuits, drum eye protection, sunlight never viewed and no lenses, splash goggles for erosion and flood work, latex-free shake table, adult-only sealed dissection, and pollen and celery allergy checks.
- sequence.py check science-grade-4: 0 failures, before and after the fixes. It prints advisory notes; one says s1-signal-device "wants retrieval". The scope's grade-number rule correctly counts grade 2 and 3 retrievals as non-resetting, so the readiness check stands.
- frame.py check: "frame science-grade-4: 0 failure(s)".

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md, materials section: the days 20 to 22 wiring turns now match the frame (90 seconds a child, 5 minutes of setup, 20 minutes a day).
2. scope-and-sequence.md check 2 row, plus days.csv day 74 goal, note and shows: each child creates two distinct codes.
3. scope-and-sequence.md check 3 row, plus days.csv day 118 note: each child sketches or describes two designs under two given conditions.
4. days.csv day 18 retrieves cleared and its note changed to "Teach ... explicitly"; day 94 retrieves set to s1-light-materials.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:science-grade-4": {"docs/courses/science-grade-4/scope-and-sequence.md": "404c1c1e91ed0c44", "data/plans/science-grade-4/days.csv": "e733b12388192b64"}} -->
