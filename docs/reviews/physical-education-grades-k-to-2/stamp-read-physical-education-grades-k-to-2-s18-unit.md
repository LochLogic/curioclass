STATUS: PASS
Line: unit physical-education-grades-k-to-2 18

I read the unit 18 plan with its rendered facts against the unit's frame row, seams, models, cross-subject handoff, scope and sequence, day ledger and progression. The final plan passes the contributor read. It teaches and checks a stationary rope jump and choices for eating and drinking around play, within the assigned days.

| File and line | FIRM or SOFT | Kind | What is wrong | Exact fix |
|---|---|---|---|---|
| `s18.md:42` | FIRM | Assessment evidence | Every picture in the draft snack item was a valid snack. A child could point without distinguishing food that supplies energy from a drink for hydration. | Use a fresh set showing two possible snacks, water and an empty pouch. Ask for something to eat for energy before play. Keep the before-play drink and during-play water prompts separate. |

Counts: 1 FIRM, 0 SOFT.

For the layer above: In `data/progressions/physical-education.csv`, replace the rationale in `g2-rope-fixed` that calls a self-turned rope “the indicator” with wording that says the indicator covers jumping a rope in a fixed setting and the local outcome teaches both self-turned and teacher-turned ropes. In `g2-foods-energy`, distinguish food that gives energy from water that supports hydration in the opening sentence. The frame already supports the assessment choices the plan uses. [National Physical Education Standards, 2024](https://shapeamerica.org/standards/pe/new-pe-standards/), [Water Access in Schools](https://www.cdc.gov/school-nutrition/water-access/)

For the layers below: none.

Checked:

- All ten day-list rows against the ledger. Verified the grade 1 rope retrieval on day 191 and the health retrieval on day 193.
- Day 191 first tries and landing baseline, cue withdrawal on day 198, and day 199 assessment at either rope with the same landing cue. Checked the two drink contexts, snack choice, conduct observation, and eight teaching-day exit rows.
- Timing for six groups of five. Day 199 uses six three-minute visits for marking and day 200 uses the same amount for response, with setup, water and put-away inside each session.
- Rope clearance, supervision and weather controls, low-equipment and small-room paths, medical access, and bilingual family note. Consulted the cited standards, rope safety, nutrition and school hydration sources. No facts in the plan carry a browser-check or memory flag.
- `python -X utf8 scripts/check_safety.py` passed. The runner owns the course gate.

Not checked: section plans, days, items. The course-wide unit plan command also reported the unfinished unit 19 starter, outside this read.

The read found 1 FIRM. Fixed in the unit plan and re-checked:

1. Revised the snack evidence and keyed the water-only response to the food and hydration error.

unitplan.py check: 0 failures on s18.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:18":{"docs/courses/physical-education-grades-k-to-2/s18.md":"9f25d1a31ccfaaf4"}} -->
