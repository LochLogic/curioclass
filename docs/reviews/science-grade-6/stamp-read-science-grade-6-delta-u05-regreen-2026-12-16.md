STATUS: PASS
Line: delta unit:science-grade-6:5
RIPPLE: none

The change makes several updates:
- Numbers the day 115 readiness prompts (1a to 1c, 2a, 2b).
- Re-splits Item 1's last seven minutes into a failed-relay annotation (4) and an unscored pulse-storage question (3).
- Adds two packet sentences: the sensor detects after onset and the buoy relays the reading.
- Rewrites the exit tickets for days 119, 129 and 132, and the day 123 prompt.
- Retouches the goal map rows for 118, 122, 127 and 132, and error B's wording.

Keys, minutes and points all still hold, and the unit agrees with days.csv days 116 to 135. The parent diff touches only unit 6. Verdict: PASS, no edit.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/science-grade-6/s05.md:88 | SOFT | The day 132 exit has seven record sentences, a four-stage model and a label. That is a heavy load for four minutes, though possible if the records are read aloud. | Optionally trim one record sentence or allow the model as labeled arrows only. |
| docs/courses/science-grade-6/s05.md:85 | SOFT | "A’s" uses a curly apostrophe. | Use a straight apostrophe. |
| docs/courses/science-grade-6/s05.md:83 | SOFT | The new header "One product per prompt" no longer says the exit has at most two parts, which the section writers rely on. | Optionally restore "at most two parts". |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Item 1 minutes: 12 + 8 + 8 + 4 + 3 = 35, matching the days.csv 135 note (35 independent plus 15 response). There are still 18 look-fors, one point each. The new packet sentences supply the evidence for "distinguish post-event detection from prediction" and "trace the warning chain". In a real system the seabed pressure sensor detects the passing wave and the surface buoy relays it, which is factually right.
- Day 119 exit: top interval A = 1, B = 9. Swapping B's last two bars under fixed labels puts 5 in the top interval and 9 in the middle, as the key says.
- Day 132 exit: 09:00 forecast, 10:05 gauge, 10:10 receivers, and the locked gate blocks the only route. This fits the key and days.csv 132 ("identify a failure that changes the whole system").
- Readiness: item 1c's key keeps the first spacing. The pulse key (one long pulse; record saved) matches the day 128 retrieval.
- Goal map rows 118, 127 and 132 agree with the days.csv goals. Header, sections and kinds match days.csv. unitplan.py PASS.
Fixed and re-checked: none. unitplan.py check: PASS (docs/courses/science-grade-6/s05.md, not edited).

<!-- read-hashes {"unit:science-grade-6:5": {"docs/courses/science-grade-6/s05.md": "8a1c86f4435ed8f6"}} -->
<!-- read-kind delta -->
