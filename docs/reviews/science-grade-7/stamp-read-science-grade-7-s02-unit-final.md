STATUS: PASS
Line: unit science-grade-7 02 (trusted final read)

Read docs/courses/science-grade-7/s02.md in full, cold. I checked it against the frame's unit 2 row, the seams, the safety and ration-heater lines and the cross-subject math bridge. I also checked it against the scope's unit 2 section and standards rows, days.csv days 24 to 41, and progression rows s7-reaction-energy, s7-design-optimize, s6-insulator-design and s6-particle-temperature. As found, these matched: the day span, sections, kinds (4/1/12/1), codes and day 41's 30/10/10 split. Practical-status handling (data-only means not yet observed) and the supervised salt route also matched. The item keys are right: only 2 g sleeved and 3 g bare meet both limits, and 2 g sleeved is the least material; the day 33 and 38 exits are correct. Two FIRMs. (1) The invented design records were physically impossible for their stated amounts. 2 g of ammonium chloride (about 0.55 kJ absorbed) cannot cool a separate 30 mL target by 5 degrees while 30 mL of compartment water must be colder still: that needs more than 1.3 kJ. The 2 g calcium chloride warming of a 30 mL target by 5 degrees is likewise at or beyond the roughly 1.5 kJ released. (2) The plan took day 42's first five minutes (unit 3's hook day) for unit 2 feedback repairs. The scope says the response is day 41's ten minutes and "no ... extra response is claimed", and s03 does not budget those minutes. As found: FAIL. After the fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-7/s02.md:160 | FIRM | unrealistic data, wrong expected result | Cooling record 20, 17, 15, 16 and the 30 mL targets need more energy than 2 g of salt transfers | Name each salt at 2 g; cooling now 20, 18.8, 18.3, 18.6; target 10 mL with the compartment at 30 mL; one sentence on why (done) |
| docs/courses/science-grade-7/s02.md:73 | FIRM | same fault in the sample answer | Item 3 sample used a 30-milliliter target | "10-milliliter target" (done) |
| docs/courses/science-grade-7/s02.md:75 | FIRM | contradicts scope; takes another unit's minutes | Unit 2 feedback repairs placed in day 42's first five minutes | Feedback returns in writing with field 7 repairs; no day 42 minutes (done) |
| docs/courses/science-grade-7/s02.md:130 | FIRM | same fault | Response field gave day 42's first five minutes to repairs | Written feedback naming at most two letters with repairs; no unit 3 minutes (done) |
| docs/courses/science-grade-7/s02.md:136 | SOFT | misstates frame | "replaces the frame's live ration-heater demonstration": the frame itself requires supplied observations | "uses supplied observations for the commercial heater, as the frame requires" |
| docs/courses/science-grade-7/s02.md:141 | SOFT | self-inconsistency | "water by graduated vessel" against materials line 134 "kitchen measuring cup ... no new ... graduated vessel" | "water by the kitchen measuring cup" |
| docs/courses/science-grade-7/s02.md:134 | SOFT | safety wording | Only the stirring student wears gloves; frame and days.csv say "eye protection and gloves" for salts | State that any student who may touch cup contents or the probe tip wears gloves, or budget gloves for all |
| docs/courses/science-grade-7/s02.md:24 | SOFT | missing content | Three-dimensions table has the MS-ETS1-4 row only; MS-PS1-6 is missing | Add the MS-PS1-6 row from ngss-pe-dimensions.csv |
| docs/courses/science-grade-7/s02.md:42 | SOFT | wording | Assessment wax table predicts a 6-degree drop from 3 g, labeled a paper model; plausible only for a small target | Optionally state the target size |

Counts: 4 FIRM (two faults), 5 SOFT.

For the layer above: none
For the layers below: Section plans 2.2 to 2.4 (not yet written) should use the revised record sizes (30 mL compartment, 10 mL target) and set no class time on day 42 for unit 2 repairs.

Checked:
- Day span 24 to 41, sections, kinds, goals and codes against days.csv. Day 41: 30 assessment, 10 response, 10 readiness for unit 3
- Retrieval days 24 and 25; math bridge days 31 and 32, with no independent proportionality before day 33
- Item 1 to 3 keys and points (20); exits for days 28, 33, 38 and 40
- Energy plausibility of the invented records (dissolution enthalpies about -81 kJ/mol CaCl2 and +15 kJ/mol NH4Cl)
- Safety: supplied heater observations (hydrogen, heat), teacher-portioned salts, goggles, gloves, no tasting, sealing or ice-melt, and the data-only status
- Cost sums ($175; one child $62)
- unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM (on four lines). Fixed in the unit plan and re-checked:
1. s02.md:160, design records: salts named, cooling values made physically possible, target 10 mL.
2. s02.md:73, item 3 sample target changed to 10 mL.
3. s02.md:75 and s02.md:130, the day 42 minutes were removed; feedback and repairs are returned in writing.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-7:2": {"docs/courses/science-grade-7/s02.md": "242df5af83716682"}} -->
