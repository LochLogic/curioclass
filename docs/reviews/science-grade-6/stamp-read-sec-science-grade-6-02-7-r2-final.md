STATUS: PASS
Line: section science-grade-6 2.7

Read cold: docs/courses/science-grade-6/u02-7.md in full and every piece in courses/science-grade-6/u02-7/ (opener, carrier, pouch, rack, readiness, solar, tabs), against s02.md field 5 (E1 to E4 cases, keys, points, day 50 and 51 minutes, readiness), days.csv rows 50 and 51, items.csv E1a to E4, P50, P50-1, P50-2, X50, R1, R2, and handbacks 49 to 54. Day 51's check minutes (30, 10, 10) and the 22-point scale (8, 8, 4, 2) match the unit plan. Pouch and cart grid lengths (3 to 1, 0 to 2) and the weather table are right. As found, there were three FIRMs. Day 50's 1-minute Together held about 140 words of teacher talk plus a mark by every child. Its 1-minute Launch asked the teacher to read 30 jotted arrows on a walk. And the Rack second card added "Losses are negligible", which makes its own data impossible: at equal input, 200 g of water rising 3 °C stores more energy (600 g·°C) than 100 g rising 5 °C (500), when it should rise 2.5 °C. All three are fixed in my files. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-6/u02-7.md:82 (day 50) | FIRM | timing | The 1-minute Together carried the anchor close and the whole consensus model (about 140 words of teacher talk; at about 130 spoken words a minute that is over 1 minute before any child marks a question). | Kept only the result (4.0 against 2.0 °C), the three posted lines and the mark. The consensus paragraph moved to the section opener (courses/science-grade-6/u02-7/opener.md:13, "The consensus model"), posted after class. |
| docs/courses/science-grade-6/u02-7.md:81 (day 50) | FIRM | timing, engine (I2) | 1-minute Launch with `Show: jot`: reading 30 arrows on a walk at about 2 s each is 60 s, leaving no time to draw. | `Show: boards`: each holds the page up, the teacher scans the room at once, and if fewer than most run from the warm base the teacher traces one from the warmer end and each redraws. |
| courses/science-grade-6/u02-7/rack.md:33 | FIRM | content | The second card said "Losses are negligible", which contradicts its own rises (equal input, 100 g 5 °C against 200 g 3 °C). s02 field 5 does not give that condition for the second card. | Deleted "Losses are negligible." from the second card. The rack card above keeps its own negligible-loss line as s02 states. The printed numbers, stems and keys are unchanged. |
| docs/courses/science-grade-6/u02-7.md:80 (day 50) | SOFT | engine (I1) | The warm-up names routes for F and I only. A child with neither has only "one priority". | Optional: everyone answers P50-1 on the page. Not changed. |
| docs/courses/science-grade-6/u02-7.md:81-82 | SOFT | timing | The anchor gets 2 minutes because the handbacks X49 repair takes 5 of s02's 7 "anchor" minutes. | See the layer above. |
| courses/science-grade-6/u02-7/rack.md:33 | SOFT | content | Even with losses allowed, 200 g rising 3 °C invites a proportional-reasoning objection. | See the layer above. |

Counts: 3 FIRM, 3 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above:
- s02.md field 5, E1 second card ("200 grams from 20 to 23"): at equal calibrated input a doubled water mass should rise 2.5 °C, not 3. Suggest "200 grams from 20.0 to 22.5" in s02 and items.csv s02-E1b key ("rises 2.5 °C versus 5 °C"), and the E1 meets sample ("shrinks the rise from 5 to 2.5 degrees"), or keep 3 and add "losses differ" to the card. SOFT as it stands, since the card no longer claims negligible losses.
- s02.md field 5, day 50 "seven minutes for the anchor": handbacks.csv 49,50,s02-X49,Warm-up,5,F puts a 5-minute repair inside those 7, leaving 2 minutes to close the anchor. Suggest saying "a five-minute repair, then two minutes to close the anchor", or taking 2 minutes from the 10-minute portfolio revision. SOFT.
For the layers below: day 50's two timing faults were also in d050.md and are fixed there (see days report).
Checked / not checked:
- Checked: E1 to E4 stems against s02 and items.csv; the point split (5+1+1+1, 4+4, 1+1+1+1, 1+1 = 22); Pouch and carts grid lengths; Two cups 7.4 to 11.4 and 7.4 to 9.4; the readiness table and keys.
- Checked: Check-day minutes against check_min; no new interview or score on day 51; E3 still due without build evidence.
- Not checked: unit 3 days 52 and 54 (not written; lesson.py notes them).
The read found 3 FIRM. Fixed and re-checked:
1. u02-7.md and d050.md Together: talk cut to fit 1 minute; consensus model moved to opener.md.
2. u02-7.md and d050.md Launch: `Show: boards` held up and scanned at once, with a move.
3. rack.md: the second card's "Losses are negligible." removed.
Checks after fixes: clean (an interim lesson.py FAIL from my own edit, which taught "consensus" as new against the ledger, was fixed by saying "Review consensus"; final run has 0 failures in u02-7).

<!-- read-hashes {"section:science-grade-6:2.7": {"courses/science-grade-6/u02-7/carrier.md": "298ea5d6ca26f42e", "courses/science-grade-6/u02-7/opener.md": "ac765b51277aabc8", "courses/science-grade-6/u02-7/pouch.md": "af8d2680d4fbbba1", "courses/science-grade-6/u02-7/rack.md": "73571fd51ebcd887", "courses/science-grade-6/u02-7/readiness.md": "5fc77f98a9052ad4", "courses/science-grade-6/u02-7/solar.md": "b683e31b7c088e99", "courses/science-grade-6/u02-7/tabs.md": "55047fad51bb42f9", "docs/courses/science-grade-6/u02-7.md": "7f9eb7e8a61b5199"}} -->
