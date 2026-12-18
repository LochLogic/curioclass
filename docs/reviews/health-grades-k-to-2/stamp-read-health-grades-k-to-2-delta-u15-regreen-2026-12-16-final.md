STATUS: PASS
Line: delta unit:health-grades-k-to-2:15
RIPPLE: none

The day 78 after-class marking switches from 'met, partly or not yet' to 'shown, shown with help, not yet seen', and three sentences add the partial-evidence, blank and shown-with-help rules. It now agrees with DEFAULTS.md and the frame/scope. The old scale contradicted DEFAULTS.md, and this change fixes that. PASS.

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
- Day 78: 2+7+8+6+2+5=30; 2 minutes a child, about an hour for 30, unchanged.
- Doing indicator NHES.S6.2.5 still judged from the school record (scope line 27); unchanged.
Fixed and re-checked: none. unitplan.py check: PASS (docs/courses/health-grades-k-to-2/s15.md, no edit).

<!-- read-hashes {"unit:health-grades-k-to-2:15": {"docs/courses/health-grades-k-to-2/s15.md": "669fe0fc1765e19a"}} -->
<!-- read-kind delta -->
