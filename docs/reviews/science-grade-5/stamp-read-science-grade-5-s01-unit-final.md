STATUS: PASS
Line: unit science-grade-5 01 (trusted final read)

Read cold: docs/courses/science-grade-5/s01.md in full, against the frame (unit 1 row, Safety, Long investigations, seams, models, cross-subject, check 1), the scope and sequence (unit 1 section, earlier-row table, coverage rows for 5-PS1-1 and 5-PS1-2, check 1), days.csv days 1 to 17 (all columns) and 42 to 44, progression rows s5-particles and s5-conserve-weight (one hop to s2-pieces-new-object), DEFAULTS.md, the science lens, the rubric's unit-plan rows and the dimension lines for both codes. The storyline is sound: the pumped-ball anchor drives a question board that the syringe, dissolving, residue and complete-system weighing days answer in order, with named revision points, a day 7 and day 15 consensus and a transfer assessment on unseen packing cases. Assessment arithmetic, keys and minutes add up (20 points, 16 of them on practice-with-idea on new cases; every U6 row 45 minutes). As found, the read failed on seven FIRM faults: a stale generated Day list, a shadow timing rule that contradicts the frame, two set-ups over their 5-minute limit, missing soil eye and apron protection, a bean count that disagrees with days.csv, and the missing higher-resolution comparison record the frame requires. All seven were fixed in s01.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:156-172 | FIRM | contradicts layer above (mechanical) | "Day list (from days.csv, do not edit)" Note cells for days 1, 2, 3, 4, 8, 12, 15 and 17 no longer match days.csv | Day list rows regenerated from days.csv with unit_skeleton's swap_day_list, for s01 only |
| s01.md:104, 129, 182, 239, 254 | FIRM | contradicts frame; wrong data | Shadow record kept "at the same clock time". The frame requires one labeled timing method (solar noon, or a fixed standard time read an hour later on the clock during daylight saving). A fixed wall-clock time across the daylight-saving change shifts sun time by an hour and spoils the unit 4 series | Each phrase now names the series' labeled timing method or labeled sun time; line 104 states the daylight-saving adjustment |
| s01.md:211 | FIRM | self-contradiction; contradicts days.csv | Day 2 gives soil spreading 10 minutes. Line 121 and DEFAULTS cap set-ups at 5, and the days.csv day 2 note says "Five-minute soil set-up" | Reconstruct pieces 21, soil set-up 5 (still 45) |
| s01.md:212 | FIRM | self-contradiction | The day 3 first shadow reading takes 10 minutes, but line 121 names it a set-up of at most 5 | Compression and models 28; supervised shadow set-up at sticks staged beforehand, each group measuring its own, 5 (still 45) |
| s01.md:123 | FIRM | safety control missing | Soil handling (days 2, 4) lists only gloves. Frame and days.csv require protective eyewear, nonlatex gloves and aprons | "protective eyewear, nonlatex gloves and aprons for soil" |
| s01.md:130 | FIRM | contradicts days.csv | Day 4 gives two beans per pot; days.csv gives four. Its legume allergy check is also missing | "four untreated grocery beans"; "plant, mold and legume allergies privately" |
| s01.md:252 | FIRM | contradicts frame | The frame requires that when the scale cannot distinguish a change, the teacher shows a labeled higher-resolution record and keeps the class readings on the graph. The plan had none | Added N12a, invented for practice: open 142.4 g then 141.9 g, balloon 145.3 g then 145.1 g, with a teacher note that a barely filled balloon reads slightly lower (buoyancy not taught) |
| s01.md:102-103 | SOFT | timing | Repairs for errors J and K are placed on day 3, which opens with 5 minutes of syringe safety and has no repair slot (the repair is really day 2's) | Name day 2 |
| s01.md:36 | SOFT | ladder | The readiness item adds a property-use demand beyond s2-pieces-new-object | Optional: keep the parts-and-whole demand only |
| s01.md:36, 128, 240 | SOFT | consistency | The readiness item and exit use "card pieces"; field 8 and N2 use "blocks" | Pick one |
| s01.md:57 | SOFT | time | Q1 (four model drawings in 8 minutes) and Q3 (six bars and three explanations in 7) are tight | Watch in the pilot |
| s01.md:254 | SOFT | clarity | "day 14 reopens the day 2 tray" is unclear after the soil was potted on day 4 | Say what the reserve tray is for |
| s01.md:239 | SOFT | data realism | Squeezing 25 mL to 15 mL needs about two-thirds of an atmosphere more pressure, so "gentle" understates the push | Use "firm" or a smaller change |
| s01.md:32 | SOFT | wording | "reteach on day 2 or 3", while the frame fixes day 2 | "day 2" |

Counts: 7 FIRM, 7 SOFT.

For the layer above: none
For the layers below: section plan u01-1 and day pages for days 2 and 3 must follow the new minutes (soil set-up 5, shadow set-up 5) and the labeled shadow timing method; the day 13 page needs N12a; days.csv opens_min for day 8 (10) differs from U6 (6).

Checked:
- Span, school days, weeks, sections, kinds, codes, assessed day 16, respond day 17, and readiness on days 1, 2 and 17, against the frame, scope and days.csv
- Seams (s2-pieces-new-object readiness), retrieval on day 8, and handoffs to units 2, 3 and 5 and check 1
- Storyline, question board, model revision points and consensus; boundaries (no particle names, evaporation mechanism, or mass versus weight)
- All exits, Q1 to Q4 keys, point and minute arithmetic, and invented records N1 to N14 (realistic amounts for the CO2 and buoyancy scale)
- Safety controls against the frame, the progression and days.csv; cost stated
- unitplan.py check

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:
1. Day list regenerated from days.csv (s01 only).
2. Shadow timing method corrected at lines 104, 129, 182, 239 and 254.
3. Day 2 soil set-up cut to 5 minutes (line 211).
4. Day 3 shadow set-up cut to 5 minutes (line 212).
5. Soil eyewear and aprons added (line 123).
6. Four beans and the legume allergy check added (line 130).
7. N12a higher-resolution record added (line 252).
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-5:1": {"docs/courses/science-grade-5/s01.md": "9d49510d0f684759"}} -->
