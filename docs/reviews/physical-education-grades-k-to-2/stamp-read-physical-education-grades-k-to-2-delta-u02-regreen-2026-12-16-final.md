STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:2
RIPPLE: none

The change switches the scale in the Marking paragraph, the day 23 paragraph and the day 22 day-list note, and rewrites the ~SHAPE.S3.2.4 limits line to "Unit 1 plans to check directions and feedback (planned only)." Each switched sentence keeps its meaning and grammar and agrees with DEFAULTS.md and frame.md. The day list matches days.csv. Unit 1 does assess S3.2.4 (items 4, days 11 and 12, from practice), so the new limits line is accurate. Verdict: PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s02.md:13 | SOFT | "(planned only)" is unclear to a teacher: it means unit 1's check is a plan, not a recorded result. | "Unit 1's check covers directions and feedback." |
| s02.md:80 | SOFT | "Use shown for a cue shown" is circular. | "Use shown for a cue shown unaided". |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day list rows 14 to 23 match days.csv exactly.
- The scale and its middle mark ("partial or prompted") match frame.md and DEFAULTS.md.
- The S3.2.4 claim matches s01.md items 4 (days 11 and 12).
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:2": {"docs/courses/physical-education-grades-k-to-2/s02.md": "d4f40a2a71dcef58"}} -->
<!-- read-kind delta -->
