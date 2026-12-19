STATUS: PASS
Line: delta unit:health-grades-k-to-2:4
RIPPLE: none

One sentence: 'Keep the independent mark and use shown with help only on a successful prompted retry' becomes the full shown-with-help rule. The old wording was narrower than the frame and scope, which also count a step seen on some tries. The new wording agrees with DEFAULTS.md and the layers above, and the 'by component' sentence before it is unchanged. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| none | | No finding. | |

Counts: 0 FIRM, 0 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- DEFAULTS.md scale is 'shown, shown with help, not yet seen'; frame.md line 74 and scope-and-sequence.md line 27 define shown with help as a step seen on some tries or only after a cue. The new sentence 'Mark shown with help for a step seen on some tries or only on a successful prompted retry' matches both.
- No 'met', 'partly' or old-scale wording is left in the file (grep).
- No minutes, day numbers, codes or kinds changed; unitplan.py check health-grades-k-to-2: s-files all PASS (run read-only, no edit).
- Items 1a, 1b and 2 indicator judgments and the day 20 feedback-only line unchanged.
Fixed and re-checked: none. unitplan.py check: PASS (docs/courses/health-grades-k-to-2/s04.md, no edit).

<!-- read-hashes {"unit:health-grades-k-to-2:4": {"docs/courses/health-grades-k-to-2/s04.md": "f62a653f48cdf0fd"}} -->
<!-- read-kind delta -->
