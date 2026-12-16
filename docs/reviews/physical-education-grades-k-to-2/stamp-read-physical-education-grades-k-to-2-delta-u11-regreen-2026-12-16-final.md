STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:11
RIPPLE: none

The change compresses the day 120 and 121 timing prose and switches the marking and response wording to shown, shown with help, not yet seen. It also marks the handoffs as "planned only" with a retrieve-first line, rewords the day 115 and 117 exits, and adds a 20-minute variant for when days 114, 117 and 118 all fold (practice 9, closure 6, three waves of five pairs, five sets of three pairs on the partner passes). All the minutes add up. The scale sentences agree with DEFAULTS.md and frame.md. The day 121 row matches days.csv. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s11.md:78, 84 | SOFT | "Straight passes" is not defined in the unit plan. It means day 118's partner bounce in straight lanes (u11-1.md uses the term), but it could be misread as a direct toss, which is day 118's miss sample. | e.g. "straight-lane partner bounces". |
| s11.md:84 | SOFT | "In 25 minutes add five practice minutes to the ordinary schedule": which schedule (the 20- or the 30-minute one) is ambiguous. | "to the 20-minute schedule". |
| s11.md:84 | SOFT | The prose is very compressed ("Store after turns", "Reserve five parallel bays ... or relocate"). | Optional smoothing. |
| s11.md:78 | SOFT | "In 64 sessions" stands for "on the 64-session path". | Restore the phrase. |

Counts: 0 FIRM, 4 SOFT.
For the layer above: none
For the lower layers: none (u11-1.md:122 and 207 carry the same fold arrangement).
Checked:
- Day 120: 2+3+12+2+10+1 = 30. Closure 15 pairs x 40 s = 10 min.
- Day 121: 2+4+18+6 = 30. Group 5 x 30 + 30 = 180 s. Spoken calm choices are heard one child at a time.
- 20 min, day 120: 1+2+7+2+8 = 20. 15 pairs x 4 x 8 s = 8 min. Three-fold variant 1+2+9+2+6 = 20, with closure 3 waves x 2 min = 6 and the pass watch 5 x 36 s = 3 min inside the 9.
- 20 min, day 121: 1+2+2+12+2+1 = 20. Watch 2 x 30 + 50 + 10 = 120 s. 20 min, day 122: 2+2+10+2+4 = 20. 30 min, day 122: 2+3+18+3+4 = 30.
- Response grouping (shown with help: cue and retry; not yet seen: model first; shown: extend) is consistent with the scale.
- days.csv rows 113 to 122: day numbers, kinds and codes match the goal map and the check table.
Fixed and re-checked: none. unitplan.py check: PASS (no edit).

<!-- read-hashes {"unit:physical-education-grades-k-to-2:11": {"docs/courses/physical-education-grades-k-to-2/s11.md": "d1248b669ed75b6a"}} -->
<!-- read-kind delta -->
