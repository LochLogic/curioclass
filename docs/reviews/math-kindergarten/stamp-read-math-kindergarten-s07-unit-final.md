STATUS: PASS
Line: unit math-kindergarten 07 (trusted final read)

Read docs/courses/math-kindergarten/s07.md in full, cold, against the frame row and course-level check lines, the scope and sequence unit 7 section and major-work table, days.csv days 118 to 136 and 152 to 155, the progression rows mk-analyze-shapes, mk-build-compose-shapes and mk-shapes-positions (one hop to m1-shape-attributes), DEFAULTS.md, the math lens and the named CCSS codes. As found, the plan's arithmetic, keys and rosters were sound, but it failed on four faults: its focus figures contradicted the scope and sequence, it said the year-end check carries geometry evidence when day 153 newly samples it, it allowed clay where days.csv's safety control says paper replaces clay, and unitplan.py check failed 16 lines because days 120 to 125 (observe) had no field 5 item row naming their earlier-unit codes. All four are fixed in s07.md; the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-kindergarten/s07.md:28 | FIRM | contradicts layer above | Focus gave 320 of 760 minutes (42.1 percent) and a course total of 80.7 percent; the scope and sequence reserves 555 instructional and 160 to 312 major minutes (its days 122 to 125 leave at most 38 number minutes, so 320 exceeds the upper bound) and a course total of 84.0 to 86.1 percent. | Rewrote Focus to the scope's 160 to 312 of 555 minutes, 28.8 to 56.2 percent, with both bound computations, and 84.0 to 86.1 percent course total. |
| docs/courses/math-kindergarten/s07.md:26 | FIRM | contradicts layer above | "The course-level check on days 152 and 153 carries recent geometry evidence"; frame and days.csv day 153 newly sample K.G.A.3 and K.G.B.4 with independent sort-and-mark products. | "The course-level check on day 153 newly samples flat/solid sorting and shape comparison with independent sort-and-mark products." |
| docs/courses/math-kindergarten/s07.md:77, 121 | FIRM | safety control | Goal map day 129 built "from clay or blocks" and field 8 allowed clay with an allergy check; days.csv safety for every unit 7 day says "Paper replaces clay." | "from rolled paper or blocks"; "Paper replaces clay: use rolled paper and soft paper joins." |
| docs/courses/math-kindergarten/s07.md:48-53 | FIRM | unitplan.py check (16 failures) | Observe days 120 to 125 carry K.G.B.5, K.G.B.6, K.CC.A.3, K.CC.B.5, K.CC.C.6, K.OA.A.1 to A.4, but no field 5 item row named them. | Added one row (day 134) naming these codes as carried earlier-unit evidence, pointing to the existing "Carried evidence" paragraph; no new item. |
| docs/courses/math-kindergarten/s07.md:52, 58 | SOFT | internal timing | F4 says "Day 131, four paper minutes" but Collect once has the day 130 six do F4 matching on day 130. | Say "Day 130 or 131". |
| docs/courses/math-kindergarten/s07.md:U3 X132a | SOFT | code label | X132a is coded K.CC.B.5, not one of day 132's codes (K.G.A.3; K.G.B.4); counting is the day's retrieval. | Recode to K.G.B.4 or label it retrieval (items.csv, layer below). |
| docs/courses/math-kindergarten/s07.md:131 | SOFT | wording | Names a program by product name (Eureka Math, EngageNY) in a source line. | Describe it as "an open kindergarten module (path in BASE-TEXTS.md)" as s08 does. |
| docs/courses/math-kindergarten/s07.md:90 | SOFT | source | Error C cites "Geometry Progression, PDF page 6" of the 2012 draft; not confirmed in this read. | Mark "source to check" until the page is confirmed. |
| docs/courses/math-kindergarten/s07.md:U3 X126 | SOFT | exit | On a paper record, a drawn sphere and a drawn circle can look alike; the key relies on real objects. | Name the shading cue or use real objects with a paper mark. |

Counts: 4 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: u07-3.md line 31 (E129) still offers "blank paper/clay"; days.csv safety says paper replaces clay. Day files for 137 to 140 (unit 8) hear pending unit 7 names; s07's response allocation does not mention those turns (s08 now notes them).

Checked:
- Day span 120 to 134, sections 7.1 to 7.4, kinds (3 understanding, 11 application, 1 check), goals, codes, assessed day 134 and observe days against days.csv; day list table matches data.
- Roster arithmetic: 20+20+5×28 = 180 cells; 16 and 22 minutes; 10 children × 2 asks = 17 minutes; 6, 8, 8, 8 children × 2.5 minutes = 15, 20, 20, 20 inside 28-minute centers; 330 asks = 247.5 minutes; day 134 parts sum to 60 and review minutes 2+4+2+2 = 10.
- Every exit key: 1 square + 2 half-squares fill a two-square rectangle (3 pieces); 6 vs 3 pieces; 5+2 = 7; 7 = 3+4; 5+2 = 7; 8-3 = 5; partners of 10; cone, cylinder, cube faces (6 vs 1 flat face); 3+2 = 5 solids. Repairs and transfers (6-2, 5+1, 8+2, 6 = 4+2, 4 = 3+1) correct.
- Within grade limits (K.G names, informal features, no volume or nets); square remains a rectangle; sphere has no flat face; pattern blocks hold no right triangles.
- Frame practices MP.3 and MP.7, compelling question, base-text lesson mapping (lessons 1 to 7, 10 to 16), family supplies optional, safety controls.
- unitplan.py check: s07.md PASS after fixes.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Line 28: Focus rewritten to the scope's 555 / 160 to 312 minutes and 84.0 to 86.1 percent.
2. Line 26: year-end check sentence corrected to day 153's new geometry sample.
3. Lines 77 and 121: clay removed; paper replaces clay.
4. Field 5 table: carried-code row added for days 120 to 125 codes.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-kindergarten:7": {"docs/courses/math-kindergarten/s07.md": "e713104a125b425a"}} -->
