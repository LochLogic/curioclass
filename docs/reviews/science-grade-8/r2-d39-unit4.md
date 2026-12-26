STATUS: PASS
Line: delta unit:science-grade-8:4
RIPPLE: yes: data/plans/science-grade-8/days.csv rows for days 88 to 91, 94 and 95 (file lines 89 to 92, 95, 96) still say "safety glasses" in supplies and safety

## What I checked
The whole change that `stamp.py line` prints since the unit plan last passed, not only the newest commit. The newest commit changes "five safety glasses" to "the class impact goggles" at s04.md:162 and :163. The earlier changes (cases, tickets of days 82, 87, 96, 102 and 104, marking nights, materials) were read too.

No hard fault. The new wording agrees with section 4.2: the pages, materials.csv and days.csv for days 83, 85 and 86 all say impact goggles, worn against bumps only.

| file:line | FIRM or SOFT | issue | exact words that mend it |
|---|---|---|---|
| docs/courses/science-grade-8/s04.md:163 | SOFT | The supplies cell now says goggles, but the safety cell still says "safety glasses do not make a lamp safe to look at". True, two names for one thing. Line 162 has the same kind of leftover. | "goggles do not make a lamp safe to look at" |

## For the lower layers
- days.csv, days 88 to 91, 94 and 95: "safety glasses" becomes "impact goggles", twice in each row. None of these days is written yet, so no page changes.

<!-- read-kind delta -->

<!-- read-hashes {"unit:science-grade-8:4": {"docs/courses/science-grade-8/s04.md": "ab11158845de11f0"}} -->

<!-- read-kind delta -->
<!-- read-hashes {"unit:science-grade-8:4": {"docs/courses/science-grade-8/s04.md": "ab11158845de11f0"}} -->
