STATUS: PASS
Line: unit science-grade-5 02 (trusted final read)

Read cold: docs/courses/science-grade-5/s02.md in full, against the frame (unit 2 row, Long investigations, Nature of science, seams, models, cross-subject, check 1), the scope and sequence (unit 2 section, earlier-row table, coverage rows for 5-LS1-1, 5-LS2-1 and 5-PS3-1), days.csv days 17 to 44, progression rows s5-plant-matter, s5-matter-movement and s5-food-energy-sun (one hop to s3-environment-traits, s3-habitat-survival, s4-structures-function and s4-energy-transfer), and the dimension lines. The van Helmont anchor drives an honest storyline. Soil is challenged, then the water-only reading is corrected by controlled air data, then routes into and out of organisms, then decomposers and newcomers, and energy is added last on the food web already built. The nature-of-science claim matches the frame (willow about 5 to 169 pounds; soil down about two ounces). Assessment points total 36, all on new cases, and every U6 row totals 45 minutes. As found, the read failed on three FIRM faults: a stale generated Day list, harvest and dry-soil fallbacks that contradict the frame and would replace an unchanged real reading with invented data, and missing harvest and leaf-collection safety controls. All were fixed in s02.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:191-214 | FIRM | contradicts layer above (mechanical) | Day list Note cells for most of days 18 to 41 no longer match days.csv | Rows regenerated from days.csv for s02 only |
| s02.md:167, 169 | FIRM | contradicts frame and field 10; wrong science | On day 35, "if a reading does not change on a whole-gram scale, use the teacher's backup data, said aloud to be invented"; on day 37, the same "if a reading fails". The frame keeps the teacher's actual readings with their limits and uses the published willow record only if readings are unavailable. A barely changed dry-soil reading is the expected result, not a failure | Day 35: "Keep every actual reading, including no whole-gram change, with its measurement limit; if readings are unavailable, use field 10's willow record." Day 37: "keep an unchanged reading as a result, and use field 10's willow record only if readings are unavailable" |
| s02.md:167, 166 | FIRM | safety control missing | Day 35 teacher soil spreading lacks "dust protection, children clear" (frame, days.csv). The day 30 leaf sample lacks "collected free of animal waste" (days.csv) | Both controls added |
| s02.md:57 | SOFT | data realism | Q1's invented radish dry weights (2 to 28 g; water-grown 2 to 24 g) are several times a real radish plant's dry mass, and the enriched-air gain (16 to 25 g) is high | Scale the values down while keeping the ratios the key needs |
| s02.md:97 | SOFT | one ask | The day 36 exit pairs the squirrel energy model with an unrelated shadow-comparability question | Move the shadow question to talk |
| s02.md:5 | SOFT | wording | "Lesson sets" boundaries (23 to 27) differ from the section spans (2.2 is days 23 to 26) | Align or drop |
| s02.md:173 | SOFT | source fit | The safety read cites an editors' and reviewers' checklist rather than classroom-facing guidance | Add a classroom safety guide |

Counts: 3 FIRM, 4 SOFT.

For the layer above: none
For the layers below: section plan u02-5 and day pages 35 and 37 must keep actual readings and use the willow record only when readings are unavailable; the day 35 page needs teacher dust protection with children clear; the day 30 page needs leaves collected free of animal waste.

Checked:
- Span, sections, kinds and codes per day, against days.csv
- Assessed days 39 and 40, respond day 41, readiness on day 17 with day 19 repair, and retrieval on days 18 and 34
- Jar schedule (days 23, 28, 31, 35, 37) and harvest and dry-soil timing (days 35 and 37, three school days apart)
- Seams, models carried and the frame's boundaries
- All formative prompts and keys, Q1 to Q3 point and minute arithmetic, and the U6 totals
- Facts: van Helmont figures and translation, the air-study framing, the rabbit predator caveat
- Safety against the frame, the progressions and days.csv; cost stated
- unitplan.py check

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. Day list regenerated from days.csv (s02 only).
2. Day 35 and 37 fallback wording now keeps actual readings and uses the willow record (lines 167, 169).
3. Dust protection with children clear on day 35, and animal-waste-free leaf collection on day 30, added (lines 166, 167).
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-5:2": {"docs/courses/science-grade-5/s02.md": "138276ba5be8a050"}} -->
