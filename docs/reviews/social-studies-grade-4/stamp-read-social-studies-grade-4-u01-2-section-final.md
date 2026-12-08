STATUS: PASS
Line: section social-studies-grade-4 1.2 (trusted final read)

Read cold: docs/courses/social-studies-grade-4/u01-2.md in full and its 14 pieces (opener, practice-bar, prepared-strips, table-repairs, boulder-windows, weather-inventory, exit-05 to exit-08, key-05 to key-08), against s01.md, days.csv days 5 to 8 and the s01 items.csv rows. The days, kinds, goals, codes and minutes (40 each, matching days.csv) agree with the data. The exits E5 to E8 and the owned Q1 distance (A1d) and Q3 shapes agree with the unit plan. The arithmetic is right:
- 2-centimeter bar, 5-centimeter segment: 200 kilometers.
- 60 kilometers is about 40 miles, so one and a half bars is 90 kilometers and about 60 miles.
- The 112/70 table gives 336/210 and 448/280.
- A1d: 3 centimeters on a 2-centimeter, 800-kilometer bar is 1,200 kilometers, and 500 plus 250 is about 750 miles.

The print sizes in the SVG sources measure right: 4, 12, 14 and 16 centimeters; exit bar 2 and segment 5. The Boulder, Denver and Seattle windows place the dots plausibly. Elliott Bay is west of the walk, and the hall is east of the pond. Verdict as found: no FIRM, four SOFT.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-4/u01-2/prepared-strips.md (448 strip SVG) | SOFT | print | The SVG is 18 centimeters wide for a 16-centimeter strip. On a letter page with normal margins it may be shrunk to fit, which breaks the measurement. The teacher note's reprint fallback covers it. | Trim the padding: viewBox "8 0 164 25", width 16.4cm. |
| courses/social-studies-grade-4/u01-2/exit-07.md (Denver SVG) | SOFT | picture | The river and the streets are identical unlabeled black lines. The "South Platte River" label is not attached to any line. | Give the river a wavy or double line, or a leader to its label. |
| courses/social-studies-grade-4/u01-2/table-repairs.md:456-460 | SOFT | piece | s01-P6-2 says "Double the two-bar row", but this table has no two-bar row. It is only in practice-bar.md and the "Another pair" line. | Add a first row: "Two, 224, 140". |
| docs/courses/social-studies-grade-4/u01-2.md:154 | SOFT | plan | Stale note: "Data needs matching practice-form changes in K5-1, P5-1/P5-2 and P6-R". The rows already hold the checking forms. | Delete the sentence. |

Counts: 0 FIRM, 4 SOFT.

Items whose printed task or key changed: none
For the layer above: none
For the layers below: none

Checked:
- Plan fields against s01 fields 2, 5, 6 and 7 and the goal map rows for days 5 to 8. Error letters E, C, D, O, H and N, with their "if many" moves.
- Day minutes match days.csv opens.
- Every exit stem matches items.csv. Keys credit the alternatives the plan names.
- Invented pins and places are labeled made up. Seattle source 8B is kept as browser check and was not fetched.
- The 1.5-bar computation and table construction are reserved for the exits, as the plan says.
- Pictures: all SVGs were rendered and inspected. Print lengths were read from the SVG units.

Not checked: day files.

The read found 0 FIRM. Fixed and re-checked: none
Checks: unitplan.py: PASS for u01-2.md. plan.py: no failing line names this section. printday.py and keypages.py: no FAIL. gate.py: 0 failing findings against the baseline. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:1.2": {"courses/social-studies-grade-4/u01-2/boulder-windows.md": "034b4f73a2d52915", "courses/social-studies-grade-4/u01-2/exit-05.md": "9e2201bea0e54d75", "courses/social-studies-grade-4/u01-2/exit-06.md": "ed474fc695b292d1", "courses/social-studies-grade-4/u01-2/exit-07.md": "efba028305830dc9", "courses/social-studies-grade-4/u01-2/exit-08.md": "f59d6f9c9f03e713", "courses/social-studies-grade-4/u01-2/key-05.md": "050e513a5a0720ad", "courses/social-studies-grade-4/u01-2/key-06.md": "c3fc17a2fa955344", "courses/social-studies-grade-4/u01-2/key-07.md": "6015cd58ff8d4ad8", "courses/social-studies-grade-4/u01-2/key-08.md": "a44fe49bd15b326b", "courses/social-studies-grade-4/u01-2/opener.md": "ac006e65debb2dfc", "courses/social-studies-grade-4/u01-2/practice-bar.md": "1c93968a178c71d3", "courses/social-studies-grade-4/u01-2/prepared-strips.md": "09148e0426b10981", "courses/social-studies-grade-4/u01-2/table-repairs.md": "64bc3067d9f35b06", "courses/social-studies-grade-4/u01-2/weather-inventory.md": "37732e6d50009c2c", "docs/courses/social-studies-grade-4/u01-2.md": "09f6f1cd64eb2c75"}} -->
