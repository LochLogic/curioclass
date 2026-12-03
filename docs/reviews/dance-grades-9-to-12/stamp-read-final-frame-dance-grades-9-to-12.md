STATUS: FAIL
Line: frame dance-grades-9-to-12 (trusted final read, align up)

I read the whole frame, its frames.csv row, the 28 dance rows for 9 to 12 in arts.csv, the arts lens, STANDARD.md and the five APPROACH sections, and I checked the named works on the web. The structure, the totals, the id placement and the minute arithmetic all hold. The frame fails on two FIRM faults: unit 2 misnames a dance as a solo, and the growth reviews in units 15 and 19 have no invented or public option.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/dance-grades-9-to-12/frame.md:347 | FIRM | wrong fact (work) | "Vincent Mantsoe, Gula Matari (South Africa, 1993, a solo ...)". Gula Matari is not a solo. It is Mantsoe's later ensemble work, built from his 1993 solo *Gula*. Mail & Guardian (2022-09-08, "The healing dance of SA's choreographic shaman") calls it "the subsequent group work *Gula Matari*" and "an ensemble piece". English Wikipedia's list of works has "Gula (Bird)" at 1993. The unit uses the work as a solo for "energy carried through the whole body". | Replace it with "Vincent Mantsoe, Gula (South Africa, 1993, a solo drawn from the movement of birds; the unit plan confirms title and year and records whether living, as of its date)". To keep Gula Matari instead, write "Gula Matari (South Africa, an ensemble work built from his 1993 solo Gula; the unit plan confirms its year)" and change the look to the group's energy. |
| docs/courses/dance-grades-9-to-12/frame.md:360, 364 (with 249-250) | FIRM | Cn10 own-life task with no option | DA:Cn10.1.IIIa in unit 15 ("review the student's own choreography over the levels ... analyze what changed as they grew") and again in unit 19 ("their own growth over the levels") ties dance to the student's own life. Neither unit row offers an invented or public option, marked the same. Line 249-250 names units 15 and 19 among the own-life tasks that "offer an invented or public option marked the same", so the rows contradict the frame's own claim and the lens's "Across the arts" rule. | In unit 15's and unit 19's last column add: "The growth review ties dance to the student's own life (Cn10): a student may instead trace a supplied invented choreographer's portfolio (a Curio Class set of three dated pieces with notes) or a public maker's change over time from the band's works, marked the same on the guide." |
| docs/courses/dance-grades-9-to-12/frame.md:249-250 | SOFT | self-inconsistency | The list of own-life tasks, "units 4, 9, 13, 15 and 19", names unit 4, which has no own-life task. It leaves out units 3 (own-life sources), 5 (a family research question) and 16 (a personal subject), which do carry options. | Change it to "(units 3, 5, 9, 13, 15, 16 and 19)". |
| docs/courses/dance-grades-9-to-12/frame.md:354, 359, 362 | SOFT | sensitive ground (APPROACH "Content notes to families") | No content note to families appears anywhere in the frame. The Rite of Spring (unit 9) ends in a sacrificial death, even if only described. Dido and Aeneas (unit 17) and Creole Giselle (unit 14) also end in deaths. | In units 9, 14 and 17 add: "Content note to families (to the student at 18 or over): the work's story includes a death (APPROACH 'Content notes to families')." Have the unit plans check units 4, 5 and 13 the same way. |
| docs/courses/dance-grades-9-to-12/frame.md:355 | SOFT | date to confirm | Tensile Involvement is dated "1955". The Nikolais/Louis Foundation's choreography page heads the entry "1953" and lists a premiere date of 2/13/55. Wikipedia and the University of Washington give 1953. | Write "Tensile Involvement (United States, 1953; the foundation also lists a 1955 premiere; the unit plan confirms the year on the foundation's page)". |
| docs/courses/dance-grades-9-to-12/frame.md:12-13 | SOFT | prose against the table | The prose says "Each owning unit joins two progression threads, one of creating or performing and one of performing, responding or connecting". Unit 3 joins ideas and form, and both are creating. | Change it to "Each owning unit joins two progression threads (unit 3 joins two creating threads), so every unit makes or dances ...". |
| docs/courses/dance-grades-9-to-12/frame.md:59-62 vs 425-426 | SOFT | self-inconsistency | The Standard bullet says the 2026-11-26 independent read checked each id against the national text. For the lead 4 says "This frame checked each id against its words line and rows only." | Change For the lead 4 to say the ids were checked against the national text in the 2026-11-26 read, with each unit plan re-checking. |
| docs/courses/dance-grades-9-to-12/frame.md:405 | SOFT | wording | The Level 1 year-end check "Samples units 3 and 4", but every item it lists comes from unit 4. | Change it to "Samples unit 4 (unit 3's statements carried unscored)". |

Counts: 2 FIRM, 6 SOFT.

Checked:
- Totals against frames.csv (19 units, 640 days, 45 minutes, 5 a week, 128 weeks). Units per level are 12+38+34+38+34, 6+40+34+40+36 (twice) and 70+24+40+22, so each level has 156 days in units plus 4 for checks, 160 a level. The output of `frame.py check` agrees.
- The short path: 6+18+16+19+17 and 3+20+17+19+17 each make 76, plus 4 days for checks, 80. The bridge's 6 of 80 days is 7.5 percent. The hours: 225 minutes a week, 120 hours a level and 60 hours on the short path.
- The minutes: day 2 is 3+7+10+18+4+3 = 45. A showing day is 3+7+24 (6 groups of 5 at 4 minutes)+5+3 = 42. A written sitting is 2+4+33+3 = 42.
- Check weeks recomputed from the unit days:
  - Level 1: days 85 and 86 fall in weeks 17 and 18, matching "respond in week 18".
  - Levels 2 and 3: days 81 and 82 fall in week 17. Days 159 and 160 fall in week 32.
  - Level 4: days 71 and 72 fall in week 15, days 137 and 138 in week 28, and unit 19 runs days 139 to 160 (weeks 28 to 32).
  - Each check follows the unit the table names.
- All 28 progression rows are placed once, in the right level, and each unit owns the right ids:
  - Levels 1 to 3 have 21 ids each (6+4+6+5 per level), 63 in all, and each matches its row's standard cell.
  - Level 4 reassesses the 11 `~` .IIIa ids. The 10 ids without a recovery route are listed correctly.
  - The Seams and Models tables agree with the `assumes` and `hands_on` cells and with the unit numbers.
- The prose agrees with the Units table on unit counts, ids per unit, day lengths, mid-unit assessments, evidence id by id, and concerts in weeks 31 and 32.
- Every Cn10 task:
  - Units 5 and 10 study public dances or topics, and unit 5's family question has a public option marked the same.
  - Unit 15's career capstone uses public sources.
  - The growth reviews in units 15 and 19 are FIRM (above).
- Safety: no lifts, no inverted moves, no jumps from heights, a floor rule, no haze or strobe, and food habits only through an invented dancer. Nothing unsafe found.
- Works checked on the web:
  - The Rite of Spring staging with the École des Sables: Pina Bausch Foundation, premiere 2021-09-23 in Madrid, dancers from 14 African countries.
  - Dancing Grandmothers: Festival d'Automne, first performed February 2011.
  - Benguelê: Grupo Corpo, 1998, choreography by Rodrigo Pederneiras.
  - The Statement: NDT page, Crystal Pite, premiered 2016-02-04 in The Hague.
  - Ella Lola, a la Trilby: 1898, Edison, per Wikipedia citing the Library of Congress. The Library of Congress item I opened (96509503) was the other film, "Turkish dance, Ella Lola".
  - Eiko and Koma, River: 1995.
  - Mantsoe and Nikolais: as in the table.
  - The other works and makers matched well-known facts, and I did not web-check each one.
- No dance named in the K to 2, 3 to 5 or 6 to 8 frames comes back as the same work except the named returns. Shen Wei's Rite of Spring in 6 to 8 is a different version. There is no ladder gap with the 6 to 8 frame, because the bridge teaches each grade 8 hand-on. This is the last dance frame.
- `python3 -X utf8 scripts/frame.py check` gives "frame dance-grades-9-to-12: 0 failure(s)". `python3 -X utf8 scripts/progression.py check arts` gives "498 rows, 0 failure(s)".

For the layer below (not judged): none.

Not checked:
- scope and sequence, days.csv and every layer below (align up)
- the Nova Scotia guideline's page number and the NDEO opportunity-to-learn URL (safety-read sources, not content)

<!-- read-hashes {"frame:dance-grades-9-to-12": {"docs/courses/dance-grades-9-to-12/frame.md": "c1cbb1ccfefb5f2d"}} -->
