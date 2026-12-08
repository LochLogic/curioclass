STATUS: PASS
Line: unit geometry 07 (trusted final read)

Read cold: docs/courses/geometry/s07.md in full, against the frame's unit 7 row, seams, models and source-map lines, the scope's unit 7 section, focus table, course-level check 3 and shorter-path lines, days.csv days 126 to 143 (all scope columns), and the progression rows geo-circle-angle-relationships, geo-inscribed-circumscribed, geo-arcs-sectors-radians and m7-compound-events, with standards G-C.A.2, G-C.A.3, G-C.B.5, A-SSE.A.1b and 7.SP.C.8a/b. Span, sections, kinds, codes, tools, assessed days, readiness and retrieval, practices, focus minutes and the day list agree with the layers above, apart from one day-list goal. Almost all of the math is right. As found, the read failed on three FIRMs: the day 142 construction print did not leave room for the circumcircle, the generated day list did not match days.csv on day 141, and day 134 practice used scissors where days.csv lists no supplies or safety control. All three are fixed, and the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/geometry/s07.md:66 | FIRM | wrong content (a part that cannot run) | E3 says "The print leaves 6 centimeters beyond the 11 centimeter side", but for the 6-8-11 triangle the circumcenter is 1.23 cm past that side (R = 5.64 cm), so the circle reaches 1.23 + 5.64 = 6.87 cm past it. The construction runs off the printed space. | "The print leaves 8 centimeters beyond the 11 centimeter side, since the circumcircle reaches about 6.9 centimeters past it." (and "circumcentre" changed to "circumcenter" in the same line) |
| docs/courses/geometry/s07.md:158 | FIRM | mechanical field differs from data | Day list goal for 141 reads "idealised"; days.csv reads "idealized". | Changed to "idealized" by hand. plan.py tables was not run, so other units were not touched. |
| docs/courses/geometry/s07.md:86 | FIRM | supplies/safety contradict days.csv | Day 134 practice "Cuts paper circles into equal sectors". days.csv day 134 lists no supplies and no safety line, so scissors are used without a control. | "Folds paper circles into equal sectors and counts..." |
| docs/courses/geometry/s07.md:82 | SOFT | supplies | Day 130 practice "Measures angles of cyclic quadrilaterals" needs a protractor, which days.csv lists on day 128 but not day 130 (no safety consequence). | Reword to "Finds angles of cyclic quadrilaterals from marked arcs and relates them to the arcs", or the scope owner adds "protractor (printed no-kit template)" to day 130 supplies. |
| docs/courses/geometry/s07.md:126 | SOFT | safety wording | The Supplies line shortens the days.csv compass routine ("Demonstrate sharp tools, pass handles first and keep points on paper") and drops "cover the point before carrying". The days carry the full text. | Use the days.csv safety text: "Demonstrate compass use at the desk; keep the point on the paper while drawing; cover the point before carrying and pass the closed compass handle first." |
| docs/courses/geometry/s07.md:55 | SOFT | code label | N2 asks for P(A followed by 2) (7.SP.C.8a) but is coded 7.SP.C.8b only. The same row appears in s08.md:52. | "7.SP.C.8a; 7.SP.C.8b; m7-compound-events" |
| docs/courses/geometry/s07.md:71, 93, 105 | SOFT | spelling | "centimetres" (E5 judgment), "idealised" (goal map 141), "circumcentre" (error G). | centimeters, idealized, circumcenter |
| docs/courses/geometry/s07.md:41 | SOFT | generated text | The "Earlier rows this unit assumes" lead-in is followed by no table. Every geometry unit has the same gap from unit_skeleton.py. | Drop the lead-in or have the generator list m8-angle-facts and m7-circles. |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (no u07 section files exist; unitplan.py check names none)

Checked:
- Days 127 to 143 (17), sections 7.1 to 7.3 with their days, and kinds 11/2/2/1/1 against days.csv; the day list goal, codes and note diffed against days.csv by script.
- Calculator days (129, 130, 135, 138 to 143), compass and string supplies and the safety routine against days.csv and the frame's paper path. Precut string on day 137 lowers the scissors hazard.
- Retrieval on days 126 and 127 against the scope, frame seams and progression re-entry notes. Arithmetic: C = 6 pi, A = 9 pi; 65 degrees; 8 pi, 16 pi; base angles 71 degrees.
- Day 142 keys recomputed. E1 is valid in both directions. E2: 66, 48, 90 and chord 8 (wrong E = 138). E3: R = 5.64 and inradius r = 1.66; the 6-8-11 triangle is obtuse, so its circumcenter lies outside, and the circle reaches 6.87 cm past the 11 cm side. E4: 104. E5: arc 4 pi, area 14 pi, 56 pi (4 times), 4 pi/7 = 102.9 degrees. Item minutes are 18 + 10 + 12 + 10 = 50, matching the day note.
- Day 141 model: sqrt(40.0004) = 6.32 km and sqrt(160.0064) = 12.65 km; d is about sqrt(2Rh), so quadrupling the height doubles the range. Invented planet.
- N2 readiness: 8 outcomes, 1/8. Day 143 minutes 10 + 20 + 10 + 10.
- Focus: 7 x 10 + 6 x 40 + 2 x 20 = 350 of 750, 46.67 percent, matching the scope table. Practices MP3/MP5/MP7 (frame) plus MP4 on the modeling day match the scope. Limits, the A-SSE.A.1b contribution and the pc-conics tangent construction match the frame and progression.
- Base text lessons 1 to 14 and modeling prompt 10 (Viewing Distances) match the frame source map and source-map.csv.
- unitplan.py check: PASS on s07.md before and after.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s07.md:66, E3 print space 6 cm changed to 8 cm with the 6.9 cm reason (and circumcentre changed to circumcenter).
2. s07.md:158, day list day 141 "idealised" changed to "idealized", matching days.csv.
3. s07.md:86, goal map day 134 practice "Cuts" changed to "Folds" paper circles.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:geometry:7": {"docs/courses/geometry/s07.md": "8e44a679dff52e57"}} -->
