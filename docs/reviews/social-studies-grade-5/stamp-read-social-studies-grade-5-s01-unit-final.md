STATUS: PASS
Line: unit social-studies-grade-5 01 (trusted final read)

Read cold: docs/courses/social-studies-grade-5/s01.md in full, against the frame (unit 1 row, seams, models, sensitivity lines), the scope and sequence (unit 1 section, year-at-a-glance, shorter path), days.csv days 1 to 14, progression rows ss5-colonial-encounters and ss5-colonial-regions (with their assumes), the lens, STANDARD.md, DEFAULTS.md and the C3 and MA codes named. As found, the plan's teaching and assessment agree with the layers above: span, sections, kinds, codes per day, the day 13 assessment (every MA.5.T1.1 to 4 part, D3.4, D4.1; 34 minutes inside 40), the day 14 respond and unit 2 readiness slot (5+20+5+10), retrieval tasks for all six assumed grade 4 rows, the California religion candidate on day 7, two accounts of each war, Native nations in the present tense, no reenactment, sensitivity study flagged. The compelling question has more than one defensible answer from the unit's sources. Facts checked (Easton 1675, RI charter 1663 assembly and conscience clauses, Massachusetts Bay charter 1629, Penn 1682 Frame and Laws XXXIV to XXXV, Williams 1644 summary points, Winthrop 1630 lending and forgiving questions, Underhill 1638) hold. Two FIRMs as found: the day list's mechanical notes no longer matched days.csv, and the day 1 goal-map row contradicted exit X1. Both fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/s01.md:213-230 | FIRM | mechanical field vs days.csv | Day list Note column stale on all 14 days; days 1 and 10 omitted retrieval rows days.csv now names (ss4-first-peoples-evidence, ss4-native-nations-sites, ss4-state-maps) | Day list notes rewritten to the days.csv notes verbatim (done); field 5 "Note (days.csv)" line 47 likewise (done) |
| docs/courses/social-studies-grade-5/s01.md:124 | FIRM | plan contradicts itself | Goal map day 1 said the exit "Writes two supporting questions", but X1 asks why the land question matters to each person (D1.1) | Row now reads "explain / Explains why the land question matters to each person in a new settler and meadow case" (done) |
| docs/courses/social-studies-grade-5/s01.md:57 | SOFT | assessed code | Q7 assesses D1.1.3-5 on day 13, which days.csv day 13 does not list (scope: an assessment day lists every code it assesses) | Either add D1.1.3-5 to day 13 codes (layer above) or drop Q7 |
| docs/courses/social-studies-grade-5/s01.md:162 | SOFT | time | Marking estimate uses 25 students; the course plans for about 30 (120 minutes) | "(30 students: 120 minutes, ours, untested)" |
| docs/courses/social-studies-grade-5/s01.md:72 | SOFT | item build | Card 5's New England row lists the labor definitions but does not say an enslaved symbol is printed there; Q4c needs one | Add "Enslaved symbol shown in Massachusetts and Rhode Island" to the row |
| docs/courses/social-studies-grade-5/s01.md:100,108 | SOFT | exit | X3 and X11 end on yes/no questions passable without the evidence; X11 holds two asks | Ask for the evidence line first; keep one ask |
| docs/courses/social-studies-grade-5/s01.md:68 | SOFT | fact precision | Hutchinson "banished in 1638": sentenced November 1637, left in 1638 | "sentenced in 1637 and expelled in 1638" |
| docs/courses/social-studies-grade-5/s01.md:51 | SOFT | item | Q1 rests on the same Aquinnah facts as X2, so it leans on recall of the exit card | Draw card 1 from a different passage or nation page |

Counts: 2 FIRM, 6 SOFT.

For the layer above: day 13 in days.csv lists no D1 code, yet units 1 to 4 each assess D1.1 (unit 3 also D1.2) on the end day: either add D1.1.3-5 to days 13, 25, 42, 58 (and D1.2.3-5 to day 42) or confirm the D1 codes are judged only on opening days.
For the layers below: day list notes now carry day-layer operational clauses ("paper evidence, neutral dictation; no live-page or visitor hinge"; s01-X10a, s01-X11a/X11b paper exits) that section plans u01-1 to u01-4 should match; X numbering in this plan vs s01-X10a style ids in days.csv.

Checked:
- Header, span, sections, kinds and day list against days.csv (script comparison, now identical).
- Codes per day, assessment rows for every MA.5.T1.1 to 4 part, D3.4, D4.1; timing 1+34+5 and day 14 5+20+5+10.
- Retrieval for all six assumed grade 4 rows plus ss3-early-colonies; frame seams and models.
- Inquiry arc, two accounts of each war, present-tense nations, sensitivity limits, candidate kept.
- Exits and goal map (unitplan.py exit-kind gate), error register coverage.
- Primary-source dates, titles and attributions listed above.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s01.md day list: Note column rewritten from days.csv for days 1 to 14; field 5 note line synced.
2. s01.md goal map day 1: verb and exit shape now match X1.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-grade-5:1": {"docs/courses/social-studies-grade-5/s01.md": "eadbd95b35f817bd"}} -->
