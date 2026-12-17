STATUS: PASS
Line: delta ss:theater-grades-3-to-5
RIPPLE: yes (unit 7 day 103 and unit 10 day 145 text; both units fixed and checked in this pass)

The change touches days.csv goal and note cells for days 1, 37, 71, 103, 145, 169 and 183, plus two prose passages in scope-and-sequence.md. Those passages add Rhodopis as the unit 12 default and give the content-note line for units 3, 6 and 12. Days, codes, kinds and minutes are unchanged and the text matches the frame, with two exceptions, both now fixed. Day 103 said the FastHorse tour "began in 2024", but it premiered in December 2023. Day 145 said all of Mummenschanz's founders met in Paris in 1970, but Frassetto met the Swiss pair in Rome. PASS after the fixes.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| days.csv:104 (day 103 goal) | FIRM | Tour "began in 2024"; it premiered at the Ordway, Saint Paul, 5 December 2023 | "began in 2023" |
| days.csv:146 (day 145 goal) | FIRM | "its founders met in Paris in 1970": only the two Swiss founders met there; Frassetto first saw them in Rome | "founded in 1972 by two Swiss performers who met in Paris in 1970 and Floriana Frassetto, who joined them; based in Switzerland since 1972" |
| days.csv:184 (day 183 note) | SOFT | "the Zuni Pueblo's own museum and heritage pages" in the note against "Zuni Pueblo's own pages" in the goal: same meaning, two wordings | none |

Counts: 2 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none. The s07 and s10 day lists were updated to match the new days.csv cells.
Checked:
- Day numbers, codes, kinds and minutes are unchanged. Only the goal cells of days 103 and 145 changed, confirmed with a csv-module before and after comparison, and the line endings are kept.
- The scope prose on Rhodopis and the content notes agrees with the frame.
- Days 169 and 183 hold the same Tshane, Laedza Batanani and Strabo facts as the frame, checked on the web.
Fixed and re-checked:
1. days.csv day 103 goal: 2024 changed to 2023.
2. days.csv day 145 goal: the Mummenschanz founding clause.
unitplan.py check: PASS. sequence.py check and plan.py check: PASS.

<!-- read-hashes {"ss:theater-grades-3-to-5": {"data/plans/theater-grades-3-to-5/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "23bd69aa41236837", "docs/courses/theater-grades-3-to-5/scope-and-sequence.md": "b7cc6ea56beac044"}} -->
<!-- read-kind delta -->
