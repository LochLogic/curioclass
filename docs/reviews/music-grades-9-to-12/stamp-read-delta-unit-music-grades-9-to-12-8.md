STATUS: PASS
Line: delta unit:music-grades-9-to-12:8
RIPPLE: none

The only change is the no-device line in the day list, on day 208 (s08.md line 166). It said the class performs the excerpt from the score card; it now says the work is described from its linked page and the class performs a public domain or course-made exemplar from the card. He Luting's The Cowherd's Flute is described and linked with its score status still a browser check (line 26), so the new line is the safe one. Mozart, Chopin and Gonzaga (days 203, 204, 205 and 207) are public domain and rightly keep the score card line, as do the new-excerpt days. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/music-grades-9-to-12/s08.md:166 | SOFT | The day 208 exemplar for no-device rooms is not named, and field 8 lists only Mozart, Chopin, Gonzaga and the unseen card. A ternary card is in the list already (Chopin), so the day runs. | Add in field 8: "day 208 with no device uses the Chopin card or a Curio Class ternary original". |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none. No section plan or day page for this course is on disk yet, so nothing below has to change.
Checked:
- Every changed line on disk matches the "+" side of the change, and the swap of that one phrase is the only difference.
- Every row of the day list has the same goal and note as its days.csv row.
- The new line agrees with frame.md, Devices: a protected work stays described and linked, and each no-device listening task gets a legal, performable card.
- No goal, code, kind, day number, minute or scored item changed. A device room does what it did before; a no-device room performs a card in the same slot, so the 45 minutes are unaffected.
- No answer to a scored item is given away by the new words.
Fixed and re-checked: none, the reader edits nothing. unitplan.py check: PASS for s08.md.

<!-- read-kind delta -->
<!-- read-hashes {"unit:music-grades-9-to-12:8": {"docs/courses/music-grades-9-to-12/s08.md": "8970dc073cdfdade"}} -->
