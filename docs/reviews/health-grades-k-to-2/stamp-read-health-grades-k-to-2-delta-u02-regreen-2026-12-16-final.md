STATUS: PASS
Line: delta unit:health-grades-k-to-2:2
RIPPLE: none

Two changes: item 5's scene now has Val sit for a story first and climb afterward (the old order, with climbing first, could leave the heart still fast during the story), and the day 13 marking line switches to the DEFAULTS.md scale and adds the shown-with-help rule. The key 'faster during climbing' and wrong answer E still hold, and the scale agrees with DEFAULTS.md, the frame and the scope. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s02.md:81 | SOFT | 'Mark components shown, shown with help, not yet seen the following day' runs the last mark into the time phrase, so it reads like 'not yet seen the following day'. | 'Mark each component shown, shown with help or not yet seen on the following day'. |
| s02.md:51 | SOFT | 'then keeps climbing the play steps' is odd after sitting ('keeps' suggests Val was already climbing). | 'then climbs the play steps again and again'. |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- DEFAULTS.md scale is 'shown, shown with help, not yet seen'; frame.md line 74 and scope-and-sequence.md line 27 define shown with help as a step seen on some tries or only after a cue. The new sentence 'Mark shown with help for a step seen on some tries or only on a successful prompted retry' matches both.
- No 'met', 'partly' or old-scale wording is left in the file (grep).
- No minutes, day numbers, codes or kinds changed; unitplan.py check health-grades-k-to-2: s-files all PASS (run read-only, no edit).
- Item 5 against days.csv day 8 ('playing hard makes the heart beat faster'): the key is right whatever the order. Putting the story first removes any doubt about a heart still beating fast right after climbing. The answer is not given away by the order of the panels, because the child has to link the faster beat to movement.
- Day 11 timing line (3+19+3+5=30) unchanged; 25 minutes of marking outside class unchanged.
Fixed and re-checked: none. unitplan.py check: PASS (docs/courses/health-grades-k-to-2/s02.md, no edit).

<!-- read-hashes {"unit:health-grades-k-to-2:2": {"docs/courses/health-grades-k-to-2/s02.md": "5b5be88159a6fa29"}} -->
<!-- read-kind delta -->
