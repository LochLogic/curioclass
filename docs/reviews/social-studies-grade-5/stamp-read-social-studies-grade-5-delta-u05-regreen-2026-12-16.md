STATUS: PASS
Line: delta unit:social-studies-grade-5:5
RIPPLE: none

The unit's own change is one spelling fix on the D1.1.3-5 line (British "Practised" to US "Practiced"); drift 0.0, meaning unchanged, and the claim still holds (day 60 exit item s05-X60 asks the D1.1 prompt; D1.1 is on no day 73 or 74 row). The parent change adds "sensitivity read" notes to days 13, 37, 42, 58, 92, 95, 104, 107, 108, 114 to 116, 125 and 143 and lists them in the scope's sensitivity line; none is a unit 5 day (60 to 75), and unit 5's days.csv rows are unchanged. Checking the unit against its rows found one stale copy: the day list row and the field 5 "Day 74" line left out days.csv day 74's D2.His.1.3-5 code and its "a timeline sequence and an overlap of dated events" part, though field 5 already has Q8 and Q9 for that code on day 74. Both copies now match days.csv. Verdict: PASS after the fix.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/social-studies-grade-5/s05.md:246 (day list, day 74) | FIRM | Codes and goal disagree with days.csv day 74: D2.His.1.3-5 and "a timeline sequence and an overlap of dated events" are missing | Copied the days.csv goal and code list into the row |
| docs/courses/social-studies-grade-5/s05.md:57 (field 5, Day 74 line) | FIRM (same fault) | The day 74 assessment description leaves out the timeline part that days.csv lists and Q8 and Q9 assess | Added "; a timeline sequence and an overlap of dated events" |
| docs/courses/social-studies-grade-5/s05.md:223 | SOFT | "not a fourth branch. then the community museum pages": the sentence starts with a lowercase letter | Capitalize "Then" (not done: not a line being edited) |

Counts: 1 FIRM (fixed), 1 SOFT.
For the layer above: none. (Only a note: the scope says each assessment day with hard-history sources carries "sensitivity read". Day 73 assesses the Three-Fifths Compromise "from unseen sources" but its days.csv note has no such flag, while days 13, 42, 58, 95 and 125 now do. The unit plan's Sensitivity agent line already flags 73 to 74, so the unit is unaffected. The scope owner may want to add the flag to day 73.)
For the lower layers: none.
Checked:
- Changed line 20 still matches day 60's row (D1.1.3-5, Understanding) and the field 5 item for 60, D1.1.3-5; D1.1 is absent from the day 73 and 74 codes in days.csv, so "not assessed in this unit" is true.
- The parent diff touches days.csv rows 13, 37, 42, 58, 92, 95, 104, 107, 108, 114 to 116, 125 and 143 only; none is in 60 to 75.
- The day list for days 60 to 75 matches days.csv for day numbers, kinds and codes (after the day 74 fix); the header says 16 days: 10 understanding, 3 application, 2 check, 1 respond.
- Day 74 timing: Q5 4 + Q6 12 + Q7 15 + Q8 2 + Q9 1 = 34 of the 35 assessment minutes (Directions 2 + assessment 35 + Collection 3 = 40).
Fixed and re-checked:
1. s05.md:246, the day 74 row of the day list: added the goal part "; a timeline sequence and an overlap of dated events" and the code D2.His.1.3-5, so both match days.csv.
2. s05.md:57, the field 5 Day 74 line: added the same goal part.
unitplan.py check: PASS docs/courses/social-studies-grade-5/s05.md

<!-- read-hashes {"unit:social-studies-grade-5:5": {"docs/courses/social-studies-grade-5/s05.md": "a3e3f1c579e9063e"}} -->
<!-- read-kind delta -->
