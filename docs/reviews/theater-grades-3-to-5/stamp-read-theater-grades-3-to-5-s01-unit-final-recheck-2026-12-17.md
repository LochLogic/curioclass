STATUS: PASS
Line: unit theater-grades-3-to-5 01 (trusted final re-check of the fixed text)

The first reader changed one line in field 3 (Builds on): `th-g2-imagine` and `th-g2-show` now name their Theater K to 2 unit 9 span (days 129 to 144) and their true last use (day 162, the year 2 mid-year respond day; day 182, the year 2 year-end respond day), replacing "day 162; strong" and "Unit 9, day 182; strong". Checked against theater-grades-k-to-2 days.csv: unit 9 is days 129 to 144; day 162 (mid-year respond) carries th-g2-imagine and th-g2-show; day 182 (year-end respond) carries th-g2-show, so the last-use days and labels are right and agree with field 4 (last day 162 and 182) and with day 2's retrieval in days.csv. Drift 0.004. Verdict: PASS, nothing broken.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|

Counts: 0 FIRM, 0 SOFT.
For the layer above: none
For the layers below: none
Checked:
- theater-grades-k-to-2 days.csv: unit 9 days 129 to 144; skills on days 161, 162, 181, 182.
- theater-grades-3-to-5 days.csv day 2 retrieves th-g2-imagine; th-g2-show (matches field 4).
- Scope Unit 1 candidate dropped (line 82), consistent with the plan's dropped-candidate line.
- No web facts changed in this diff.
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:theater-grades-3-to-5:1": {"docs/courses/theater-grades-3-to-5/s01.md": "7b8828d67fc98aa5"}} -->
