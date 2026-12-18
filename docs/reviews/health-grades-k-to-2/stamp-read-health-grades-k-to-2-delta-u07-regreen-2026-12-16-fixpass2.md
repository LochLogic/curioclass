STATUS: PASS
Line: delta unit:health-grades-k-to-2:7
RIPPLE: yes (u07-1.md:93 says "mark help only for a successful prompted retry", against the frame's definition)

The only change is in the day 38 Check row note (s07.md:135): "the step most often not yet" became "the step most often not yet seen". It is grammatical, matches days.csv day 38 exactly and matches the scale in DEFAULTS.md. Which steps count as "not yet seen" depends on the unit's marking line (s07.md:96), which limits shown with help to "a successful prompted retry". That contradicts the frame and scope: frame.md line 74 and scope-and-sequence.md line 27 define the middle mark: "shown with help covers a step seen on some tries or only after a cue." Under the unit's rule, a step seen on some tries would be counted not yet seen and rehearsed. Fixed with the smallest change; FAIL for another pass.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s07.md:96 | FIRM | Shown with help limited to a prompted retry contradicts frame.md:74 and scope line 27; the switched response line depends on it. | Now "Keep the independent mark; use shown with help for a step seen on some tries or only on a successful prompted retry." |

Counts: 1 FIRM, 0 SOFT.
For the layer above: none
For the lower layers: u07-1.md:93 "mark help only for a successful prompted retry" should follow frame.md:74.
Checked:
- s07.md:135 equals days.csv day 38 (school day 188, Check, goal, four codes, note) exactly.
- The response goes to the mid-year respond day (day 40 covers units 6 and 7).
- Marking budget unchanged: about 2 minutes a sheet and 30 seconds a hearing record, after class.
Fixed and re-checked:
1. s07.md:96: the shown-with-help rule now matches frame.md:74 and scope line 27. unitplan.py check: PASS docs/courses/health-grades-k-to-2/s07.md.

Filed by the lead as a fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader, so the text as it now stands passes; an independent final read follows.

<!-- read-hashes {"unit:health-grades-k-to-2:7": {"docs/courses/health-grades-k-to-2/s07.md": "3d6db457deed79f1"}} -->
<!-- read-kind delta -->
