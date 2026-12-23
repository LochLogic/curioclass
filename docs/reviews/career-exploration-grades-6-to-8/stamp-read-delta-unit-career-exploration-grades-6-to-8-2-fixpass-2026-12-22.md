STATUS: PASS
Line: delta unit:career-exploration-grades-6-to-8:2
RIPPLE: none

The day 18 repair now uses an invented count strip. Q1 and Q3 are split into parts, and Q2, Q5 and most exit shapes are reworded. Error O becomes the waste error and the old O moves to T. The changes hold together and match the section's reserved shapes and items.csv.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s02.md:96 (Q2) | SOFT | "The lowest price that works at 17 sales" leaves "works" undefined. items.csv already prints it plainly. | Old: "Defend the lowest price that works at 17 sales with its minimum sales count." New: "Defend the lowest price that covers the kit at 17 sales, using its minimum sales count." |
| s02.md, field 6 | SOFT | Letters jump from Q to T. The section adds R and S itself, so nothing clashes, but the gap looks like a missing row here. | Add after the table: "Section 2.1 adds R and S." |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Repair 2 + 2 + 6 = 10 minutes. 10 less 6 is 4. Day 29 adds to 45.
- Q2: $63 over $4 needs 16 sales, $60 at 15, $64 at 16, $51 at $3 and 17 sales, $68 at $4 and 17.
- Q3a: 13 less 4 is 9, 9 less 7 is 2. Both parts of Q1 and Q3 ask for what their keys score.
- O and T are both routed on day 30. Folded days 17, 20 and 25 match the scope's shorter path.
- Prompts and keys against the s02 end rows in items.csv, and u02-1.md field 3 shapes and error table.
Fixed and re-checked: none (read only). No checker or gate was run.

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:2": {"docs/courses/career-exploration-grades-6-to-8/s02.md": "872b5daa3b780770"}} -->
<!-- read-kind delta -->
