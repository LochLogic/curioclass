STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:13
RIPPLE: none

Pure scale switch: the day 136 baseline, the field 5 marking guide (movement tasks and the conduct handoff), and the day 145/146 days.csv rows now use shown, shown with help, not yet seen. The meaning holds: shown = sustained, shown with help = some tries or only after a cue, not yet seen = unseen after a repeat. For conduct the middle mark is "one of invite and yield". The grammar holds, and the wording agrees with DEFAULTS.md and days.csv. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s13.md:53 | SOFT | For conduct, "shown with help if they do one" stretches "with help" to mean "half the behavior". It agrees with the DEFAULTS reading (partial), but it reads oddly. | Optional: "shown with help if they do one, or both only after a cue". |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Lines 34, 53, 128 and 129 use the DEFAULTS.md scale exactly. Lines 128 and 129 match the days.csv day 145 and 146 notes word for word.
- The baseline (line 34) and the check (line 53) use the same scale and the same beat criterion, so the comparison with day 136 still holds.
- No minutes changed.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:13": {"docs/courses/physical-education-grades-k-to-2/s13.md": "f783716f68802fbe"}} -->
<!-- read-kind delta -->
