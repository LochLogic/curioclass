STATUS: PASS
Line: unit theater-grades-6-to-8 05 (trusted final re-check of the fixed text)

The first reader's changes (drift 0.137) were judged against the frame's unit 5 row, the scope's unit 5 block and days 65 to 82 of days.csv, with the whole plan read once. The changes are:
- The day count is now 8 understanding, 3 fluency, 4 application, 2 check, 1 respond, which matches days.csv.
- The Cr1.1.7c days are now 68, 70, 78 and 80.
- `look-describe-interpret` is carried, as the frame's Models table names it for unit 5.
- The baseline now runs days 69 to 72, matching the notes on days 69 and 72.
- The day 76 goal map row matches days.csv.
- A respond day now has groups A to D, timed 3 + 5 + 28 + 4 = 40.
- The safe-use line names its floor and voice days, with the seated faint.
- The works lines are rewritten with exact sources.
Every changed fact checks out: The Proposal was written 1888 and first staged 1889, and West's translation (Duckworth, 1915) is Gutenberg eBook 7986, which contains it. A Raisin in the Sun opened on Broadway in March 1959, per the LOC law blog of January 2023, which cites 311 U.S. 32 (1940). In the Heights played off-Broadway in 2007 and on Broadway in 2008; IBDB production 465745 is that Broadway run. Miranda's Octet film directing was reported in April to May 2026. No FIRM.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
| --- | --- | --- | --- |
| docs/courses/theater-grades-6-to-8/s05.md:16 | SOFT | The Pr4.1.7b part lists only days 67, 69 and 80. days.csv also codes it on 72, 74 to 76, 78 and 79 (Cr3.1.7b and Pr5.1.7a lines are thin the same way). This is an unchanged line | Add "making days 72, 75, 76, 78; run-through 79" |
| s05.md:26 | SOFT | "first staged on Broadway, New York, March 1959" can be read as the play's very first staging, but it had tryouts (New Haven, Philadelphia, Chicago) first | "opened on Broadway, New York, March 1959" |
| s05.md:3 | SOFT | The header gives in-year school days (3 to 45), while the scope header and days.csv give band days 163 to 205. The line is generated | none in the plan; the generator may print band days |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the layers below: none
Checked:
- The kinds count, the parts' changed days, the carried models against the frame, the baseline days, the goal map's day 76 and the respond-day arithmetic were all checked against days.csv and the frame. The error letters A to D are all used.
- Safe use: the seated faint, no falls and the frame rules are present. The family note (English and Spanish) asks the family's yes for outside showings.
- Web: the Gutenberg 7986 contents and the West edition dates (1915 Duckworth, 1916 Scribner); The Proposal's 1888 writing and 1889 premiere (the Alley Theatre preface gives 12 April 1889); the LOC blog's title, date and case citation; IBDB 465745 (Broadway, 9 March 2008 to 9 January 2011); Miranda's Octet direction (Playbill and BroadwayWorld, April 2026; a reprint in May 2026).
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:theater-grades-6-to-8:5": {"docs/courses/theater-grades-6-to-8/s05.md": "318402d5454646fe"}} -->
