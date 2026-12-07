STATUS: PASS
Line: unit science-grade-5 03 (trusted final read)

Read cold: docs/courses/science-grade-5/s03.md in full, against the frame (unit 3 row, Safety, seams, models, cross-subject, check 2 context), the scope and sequence (unit 3 section, earlier-row table, coverage rows for 5-PS1-3 and 5-PS1-4), days.csv days 44 to 61, progression rows s5-identify-materials and s5-new-substances (one hop to s2-material-properties, s2-best-material and s2-heat-cool-change), and the dimension lines and clarification. The coded-powder anchor drives identification by several properties: color, hardness, shine, magnetism, dissolving, and heat and electrical conduction, with no density. The class then plans controlled three-trial mixing comparisons, with separation, curdling and rusting kept as limits on single signs. Facts hold: salt about 36 g per 100 mL leaves solid at 8 g in 20 mL while sugar dissolves; gypsum scratches with a fingernail and calcite does not; milk curds are existing protein. Points (20 and 20) and minutes (every day 45, observation windows 28) add up. As found, the read failed on two FIRM faults: a stale generated Day list, and a battery-and-bulb tester row missing the frame's controls. Both were fixed in s03.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:184-200 | FIRM | contradicts layer above (mechanical) | Day list Note cells for most of days 45 to 61 no longer match days.csv | Rows regenerated from days.csv for s03 only |
| s03.md:157 | FIRM | safety control missing | Day 48 says only "Teacher assembles low-voltage bulb circuit". The frame, progression and days.csv require that the teacher operates the tester for dry samples only, keeps the bulb in the circuit (no short circuit) and keeps liquids away | "Teacher alone assembles and operates the low-voltage tester for dry samples, keeping the bulb in the circuit; disconnect promptly; keep sealed liquids away from the circuit, never immerse." ("aluminium" corrected to "aluminum" on the same line) |
| s03.md:68, 80 | SOFT | US spelling | "aluminium" | "aluminum" |
| s03.md:12 | SOFT | US spelling | "unlabelled" | "unlabeled" |
| s03.md:154 | SOFT | consistency | Day 47 lists "powder pinches" while the exit and days.csv measure portions on a 1 g scale | "weighed powder portions" |
| s03.md:57 | SOFT | new case | Q1 uses class materials under new codes rather than new samples; acceptable because Q1 scores measuring and identification is scored in Q2's new records | Optional: swap in one unseen sample |
| s03.md:57, 165 | SOFT | consistency | Q1 says "magnet or dissolving observation"; field 8 says magnet only | Align |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: days.csv day 51 equips hands-on powder weighing (goggles through clean-up, handwashing), but the unit plan's day 51 is a paper consensus day with 0 clean-up minutes; reconcile in u03-2 and the day 51 page. The day 48 page must carry the full tester controls.

Checked:
- Span, sections, kinds and codes per day, against days.csv
- Readiness on day 44 with repairs on days 46 and 52, retrieval on day 52, assessed days 59 and 60, and respond day 61 with unit 4 readiness
- Candidate mineral day 49 and the source-lined note bridge
- Storyline, question board and models; boundaries (no density, no mass versus weight)
- All formative prompts and keys; Q1 to Q4 points, keys and the observed-turn timing (5 x 45 s + 15 s)
- Every safety control against the frame, progressions and days.csv; cost stated
- unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Day list regenerated from days.csv (s03 only).
2. Day 48 tester controls completed (line 157).
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-5:3": {"docs/courses/science-grade-5/s03.md": "6cec14a48bf7b6c9"}} -->
