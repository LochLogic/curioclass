STATUS: PASS
Line: unit physics 05 (trusted final read)

Read docs/courses/physics/s05.md in full. I checked it against the frame's unit 5 row (kit, hazards, no-kit limitation) and its seam line, the scope's unit 5 section with its coverage, materials, cost and shorter-path lines, days.csv days 65 to 78, and the progression row phys-electromagnetism plus s8-electromagnetic-forces. The plan agrees on the span, sections, kinds, codes, the retrieval-only start on day 67, the day 75 record-plus-new-case design and the day 76 readiness slot. The electrical safety matches the frame line for line: one alkaline cell at the teacher station, current limiting, disconnecting, the meter only on the unpowered coil, no wall power. The station minutes work out (10 x 3 + 10 + 5 + 5 = 50), and the assessment adds up to 50 minutes and 60 points. The induction data and the key are correct. One FIRM was found and fixed: a wrong license for a named reference.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/physics/s05.md:143 | FIRM | source fact | The OpenStax Physics "motors and generators" page is labeled CC BY-NC-SA. The book's own license line reads "This book uses the Creative Commons Attribution License" (checked 2026-12-07). | Fixed: "CC BY 4.0 (the book's own license line), reference only". |
| docs/courses/physics/s05.md:58 | SOFT | minutes | Three minutes per pupil to show both causal directions, including repeated trials, at the station is tight. | Name which repeats happen at the station and which come from the pupil's own passive-induction trials. |
| docs/courses/physics/s05.md:129 | SOFT | wording | "a 1.5-volt AA cell matching field 10's sheet, checking maker" in effect names a brand through the sheet. | Say "an alkaline AA cell whose safety data sheet the teacher has read". |
| docs/courses/physics/s05.md:70 | SOFT | transfer | Item 5's falling counterweight driving a device echoes unit 4's day 61 counterweight case. | Use a different mechanical input, such as a hand-turned wheel. |
| docs/courses/physics/s05.md:113-118 | SOFT | sources | Errors B, D and G cite the "HS-PS2-5 dimensions file", which states the idea, not the error. | Mark them "anticipated from memory". |
| docs/courses/physics/s05.md:29 | SOFT | wording | "No written day 65 Tomorrow line exists" is process noise. | Delete. |
| docs/courses/physics/s05.md:20-21 | SOFT | layout | The "Three dimensions" lead-in has an empty block under it. | Fill it or drop the lead-in. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none
For the layers below: The section 5.2 plans must fix the station script so that each observed pupil fits both directions in three minutes. The safety sheet named in field 10 is a brand's sheet, so day pages should describe the cell generically.

Checked:
- Days 66 to 76, kind counts, codes (RST.11-12.3 on days 69 and 70, RST.11-12.9 on day 71, WHST.11-12.2 on day 73), day 75 and the day 76 readiness, against days.csv and the scope.
- Item points 10 + 20 + 10 + 10 + 4 + 6 = 60, minutes 8 + 16 + 8 + 8 + 5 + 5 = 50, 54/60 = 90 percent; day 76 minutes 5 + 15 + 15 + 5 + 10.
- Physics: induction only while the flux changes, sign reversal on withdrawal, a larger reading with faster entry, compass reversal, battery stores versus current carries, the magnet is not fuel.
- Safety and the no-kit limitation against the frame, scope and days.csv; cost $194.70 / $28.05.
- Sources: the alkaline safety sheet (document PSDS Alk, 12/5/2025, 15-minute eye flush) and the OpenStax license, both fetched.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s05.md:143, the OpenStax Physics license corrected to CC BY 4.0.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physics:5": {"docs/courses/physics/s05.md": "bb0aa8b9e10deb54"}} -->
