STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:21
RIPPLE: none

The scale switches in the day 224 marking (field 7) and the day list rows 219 and 224. The day 223 closure example was reworded. The current day 224 schedule differs from the JSON: a fix pass removed the two-assessor design. It now uses six groups of five, each child taking a 30-second solo turn (10 s dance, 3 s cue recall, 15 s moving sentence, 2 s mark), which matches days.csv's "six groups of five". The day 225 response was compressed. Meaning and grammar hold. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s21.md:63 | SOFT | "describing each as it happens after changing the height of the curl" is awkward. | Optional rewording. |
| s21.md:81 | SOFT | "Secure dancers" doesn't name a mark. Other units use "marked shown". | Could say "Children marked shown". |
| s21.md:79 | SOFT | 15 s for a three-part moving sentence is tight. Closure catches overflow. | Optional. |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 224: 3 + 4 + 18 + 5 = 30. Each visit is 5 x 30 + 30 = 180 s, and six visits = 18 minutes. One adult watches one child at a time while the others are at review stations beyond earshot.
- Day 225: 5 + 20 + 5 = 30.
- The scale matches DEFAULTS.md, frame.md:68 and scope:51. Day list rows 219 and 224 match days.csv.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:21": {"docs/courses/physical-education-grades-k-to-2/s21.md": "73e22076543db10b"}} -->
<!-- read-kind delta -->
