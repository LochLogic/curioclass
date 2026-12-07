STATUS: PASS
Line: unit science-grade-8 03 (trusted final read)

Read docs/courses/science-grade-8/s03.md in full, cold. I judged it against the frame (unit 3 row, including its safety controls and the field 8 apparatus it delegates; seams; models; course-level check 1), the scope and sequence (unit 3 section, the readiness table, the band reservations for days 47 to 74, the materials estimate and the shorter path), the days.csv rows for days 46 to 74, and the progression rows s8-electromagnetic-forces, s8-fields, s8-potential-energy and s8-energy-transfer-argument. Header facts, sections, kinds and the readiness (day 46), reteach (day 48), mid-unit (day 66), end (day 73) and response (day 74) days all match. The minute splits on days 46, 48, 65, 66, 72, 73 and 74 add up, and so do the point totals (40, of which 32 fresh transfer). Every stored-energy and energy-transfer key is physically right (repelling pair pushed closer, attracting pair released, Earth-book raised). The series-resistor circuit (1.5 volts through 10 ohms, about 0.15 ampere and 0.23 watt in a 1-watt resistor) is a sound current limit. The read found two FIRM faults. Field 8's main magnet row dropped two of the frame and days.csv magnet controls: kept apart (pinch) and away from phones and cards. The goal map had students "test barriers between magnets" on day 53, which days.csv makes a no-kit printed-evidence day with no safety controls. As found: FAIL. Both are fixed in s03.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:172 | FIRM | safety control missing (frame, days.csv) | The frame says strong magnets are "kept apart and away from pacemakers, phones and cards", and days.csv says "magnets: kept apart and away from medical implants, phones and cards". The field 8 row for days 49 to 52, 54 to 56, 60 to 62 and 68 to 71 named only the 15-centimeter implant distance. | The row now reads "Keep magnets apart (pinch), away from phones and cards, and at least 15 centimeters from implanted devices". (done) |
| s03.md:117 | FIRM | contradicts days.csv and field 8 (safety) | The day 53 practice shape was "Tests barriers between magnets". days.csv day 53 gives printed evidence (no-kit) and safety "none", field 8 does not list day 53, and field 5 says day 53 contrasts a barrier with a labeled empty-gap model on paper. | Changed to "Contrasts a printed barrier case with the empty-gap model and plans how to map field direction". (done) |
| s03.md:24 | SOFT | model path | "Data-graph returns on day 62, gains controlled current comparisons on day 62": it returns and gains on the same day. | Give the return day as 61 (coil behavior recorded), or drop "returns on day 62". |
| s03.md:189 | SOFT | sources | The sensitivity reads name Deaf-education and hearing-loss communication guidance, which belong to unit 2. Unit 3's sensitive ground is implants and private accommodation. | Drop the two hearing links from unit 3's reads. |
| s03.md:14, 24 | SOFT | frame content | The frame's unit 3 row says the Earth-book addition is "a start of MS-PS2-4, completed in unit 4". The plan never names the gravitational attraction between Earth and the book as that start. | Add to the day 71 and 72 Carried line: "the Earth-book pair's attraction starts the gravity-and-mass argument unit 4 completes". |
| s03.md:173 | SOFT | apparatus detail | The frame and the progression say "a large indicator on a stand"; field 8 says "large foil indicator" with no stand. | Write "large foil indicator on a stand". |
| s03.md:28 | SOFT | wording | "no day 46 Tomorrow file exists" refers to the layer below and will go stale. | Delete the clause. |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below:
- The day 53 page must run the barrier contrast on paper (or days.csv must add kit and safety for day 53).
- Supplied teacher records R1 to R8 are "not yet available" (field 5). They must be collected before any no-kit route uses them.
- The field tool's specification is missing from TOOL-ASKS.md (field 8 says so). Days 54 to 56 and 61 to 65 use physical stations until it exists.

Checked:
- Header facts, sections, kinds, codes and assessed days against days.csv; unitplan.py check.
- Readiness items on day 46 (match s02 field 7 timing: 3, 3, 2, 2) and the day 48 repairs; retrieval on days 46, 47, 49, 53 and 57 against days.csv.
- M1, M2 and T1 to T4: one code each, new cases (rolling ball, shuttle, parcel latch), keys, points and minutes. Practical evidence is scored once on day 66 and reused on day 73, as the scope requires.
- Exits on days 52, 58, 63, 67, 72 and 74 and the response cards: keys and energy directions.
- Storyline: opened-speaker anchor, question board day 50, model revisions, the static-charge and gravity additions placed as the frame places them, consensus on day 72.
- Safety against the frame and days.csv: teacher-opened speaker, switched current-limited coil, brief connection, stop for warmth, implants, tape by default, the latex-free balloon option with allergy check and fragment collection, goggles, light book at low height. Materials against the scope estimate ($192; $25.60).

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s03.md:172: field 8's main magnet row now keeps magnets apart (pinch) and away from phones and cards, as well as 15 centimeters from implanted devices.
2. s03.md:117: the day 53 practice shape is now a printed barrier contrast, matching days.csv's no-kit day.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-8:3": {"docs/courses/science-grade-8/s03.md": "4a6a8e3fb7a38e74"}} -->
