STATUS: PASS
Line: unit media-arts-grades-6-to-8 04 (trusted final re-check of the fixed text)

The first reader's fixes (drift 0.113) tightened the supporting questions, closing claim and teaching moves; replaced the collection-level works lines with two single named works (Hine, *Spinners and doffers in Lancaster Cotton Mills*, 1 December 1908; Bey, *Mary Parker and Caela Cowan, Birmingham, AL*, 2012) with checked pages and an "As of December 2026" living line; replaced four invented discipline words with the frame's six (format, core message, blend, resource, research, review); trimmed the sensitive ground line; rebuilt day 62 minutes to sum to 40 (5+25+5+5); added space, surface, cords, blades and glue lines to Safe use; and rewrote section 10. Every changed fact checks out on the web, the words now match the frame, the day 62 arithmetic holds, nothing else in the plan depends on the removed text, and unitplan.py passes. Verdict: PASS, no FIRM.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/media-arts-grades-6-to-8/s04.md:21 | SOFT | The one plain sentence is sourced to the Birmingham Civil Rights Institute only; frame and days.csv day 51 say "the Birmingham Civil Rights Institute's and the museum's published words" | "from the Birmingham Civil Rights Institute's and the museum's published words" (same on line 115) |
| s04.md:8 and :105 | SOFT | Hook and supplies say "Library of Congress" prints while the studied work's checked page is the National Archives (DocsTeach) copy | Name both, e.g. "(Library of Congress and National Archives)" |
| s04.md:116 | SOFT | "the readers study ..." is unclear about who reads what and when | "Sensitivity and safety agents read the Sensitive ground and Safe use lines, the Hine caption and the Bey description before day 49." |
| s04.md:69 | SOFT | Day 60 and 61 timings sum to 35 of 40 minutes (as days.csv does); the spare 5 is unnamed | Name the spare 5 (screen break / buffer) |

Counts: 0 FIRM, 4 SOFT.
For the layer above: none (day 60 and 61 plans in days.csv also sum to 35 of 40; not a fault).
For the layers below: none.
Checked:
- Diff read line by line; whole plan read once; frame row for unit 4, threads, models and year-end rows; days.csv rows 49 to 62 (Day list matches, per unitplan.py).
- Discipline words now equal the frame's six; parts, ids per day, check days 60 and 61, respond day 62, retrieval on day 50 and the grade 7 unit 8 day 114 return all match the layers above.
- Day 62: 5 + 25 + 5 + 5 = 40 minutes.
- Cn10: public, class-chosen or invented event beside any family event, marked the same (line 20).
- Web: DocsTeach (National Archives) item page: *Spinners and doffers in Lancaster Cotton Mills*, Lewis W. Hine, Lancaster, S.C., 12/1/1908, National Child Labor Committee, Public Domain Mark 1.0.
- Web: Whitney page lists *Mary Parker and Caela Cowan, Birmingham, AL* (2012), The Birmingham Project, pairing children the victims' ages with adults fifty years older.
- Web: Toronto Biennial page: Dawoud Bey, *Material Histories, Living Landscapes*, Art Gallery of Ontario, from July 24, 2026 (supports "living, as of December 2026").
- 16th Street Baptist Church bombing, September 15, 1963: four girls killed, two boys killed that day; plan's wording agrees with the frame.
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:media-arts-grades-6-to-8:4": {"docs/courses/media-arts-grades-6-to-8/s04.md": "fd4c9c5484fcc0af"}} -->
