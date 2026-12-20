STATUS: PASS
Line: days social-studies-grade-5 39-42

Split (2026-12-20): this report covers days 39-42 only. Day 43 stays held: its open daycheck lines are a writing or scope gap queued by the lead for a Codex write after the burn (lead-post-burn-2026-12-19.md), not a fault in days 39-42. The report body below covers the whole range as read.

Read d039 to d043 in full. Days 39 to 41 had the sources-engine fault and were re-timed in place to 40 minutes each. Day 42 (Check, 38 + 2) and day 43 (Respond, 5 + 20 + 5 + 10) are sound. The read stays FAIL on one FIRM only a CSV or checker change can clear: day 43 has no exit row in items.csv.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d039, d040, d041 The day | FIRM | engine | No Warm-up, no Show line, no On your own, no role words | Rewrote The day: Warm-up repair, Teach, two Together parts with Show, On your own 12, Partners 2, Exit ticket |
| d043 At home | FIRM | mechanical | lesson check: the last At home part is "Next readiness", not an exit ticket | Renamed the part "Exit ticket: next readiness"; fixed |
| days.csv row 43 and items.csv s03-R43a, s03-R43b | FIRM | mechanical | plan check "day 43: no exit question in items.csv"; the Respond day's closing items are check=readiness | Data: see below; not fixable in the day |
| d041 Exit | SOFT | one-adult | 30 children at 90 seconds is 45 minutes after class | none |
| d039 Teach | SOFT | other | Day 39 teaches navigation on an invented diagram only; authentic map reading stays not yet seen, as stated | none |

Arithmetic: days 39 to 41 each 5+5+5+3+12+2+8 = 40; day 42 38+2 = 40; day 43 5+20+5+10 = 40. Day 43 meetings: 4 x (2 + 4 x 45 s = 3) = 20 minutes.
Counts: 5 FIRM (3 engine, 1 At home fixed, 1 data open), 2 SOFT. Per day: 39: 1; 40: 1; 41: 1; 42: 0; 43: 2 (one fixed, one open).
Items whose printed task or key changed: none
Data fixes for the lead: items.csv s03-R43a and s03-R43b: change check from readiness to exit, provided that clears the row 43 gate without disturbing readiness reporting.
For the layer above: if readiness rows must stay check=readiness, scripts/plan.py (about line 1130, "no exit question in items.csv") should accept a Respond day whose last part holds readiness rows, and scripts/lesson.py (about line 393) should accept a Respond day's closing readiness part as its exit; days.csv row 43 lists "= none" for exits by design.
For the layers below: n/a
Checked / not checked: hand-offs both ways (day 41 feedback held to 43, day 42 independent); safety (invented cases labeled, no reenactment); day 42 panels and minutes (4+4+6+4+4+3+3+8+2 = 38). Not checked: live pages.
The read found 5 FIRM. Fixed and re-checked: 1. days 39 to 41 re-timed; 2. d043 At home label. The data FIRM is open.
Checks after fixes: daycheck 1 FAIL line (day 43: no exit question in items.csv); dayshape clean; unitplan PASS.

<!-- read-hashes {"day:social-studies-grade-5:39": {"courses/social-studies-grade-5/u03-5/d039.md": "db6322d473ee8939"}, "day:social-studies-grade-5:40": {"courses/social-studies-grade-5/u03-5/d040.md": "66c33d907d7f0112"}, "day:social-studies-grade-5:41": {"courses/social-studies-grade-5/u03-5/d041.md": "9a3659865ea12d3c"}, "day:social-studies-grade-5:42": {"courses/social-studies-grade-5/u03-5/d042.md": "ac8db058bbe55c46"}} -->
