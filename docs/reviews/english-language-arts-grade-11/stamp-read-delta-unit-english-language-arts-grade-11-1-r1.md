STATUS: FAIL
Line: delta unit:english-language-arts-grade-11:1
RIPPLE: none

The day 3 exit row now asks about the last two sentences on the Mather page. The row itself is right: it matches the excerpt, item s01-X3 and E3 in the section plan. But field 10 of the same unit plan still stops the reading at "which yet she refused", inside section I, so the sentences the new row needs fall outside the unit's own stated text.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/english-language-arts-grade-11/s01.md:180 (against line 107) | FIRM | The plan contradicts itself. Line 20 says field 10 fixes the text boundaries. Field 10 ends the page at the drowning sentence, so the "last two sentences" there are the old exit's, and the new answer (she could not be troubled) is not on the page. The printed excerpt runs through section II. | Old: `Read Bishop subsection I from "She was Indicted" through "which yet she refused."` New: `Read Bishop subsections I and II from "She was Indicted" through "the afflicted thus tormented."` |
| docs/courses/english-language-arts-grade-11/s01.md:109 | SOFT | The day 5 answer calls the indictment "confident" and says both texts convey certainty. Item s01-X5 says the indictment is only a charge, not a finding. Both end at "neither settles guilt", so scoring holds. | Old: `Mather's confident indictment is also an assertion. Both texts convey certainty, but neither assertion settles guilt.` New: `Mather's opening sentence reports only a charge, not a finding. Neither sentence settles guilt.` |

Counts: 1 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Row 3 against mather-excerpt.md: the last two sentences are "And many of the like Accidents..." and "One at the same time testifying..."; the question can be answered from them and the key is right.
- Row 3 against s01-X3 in items.csv, and E3 and the day 3 fold in u01-1.md: they agree.
- Exits X1, X2, X4 and X5 in items.csv against the plan's rows: same passages and same main answers.
- Goal map day 3 and the held-aside rule: still fit. Example s01-K3-1 uses the drowning sentence, so moving the exit off it is right.
- Not checked: the Gutenberg source page, and the Brown text itself.
Fixed and re-checked: none (read only).

<!-- read-hashes {"unit:english-language-arts-grade-11:1": {"docs/courses/english-language-arts-grade-11/s01.md": "db4c4cf488c82ba6"}} -->
<!-- read-kind delta -->
