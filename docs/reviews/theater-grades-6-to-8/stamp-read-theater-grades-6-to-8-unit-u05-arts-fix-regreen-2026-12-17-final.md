STATUS: PASS
Line: delta unit:theater-grades-6-to-8:5
RIPPLE: none

The header now names the two sections, 5.1 (days 65 to 72) and 5.2 (days 73 to 82); the day 80 and 81 items' Owner is now section 5.2; the For the lead split note is removed. These agree with days.csv's stretch column and the scope's new Sections line. Day numbers, codes, kinds and the day counts are unchanged. No fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|

Counts: 0 FIRM, 0 SOFT.
For the layer above: none
For the lower layers: none (the course has no section plan files on disk)
Checked:
- The section boundaries match the days.csv stretch cells at each split.
- All check items sit on check days inside the second section, so the Owner labels are correct.
- The header's school days follow the within-grade count used across the course (160-day offset per grade), consistent with days.csv school_day.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:theater-grades-6-to-8:5": {"docs/courses/theater-grades-6-to-8/s05.md": "125eb22836387262"}} -->
<!-- read-kind delta -->
