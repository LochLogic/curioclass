STATUS: PASS
Line: unit theater-grades-3-to-5 04 (trusted final re-check of the fixed text)

One change (drift 0.002): the day 57 practice shape now has students look at Gerhard Marcks's statue on its linked page on the teacher screen instead of a "bronze statue photo card". That fits the work's rights line ("described and linked, not copied"), days.csv day 57 ("Statue described and linked") and the frame. Nothing else in the plan depends on a printed photo card (field 8 supplies never listed one). Full read of s04.md found no other hard fault. Verdict: PASS.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/theater-grades-3-to-5/s04.md:104 | SOFT | Field 8 supplies do not name the teacher screen that day 57 now uses | Add "teacher screen (day 57 linked statue page)" to the supplies line |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the layers below: none
Checked:
- Day 57 change against days.csv note, frame unit 4 row, and the works' rights line.
- Full read of s04.md against frame and scope unit 4 (works, griot candidate, showing, content-note line).
- No changed fact needed web verification (the change is a delivery mode, not a fact).
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:theater-grades-3-to-5:4": {"docs/courses/theater-grades-3-to-5/s04.md": "70215bd4bfac1021"}} -->
