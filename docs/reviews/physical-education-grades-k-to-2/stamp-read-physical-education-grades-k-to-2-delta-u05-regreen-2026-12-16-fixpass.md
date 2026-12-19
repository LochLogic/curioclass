STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:5
RIPPLE: none

The marking words switch to the DEFAULTS.md scale in three places: the day 46 unscored baseline, the items 4 to 6 marking line and the day 57 and 58 day-list rows. The day 49 closure-guide row is also rewritten so that contact, lane direction and tally are recorded separately, with a worked example: one hit in the lane, one off line and one miss give two contacts, one in-lane send, and the child marks two. The example adds up and matches the day 49 exit (three turns with a private tally). The day list matches days.csv. Verdict: no hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s05.md:71 | SOFT | "record shown (cue shown)" repeats the same word. | "shown (cue seen unaided)". |
| s05.md:100 | SOFT | The Look-for cell is now an instruction ("Record ... Count every actual hit") where the other rows name a cue. | "Accurate private tally of contacts". |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 49 example: 3 turns, 1 lane hit + 1 off-line hit = 2 contacts, 1 in-lane send. "Child marks two" is the correct tally.
- The baseline marks are unscored and match the frame's unit 5 "marked as growth from the first try".
- The Marking line agrees with DEFAULTS.md and frame.md line 68. The day list for days 46 to 59 matches days.csv.
Fixed and re-checked: none. unitplan.py check: PASS (s05.md not edited).

<!-- read-hashes {"unit:physical-education-grades-k-to-2:5": {"docs/courses/physical-education-grades-k-to-2/s05.md": "5c8e436ce4e2678b"}} -->
<!-- read-kind delta -->
