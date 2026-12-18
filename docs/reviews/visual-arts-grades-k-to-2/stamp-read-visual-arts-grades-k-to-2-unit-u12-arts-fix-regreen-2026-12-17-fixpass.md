STATUS: PASS
Line: delta unit:visual-arts-grades-k-to-2:12
RIPPLE: none

The day 190 row in the day list now uses the inside/outside-school Pr6.1.2a wording. The section 5 item, error B, look-for 3 and the samples already matched. One FIRM was found and fixed: the section 5 lead-in line for day 190 still quoted the old days.csv goal ("talk items on how public art helps a community"), so the plan contradicted days.csv. It now quotes the current goal word for word. PASS after the fix.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s12.md:43 | FIRM | The day 190 lead-in quoted the old days.csv goal and disagreed with days.csv and the day list. | Replaced it with the current days.csv goal text. |

Counts: 1 FIRM (fixed), 0 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 190: 5 + 5 + 24 + 4 = 38 + 2 slack = 40; day 191: 5 + 24 + 4 + 4 = 37 + 3 slack = 40; day 192: 5 + 3 + 22 + 6 + 4 = 40.
- Pr6.1.2a inside-school part taught on day 187 and outside-school part on day 181 (museum from unit 8, retrieved day 182) before day 190.
- The day list row for 190 matches days.csv word for word.
Fixed and re-checked:
1. s12.md:43: lead-in now reads "End-of-unit assessment, day 1: self-check, then talk items on one way art outside school and one way art inside school help a community and how the two cut-paper uses compare." Re-read against days.csv day 190: same.
unitplan.py check: PASS (s12.md); sequence.py and plan.py: 0 failures.

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:12": {"docs/courses/visual-arts-grades-k-to-2/s12.md": "11cae167ff237019"}} -->
<!-- read-kind delta -->
