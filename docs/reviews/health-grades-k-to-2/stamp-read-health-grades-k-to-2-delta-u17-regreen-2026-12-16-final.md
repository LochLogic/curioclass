STATUS: PASS
Line: delta unit:health-grades-k-to-2:17
RIPPLE: none

One sentence is replaced by the full shown-with-help rule. It agrees with DEFAULTS.md and the frame/scope, and the valuing-item rule and accommodations are unchanged. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s17.md:46 | SOFT | 'Record a blank as missing evidence' and the new 'Leave missing observations blank' sit side by side. They are compatible, but a reader may not know whether a blank answer is marked not yet seen or left blank. | Optional: say which one, once. |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- DEFAULTS.md scale is 'shown, shown with help, not yet seen'; frame.md line 74 and scope-and-sequence.md line 27 define shown with help as a step seen on some tries or only after a cue. The new sentence 'Mark shown with help for a step seen on some tries or only on a successful prompted retry' matches both.
- No 'met', 'partly' or old-scale wording is left in the file (grep).
- No minutes, day numbers, codes or kinds changed; unitplan.py check health-grades-k-to-2: s-files all PASS (run read-only, no edit).
Fixed and re-checked: none. unitplan.py check: PASS (docs/courses/health-grades-k-to-2/s17.md, no edit).

<!-- read-hashes {"unit:health-grades-k-to-2:17": {"docs/courses/health-grades-k-to-2/s17.md": "3c492883c3921f28"}} -->
<!-- read-kind delta -->
