STATUS: PASS
Line: delta unit:health-grades-k-to-2:3
RIPPLE: none

One sentence: 'Mark help only for successful prompted retries' becomes the full shown-with-help rule (some tries or a successful prompted retry). This now agrees with DEFAULTS.md and the frame/scope definition; the surrounding sentences ('Note partial work. Leave unobserved steps blank.') stay coherent. PASS.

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
- Section 7 minutes (20 next day plus 5 after the last visits) unchanged.
Fixed and re-checked: none. unitplan.py check: PASS (docs/courses/health-grades-k-to-2/s03.md, no edit).

<!-- read-hashes {"unit:health-grades-k-to-2:3": {"docs/courses/health-grades-k-to-2/s03.md": "143a3b1375c3f037"}} -->
<!-- read-kind delta -->
