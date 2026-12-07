STATUS: PASS
Line: frame physical-education-grades-k-to-2 (trusted final read)

Read cold: docs/courses/physical-education-grades-k-to-2/frame.md in full, against its frames.csv and course-list.csv rows, all 48 owned rows of data/progressions/physical-education.csv (grades K, 1, 2), the grade 3 to 5 rows that assume them (one hop), the PE lens, STANDARD.md, APPROACH.md, the edges file, the named SHAPE codes and the AGENTS.md rules. The frame agrees with the layers above on every count (22 units, 240 days, 30 minutes, 32 weeks a year), places every owned row once, keeps every assumes order, and its seams and handoffs match the rows. As found it had four FIRMs. (1) The balloon safety control the rows require was missing: units 3, 5 and 11 use balloons with only an allergy check, and the rows say bare balloons are never used under age 8 (choking risk) and only a balloon in a cloth cover is. (2) The frame said units 6, 7, 11, 12, 18 and 22 and every unit's disability adaptations name their sources in the last column, but unit 7 and the disability adaptations named none. (3) It said each cultural pick was spot-checked on 2026-11-25, but unit 14 names no spot-check for Dona Blanca and says Mugunghwa's source is unconfirmed. (4) Unit 5 bought all of unit 18's ropes in kindergarten if the school had none, which put kindergarten at about $192 against the decided $150 a year ceiling. All four are fixed in frame.md, and the read now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:90, 232, 234, 240 | FIRM | safety, row notes | Units 3, 5 and 11 (and the grade 1 year-end balloon keep-up) use balloons with only an allergy check. Rows k-catch, k-short-strike and g1-hand-strike say: a balloon in a cloth cover only; bare balloons are not used under age 8 (choking risk from burst pieces); check latex allergy | Fixed. A course-wide rule was added to "Space, weather and equipment", and units 3, 5 and 11 now say "Balloons in a cloth cover only, never bare (choking risk under age 8); latex allergy check" |
| frame.md:142-144, 236 | FIRM | internal consistency | "Sensitivity reads" says units 6, 7, 11, 12, 18 and 22 and the disability adaptations in every unit name their sources in the last column. Unit 7 names none, and no unit names a disability source | Fixed. Unit 7 now names its sources. The bullet now says the disability adaptations name their sources in each unit plan |
| frame.md:140-141 | FIRM | claim not supported | "Each pick was spot-checked at a source on 2026-11-25" is false for unit 14: Dona Blanca has no spot-check, and the Mugunghwa source is recorded as unconfirmed | Fixed. It now says "Each pick's spot-check at a source (2026-11-25), or the source still to find, is in the unit's last column" |
| frame.md:234 | FIRM | internal consistency, quantities | Unit 5 says unit 18's ropes are "bought here if the school has none". That is $60 of 30 ropes, which puts kindergarten at $132 + $60 = $192 against the decided ceiling of $150 a year | Fixed. Unit 5 now buys one station of 8 ropes ($16, at the frame's own $2 a rope), counted in unit 18's 30. Kindergarten is now at most $148, and the band total stays about $370 |
| frame.md:79-80, Units Ends | SOFT | assessment | The Assessment bullet requires two tasks for each S1.2.6 to S1.2.14 indicator: the end task and a second task watched at the owning unit's last Fluency day. Units 3, 4, 5, 11, 16 and 19 name only one task for some of their owned codes (unit 3 roll and catch, unit 4 kick, unit 5 strike, unit 11 bounce, units 16 and 19) | The scope and sequence or unit plans name the second task for each code |
| frame.md:243 | SOFT | can it run | Unit 14's one check day asks four knowledge prompts plus a skill task per group of five in about 3 minutes. The Assessment bullet describes "a short knowledge prompt" | Carry the star and wish from the last Fluency day's closure, and join the favorite and the with-others prompts into one |
| frame.md:216 | SOFT | models | The safe-space "Used again" list leaves out unit 12, although g1-heart-muscle has safe-space as its model_in | Add 12 |
| frame.md:187-189 | SOFT | handoff | The handoff note names readiness checks only for g1-heart-muscle and g1-world-games. g5-water-skills and g5-food-drink assume g2 rows three grades back and need them too | Add "g2-water-skills and g2-foods-energy are three grades back from their grade 5 pickers" |
| frame.md:250 | SOFT | wording | "grade 1 unit 11's calm steps and unit 16's goal cycle" reads as if unit 16 were in grade 1. Unit 16 is in grade 2 | "and grade 2 unit 16's goal cycle" |
| frame.md:97, 91-93 | SOFT | consistency | Required access names a soft surface for units 2, 9 and 15, but Supplies lists mats only for units 9 and 15. Unit 2 says "standing balances only that day", while Required access says those tasks move to a dry outdoor day | Make Supplies name unit 2, and make the two lines say the same thing |
| frame.md:89, 249, 254 | SOFT | equipment | "One item a pair or better" against 8 bats (unit 19) and 4 life jackets (unit 22) | Say these are station items, one a station, for the swing-space and fastening reasons |
| frame.md:248 | SOFT | row match | Unit 18's knowledge prompt (pick a snack and a drink) differs from the row's assessment (sort a picture set into "gives energy for play") | Name the sort as the prompt, or add it |

Counts: 4 FIRM, 8 SOFT.

For the layer above:
- Optional, not a fault: frames.csv `per_week` 3 for physical-education-grades-k-to-2 is the top of the frame's "two or three a week". The real average is 2.5 (240 / 96). If the column should hold the average, the frame's timing line, which frame.py reads, would need a single number. Otherwise none.

For the layers below:
- Name the second in-place task for each of S1.2.6 to S1.2.14 at the owning unit's last Fluency day (units 3, 4, 5, 11, 16, 19).
- Unit 14's check day: carry the star and wish from closure so the check fits.
- Unit plans name disability adaptation sources (moved there from the frame's last column).
- Unit 9's ropes are the 8 bought in unit 5, so rope work in unit 9 runs at a station.
- Unit 14: find and confirm a source for Mugunghwa and for Dona Blanca before the unit names them.

Checked:
- frames.csv: 22 units, 240 days, 30 to 30 minutes, 96 weeks (32 a year), term year. All match. Unit days are K 13+10+11+8+14+8+10 = 74, grade 1 10+11+11+10+10+12+10 = 74, grade 2 10+10+10+10+9+6+7+12 = 74, plus 6 course-level days each year = 240.
- Check days follow the frame's rule (10 days or fewer gets 1, more gets 2) in all 22 units. Every unit has 1 respond day except unit 20, which says so.
- Course-level days: K and grade 1 at days 43 and 44 (respond 45) and 68 and 69 (respond 70); grade 2 at days 41 and 42 (respond 43) and 66 and 67 (respond 68). Each is right after its "after unit". The weeks (18, 28; 17, 27; respond days in weeks 18 and 28) are right on school day 2d. Every unit week named in Cross-subject is right (units 4, 6, 10, 11, 12, 14, 17, 18, 19, 22). Core weeks are avoided.
- 48 owned rows each placed in exactly one unit. All 49 span-2 codes are owned once (S1 17, S2 12, S3 10, S4 10, codes checked in shape-pe-2024.txt). `~` codes are named as begun or used, never as owned. Grade outcomes cite the right codes and units.
- No intra-grade assumes. Every grade 1 and grade 2 assumes appears in Seams with the right unit. Every hands_on and the edges file "K-2 to 3-5" list match the handoff table and the g3, g4 and g5 rows' assumes.
- Model reuse checked against model_in and model_out (one omission, SOFT).
- Every standard is sampled across each year's two checks from units before the check.
- Shorter path: 16 Fluency days a year, at most 3 per unit, is feasible.
- Costs: the unit sum is $369 (about $370). Each year is within $150 after the rope fix, with the life jackets kept apart as the ceiling states.
- Facts: SHAPE's 150 minutes a week for elementary school. "Reach, Throw, Don't Go". Static stretching only after a warm-up. Balloon choking risk under 8 (the rows' notes). Syvspring and De Zevensprong. La Raspa (Mexican). Mugunghwa kkochi pieotseumnida ("the rose of Sharon has bloomed"). Dona Blanca (a Mexican circle game). Kinderpolka (German). Paw Paw Patch (a US play-party game). Water, tag, mats, striking, food, body and disclosure controls all match the rows and APPROACH.md.
- No em dashes, US spelling, no product names in the changed lines.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Balloons. In "Space, weather and equipment" (line 90): "Every balloon is in a cloth cover: bare balloons are not used under age 8 (choking risk from burst pieces), and latex allergy is checked first (the rows' notes)." Unit 3: "balloons in a cloth cover only, never bare (choking risk under age 8), and a latex allergy check before any balloon (soft ball instead)". Units 5 and 11: "Balloons in a cloth cover only, never bare (choking risk under age 8); latex allergy check".
2. Sensitivity sources (lines 142-144, 236). The bullet now reads "Units with emotion, body or food content (6, 7, 11, 12, 18, 22) name their sources in the last column; the disability adaptations name theirs in each unit plan." Unit 7 adds "sensitivity read sources: the national child mental health center's pages on young children's feelings".
3. Spot-checks (lines 140-141): "Each pick's spot-check at a source (2026-11-25), or the source still to find, is in the unit's last column;".
4. Rope cost (unit 5, line 234): "Cost: $50 (15 short paddles, balloons; tees are unit 4's cones), plus $16 for one station of 8 ropes if the school has none, counted in unit 18's 30".

`frame.py check`: 0 failures. Status flipped to PASS.

## Lead addendum (cross-course consistency, after the read)
The grades 3 to 5 frame read found this frame saying g1-heart-muscle needs a readiness check in grade 3, while its own unit 15 reuses the pulse-check in grade 2 and the 3 to 5 frame retrieves it. Lines 190, 210 and 324 now say grade 3 retrieves it; g1-world-games keeps its grade 4 readiness check. frame.py check: 0 failures.

<!-- read-hashes {"frame:physical-education-grades-k-to-2": {"docs/courses/physical-education-grades-k-to-2/frame.md": "6a32c79563237582"}} -->
