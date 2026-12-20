STATUS: PASS
Line: unit media-arts-grades-9-to-12 04

I read docs/courses/media-arts-grades-9-to-12/s04.md in full and its merged view, the Units row for unit 4, the Level 1 scope and sequence, the days.csv rows for days 79 to 116 (as the checked day list), the ma-g9-make and ma-g9-judge progression rows, and the shared course documents. `unitplan.py check` gives PASS. Every id has its item, matching the frame:
- MA:Cr3.1.Ia as a look-for on the kept piece;
- MA:Cr3.1.Ib from the revision log across three revisions;
- MA:Re8.1.I in the day 115 sitting with a reception sheet;
- MA:Re9.1.I in two kept critiques, at the rough cut (day 96, mid-unit) and at the final (day 113), as the progression's "two production stages" asks.

Arithmetic for the day 112 screening circles: four circles of about seven, each piece about 2 minutes plus change-over, so 7 × 3 = 21 within 25 minutes, and nothing is scored live. Facts checked: Martel born 1966, La Ciénaga 2001, the opening pool scene with drinking and a fall onto glass; Faye 1943 to 2023, Kaddu Beykat 1975, a Serer village; Americans All, Immigrants All, 1938 to 1939; the LOC San Francisco 1906 film collection. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-9-to-12/s04.md:19 | SOFT | source | Americans All, Immigrants All is called a "public domain U.S. federal work". The series was made by the Office of Education with CBS, so it is not purely a government work, and the archive.org item is still a browser check. | Write "rights: confirm on the archive.org item page (Office of Education and CBS co-production)" until the page is opened, and name the episode. |
| docs/courses/media-arts-grades-9-to-12/s04.md:17 | SOFT | source | IDFA is a documentary festival and an unlikely page for the fiction feature La Ciénaga. | Link a film archive or distributor page for La Ciénaga (MoMA's or the distributor's item page) after a browser check. |
| docs/courses/media-arts-grades-9-to-12/s04.md:44 | SOFT | data-agreement | A day 87 retrieval of ma-g8-judge is added in the plan only. days.csv day 87 has no retrieval, and the scope and sequence lists unit 4's retrieval as day 80 only. | Either drop the row, or ask the lead to add it to the days.csv day 87 note (inside the opener). |
| docs/courses/media-arts-grades-9-to-12/s04.md:83 | SOFT | timing | The day 96 and 113 timings ("35 of 45") leave out set-up and collecting. | "set-up 3, written 30, self-check 5, collecting 2 (40 of 45)". |

Counts: 0 FIRM, 4 SOFT.
Data fixes for the lead: none (optional: the day 87 retrieval note, as above)
For the layer above: none
Checked / not checked:
- Checked: the unitplan.py PASS; the header kinds (8/5/19/4/2); the evidence id by id against the frame and the progression; the circle, sitting and respond arithmetic; three revisions each logged against a goal; the step card withdrawn on day 92, before the check; the content note for La Ciénaga; headphone and screen-break controls; the family note's leave-out ids; the hand-on to the year-end Re8 and Re9 items.
- Not checked: the item pages for La Ciénaga, Kaddu Beykat, the radio episode and the LOC film (marked "browser check").

The read found 0 FIRM. This is a no-edit final: nothing was changed.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:4": {"docs/courses/media-arts-grades-9-to-12/s04.md": "8bf27aafc0c7ea5d"}} -->
