STATUS: PASS
Line: delta unit:health-grades-k-to-2:16
RIPPLE: none

Two changes. First, the Met/Partly/Not yet definitions after the day 80 item table become the DEFAULTS.md scale with the shown-with-help rule. Second, the family note swaps the fixed 'grade 2 weeks 23 and 24' for date placeholders in both languages, adds a placeholder for extra practice and late checks, and tells the teacher to fill every window, verify participation and supervision, and renew notice if dates change. The placeholders fit the plan's own rule that unit 16 moves to weeks 25 and 26 if unit 17 is omitted. The send days (note on day 77, week 21; home task on day 79) still match the scope and the frame's two-week rule. The Spanish matches the English. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s16.md:45 | SOFT | The dropped 'Distinguish a blank from a misconception' leaves 'Leave missing observations blank' as the only guide to a blank answer sheet. A teacher might leave a blank response unmarked rather than mark it not yet seen. The error letters still pick out misconceptions. | Optional: 'A blank answer is not yet seen; a step not observed is left blank.' |
| s16.md:78 | SOFT | 'Verify participation and separate supervision each time' is terse; 'participation' means each family's opt-in or opt-out status. | Optional: 'Check each family's leave-out choice and the separate supervision each time.' |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- DEFAULTS.md scale is 'shown, shown with help, not yet seen'; frame.md line 74 and scope-and-sequence.md line 27 define shown with help as a step seen on some tries or only after a cue. The new sentence 'Mark shown with help for a step seen on some tries or only on a successful prompted retry' matches both.
- No 'met', 'partly' or old-scale wording is left in the file (grep).
- No minutes, day numbers, codes or kinds changed; unitplan.py check health-grades-k-to-2: s-files all PASS (run read-only, no edit).
- Scope line 59 and frame line 88: unit 16 family note on day 77 (grade 2 week 21), two weeks before weeks 23 and 24; plan unchanged on that.
- Spanish: 'Puede haber práctica adicional, comentarios en privado o una evaluación posterior en [fechas y horarios]' matches the English sentence.
- No disclosure-step, no-blame or leave-out wording changed.
- Day 80 minutes (5+13+5+2+5=30) unchanged.
Fixed and re-checked: none. unitplan.py check: PASS (docs/courses/health-grades-k-to-2/s16.md, no edit).

<!-- read-hashes {"unit:health-grades-k-to-2:16": {"docs/courses/health-grades-k-to-2/s16.md": "92d09645a69e8ea6"}} -->
<!-- read-kind delta -->
