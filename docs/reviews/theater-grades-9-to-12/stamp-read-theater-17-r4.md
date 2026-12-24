STATUS: PASS
Line: unit theater-grades-9-to-12 17

Fourth read: a check of the three fix3 swaps against the lines they touch, not a new full read. s17.md is byte for byte the output of `fix3.py`; only lines 65, 132 and 154 changed since r3. The three swaps hold, nothing new contradicts them, and no hard fault is known. No fix4.py is needed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| none | | | | |

Counts: 0 FIRM, 0 SOFT.

For the layer above: none.

For the layers below: as in r2 (a place for the self-score on page forms 1 to 5 and the record sheet; one short card for each of the two gates).

Checked:
- Line 154 (lights and objects): agrees with the day 519 hook (line 10), the rules on days 527 and 526 (shorter path), the owed-work gate (line 207), safe use (line 295, "The teacher checks props") and the days.csv notes ("props checked by the teacher before use").
- Line 65 (a part that nobody takes): agrees with "never has to act" in field 2, the rule that somebody may read two parts, and the leave-out row at line 216.
- Line 132 (self-score): agrees with the collections for a mark on days 536 and 551 to 554, and leaves the shorter path's letter-only collections (520, 526, 532, 543, 548) free of it.
- Minutes, marking and owed work: none of the three swaps touches a clock, a marking list or the owed-work order. All were re-added or walked in r3 on this same text: 45 minutes every day, both paths; 1,559 of 1,600 words.

Not checked:
- No web page was opened. https://www.afrik.com/entretien-avec-adama-bagayoko (403 in the first read) is still a browser check for the lead.
- The kamishibai PDF, the ITU page, the Actsafe manual and the text of *Macbeth* were not opened in any read; they rest on units 12, 15 and 16.

unitplan.py check: 0 failures on s17.md.

<!-- read-hashes {"unit:theater-grades-9-to-12:17": {"docs/courses/theater-grades-9-to-12/s17.md": "7431659770dc65ec"}} -->
