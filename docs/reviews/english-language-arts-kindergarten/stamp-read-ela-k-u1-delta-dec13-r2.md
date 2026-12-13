STATUS: PASS
Small-change re-check of unit:english-language-arts-kindergarten:1
## unit:english-language-arts-kindergarten:1
**What changed.** The day 31 timing paragraph was rewritten (s01.md:166). Each child now gives two of the four T responses on day 31, rotating T1+T3 and T2+T4 within each group of five. Days 33 and 34 each use 20 seconds of the foundations teacher-table turn for one missing Folio B response. The T2 and T4 rows now read "one 20-second hearing per child" in place of "on day 33" and "on day 34" (s01.md:174, 176). Prompts, Meets keys and error letters are unchanged.
**Checked and sound.** The FIRM is cleared. All four T items are now administered on day 31, which matches days.csv day 31 `shows` (s01-T1..T4). The new split matches the day 31 note word for word: "two hearings per child today and one more in each of the day 33 and 34 foundations rotations". The days 33 and 34 slots match the days.csv notes ("lower-numbered missing Folio B item" and "last missing Folio B item", 20 seconds each, foundations rotation). This leaves day 33's topic as retained O4 with no new opinion performance (s01.md:215), and day 34's single closing topic response untouched, as the scope requires.
- Minutes: the T2+T4 turn is 20 + 20 = 40 s, and T1+T3 is 45 s combined, as before. That gives 5 × 45 + 15 = 240 s per group, and 6 groups make 24 topic minutes.
- The missing-response order works out. A child who did T1+T3 gives T2 on day 33 and T4 on day 34. A child who did T2+T4 gives T1 on day 33 and T3 on day 34.
- Not aligned down: every child still gives all four T responses against the same keys. Only the time per turn shrank.
- The prior SOFT about "five groups of six" is gone with the rewrite.
- The register line (s01.md:312) and the s01.md:444 count row "Day 31 T1 to T4 | 4 | 4" stay consistent.
- `unitplan.py check english-language-arts-kindergarten`: PASS, exit 0. Its only output is notes on s02.md.
Verdict: PASS. No FIRM.

| file:line | FIRM/SOFT | issue | fix |
|---|---|---|---|
| s01.md:176 | SOFT | The T4 turn now fits a question, an answer and a clarification request into 20 s, down from 40 s. That is tight for kindergarten, though days.csv fixes 20 s on days 33/34. | Let the partner question be pre-modeled, or allow the day 31 T2+T4 child up to 25 s on T4 within the 45 s. |
| s01.md:174 | SOFT | On days 33/34 at the foundations table, the T2 "answer a partner" item does not say who the partner is. | Name the partner as the adjacent child or the teacher. |
| s01.md:175 | SOFT | The T3 row still says "one 45-second explanation". On day 31 the explanation shares 45 s with T1, and on day 34 it gets 20 s. This was there before the fix and is not new. | Change it to "one explanation within the turn". |
| s01.md:55 | SOFT | Carried over from the last read, unchanged: five minutes of day 34 shared reading are set aside for missing battery cells on the Respond day. | Label it retry-only, or move it. |

RIPPLE: none
## For the layer above
- days.csv puts the first hearing of T3 or T4 for about half the class on day 34 (the Respond day). Those children get no response to that evidence inside unit 1. The scope accepts this only by implication. Worth noting at scope level; it is not a plan fault.
## For the lower layers
- gk-u1-folio-b.md "31, then 33 and 34 for missing responses only" now agrees with the plan. Its "word count: 31" still carries no masking note (listed before).
- items.csv s01-T2 and s01-T4 at day 31 now agree with the plan.
## Fixed and re-checked
None.

<!-- read-kind delta -->
<!-- read-hashes {"unit:english-language-arts-kindergarten:1": {"docs/courses/english-language-arts-kindergarten/s01.md": "6eafbf028aad213a"}} -->
