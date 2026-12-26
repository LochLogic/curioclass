STATUS: PASS
Line: delta unit:music-grades-9-to-12:11
RIPPLE: none

The only change is the no-device line in the day list, on days 321 and 325 (s11.md lines 99 and 103). It said the class performs the excerpt from the score card; it now says the work is described from its linked page and the class performs a public domain or course-made exemplar from the card. Sonic Meditations and Landscapes are both described and linked, not copied (lines 15 and 17). The day 326 record already gives no-device rooms a Curio Class original three-section card in place of Landscapes, which agrees with the new line. Alla Turca stays a public domain card. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/music-grades-9-to-12/s11.md:47 | SOFT | Not part of this change: "Curio Class original three-section orchestral reduction score card" can be misread as a reduction of Landscapes, which the frame does not allow. Lines 51, 80 and 93 say it plainly. | Old: "a Curio Class original three-section orchestral reduction score card". New: "a Curio Class original three-section score card". |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none. No section plan or day page for this course is on disk yet, so nothing below has to change.
Checked:
- Every changed line on disk matches the "+" side of the change, and the swap of that one phrase is the only difference.
- Every row of the day list has the same goal and note as its days.csv row.
- The new line agrees with frame.md, Devices: a protected work stays described and linked, and each no-device listening task gets a legal, performable card.
- No goal, code, kind, day number, minute or scored item changed. A device room does what it did before; a no-device room performs a card in the same slot, so the 45 minutes are unaffected.
- No answer to a scored item is given away by the new words.
Fixed and re-checked: none, the reader edits nothing. unitplan.py check: PASS for s11.md.

<!-- read-kind delta -->
<!-- read-hashes {"unit:music-grades-9-to-12:11": {"docs/courses/music-grades-9-to-12/s11.md": "88eb8f5aec9a20c9"}} -->
