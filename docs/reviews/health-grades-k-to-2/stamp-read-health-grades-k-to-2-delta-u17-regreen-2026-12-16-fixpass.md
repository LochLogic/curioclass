STATUS: PASS
Line: delta unit:health-grades-k-to-2:17
RIPPLE: none

The alignment edit is the whole change. The middle-mark rule in the marking paragraph (s17.md:46) read "Keep the independent mark and use shown with help only on a successful prompted retry." and gave shown with help only for a successful prompted retry. It now reads "Mark shown with help for a step seen on some tries or only on a successful prompted retry.", word for word as in units 1 and 8. That matches frame.md line 74 and scope-and-sequence.md line 27, where shown with help covers a step seen on some tries or only after a cue. The three-point scale is unchanged and matches DEFAULTS.md ("One marking scale: shown, shown with help, not yet seen"). No other line in the unit narrows the middle mark, so the verdict is PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/health-grades-k-to-2/s17.md:46 | FIRM (fixed) | The middle mark was limited to a successful prompted retry. That left out the partial evidence (some tries) that the frame and scope include. | Replaced with the unit 1 and 8 sentence. |

Counts: 1 FIRM (fixed), 0 SOFT.
For the layer above: none (the unit's days.csv rows carry no narrow middle-mark rule)
For the lower layers: none
Checked:
- frame.md:74 and scope-and-sequence.md:27 define shown with help as a step seen on some tries or only after a cue. The new line covers both, and a prompted retry counts as a cue.
- DEFAULTS.md line 11: same three marks, so the scale is unchanged.
- The rest of the unit has no other "with help", "retry-only" or "first response only" scoring rule that conflicts. The check-day row in the table scores on the steps.
- No minutes, day numbers or codes were touched.
Fixed and re-checked:
1. s17.md:46: the narrow middle-mark sentence was replaced with "Mark shown with help for a step seen on some tries or only on a successful prompted retry.". unitplan.py check: PASS (docs/courses/health-grades-k-to-2/s17.md).

<!-- read-hashes {"unit:health-grades-k-to-2:17": {"docs/courses/health-grades-k-to-2/s17.md": "3c492883c3921f28"}} -->
<!-- read-kind delta -->
