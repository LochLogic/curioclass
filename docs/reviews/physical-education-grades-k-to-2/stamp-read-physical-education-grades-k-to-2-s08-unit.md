STATUS: PASS
Line: unit physical-education-grades-k-to-2 8

Read the complete unit 8 plan and its `plan_facts.py` view against the frame, scope and sequence, unit day ledger, progression rows and their handoffs, local standards, and physical education approach, standard and lens. The plan takes the kindergarten travel and space cues into changing routes, then withdraws the cards before independent practice. The end-of-unit assessment samples controlled travel, movement vocabulary in all three settings, and conduct from practice. No firm fault remains in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|

Counts: 0 FIRM, 0 SOFT.

For the layer above: In `docs/courses/physical-education-grades-k-to-2/frame.md:237`, unit 8's closing knowledge prompt lists traveling and an object. `scope-and-sequence.md:57` and the `days.csv` row for day 89 explicitly add movement in place to cover the full indicator. In the frame's unit 8 evidence line, use “name the idea in one traveling, one in-place and one object movement the teacher shows.” The plan already uses all three settings.

For the layers below: none.

Checked:

- Aligned the day span, kinds and school days. Compared every Day list cell to `days.csv` and the generated starter. The starter header used the grade-local school-day span. The plan uses band school days 162 to 180, as in the ledger and scope and sequence.
- Traced both kindergarten unit 1 assumptions to day 81 and the day 84 in-place and day 85 roll retrievals to their ledger entries. Checked the short path and the handoffs into the mid-year check and grade 2.
- Checked all three sampled codes, keeping directions and feedback distinct in the conduct record. Checked eight Goal map rows, teacher look-fors, samples and their error letters, movement and language accommodations, and feedback before the fresh day 89 observation.
- Checked the 30-minute assessment against six groups of five at three minutes each, with 12 minutes for the remaining parts of the session. The short-period version gives six groups two minutes each and uses eight minutes for set-up, instant activity, warm-up, cool-down, closure and put-away. Day 90 gives 17 of 30 minutes to practice and keeps marking outside class.
- Checked space, equipment, collision controls, privacy, access, weather, the empty-room path and the English and Spanish family note. Verified the indicator scope and safety facts against the standards page, Prince Edward Island safety guidelines and federal weather guidance. Anticipated errors are marked from memory. No retained source requires a browser check.
- `python -X utf8 scripts/check_safety.py` reported `safety scan: all tools clean`. The course-wide `unitplan.py check` exits 1 because the unit 9 starter has outstanding checks. The unit 8 line is `PASS docs/courses/physical-education-grades-k-to-2/s08.md`. The runner handles the course gate.

Not checked: section plans, days, items. The sessions have yet to be tried with children.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none required at the final read.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:8": {"docs/courses/physical-education-grades-k-to-2/s08.md": "e542af35d68130fa"}} -->
