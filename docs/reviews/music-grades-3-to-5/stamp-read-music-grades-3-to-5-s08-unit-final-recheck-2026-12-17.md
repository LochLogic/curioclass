STATUS: PASS
Line: unit music-grades-3-to-5 08 (trusted final re-check of the fixed text)

The fix (drift 0.001) widens the hearing and volume safe-use line in field 8. It used to list days 113, 120, 125, 127 and 128. It now says "every day, 113 to 128". Every day in the unit has listening, singing or stick playing (goal map and days.csv), so the wider line is correct and safer, and it contradicts nothing. Verdict: PASS.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/music-grades-3-to-5/s08.md:121-123 | SOFT | The family note still has "students 18 or older decide themselves", which was removed from sibling units. | Optional: drop it in both languages. |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the layers below: none
Checked:
- The changed line against the goal map (playback on day 120; voice and sticks on 114 to 128) and the days.csv notes.
- Unit plan read in full once: Day list, arithmetic for day 125 and day 127 (40 each).
- No facts changed, so no web check was needed.
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:music-grades-3-to-5:8": {"docs/courses/music-grades-3-to-5/s08.md": "968e8f655acc5d70"}} -->
