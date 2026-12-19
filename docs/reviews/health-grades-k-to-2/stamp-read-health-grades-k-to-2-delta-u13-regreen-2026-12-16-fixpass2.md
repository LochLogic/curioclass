STATUS: PASS
Line: delta unit:health-grades-k-to-2:13
RIPPLE: yes (u13-1.md:24 says "Mark help only after a successful prompted retry", against the frame's definition)

The only change is in the day 66 Check row note (s13.md:160): "not yet" became "not yet seen". It is grammatical, matches days.csv day 66 exactly and matches the scale in DEFAULTS.md. The unit's marking line (s13.md:111) says "Mark help only for successful prompted retries", which contradicts the frame and scope: frame.md line 74 and scope-and-sequence.md line 27 define the middle mark: "shown with help covers a step seen on some tries or only after a cue." That rule decides which step is "most often not yet seen" in the switched response. Fixed with the smallest change; FAIL for another pass.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s13.md:111 | FIRM | Shown with help limited to a prompted retry contradicts frame.md:74 and scope line 27; the switched response line depends on it. | Now "Mark shown with help for a step seen on some tries or only on a successful prompted retry." |

Counts: 1 FIRM, 0 SOFT.
For the layer above: none
For the lower layers: u13-1.md:24 "Mark help only after a successful prompted retry" should follow frame.md:74.
Checked:
- s13.md:160 equals days.csv day 66 (school day 328, Check, goal, NHES.S3.2.3, note) exactly.
- The response goes to the mid-year respond day (day 68 covers units 12 and 13).
- Marking budget unchanged: 90 minutes for 30 sets before day 67.
Fixed and re-checked:
1. s13.md:111: the shown-with-help rule now matches frame.md:74 and scope line 27. unitplan.py check: PASS docs/courses/health-grades-k-to-2/s13.md.

Filed by the lead as a fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader, so the text as it now stands passes; an independent final read follows.

<!-- read-hashes {"unit:health-grades-k-to-2:13": {"docs/courses/health-grades-k-to-2/s13.md": "106af6f447dec8df"}} -->
<!-- read-kind delta -->
