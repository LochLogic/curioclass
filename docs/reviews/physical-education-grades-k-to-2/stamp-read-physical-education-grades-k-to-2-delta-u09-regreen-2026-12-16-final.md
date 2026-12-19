STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:9
RIPPLE: none

The change makes the day 96 retrieval miss safer: stop and straighten the rope, then watch a tiny two-foot jump on a soft spot before returning to the crossing. It also changes "jump met" to "jump shown" and replaces the marking sentence with the DEFAULTS.md scale (shown unaided, shown with help for partial or prompted, not yet seen, with unavailable chances left blank), and updates the scale note in the day 99 and 100 rows. All of it agrees with DEFAULTS.md, frame.md and days.csv. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s09.md:80 | SOFT | "Note incomplete actions separately" overlaps with "shown with help (partial...)". | Optional trim. |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Check day: 3+3+4+17+2+1 = 30. Marking 3 groups x (5 x 30 s + 30 s) = 9 min. The other 8 focus minutes are for movement.
- The day 96 repair matches the day 101 G repair (a tiny jump on a soft spot before the rope). It is safe on a soft surface.
- Item 2 / 2-finish: "jump shown, balance needs practice" keeps the separate jump and balance marks (line 34).
- days.csv rows 99 and 100: days, Check kind, codes and the scale note match.
Fixed and re-checked: none. unitplan.py check: PASS (no edit).

<!-- read-hashes {"unit:physical-education-grades-k-to-2:9": {"docs/courses/physical-education-grades-k-to-2/s09.md": "2c7b0b5eac2bb3c4"}} -->
<!-- read-kind delta -->
