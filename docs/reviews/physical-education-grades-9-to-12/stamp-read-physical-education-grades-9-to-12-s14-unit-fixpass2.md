STATUS: PASS
Line: unit physical-education-grades-9-to-12 14

Lead correction after the trusted re-check of this unit's final-read fixes. The re-check found that field 4 (s14.md:22) correctly dropped the false day 161 claim but then put a grade 12 student's before-teaching evidence for this grade 11 elective on day 176, inside the unit, "until" days.csv places a check. That breaks the frame's Readiness and retrieval rule (a ten-minute readiness check in the last ten minutes of the previous unit's respond day), which s15 to s18 already apply in their own text. Line 22 now gives the day 176 prompts in the last ten minutes of day 174, before unit 14 opens, and keeps day 161 scoped to unit 13's rows. The repair uses the unit 7 picture or unit 8 schedule cell in the five warm-up minutes on 175 (teaching-day warm-up is 5, s14.md:151; day 175's focus is unchanged: six fives x 2.5 = 15 of 27 minutes), as a class if more than a third missed (matching field 7's rule at line 143), otherwise with that group. The hook and baseline are kept. The re-check's wording was applied as written. unitplan.py check: 0 failures on s14.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s14.md:22 | FIRM (fixed) | contradicts frame (Readiness and retrieval) | Before-teaching evidence for a grade 11 elective taken in grade 12 was put on day 176, inside the unit, until days.csv places a check | Replaced with the re-check's line: day 176 prompts in the last ten minutes of day 174; for a miss, the unit 7 picture or unit 8 schedule cell in the five warm-up minutes on 175, class if more than a third, otherwise that group; keep the hook and baseline; no test on 175 |

Counts: 1 FIRM (fixed), 0 SOFT.

For the layer above: none required by this fix. As the final read said, day 174's note in days.csv could name this readiness check, and the scope's Leave-out bridges line could name days 174, 187, 200, 216 and 227 next to 161 (owner call: day 174's respond minutes in s13 give up 10 minutes).
For the layers below: section plans and items follow the revised line 22 where they copy it.

<!-- read-hashes {"unit:physical-education-grades-9-to-12:14": {"docs/courses/physical-education-grades-9-to-12/s14.md": "722a40cf3b6985c5"}} -->
