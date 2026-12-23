STATUS: PASS
RIPPLE: none
Nodes read: the unit plan pack carries no Nodes line

Read the whole unit plan pack, then compared its changed rows with items.csv, section plans 4.1 to 4.7 and the day pages. As found: one hard fault, a mangled table row for the day 137 relative-form check. Everything else changed agrees with the layers below. Nothing wrong was found in a layer above.

| file:line or item | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/english-language-arts-grade-4/s04.md:196 | FIRM | The day 137 L.4.1a row had the new D3 pairs written over the standard's wording, while the item column still held the old eight pairs and keys. It contradicted items.csv, u04-4 and the D3 set and rubric rows lower in the same file. | Column 3 restored to "Use relative pronouns (who, whose, whom, which, that) and relative adverbs (where, when, why)."; the new D3 text moved to column 4; the old pairs removed. |

Counts: 1 FIRM, 0 SOFT.
CSV changes for the lead: none
Fixed and re-checked: 1. s04.md:196 now has its five columns, the standard wording matches the day 153 row, and the pairs match items.csv and u04-4.
Checked / not checked: checked the changed rows, the D3 set, the rubric rows and leftover old wording by search. Not checked: days 157 to 160, which belong to other agents; gate.py was not run.

<!-- read-kind delta -->
<!-- read-hashes {"unit:english-language-arts-grade-4:4": {"docs/courses/english-language-arts-grade-4/s04.md": "3ad21eee793b3819"}} -->
