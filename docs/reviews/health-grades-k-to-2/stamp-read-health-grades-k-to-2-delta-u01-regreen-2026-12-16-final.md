STATUS: PASS
Line: delta unit:health-grades-k-to-2:1
RIPPLE: none

The change switches the K-2 marking words in section 7 and the day 5 day-list row to "shown, shown with help, not yet seen", and defines the middle mark as a step seen on some tries or only on a successful prompted retry. The wording matches DEFAULTS.md and the frame's definition, and the day list still matches days.csv exactly. Pass.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/health-grades-k-to-2/s01.md:72 | SOFT | "Note partial work" sits beside a middle mark that now also covers "some tries"; a teacher may not know whether partial work on a one-off check item is shown with help or a note. | Optional: say partial work on a single try is noted, not marked. |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- DEFAULTS.md line 11 scale is "shown, shown with help, not yet seen"; frame.md line 74 defines shown with help as a step seen on some tries or only after a cue; both changed lines agree.
- Day list rows 1 to 5 match data/plans/health-grades-k-to-2/days.csv field by field (script compare).
- Day 5 minutes unchanged: 5 + 15 + 5 + 5 = 30.
- No residual "met" or "partly" in the file.
Fixed and re-checked: none. unitplan.py check: PASS (not edited; check run shows PASS).

<!-- read-hashes {"unit:health-grades-k-to-2:1": {"docs/courses/health-grades-k-to-2/s01.md": "f6c0fc1cd2c4b030"}} -->
<!-- read-kind delta -->
