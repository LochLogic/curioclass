STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:1
RIPPLE: none

The change switches the marking words from "met, partly, not yet" to the DEFAULTS.md scale ("shown, shown with help, not yet seen") in the Marking paragraph, the day 13 response line and the copied day list. It also adds a day 10 assessment row for ~SHAPE.S1.2.1 (begun here, owned by grade 1 unit 8, no grade). Each switched sentence keeps its meaning and grammar. The day list rows match days.csv exactly. The new day 10 row agrees with field 2's evidence entry ("Day 10 station watch") and with the frame ("begun toward SHAPE.S1.2.1, owned in grade 1, unit 8"). The section plan's day 10 On your own part has time for it. Verdict: no hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s01.md:39 | SOFT | "Record with help or not yet seen" shortens the mark name "shown with help". | "Record shown with help or not yet seen". |
| s01.md:39 | SOFT | "see up to ten children not yet seen" reuses the mark phrase "not yet seen" for "not yet observed", which could confuse. | "children with no observation yet". |
| s01.md:37 | SOFT | The column headers "Meets" and "Needs practice" are not scale words. This text was not changed in this delta. | Leave for a later full read. |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- The Marking line agrees with DEFAULTS.md and with frame.md line 68 (shown with help covers partial or prompted performance).
- The copied day list (days 1 to 13) matches the days.csv day, school_day, kind, goal, codes and note cells one for one.
- Day 10 timing in u01-1.md: 5 minutes of On your own, with the last 2 minutes used to watch up to ten children's travel (two waves of five at 40 seconds each, 80 seconds). The 12-minute Partners part holds the six two-minute group watches. Together this fits a 30-minute day.
- The ~S1.2.1 row is marked "no grade", so no owned standard is assessed early. Travel was taught on days 4 to 9.
Fixed and re-checked: none. unitplan.py check: PASS (s01.md not edited; check line "PASS docs/courses/physical-education-grades-k-to-2/s01.md").

<!-- read-hashes {"unit:physical-education-grades-k-to-2:1": {"docs/courses/physical-education-grades-k-to-2/s01.md": "be939ca5fce95dd0"}} -->
<!-- read-kind delta -->
