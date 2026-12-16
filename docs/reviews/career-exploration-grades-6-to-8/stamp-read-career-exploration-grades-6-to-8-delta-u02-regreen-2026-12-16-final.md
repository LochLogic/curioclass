STATUS: PASS
Line: delta unit:career-exploration-grades-6-to-8:2
RIPPLE: none

Three lines changed in s02.md: the day 18 readiness repair now gives every student an invented two-period count strip and models a fresh subtraction (Monday 6 orders, Tuesday 10, 4 more) instead of reusing the item's own figures; the Q5 assessment-table row and the Q5 prompt now ask for the trade-off the bicycle owner faces by working independently. The parent diff is empty. The current file matches the JSON's "+" side. The repair still fits its ten minutes and stays on day 18 (19 on the shorter path), as days.csv says. Q5 still needs both an upside and a risk (its look-fors are unchanged) and the trade-off idea was taught on day 24. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s02.md:51 | SOFT | "beside the Unit 1 study or a replacement copy" leaves open which study the strip goes beside. | Optional: "beside the Unit 1 job study (or a reprint)". |
| s02.md:110 | SOFT | "Trade-off" does not say that both sides must be named; a student could name only the cost. The look-fors cover it, but the prompt cues it less than the old "upside and a risk" did. | Optional: "...face, with one upside and one risk?" |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Repair arithmetic: 10 - 6 = 4. Minutes: 2 + 2 + 6 = 10, which matches the days.csv day 18 "ten-minute readiness reteach"; on the shorter path it moves to day 19, the second session.
- The repair uses new numbers, so it does not rehearse readiness item 1 (9 and 14 calls; key 5).
- Q5 (CD4.K6) still matches days.csv day 29 ("one upside and one risk of working for yourself"); the look-fors and the T miss are unchanged. The trade-off framing was taught before the check (day 24 owners' accounts; the exit asks for "the owner's trade-off").
- The assessment-table row and the item prompt agree.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:career-exploration-grades-6-to-8:2": {"docs/courses/career-exploration-grades-6-to-8/s02.md": "90ec9186c7beeb56"}} -->
<!-- read-kind delta -->
