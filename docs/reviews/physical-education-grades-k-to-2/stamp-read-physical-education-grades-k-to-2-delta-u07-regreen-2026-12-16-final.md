STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:7
RIPPLE: none

The change switches the day 79 item samples, marking rule and the day 79 and 80 rows to the DEFAULTS.md scale (shown, shown with help, not yet seen), rewords item 1's prompt, splits the day 73 and 75 exits into separate asks, and rewrites the day 79 marking and 20-minute timings around simultaneous signed or acted answers at screened spots, with spoken replies in counted private slots. Each switched sentence keeps its meaning and agrees with DEFAULTS.md, frame.md line 68 (shown with help covers partial and prompted) and the days.csv rows for 79 and 80. The new timings add up. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s07.md:41-43, 45 | SOFT | Samples keep the label "Meets:" beside "Shown with help:". The top mark on the scale is "shown". | Optionally relabel "Meets:" as "Shown:". |
| s07.md:45 | SOFT | "shown with help for one or with help" is hard to parse. | e.g. "shown with help for one part, or for both with help". |
| s07.md:37 vs 78 | SOFT | Line 37 names only the spare block and the day 80 opening for spoken replies. Line 78 adds two slots in each day 80 practice round. | Name the practice-round slots on line 37 too. |
| s07.md:57 | SOFT | "shows a feeling then answer" needs a comma or "and then". | Add a comma. |

Counts: 0 FIRM, 4 SOFT.
For the layer above: none
For the lower layers: none (u07-1.md:191 and 198 match the new visit timing and reply slots).
Checked:
- Day 79, 30 min: 3+3+18+3+3 = 30. Visit 180 s = 50 (five 10 s jumps, one at a time) + 2 x (45 + 5) + 30 change.
- Spare block 3 min = four 45 s private replies. Day 80: 2 at the opening + 2 in each of six rounds (90 s within a 3 min round). Unseen parts stay pending.
- 20 min, day 79: 1+2 + 6 x 135 s (13.5) + 0.5 notes + 2 + 1 = 20. Visit 15 + 50 + 50 + 20 = 135.
- 20 min, day 80: 3 + 12 + 2 + 3 = 20. 30 min, day 80: 5+18+4+3 = 30.
- Item 1 and 2 partial samples (A, B) are one part of two, which matches "shown with help for one". Item 3 C and D are one feature of two.
- days.csv rows 79 and 80: day numbers, codes, kinds and the shown / not yet seen note match the plan's table.
Fixed and re-checked: none. unitplan.py check: PASS (no edit).

<!-- read-hashes {"unit:physical-education-grades-k-to-2:7": {"docs/courses/physical-education-grades-k-to-2/s07.md": "3328ba5dc6387c37"}} -->
<!-- read-kind delta -->
