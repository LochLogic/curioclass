STATUS: PASS
Line: delta unit:science-grade-6:6
RIPPLE: yes (docs/courses/science-grade-6/u06-3.md, day 147: add the living, formerly living or never living sort to the waiting or interpreting time)

The unit's own change adds:
- a day 150 scope note (same type and size describe only the tracked patches);
- the day 144 retrieval wording;
- a timed day 142 rule for record P, with thresholds for live and supplied fields and the procedure point;
- a corrected error-letter note on the T1 "does not meet" sample;
- a "built and unsigned" virtual-microscope line;
- a pointer to the timing thresholds in the supplies row.

All of these hold, and the timing arithmetic fits.

The parent change adds to days.csv and the scope a day 147 sort of each sample as living, formerly living or never living. The unit plan did not plan that sort, and its day list still carried the old day 147 goal. Both were fixed in s06.md, so the read now passes.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/science-grade-6/s06.md:172 | FIRM | The day list's day 147 goal disagreed with days.csv, which now ends "and sort each as living formerly living or never living". | Copied the days.csv goal into the row. Fixed. |
| docs/courses/science-grade-6/s06.md:69 | FIRM | The scope and days.csv put the sort on day 147, but the unit's 147 plan had no sort. The unit also scores formerly-living and never-living judgments on 155 (T1). | Added the sort to waiting time in record P. Preserved material on a prepared slide is called formerly living, so its cells show origin, not present life. Fixed. |
| docs/courses/science-grade-6/s06.md:48 | SOFT | "Supply both arrows" could mean the teacher gives the arrows, which would leave little to retrieve. | Say "Students draw both arrows". |
| docs/courses/science-grade-6/s06.md:131 | SOFT | The id "virtual-microscope" is used as a noun. | Write "the optional virtual microscope". |
| docs/courses/science-grade-6/s06.md:139, 155 | SOFT | "The proposed simulation" (line 139) and "make ... simulation; no specification found" (line 155) are stale now that line 131 lists the tool as built. | Align both lines with line 131. |

Counts: 2 FIRM (both fixed), 3 SOFT.
For the layer above: none
For the lower layers: docs/courses/science-grade-6/u06-3.md, day 147: the day lacks the living, formerly living or never living sort that days.csv now asks for. Place it in the waiting time of the 30 minutes or in the interpreting minutes, and treat prepared-slide specimens as formerly living.
Checked:
- Day 147 minutes: 5 + 5 + 30 + 5 + 5 = 50. Six benches with five students each take five six-minute turns, which is 30 minutes. Eight views at 45 seconds is 6 minutes, and four slides at 90 seconds is 6 minutes. The teacher spot-checks six observers at 45 seconds each, 4.5 minutes per 6-minute round, so one adult can do it.
- Day 151: 30 children at 60 seconds over six microscopes is 5 minutes, inside the 10.
- T1 sample: the twig claim matches error C. The ear and quartz claims match no letter, so component feedback is right, and the header's 0/1/0 points agree.
- Fact: specimens on commercial prepared slides are preserved, so they are formerly living. The added sentence is correct and fits error C and the M and T packets.
- Tool: data/instruments.csv lists virtual-microscope as "unsigned", "Built, not signed off".
- Day 150 note agrees with days.csv 150 ("new cells of the same type"). The day 144 retrieval still asks for the receptor-to-brain route with nerves as the carrier (day 140).
- Day list against days.csv for days 136 to 158 (goal, codes, note): only 147 differed, and it now matches.
Fixed and re-checked:
1. docs/courses/science-grade-6/s06.md:172: the day 147 goal in the day list now matches days.csv.
2. docs/courses/science-grade-6/s06.md:69: record P's waiting time now includes each student's living, formerly living or never living sort from history and observations, with prepared-slide material named formerly living.
Re-read both lines in place. unitplan.py check: PASS docs/courses/science-grade-6/s06.md.

<!-- read-hashes {"unit:science-grade-6:6": {"docs/courses/science-grade-6/s06.md": "da04d8948b3d139b"}} -->
<!-- read-kind delta -->
