STATUS: PASS
Line: delta unit:music-grades-9-to-12:2
RIPPLE: none

The only change is the no-device line in the day list, on days 17, 18 and 41 (s02.md lines 163, 164 and 187). It said the class performs the excerpt from the score card; it now says the work is described from its linked page and the class performs a public domain or course-made exemplar from the card. Haru no Umi, Leyendas and Euba's Scenes are all listed as described and linked, not copied (lines 23 to 25), so the old promise of a score card for them was the wrong one and the new line fits. The lines that still say "performs the excerpt from the score card" are days 13 and 14 (Mussorgsky, public domain), day 24 (the log, where Mussorgsky's card is one of the studied works) and days 27, 43 and 46 (new excerpts): all still true. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/music-grades-9-to-12/s02.md:163, 164, 187 | SOFT | The plan does not say which card is performed on these days with no device. The sitting on day 47 does name its two public domain exemplars, so every scored listening item is covered. | Name one in field 8, for example: "no-device study days 17, 18 and 41 use the Mussorgsky score card or a Curio Class original". |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none. No section plan or day page for this course is on disk yet, so nothing below has to change.
Checked:
- Every changed line on disk matches the "+" side of the change, and the swap of that one phrase is the only difference.
- Every row of the day list has the same goal and note as its days.csv row.
- The new line agrees with frame.md, Devices: a protected work stays described and linked, and each no-device listening task gets a legal, performable card.
- No goal, code, kind, day number, minute or scored item changed. A device room does what it did before; a no-device room performs a card in the same slot, so the 45 minutes are unaffected.
- No answer to a scored item is given away by the new words.
Fixed and re-checked: none, the reader edits nothing. unitplan.py check: PASS for s02.md.

<!-- read-kind delta -->
<!-- read-hashes {"unit:music-grades-9-to-12:2": {"docs/courses/music-grades-9-to-12/s02.md": "6c6bdba81c0b59db"}} -->
