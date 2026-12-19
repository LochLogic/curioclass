STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:17
RIPPLE: none

The marking scale moves from met, partly, not yet to shown, shown with help, not yet seen in field 5 (motor and exit marks), field 7 (day 190 groups) and the day list's day 189 note. Field 5's day 189 visit and field 7's day 189 and 20-minute schedules were also reworked, and the file now differs from the JSON: a fix pass replaced the two-wave design with one private 20-second account per child. Each switched sentence keeps its meaning and grammar. The middle mark covers a cue that starts but breaks down or needs a cue, which matches DEFAULTS.md, frame.md line 68 and scope line 51. The current timings add up. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s17.md:38 | SOFT | "read row 7" means the seventh row of the item table, and a teacher may not see that at once. | Could say "read the team-talk item". |
| s17.md:52 | SOFT | "Partial sequences are shown with help, no relevant step is not yet seen" joins two clauses with a comma. | Could use a semicolon or two sentences. |
| s17.md:88 | SOFT | The 20-minute visit gives 25 seconds for five motor turns (5 seconds each). This is unchanged from the read version and tight. | Optional. |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 189 (30 minutes): 3 + 2 + 3 + 18 + 2 + 2 = 30. Six visits of 180 s = 18 minutes. Each visit is 50 + 5 x 20 + 30 = 180 s, and one adult hears one child at a time while the other four march out of earshot.
- 20-minute period: 2 + 1 + 2 + 12 + 2 + 1 = 20. Six visits of 120 s: 25 + 75 (5 x 15) + 20 = 120.
- The scale words match DEFAULTS.md ("shown, shown with help, not yet seen"), frame.md:68 and scope:51. The day list row 189 matches days.csv.
- Day 190's groups (not yet seen, shown with help, shown) map to the three marks without a gap.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:17": {"docs/courses/physical-education-grades-k-to-2/s17.md": "ab28522b971c37ee"}} -->
<!-- read-kind delta -->
