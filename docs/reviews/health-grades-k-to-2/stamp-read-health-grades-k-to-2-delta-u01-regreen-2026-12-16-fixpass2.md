STATUS: PASS
Line: delta unit:health-grades-k-to-2:1
RIPPLE: yes (u01-1.md marking lines should be checked against the frame's definition of shown with help; s02 to s04, s09 to s12, s14 to s17 carry the same narrow rule)

The change switches the day 5 Check row (s01.md:119) from "met, partly or not yet" to "shown, shown with help or not yet seen", and the response wording to "not yet seen". The row is grammatical, matches days.csv day 5 exactly and the scale matches DEFAULTS.md. But the switched scale is defined in the unit's marking line (s01.md:72) as "Mark help only for successful prompted retries", which contradicts the frame and scope: frame.md line 74 and scope-and-sequence.md line 27 define the middle mark: "shown with help covers a step seen on some tries or only after a cue." Under the old wording "partly" took partial performance; under the unit's rule a step seen on some tries had no mark but not yet seen, so the switch changed what the day 5 response re-rehearses. Fixed with the smallest change; a FIRM was found, so FAIL for another pass.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s01.md:72 | FIRM | "Mark help only for successful prompted retries" contradicts frame.md:74 and scope-and-sequence.md:27 (shown with help also covers a step seen on some tries); the switched day 5 row depends on it. | Now "Mark shown with help for a step seen on some tries or only on a successful prompted retry." |
| s01.md:72 | SOFT | "Note partial work" now overlaps with the middle mark; it reads as an extra note, harmless. | none |

Counts: 1 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: u01-1.md marking lines should use the frame's definition of shown with help.
Checked:
- s01.md:119 equals days.csv day 5 (school day 23, Check, goal, codes, note) exactly.
- Scale words match DEFAULTS.md "shown, shown with help, not yet seen"; "not-yet-seen steps" agrees with scope line 27's "not-yet-seen steps".
- Day 5 minutes: 5 setup + 15 work + 5 collect and tally + 5 rehearsal = 30, the course's 30 minutes.
- No body-name item; the response stays on the mid-year respond day (day 13 in days.csv).
Fixed and re-checked:
1. s01.md:72: the shown-with-help rule now matches frame.md:74 and scope line 27. unitplan.py check: PASS docs/courses/health-grades-k-to-2/s01.md.

Filed by the lead as a fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader, so the text as it now stands passes; an independent final read follows.

<!-- read-hashes {"unit:health-grades-k-to-2:1": {"docs/courses/health-grades-k-to-2/s01.md": "f6c0fc1cd2c4b030"}} -->
<!-- read-kind delta -->
