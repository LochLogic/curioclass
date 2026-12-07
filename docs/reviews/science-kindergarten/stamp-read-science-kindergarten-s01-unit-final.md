STATUS: PASS
Line: unit science-kindergarten 01 (trusted final read)

Read cold: docs/courses/science-kindergarten/s01.md in full (with its data facts rendered by plan_facts.py), against the frame's unit 1 row, seams, models, checks and cross-subject lines; the scope and sequence's unit 1 section, course-level checks and coverage tables; days.csv rows 1 to 9 (and 29 to 31 where they name unit 1); the sk-push-pull progression row; K-PS2-1 in ngss-pes.txt and ngss-pe-dimensions.csv; the science rubric and lens. The plan agrees with the layers above on days, sections, kinds, codes, assessed days, the one-change contact-only boundary, minutes (day 8: 4 x 7 + 2 = 30; day 9: 2 x 7 + 6 + 10 = 30; items 1 + 1.75 + 1.25 + 1.25 + 0.75 + 1 = 7 minutes and 2 + 2 + 1 + 2 + 2 + 1 = 10 points; the 20-minute route sums correctly) and the eye-protection rule. The storyline is sound: the rug ball anchors, each day answers a board question, the before-touch-after chart is revised on days 3 to 7, and days 8 and 9 transfer to an unseen parcel-collision layout. As found it had two FIRM faults: the plan contradicted itself and days.csv about the day 1 exit case, and its day 4 materials and hazard row left out the box and string that the plan, the day row and the day's safety cell use. Both were fixed in s01.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:83 | FIRM | contradiction (self and days.csv) | Says the cushion case is "not used", but the Goal map (line 91), days.csv day 1 exit and items.csv s01-X1 all use a cushion | "(cushions, drawer, tray)" changed to "(drawer, tray)" (done) |
| s01.md:133 | FIRM | safety control missing | Day 4 materials list only a ball, but line 24 and days.csv day 4 (supplies, by_hand, safety) pull a box on a string toward the X marks; the string hazard and its control are not named | Row now lists "one light box with teacher-attached string" and adds "String: short, straight, teacher-attached, no body loops." (done) |
| s01.md:61-62, 139 | SOFT | time | Item 6 has one minute, of which the last half-minute is clean-up, leaving about 6 seconds a child for a pointed reason; no change-over minutes between groups (days.csv check_min has none either) | Consider item 6 at 1 minute plus clean-up taken from set-up, or name a change-over inside item 1 |
| s01.md:59 | SOFT | time | Item 3: five children, two pulls each with resets, in 75 seconds (about 15 seconds a child, staggered) is tight | Note that children pull concurrently on their own lanes and the teacher scans |
| s01.md:93 | SOFT | wording vs days.csv | Goal map day 3 exit says "a new box"; days.csv exit is a new wagon | "a new box" to "a new wagon" |
| s01.md:94 | SOFT | wording | "toward each X mark in halves" is unclear | Drop "in halves" |
| s01.md:123 | SOFT | wording | "one adult pair of child-sized splash goggles" reads as an adult wearing child-sized goggles | "30 child-sized pairs and one adult pair" |
| s01.md:28-29 | SOFT | storyline | Hand-written "Returns" names only same-year returns; the grade 1 and 3 hand-ons appear only in the generated block | Optional: one clause naming s1-sound-vibrates and s1-light-materials as the next uses |

Counts: 2 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none found from this read (section plans and days not opened; unitplan.py reports PASS for u01-1.md and u01-2.md).

Checked:
- Header, sections, day span, school days, weeks and kinds against days.csv and scope.
- Code K-PS2-1 per day; assessed days 8 and 9 (observe); no readiness check; 20-minute route days 5, 6, 8, 9.
- Every clarification example (gentle/strong push, box pulled by string, hand stopping ball, balls bumping) taught before day 8 and sampled in items 2 to 5; strength or direction varied alone; no magnets; farther not equated with faster.
- Item minutes and points arithmetic; day 9 response 2 + 5 + 3 = 10; 20-minute route arithmetic.
- Exits against days.csv exit cells (pram, wagon, bus, sled, cart, puck and cloth).
- Error register letters A to F each tied to an item or exit with one repair.
- Safety: floor-only rolling, large balls, teacher-attached string, fingers clear of collisions, goggles for everyone (frame, progression note, days.csv), hand lens plastic and never toward the sun.
- Cost $4 against the scope allocation; goggles school-supplied; no-kit path labelled weaker.
- Sources: OpenSciEd elementary CC BY-NC agrees with docs/sources/BASE-TEXTS.md; course safety page exists at courses/science-kindergarten/safety.md.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s01.md line 83: removed "cushions" from the list of unused cases, so it agrees with the Goal map, days.csv and items.csv.
2. s01.md line 133: day 4 materials and hazard row now names the light box, teacher-attached string and the string control.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-kindergarten:1": {"docs/courses/science-kindergarten/s01.md": "d4e71dbc08d0971d"}} -->
