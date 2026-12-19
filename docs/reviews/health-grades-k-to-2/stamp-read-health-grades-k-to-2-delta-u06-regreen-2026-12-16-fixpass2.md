STATUS: PASS
Line: delta unit:health-grades-k-to-2:6
RIPPLE: yes (u06-1.md marking lines should be checked against the frame's definition of shown with help)

The change switches the item 7 routine-record line (s06.md:65), the day 29 doing-record note (s06.md:128) and the day 32 response note (s06.md:131) to "shown, shown with help or not yet seen". Each sentence keeps its meaning and grammar, and days 29 and 32 match days.csv exactly. But the unit defines the middle mark (s06.md:67) as shown with help "only on a successful prompted retry", which contradicts the frame and scope: frame.md line 74 and scope-and-sequence.md line 27 define the middle mark: "shown with help covers a step seen on some tries or only after a cue." This matters most here: the NHES.S7.2.2 doing record observes daily routines across the unit, so a routine seen on some days is exactly the frame's "seen on some tries". Under the unit's rule it would land in the "not yet seen" totals that the switched line 65 carries into day 32. Fixed with the smallest change; FAIL for another pass.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s06.md:67 | FIRM | Shown with help limited to a prompted retry contradicts frame.md:74 and scope line 27; the switched routine-record and response lines depend on it. | Now "Keep the independent mark; use shown with help for a step seen on some tries or only on a successful prompted retry." |
| s06.md:65 | SOFT | Item 7 look-fors still say "meets washing and is not yet using their own cup", which is informal wording beside the new scale. | none |

Counts: 1 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: u06-1.md marking lines should use the frame's definition of shown with help.
Checked:
- s06.md:128 and :131 equal days.csv days 29 and 32 (school days 143 and 158, kinds, goals, codes, notes) exactly.
- Scale matches DEFAULTS.md; cough covering still "marked when seen, not required", consistent with frame.md:74 to 78 (doing indicator judged from the teacher's school record, never home habits).
- Day 32 response stays on the mid-year respond day (day 40 in days.csv covers units 6 and 7).
Fixed and re-checked:
1. s06.md:67: the shown-with-help rule now matches frame.md:74 and scope line 27. unitplan.py check: PASS docs/courses/health-grades-k-to-2/s06.md.

Filed by the lead as a fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader, so the text as it now stands passes; an independent final read follows.

<!-- read-hashes {"unit:health-grades-k-to-2:6": {"docs/courses/health-grades-k-to-2/s06.md": "30f2ccf156614e4c"}} -->
<!-- read-kind delta -->
