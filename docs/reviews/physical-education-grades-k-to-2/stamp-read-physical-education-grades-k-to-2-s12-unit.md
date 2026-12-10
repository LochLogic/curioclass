STATUS: PASS
Line: unit physical-education-grades-k-to-2 12

Read the unit 12 plan with its facts view against the frame, scope and sequence, days.csv rows 126 to 135, and the grade 1 progression and its handoffs. The corrected plan covers the three kindergarten motor skills in new settings, the two grade 1 heart outcomes and the conduct review. The assessment and response fit the scheduled sessions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:8 | FIRM | Teaching before assessment | Day 126's exit asks the child to name what is beating, but the hook modeled the chest check without explicitly naming the heart as muscle. | Name the heart as muscle before the first demonstration. Fixed. |

Counts: 1 FIRM, 0 SOFT.

For the layer above: `g1-feet-and-tools` says “a kick at a moving-in-place target.” The frame's Unit 12 row and day 127 say “a target.” The plan shifts the target within the goal between turns with the lane closed. If that matches the intended setting, clarify the progression as “a kick at a target shifted within the goal between turns.” The rendered facts view also describes the three `~SHAPE.S1` indicators as begun here and owned later. Kindergarten Units 4 and 5 own them. The plan uses the frame's ownership.

For the layers below: none.

Checked:

- All ten Day list rows match the ledger. The header identifies band school days 252 to 270 and grade 1 school days 92 to 110. The three retrieval days cover all five assumed rows. Day 133 withdraws the cards and keeps the watch and the drawing on the 64-session path.
- Each claimed action has an item, a look-for and two samples. Each wrong sample maps to its own error. The live watch has six three-minute rotations. Each uses 20 seconds for questions, 140 seconds for five turns and 20 seconds to switch. Day 134 totals 30 minutes including setup, water and put-away. Day 135 totals 30 minutes with separate practice by cue.
- Safety controls name every day, including the assessment and response. Checked privacy, adapted movement, supervision, dry-room supplies and the bilingual family note. The error predictions are from memory. The health and safety sources used in the plan were readable. No fact is held for browser check.
- `python -X utf8 scripts/check_safety.py` reported all tools clean. The runner owns the course gate.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked: 1. Field 2 names the heart as muscle on day 126 before the first watched rest-and-run comparison.
unitplan.py check: 0 failures on s12.md. Result after fixes: PASS. Course output also listed unfinished starter findings in s13.md.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:12": {"docs/courses/physical-education-grades-k-to-2/s12.md": "353113d63d193b70"}} -->
