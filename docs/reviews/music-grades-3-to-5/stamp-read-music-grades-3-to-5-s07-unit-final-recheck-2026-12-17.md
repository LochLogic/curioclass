STATUS: PASS
Line: unit music-grades-3-to-5 07 (trusted final re-check of the fixed text)

The fix (drift 0.003) widens the hearing and volume safe-use line in field 8. It used to list days 95, 111 and 112. It now says "every day, 95 to 112", naming playback on 95, 107 and 111 and playing on 96 and 98 to 112. That matches the goal map: playback on day 95 and on day 107 (excerpts), and clapping, voice, bottles or sticks on the playing days. Day 97 (clapping note-value swaps) is not named in either sub-list, but "every day" covers it. Nothing else changed. Verdict: PASS.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/music-grades-3-to-5/s07.md:111 | SOFT | Day 97 (clapping in the practice shape) is left out of the "playing on" list, though "every day" covers it. | Optional: "playing on 96 to 112". |
| docs/courses/music-grades-3-to-5/s07.md:115-117 | SOFT | The family note still has "students 18 or older decide themselves", which was removed from sibling units as noise for grades 3 to 5. | Optional: drop the clause in both languages. |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the layers below: none
Checked:
- The changed safe-use line against the goal map and the days.csv notes (day 95 speaker at a low level, day 96 instruments, day 97 pencil and paper).
- Unit plan read in full once: Day list, check-day arithmetic (3+6+3+24+3+1 = 40).
- No facts changed, so no web check was needed.
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:music-grades-3-to-5:7": {"docs/courses/music-grades-3-to-5/s07.md": "615f4d1a97c76a00"}} -->
