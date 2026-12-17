STATUS: PASS
Line: delta unit:music-grades-6-to-8:1
RIPPLE: none

Two lines changed: the header now names two sections, 1.1 (days 1 to 11) and 1.2 (days 12 to 18), and the closing claim shortens its sittings wording to "the two sittings (days 16, 17)". Both match days.csv and the scope; nothing else in the unit depends on the change. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s01.md:57-69 | SOFT | Every end-of-unit item still names "section 1.1" as owner; true for teaching (all study days fall in 1.1), though the kept sheet (day 14) and the sittings now sit in 1.2. Matches the section that teaches each id, so not a contradiction. | none |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- days.csv unit column: days 1 to 11 are 1.1, days 12 to 18 are 1.2; scope-and-sequence.md unit 1 gives the same split.
- Kinds unchanged: 9 understanding, 2 fluency, 4 application, 2 check, 1 respond (days 1 to 18).
- Every Parts study day (2 to 11) sits in 1.1, so the 1.1 owners still hold.
- Closing claim: day 15 showing, day 14 kept sheet, days 16 and 17 check rows in days.csv.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:music-grades-6-to-8:1": {"docs/courses/music-grades-6-to-8/s01.md": "c2644a8a11651f87"}} -->
<!-- read-kind delta -->
