STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:20
RIPPLE: none

The diff switches the scale in the "comes back" line, the item rows, the response line and the day 218 table row, has day 218 take each child's two answers privately by gesture, sign, aid or speech, and re-times the day 218 visit (five 12-second movement turns, two 45-second private rounds where children trace routes, one speaker per round). The switched sentences read correctly and agree with DEFAULTS.md; "not yet seen" for the carried tactic matches frame.md and days.csv. The new visit adds to 180 s, every child can answer by tracing a route, and the knowledge stays in the same visit as the frame asks. Nothing fails.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s20.md:70 | SOFT | "two cues shown earn shown, one shown with help and zero not yet seen" is hard to parse; "one cue earns shown with help" is clearer. | Not changed. |
| s20.md:70 | SOFT | A traced route shows a curve or dodge well but a fake less clearly; the plan could say a fake may be acted. | Not changed. |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 218: 2 + 2 + 4 + 18 + 2 + 1 + 1 = 30; visit 5 x (7 + 5) + 2 x 45 + 30 = 180 s.
- Frame.md one-day check: knowledge prompt asked in the same visit, kept.
- Scale and "not yet seen" tactic agree with DEFAULTS.md, frame.md row 20 and the days.csv day 218 note.
Fixed and re-checked: none. unitplan.py check: PASS docs/courses/physical-education-grades-k-to-2/s20.md

<!-- read-hashes {"unit:physical-education-grades-k-to-2:20": {"docs/courses/physical-education-grades-k-to-2/s20.md": "b230baed09c81bc7"}} -->
<!-- read-kind delta -->
