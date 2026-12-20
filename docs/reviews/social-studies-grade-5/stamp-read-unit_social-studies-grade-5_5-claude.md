STATUS: PASS
Line: delta unit:social-studies-grade-5:5
RIPPLE: none

The parent diff for this node is wider: the same Sensitivity line in the scope and sequence (now naming day 73, this unit's end-of-unit assessment part 1, among the days with a sensitivity read) plus days.csv rows 80 to 157 (units 6 to 10), where leans_on cells were filled and days 113 and 127 gained an "observe" mark. The one changed row that leans back on this unit is day 119 (unit 8): "retrieval task on unit 5's amendment process", now with leans_on ss5-constitution. I checked docs/courses/social-studies-grade-5/s05.md: its Returns line names "unit 8, days 119 to 120, amendments", and days.csv gives the amendment process to ss5-constitution on day 68 (proposal by two-thirds of each house, ratification by three-fourths of the states), checked on day 74. So the lean matches what the node teaches and hands on. Days 80 and 81 (unit 6 opening) lean on grade 4 rows, not on this unit; s05's handoff "unit 6's plan (s06.md) opens on day 80" still holds. Day 73's days.csv note does carry the sensitivity read; the node's generated day list copy lacks it (SOFT, below). Verdict: PASS; RIPPLE none.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/s05.md:245 | SOFT | stale generated copy | Day list row 73 ends "every part of each listed code asked once, across days 73 and 74"; days.csv adds "; sensitivity read (docs/pipeline/briefs/sensitivity-read.md) with the unit plan: the unseen sources", as the parent now says. | Regenerate the day list from days.csv (not by hand). |

Counts: 0 FIRM, 1 SOFT.
Fixed and re-checked: none
For the layer above: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:social-studies-grade-5:5": {"docs/courses/social-studies-grade-5/s05.md": "a3e3f1c579e9063e"}} -->
