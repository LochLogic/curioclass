STATUS: PASS
Line: days math-grade-1 40-44

Read cold, in full and in order: d040 to d044, each against its block in the section plan, its days.csv row and its items.csv rows. The checks covered the day shape, the minutes of every part with one adult and 30 children, rule 4, the hand-offs both ways (d039 to d040, and d044 to d045), safety and At home. Every day runs Warm-up, Teach, Together (every child answers on a whiteboard), On your own (alone on the student page, with a small group pulled), Partners and Exit, in its block's minutes. dayshape.py does not list any of these days. Exits and keys match the data, and no exit case is shown in teaching beforehand. As found there were 3 FIRM (one material count, one hand-off and one warm-up over its minutes), all now fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d042.md:6,18 (and Teach :28, On your own :42) | FIRM | one-adult (materials) | Teach has each child build 6 + 4 beside 10 + 0, which is 20 counters a child, so 40 a pair. On your own builds nine two ways, 18 a child, so 36 a pair. paper-counters.md puts one sheet of 30 on each pair's tray, so neither part can run | Before class, materials and print now add a second cut sheet to each tray from day 42 ("two full frames take twenty counters a child"). paper-counters.md says two sheets a pair from day 42 |
| d043.md:30 | FIRM | handoff | Teach reviews "the day 40 partner round", but d040 has none: its Partners compare marks. s03.md U6 day 43 says "Introduce no new routine" | Changed to "the day 41 partner round" (d041 Partners: one covers, the other counts on, then they trade) |
| d044.md:24-26 | FIRM | timing | The warm-up adds up to 11 minutes in 10: two covered-part asks (5) + hand back (1) + look (2) + retry (3) | The two asks now take 4 minutes (two asks with one build), so 4 + 1 + 2 + 3 = 10 |
| d040.md:48 | SOFT | other | "Each child then tries one fresh card" for letters A, B, F and J, but no item row exists for those cards, so the teacher would make them up (DEFAULTS: every question is a row) | See "Data fixes for the lead" |
| d040.md:48 | SOFT | one-adult | Children with no unit 2 letter have no task named for the 10 center minutes. d041 says they start Side 1 | Add "Children with no letter start Side 1" |
| d040-d044 Partners (d040:58, d041:55, d042:54, d043:54, d044:52) | SOFT | timing | "One 45-second turn each and 30 seconds to change over (5 minutes)": 30 seconds per child would make 6 × 75 s = 7.5 min, so only "30 seconds in all" fits 5 | Say "30 seconds of changeovers in all" |
| d041.md:26 | SOFT | one-adult | 30 tickets and Exit boxes with notes, handed back privately in 1 minute, is 2 seconds a child | Lay them face down on desks before class |
| d042.md:34 | SOFT | content | The puppet shows error J "after the right way", but the day never shows the right card, 7 + 3 (the key of s03-K42-3) | Name 7 + 3 built beside 6 + 4 before the puppet |
| d043.md:120 (On your own :44) | SOFT | rule4 | In "My own", a child may pick 8 + 2 then 8 + 3, which is the exit's case (the plan's E43 shape keeps it out of rounds) | Say "not eight" when reading the ask |
| d043.md:44 | SOFT | content | Only 1 + 9 of the three practice pairs starts from a partner of ten, though the goal names partners of ten | Weaker practice for the goal: no fix needed |
| d044.md:24 | SOFT | content | "Build nine, cover the empty box" hid nothing | Changed to "build ten, cover one counter so nine show" (fixed) |

Counts: 3 FIRM, 9 SOFT. d040: 0 FIRM, 3 SOFT. d041: 0 FIRM, 1 SOFT (plus 1 shared Partners SOFT). d042: 1 FIRM, 1 SOFT. d043: 1 FIRM, 2 SOFT. d044: 1 FIRM, 1 SOFT. The Partners changeover SOFT is counted once and applies to all five days.
Items whose printed task or key changed: none
Data fixes for the lead:
- items.csv: add the day 40 fresh-transfer rows s03-P40u-A2, s03-P40u-B2, s03-P40u-F2 and s03-P40u-J2 (fresh numbers, checked against unit 2's exits). For example: A2 "8 = 5 + 3. True or false? Read it both ways." True. B2 "2 + 4 = 3 + 2. True or false? Build each side." False, 6 and 5. F2 "11 = □ − 4. What was the start?" 15. J2 "14 = 14. True or false? Match the two groups." True. Then d040:48 names them.
- days.csv day 40 note: delete "The hook comes before retrieval." (see sec-3.1.md).
For the layer above: see sec-3.1.md: s03.md U3 exits, the U6 timing and the U10 At home minutes are stale, and s03-X42 has code 1.OA.B.3.
Checked / not checked:
- Checked: the minutes of every part, with its arithmetic; small groups against each day's last exit; the hand-backs (E40 to E43, R40 and R41 on day 42); the d039 to d040 and d044 to d045 hand-offs; rule 4 for each exit; safety (counter size, trays, no food or scissors); At home (20 minutes each); the student pages (no keys printed).
- Not checked: a cold solve of every item (that is the blind key read); the unit 2 repair cards against unit 2's own pages.
The read found 3 FIRM. Fixed and re-checked:
1. d042: a second counter sheet a pair (Before class, materials, print) and paper-counters.md.
2. d043:30: "day 41 partner round".
3. d044:24: the warm-up asks take 4 minutes; the wording now covers a counter.
daycheck.py after fixes: clean (one NOTE, not a FAIL: d044 prints s03-P44-5 before s03-P44-2 because the plan says "the whole day 44 deck again in a new order"). dayshape.py does not list days 40 to 44.

<!-- read-hashes {"day:math-grade-1:40": {"courses/math-grade-1/u03-1/d040.md": "f0aaefc86c41a62e"}, "day:math-grade-1:41": {"courses/math-grade-1/u03-1/d041.md": "0a335e16a1c4a53a"}, "day:math-grade-1:42": {"courses/math-grade-1/u03-1/d042.md": "324d6d6372d61bf0"}, "day:math-grade-1:43": {"courses/math-grade-1/u03-1/d043.md": "d12cc1011564875e"}, "day:math-grade-1:44": {"courses/math-grade-1/u03-1/d044.md": "7ac0a1f1066d1a38"}} -->
