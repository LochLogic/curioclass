STATUS: PASS
Line: delta unit:health-grades-k-to-2:10
RIPPLE: none

One sentence in the day 52 response paragraph is replaced by the full shown-with-help rule. It agrees with DEFAULTS.md and the frame/scope definition, and the rest of the paragraph is untouched. PASS.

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
- Day 52: 5+12+8+5=30; scan 30 x 4 s = 2 min; 30 x 40 s = 20 min after class; unchanged.
Fixed and re-checked: none. unitplan.py check: PASS (docs/courses/health-grades-k-to-2/s10.md, no edit).

<!-- read-hashes {"unit:health-grades-k-to-2:10": {"docs/courses/health-grades-k-to-2/s10.md": "cc9f910d60958606"}} -->
<!-- read-kind delta -->
