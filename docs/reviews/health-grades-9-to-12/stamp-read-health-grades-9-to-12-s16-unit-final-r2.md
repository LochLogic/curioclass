STATUS: PASS
Line: unit health-grades-9-to-12 16

Trusted final re-check of the fixes made during this unit's final read (diff of s16.md against the text the contributor read passed). Fix 1 moved unit 15's 5-minute retry from day 59 to day 60's opening. That matches days.csv day 58 ("the next unit's second day", which is day 60) and s15.md field 7 ("one five-minute retry on day 60"). Day 59 now sums 4 + 3 + 6 + 15 + 10 + 5 + 2 = 45, and "the first self-check and the family notes 2" removes the old ambiguity where "self-check 1" could be read as one more minute. Day 60 sums 5 + 5 + 10 + 6 + 14 + 5 = 45, and the self-check stays in the last five minutes as days.csv requires. No other line in s16 placed the retry on day 59. Fix 2: in the grade 10 to 12 path, day 60's ten minutes are now saved by printing directions (5 to 2), flags (items 1 to 3, 10 to 5) and short Devon lines (items 5 to 7, 14 to 12). That is 3 + 5 + 2 = 10, so day 60 is 5 + 2 + 5 + 6 + 12 + 5 + 10 = 45. The 40-minute path (save 5 on directions and setup) still works with the retry kept. Both fixes hold and change nothing beyond what the faults needed. US spelling, no em dashes. The rest of the unit was read in full by the final read and is unchanged. unitplan.py check: 0 failures on s16.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| none | | | | |

Counts: 0 FIRM, 0 SOFT.

For the layer above: none
For the layers below: section plans and items follow the revised text where they copy it.

<!-- read-hashes {"unit:health-grades-9-to-12:16": {"docs/courses/health-grades-9-to-12/s16.md": "7419c43ea3718fac"}} -->
