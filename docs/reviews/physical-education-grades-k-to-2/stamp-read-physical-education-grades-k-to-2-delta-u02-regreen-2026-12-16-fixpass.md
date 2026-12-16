STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:2
RIPPLE: none

The change switches the marking words to "shown, shown with help, not yet seen" in the Marking paragraph, the day 23 line and the copied day 22 row. It also rewords the ~SHAPE.S3.2.4 limits cell to "Unit 1 plans to check directions and feedback (planned only)." That sentence is true: unit 1's item 4 checks signals and acting on feedback. Each switched sentence keeps its meaning and grammar and agrees with DEFAULTS.md. The day list matches days.csv. Verdict: no hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s02.md:13 | SOFT | "(planned only)" is awkward in a teacher plan and adds nothing a teacher can use. | "Unit 1 checks directions and feedback." |
| s02.md:84 | SOFT | "Use shown for a cue shown" repeats the same word. | "Use shown when the cue is seen unaided". |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- The Marking line agrees with DEFAULTS.md "One marking scale" and with frame.md line 68.
- The day 22 day-list row matches days.csv word for word, as do all rows for days 14 to 23.
- The ~S3.2.4 claim agrees with s01.md item 4 (SHAPE.S3.2.4: follow directions, act on feedback) and with the frame's unit 1 row.
Fixed and re-checked: none. unitplan.py check: PASS (s02.md not edited).

<!-- read-hashes {"unit:physical-education-grades-k-to-2:2": {"docs/courses/physical-education-grades-k-to-2/s02.md": "d4f40a2a71dcef58"}} -->
<!-- read-kind delta -->
