STATUS: PASS
Line: delta unit:music-grades-9-to-12:12
RIPPLE: none

The only change is the no-device line in the day list, on days 327, 328, 331, 332, 338 and 355 (s12.md lines 162, 163, 166, 167, 173 and 190). It said the class performs the excerpt from the score card; it now says the work is described from its linked page and the class performs a public domain or course-made exemplar from the card. Saariaho, Chacon, Pärt and El-Dabh are all described and linked, not copied (lines 22 to 25), so the new line fits all six days, the log day 338 included. Field 8 already says "printed score cards plus linked descriptions", the same path. The exemplar is a public domain or course-made piece, so the no-imitation rules for Voiceless Mass and Ta'abir al-Zaar still hold. Days 341, 357 and 360 use new excerpts and keep the old line, still true. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/music-grades-9-to-12/s12.md:162 to 190 | SOFT | The study-day exemplar for no-device rooms is not named. The day 361 sitting names its Curio Class original card, so the scored item is covered. | Add to field 10, Still to make: "study-day exemplar card (Curio Class original)". |
| docs/courses/music-grades-9-to-12/s12.md:169 (day 334) | SOFT | Not part of this change: "sing or play a studied passage" has no card to play from, since all four studied works are protected. | The same exemplar card can carry it; say so in field 8. |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none. No section plan or day page for this course is on disk yet, so nothing below has to change.
Checked:
- Every changed line on disk matches the "+" side of the change, and the swap of that one phrase is the only difference.
- Every row of the day list has the same goal and note as its days.csv row.
- The new line agrees with frame.md, Devices: a protected work stays described and linked, and each no-device listening task gets a legal, performable card.
- No goal, code, kind, day number, minute or scored item changed. A device room does what it did before; a no-device room performs a card in the same slot, so the 45 minutes are unaffected.
- No answer to a scored item is given away by the new words.
Fixed and re-checked: none, the reader edits nothing. unitplan.py check: PASS for s12.md.

<!-- read-kind delta -->
<!-- read-hashes {"unit:music-grades-9-to-12:12": {"docs/courses/music-grades-9-to-12/s12.md": "6597883442dd9f3f"}} -->
