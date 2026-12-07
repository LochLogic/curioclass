STATUS: PASS
Line: unit us-history-i 03 (trusted final read)

Read cold: docs/courses/us-history-i/s03.md in full, against the frame's unit 3 row, seams, models, course-level check 1 and safety lines, the scope and sequence's unit 3 section, days.csv days 34 to 47 (and the days the plan names as returns), the progression rows us1-jackson-removal and us1-westward-expansion with their assumed rows, the lens, STANDARD.md, DEFAULTS.md and the named MA and C3 codes. Day span, sections, kinds, codes, readiness (day 34, four items, repairs on separate days), retrieval (day 40), the day 46 assessment (5 + 40 + 5 = 50; 16 + 14 + 10 = 40), day 47 (5+20+10+15 = 50, unit 4's readiness correctly left to day 50), the Tecumseh candidate on day 41 and the safety controls all match. These are removal and the deaths named plainly, nations as governments now, 1848 citizens with rights unequally honored, and no role play. Facts spot-checked held: Worcester 1832, the Van Buren roundup 1838, the Force Bill and compromise tariff of March 1833, Ghent, Monroe 1823, Oregon 1846, Guadalupe Hidalgo articles VIII and IX, McGirt, Castro-Huerta, and the Reynolds map of about 1856. One FIRM as found: line 24 said the local C3 file "holds the identifier only" for D2.Geo.2, but data/standards/c3-indicators.txt holds its wording. Fixed. Verdict as found: FAIL on one FIRM; PASS after the fix.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/us-history-i/s03.md:24 | FIRM | claim the source does not support | "The local file holds the identifier only": c3-indicators.txt line 150 holds D2.Geo.2.9-12's wording | "The local file (data/standards/c3-indicators.txt) holds a plain-words version" (done) |
| docs/courses/us-history-i/s03.md:20, 70, 81 | SOFT | US spelling | "labour", "coloured" (twice), "centres" | "labor", "colored", "centers" |
| docs/courses/us-history-i/s03.md:28 | SOFT | models beyond the frame | Timeline, source-sourcing, corroboration and claim-evidence-reasoning are placed on days 36, 37 and 45; the frame's models table and days.csv list none of them for unit 3 | Drop them from Carried, or list them for the frame's table |
| docs/courses/us-history-i/s03.md:20, 91, 167 | SOFT | source not yet read | Ross's 1836 protest feeds day 37's exit and day 45's claim but is "catalogue only" | Fix the transcription before the section plans |
| docs/courses/us-history-i/s03.md:89-99 | SOFT | one ask | Several exits are two asks (days 38, 40, 41, 44) | Keep the ask that measures the goal |
| docs/courses/us-history-i/s03.md:68 | SOFT | tight minutes | Task 1c asks Worcester, forced removal, continuing nationhood and Jackson against Van Buren in four minutes | Drop the Van Buren distinction or give 1c a minute from Task 2 |
| docs/courses/us-history-i/s03.md:80 | SOFT | date | "The Gadsden Purchase secured a southern railway corridor in 1854": signed December 1853, ratified 1854 | "signed in 1853 and ratified in 1854" |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none (the frame's models table could add unit 3 for any model the plan keeps, as noted under SOFT)
For the layers below: none (section plans and days not opened)

Checked:
- Day span, sections, kind counts, codes per day and the Day list against days.csv
- Readiness rows (ss5-republic-growth last used grade 6 matches the progression), repair routing, the day 40 retrieval, models and the candidate
- Day 46 and day 47 minutes
- Returns against days 48, 57, 72, 73, 95, 104, 142
- Safety controls against the frame's unit 3 row
- Facts as listed above, the D2.Geo.2 wording in the local file
- unitplan.py check

Not checked: section plans, days, items. The O'Brien date and the status of the Tulsa agreement were not checked; the plan already marks them to check.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s03.md line 24: the D2.Geo.2 line now says the local file holds a plain-words version.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:us-history-i:3": {"docs/courses/us-history-i/s03.md": "3ab22b8dd93a7739"}} -->
