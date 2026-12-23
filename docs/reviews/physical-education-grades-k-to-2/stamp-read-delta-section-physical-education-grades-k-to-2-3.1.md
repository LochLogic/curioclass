STATUS: PASS
Line: delta section:physical-education-grades-k-to-2:3.1
RIPPLE: none

Every changed roll call now starts "From your spot", and the look-fors require it. The plan, record, items and day pages agree.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| courses/physical-education-grades-k-to-2/u03-1/record.md, X34a | SOFT | The day 34 retry call "Roll to the place your partner picked" does not name the spot, though field 3 asks for the sending spot on all rolls. It is unscored and its key does not score the spot. | Optional. New: "From your spot, roll to the place your partner picked." Change it in u03-1.md, items.csv and record.md together. |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none

Checked:
- Calls X24b, X28, X30a, X31a, E1a and E1b are word for word the same in u03-1.md, record.md and items.csv.
- A weight shift or an agreed adapted movement still counts, so seated access is kept.
- unitplan.py check: PASS.

Fixed and re-checked: none (reader edits nothing).

<!-- read-kind delta -->
<!-- read-hashes {"section:physical-education-grades-k-to-2:3.1": {"courses/physical-education-grades-k-to-2/u03-1/catch.md": "24d88ef042e20ed8", "courses/physical-education-grades-k-to-2/u03-1/equipment.md": "b0cbedb857503fd6", "courses/physical-education-grades-k-to-2/u03-1/family.md": "f785367bee39c1d9", "courses/physical-education-grades-k-to-2/u03-1/marks.md": "4ad9a5a352d5d352", "courses/physical-education-grades-k-to-2/u03-1/opener.md": "64092e5e244180ed", "courses/physical-education-grades-k-to-2/u03-1/record.md": "14a0fa790665f8f8", "courses/physical-education-grades-k-to-2/u03-1/roll.md": "05113b334ffbba82", "courses/physical-education-grades-k-to-2/u03-1/slips.md": "a070cb0cd4e40f02", "docs/courses/physical-education-grades-k-to-2/u03-1.md": "850daae506b1de65"}} -->
