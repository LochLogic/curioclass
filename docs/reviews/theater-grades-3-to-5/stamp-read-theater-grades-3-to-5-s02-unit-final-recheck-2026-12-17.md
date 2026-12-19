STATUS: PASS
Line: unit theater-grades-3-to-5 02 (trusted final re-check of the fixed text)

The first reader made three small changes: the kyogen rights line now names the Japan Arts Council's "Kyogen techniques" page instead of Wikipedia as the checked cultural-body source (field 2 and field 10 Sources); the line "Day 18 candidate (second tradition exercise set) dropped" was removed; and field 3 (Builds on) now names `th-g2-actor` and `th-g2-notice` as Theater K to 2 unit 10 (days 145 to 160), last used day 182, the year 2 year-end respond day. Checked against theater-grades-k-to-2 days.csv: unit 10 is days 145 to 160 and day 182 carries both ids; field 4 already says last day 182. Removing the candidate line is safe: scope Unit 2 records the candidate as dropped, and the plan has no other reference to it. The JAC page addition backs days.csv day 17's "a Japanese cultural body's page". Drift 0.013. Verdict: PASS.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|

Counts: 0 FIRM, 0 SOFT.
For the layer above: none
For the layers below: none
Checked:
- theater-grades-k-to-2 days.csv: unit 10 days 145 to 160; day 182 skills th-g2-show, th-g2-actor, th-g2-notice.
- theater-grades-3-to-5 days.csv day 18 retrieves th-g2-actor; th-g2-notice (matches field 4).
- scope-and-sequence.md Unit 2 candidate line (dropped) agrees with the removal.
- Sources line parentheses and links intact; kyogen/Noh UNESCO 2008 inscription unchanged.
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:theater-grades-3-to-5:2": {"docs/courses/theater-grades-3-to-5/s02.md": "cc389da9c7445091"}} -->
