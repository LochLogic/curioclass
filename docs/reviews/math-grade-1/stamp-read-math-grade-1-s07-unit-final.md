STATUS: PASS
Line: unit math-grade-1 07 (trusted final read)

Read docs/courses/math-grade-1/s07.md in full against the frame (unit 7 row, course-level checks, seams, source map), the scope and sequence (unit 7 section, focus table, observation and response minutes, practices), days.csv rows 128 to 150, the progression rows m1-shape-attributes, m1-compose-shapes, m1-halves-quarters and m1-tell-time, DEFAULTS.md, the math lens and the rubric. Day span, sections, kinds (12/3/2/1), codes, assessed days, retrievals (129, 130), minutes per part and the focus arithmetic (17 x 60 = 1,020 - 107 observation - 20 response = 893; 17 x 15 = 255; 28.6 percent) all match the data. Every key checks out: the clock readings, the shape classifications, the shares and the retrieval rectangle. As found, the read was FAIL on three FIRMs. The plan said drawing from digital times was first taught on 144 while R4 scored that skill on 143 and 144, against its own rule never to score first-teaching work. The day 145 exit kept the square count that days.csv sets aside. The plan also kept a square-sharing extension that the scope and sequence drops. All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:14, 19, 56 | FIRM | contradicts itself (assessed before taught) | Field 2 put drawing hands from digital times first on 144, but R4 scores the digital 7:00 drawing card on 143 and both digital drawing cards on 144, against "Never score first-teaching work". Section 7.4 treats digital half-hours as first practiced on 143 | Line 14: "...for half-hours from words on 142 and from digital times on 143, and translate both times on 144." Line 19: "...draw analog hands for half-hours on 142 and from digital half-hours on 143; translate both on 144." Line 56: "...because writing :30 and drawing from digital half-hours are first taught on 143; S2 supplies both parts." (done) |
| s07.md:185 | FIRM | contradicts days.csv | The day 145 exit asked how many squares both motifs contain (key 4) and was tagged 1.OA.C.6. The days.csv note for 145 says "Use only the copy and clock panels. Set aside the former square count and its key entry", and exit ids are s07-X145a and s07-X145c | Removed the square count and the 1.OA.C.6 tag; the key now reads "An intact copy of the two-square motif; 12:30 ... No square count (days.csv sets it aside)." (done) |
| s07.md:135, 230 | FIRM | contradicts the scope and sequence | "Keep the square-sharing extension" and U9 "Extend by halving a square in two ways". The scope says "Drop a separate square-sharing extension ... contrasting valid circle/rectangle partitions and nonexamples ... provides the needed depth" | Line 135: "No separate square-sharing extension (scope and sequence); contrasting valid and invalid circle and rectangle partitions gives the depth." U9: "Extend by contrasting a valid and an invalid four-share partition of a new circle or rectangle; remain within halves and quarters." (done) |
| s07.md:135 | SOFT | source title | The geometry Progressions draft is titled K-6, Geometry (the file name says gk6), not "Grades K-5, Geometry" | Changed to "K-6, Geometry" in the line already being edited (the host was unreachable, so not re-opened) |
| s07.md:178-179 | SOFT | exit not a new case | The day 140 exit (a rectangle quartered by a centered cross beside a rectangle halved into tall shares) is close to the day 139 rectangle pair | Use a different matching whole or orientation, such as a long rectangle quartered in strips beside a halved one |
| s07.md:213 (U6 136) | SOFT | wording against data | U6 says "nineteen for independent shape practice"; check_min splits it as Seam practice 11 and Independent practice 8 | Name the 11 + 8 split |
| s07.md:101-110 | SOFT | sources | B, C, G, H and J are "From memory" | Replace with teacher records after the first trial, as field 10 already says |
| s07.md:53 | SOFT | item load | R1's card bundles many asks (sort, mark, cross out, build, draw, label, change, mark rectangles); it is spread across observation groups, but it is heavy for one card | Split into two printed cards |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: u07-4.md and days.csv rows 139 and 145 still mention retired ids (the day 139 note names "Exit box: s07-X139b" while the exit column holds s07-X139a-circle and s07-X139a-rectangle; s07-X145b is the held square count). Section 7.4 should state that digital-to-analog half-hour drawing is first practiced on 143, matching the corrected field 2.

Checked:
- Day span 129 to 146, sections 7.1 to 7.4, kinds, goals, codes and assessed days (observe 135, 136, 138, 140, 143 to 145; end 146) against days.csv
- check_min against every U6 allocation (each 60) and the day 146 split 5 + 20 + 16 + 15 + 4
- Focus 255/893 and the observation minutes 32 + 30 + 45 = 107 against the scope table
- Collection arithmetic: groups of 8 in 8 minutes, 15 in 15, 10 x 90 s = 15 minutes
- Every key in field 4, field 5, S1, S2 and U3; error letters against field 6
- Limits (halves and quarters, hours and half-hours, no notation), safety cells, the paper path and school-event-only times
- Response on days 149 to 150 (40 station minutes, 15 transfer, 5 update) against days.csv
- MP.6 and MP.7 against the frame; sources and safety reference named
- unitplan.py check

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s07.md lines 14, 19 and 56: digital-to-analog half-hour drawing is now first taught on 143, so R4 scoring on 144 and 145 and the 143 exclusions are consistent.
2. s07.md line 185: the day 145 exit no longer has the square count or the 1.OA.C.6 tag.
3. s07.md lines 135 and 230: the square-sharing extension is replaced by the scope's contrast of circle and rectangle partitions. The source title is corrected to K-6 in the same line.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-1:7": {"docs/courses/math-grade-1/s07.md": "94bad879dbd708bb"}} -->
