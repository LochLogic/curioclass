STATUS: PASS
Line: delta day:physical-education-grades-k-to-2:109
RIPPLE: none

The only change adds "assessment: observe" to the page header. It is right: days.csv has assess = observe for day 109, and the page, s10.md and u10-1.md agree on what is watched and recorded.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| data/plans/physical-education-grades-k-to-2/days.csv, day 109, shows | SOFT | The note and codes name both conduct marks, but the shows cell lists only s10-X109a, s10-E1, s10-E1r and s10-X109b. The two items watched that day, s10-E6 and s10-E7, are missing from it. The goal itself names only the toss, so this is bookkeeping. | If the cell may hold items beyond the goal words, append "; both conduct marks = s10-E6 s10-E7". |

Counts: 0 FIRM, 1 SOFT.
For the layer above: the shows cell above, optional
For the lower layers: none
Checked:
- Watched and recorded in all four places: the cheer (item 6, S3.2.2), the toss from the farther mark (E109a), the restart after a short ball (item 7, S3.2.5) and recall of the reminders at closure (E109b).
- Both conduct marks are taken once on 109 and carried to 110 and 111 in days.csv, s10.md:44, 53, 54, 58 and 59, and u10-1.md:19. The feeling question is left to 110 and 111 everywhere.
- The unit 10 record sheet has Cheer, Toss, Restart and Recall in play order, and H covers partial or prompted work, as on the page.
- The short calls at the turn match the steps cells of s10-E6 and s10-E7. The full situations are read once in Together.
- Watch: 30 turns at 32 seconds = 16 minutes, six changes at 10 seconds = 1, one spare = 18. Day 2+5+1+18+3+1 = 30. s10.md gives 3+4+20+2+1; the last warm-up minute counts as practice (u10-1.md field 6), so the two agree.
- Other pages with an observed day (d010, d021, d031) use the same header line.
Fixed and re-checked: none, this read edits nothing. unitplan.py check: not run (no gate in this read).

<!-- read-hashes {"day:physical-education-grades-k-to-2:109": {"courses/physical-education-grades-k-to-2/u10-1/d109.md": "02e229c49f46747e"}} -->
<!-- read-kind delta -->
