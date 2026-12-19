STATUS: PASS
Line: delta unit:visual-arts-grades-3-to-5:8
RIPPLE: none

One change: day 121's row in the Day list now reads "candidate kept: the teacher checks the community source list open and free for the school's town before day 121 (no day cost)", copied word for word from days.csv. It agrees with the frame and scope. Nothing else depends on it. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s08.md:17 | SOFT | "candidate kept day 121" in the works list reads as if the check happens on day 121; the Day list says before | Optional: "(teacher check before day 121)" |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- s08.md:137 day 121 note matches days.csv day 121 note word for word.
- Day 121 is the planning day for the tradition piece; checking sources before it is the right order; no minutes added.
- unitplan.py check s08.md: PASS.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:visual-arts-grades-3-to-5:8": {"docs/courses/visual-arts-grades-3-to-5/s08.md": "583c3e1f32f4adb8"}} -->
<!-- read-kind delta -->
