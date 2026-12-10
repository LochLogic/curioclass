STATUS: PASS
Line: unit physical-education-grades-k-to-2 6

I read the rendered unit plan against the course frame, scope and sequence, days 60 to 67 of the ledger, the placement and handoff rows of the PE progression, and the PE standards, approach and unit-plan guidance. The plan passes after the timing fix below. The three day 66 tasks preserve the kindergarten evidence and day 67 provides practice by observed need.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:47 | FIRM | Assessment timing and space, fixed | The first draft gave the group a simultaneous travel task even when the small room held only one lane. | Use five brief walking turns in the single lane within the 60-second movement block, followed by an in-place movement together. Keep the cue and both face choices. |

Counts: 1 FIRM found and fixed, 0 FIRM remaining, 0 SOFT.

For the layer above:

- The generated read view calls `~SHAPE.S3.2.4` “begun here” and “owned and assessed later.” The PE progression's `k-share-space` row already owns it, day 1 carries the unprefixed code, and the frame's unit 6 row labels the stop cue as review. Have the rendered text distinguish review of earlier ownership from preparation for later ownership. The plan samples the stop as review.
- The glossary describes sections as one to six days. The unit 6 ledger assigns eight days to section 6.1. Align the PE section rule with the intended calendar at the scope layer. This plan follows the existing ledger section and keeps all eight days.

For the layers below: none.

Checked:

- The generated day list matches verbatim. Day 60 retrieves both Unit 1 rows and the health heartbeat fact. Day 65 withdraws the picture cues before the day 66 observation. The kindergarten year-end check reuses the freeze evidence.
- Day 66 has 18 minutes for six groups of five. Each group has 60 seconds for movement and face choices, 100 seconds for five brief individual responses, and 20 seconds to rotate. Setup, warm-up, water, closure and cleanup fit the other 12 minutes. Day 67 budgets response time separately from teacher marking.
- The assessment asks for three activities, two private face choices with one named body change, and the freeze. Partial examples, error letters and practice groups map to those asks. The plan keeps personal effort private and uses accessible signals and movement choices.
- The safety steps cover days 60 through 67, including the assessment and response. The English and Spanish family note offers a home movement break. The official standards, CDC, pediatric and school safety references are linked in field 10. No planned fact needs a browser check. The four hypothetical error examples are marked from memory.
- `python -X utf8 scripts/check_safety.py` passed. The course gate is assigned to the runner.

Not checked: section plans, days, items, local room layouts or individual access plans.

The read found 1 FIRM. Fixed in the unit plan and re-checked: gave the one-lane setup an explicit rotation that fits the assessment block.
unitplan.py check: 0 failures on s06.md. The course command exits 1 for unfinished starter content in s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:6": {"docs/courses/physical-education-grades-k-to-2/s06.md": "a808199b26947752"}} -->
