STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:8
RIPPLE: none

The change rewrites the day 89 visit as three separate 35-second knowledge rounds. Children answer at the same time with held signs or traced paths at screened spots, and spoken or access answers move to the day 90 opening. It also recasts the 20-minute version the same way and switches the item samples, the marking rule and the day 89 row to shown, shown with help, not yet seen. The marking rule ("shown with help for some or after a cue") agrees with DEFAULTS.md and frame.md. The timings add up. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s08.md:45-49 | SOFT | "Meets:" remains as the top-sample label beside "Shown with help:" and "Not yet seen:". | Optionally "Shown:". |
| s08.md:41, 93 | SOFT | The number of spoken or access answers moved to the day 90 opening (5 minutes) is not capped. u08-1.md:216 provides a separate observation for overflow, but the unit plan does not say so. | Add "keep unseen answers open for a separate observation". |
| s08.md:93 | SOFT | "use the five added minutes for individual answers" and "A 25-minute period adds 5 minutes to focus" say the same thing twice in slightly different ways. | Merge the two. |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none (u08-1.md:212 and 216 match the new visit).
Checked:
- Day 89, 30 min: 2+3+3+18+2+1+1 = 30. Visit 20 + 50 + 3 x 35 (10 + 22 + 3) + 5 = 180 s.
- 20 min: 1+1+1+1+2+2+12 = 20. Visit 15 + 40 + 3 x 21 (7 + 12 + 2) + 2 = 120 s, six visits = 12 min.
- Knowledge answers are signs or traces read by sight, so no teacher has to hear two children at once. Spoken answers are taken one at a time.
- Marking rule: travel and conduct are shown / shown with help (some, or after a cue) / not yet seen. A category without detail is shown with help. This is consistent with item samples B, F, G, H and I.
- days.csv row 89: day, kind, codes and the scale note match.
Fixed and re-checked: none. unitplan.py check: PASS (no edit).

<!-- read-hashes {"unit:physical-education-grades-k-to-2:8": {"docs/courses/physical-education-grades-k-to-2/s08.md": "c303ea74a425958e"}} -->
<!-- read-kind delta -->
