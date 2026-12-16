STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:8
RIPPLE: none

The diff switches field 5 and field 7 to shown, shown with help, not yet seen ("Partly" becomes "Shown with help" and "Not yet" becomes "Not yet seen"). It also reworks the day 89 knowledge items: three 35-second rounds where all five children in the group answer at once with a held sign or traced path at screened spots, and spoken or access answers move to the day 90 opening. The short-period timing changes to match. The arithmetic holds, and the scale matches DEFAULTS.md, frame.md and days.csv row 89. Lines 39 and 41 agree ("privately" means at screened spots). No FIRM.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s08.md:45-49 | SOFT | The samples still say "Meets:" next to "Shown with help:" and "Not yet seen:". | Optional: "Shown:". |
| s08.md:83 | SOFT | The rule "a category ... is shown with help" applies only to spoken answers, because a held sign rarely shows a category. | none needed |
| s08.md:93 | SOFT | "In 25 minutes ... use the five added minutes for individual answers" and "A 25-minute period adds 5 minutes to focus" both say what the 25-minute period does with its 5 minutes. | Keep one. |
| s08.md:41 | SOFT | The day 90 opening (9 minutes) has no cap on how many spoken answers it takes. | Optional: cap it, or route extras to the practice rounds. |

Counts: 0 FIRM, 4 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 89: 2+3+3+18+2+1+1 = 30. Visit 180 s = 20 + 50 + 3 x 35 (10+22+3) + 5 spare.
- 20-minute version: 4 x 1 + 2 x 2 + 12 = 20. Visit 120 s = 15 + 40 + 3 x 21 (7+12+2) + 2 spare. Six visits = 12.
- The scale matches DEFAULTS.md, frame.md line 68 and days.csv row 89. Line 83's "shown with help for some or after a cue" agrees with "partial or prompted".
- Items 2 to 4 still test direction, level and pathway named from a demonstration (S2.2.3, taught on days 84 and 85).
Fixed and re-checked: none. unitplan.py check: PASS docs/courses/physical-education-grades-k-to-2/s08.md

<!-- read-hashes {"unit:physical-education-grades-k-to-2:8": {"docs/courses/physical-education-grades-k-to-2/s08.md": "c303ea74a425958e"}} -->
<!-- read-kind delta -->
