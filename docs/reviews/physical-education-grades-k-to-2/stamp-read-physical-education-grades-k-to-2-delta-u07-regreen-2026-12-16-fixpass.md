STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:7
RIPPLE: none

The diff switches the field 5 and field 7 marks from met/partly/not yet to shown, shown with help, not yet seen. It also rewrites the item 1 prompt and the day 73 and 75 exit shapes so each asks one thing, and it reworks the day 79 marking (simultaneous signed or acted answers at screened spots, private spoken replies in the spare block and at day 80) and the 20-minute schedule. The scale now agrees with DEFAULTS.md, frame.md line 68 and days.csv rows 79 and 80, and the timings add up. One FIRM was introduced: line 37 said all three responses are collected in one visit, but lines 78 and 82 now move spoken replies to the spare block or day 80. I fixed line 37. Verdict: PASS after the fix.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s07.md:37 | FIRM | "Collect each child's three responses individually during one visit" contradicted the reworked lines 78 and 82, which take spoken replies in the spare block or at the day 80 opening. | Fixed: "...individually in the group's visit, or privately in the spare block or at the day 80 opening for a spoken reply." |
| s07.md:41-45 | SOFT | The samples still say "Meets:" next to "Shown with help:". The scale word is "shown". | Optional: change "Meets:" to "Shown:". |
| s07.md:78 | SOFT | There are 18 private spoken-reply slots (4 in the spare block, 2 at the day 80 opening, 12 in practice rounds). That is enough only if most children can act or sign item 2, and acting two benefits is hard for some kindergartners. | Say what happens if more than 18 children need to answer aloud. |
| s07.md:82 | SOFT | In the 20-minute version, "Take individual replies on day 80 before help" gives no minutes on day 80. | Name the part of day 80 that holds those replies. |
| s07.md:57 | SOFT | "...shows a feeling then answer..." needs a comma before "then". | One comma. |
| s07.md:41 | SOFT | "a feeling of your choice" is adult phrasing for a kindergartner. | "any feeling you like". |

Counts: 1 FIRM, 5 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 79 (30 min): 3+3+18+3+3 = 30. Visit 180 s = 50 (five jumps) + 2 x 50 (items 1 and 2: 45 answers + 5 notes) + 30 change. Six visits = 18 min. Spare block 3 min = 4 x 45 s.
- 20-minute day 79: 1+2 + 6 x 135 s (13.5) + 0.5 notes + 2 + 1 = 20. Visit 135 = 15 + 100 + 20. Day 80: 3 + 12 + 2 + 3 = 20.
- Day 80 (30 min): 5+18+4+3 = 30.
- The scale wording matches DEFAULTS.md ("shown, shown with help, not yet seen"), frame.md line 68 (shown with help covers partial and prompted) and days.csv rows 79 and 80, word for word.
- The day 73 and 75 exit rewrites fit the days.csv goals for 73 and 75 (S4.2.3 benefits, a move for a feeling plus one way it helps).
Fixed and re-checked:
1. s07.md:37, the collection sentence now matches lines 78 and 82. Re-read lines 37, 78 and 82 together.
unitplan.py check: PASS docs/courses/physical-education-grades-k-to-2/s07.md

<!-- read-hashes {"unit:physical-education-grades-k-to-2:7": {"docs/courses/physical-education-grades-k-to-2/s07.md": "3328ba5dc6387c37"}} -->
<!-- read-kind delta -->
