STATUS: PASS
Line: unit math-kindergarten 06 (trusted final read)

Read docs/courses/math-kindergarten/s06.md in full, cold, against the frame (unit 6 row, ten-frame model, fingerprint and safety notes, the grade 1 handoffs), the scope and sequence (unit 6 section and its major-work row), the days.csv rows for days 104 to 121, 141, 152 and 160, and the progression rows mk-count-to-20, mk-teen-ten-ones and mk-count-on-from. Day span, sections, kinds, codes, limits (20 arranged, 10 scattered, teens 11 to 19 as ten ones, no unit called a ten), the 8/8/8/6 roster of four 45-second asks (24, 24, 24 and 18 minutes in 28-minute centers), the 180 feedback minutes, the day 119 budget and every key are right. As found, the read failed on one FIRM: the Focus line excluded 80 minutes (820 instructional) against the scope's unit 6 row, which excludes 95 (805). It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-kindergarten/s06.md:29 | FIRM | contradicts layer above | Focus excludes 80 embedded minutes (820 instructional); scope's unit 6 row subtracts 24 + 24 + 24 + 18 turns and the 5-minute day 114 equation check = 95, giving 805. | Now "Of 900 teaching minutes, excluding 95 embedded evidence minutes (conference turns of 24, 24, 24 and 18 minutes on days 115 to 118 and the five-minute day 114 equation check) leaves 805 of 805 instructional minutes major, 100 percent." |
| docs/courses/math-kindergarten/s06.md:52 | SOFT | not a new case | F4 "Start at seven and count through twelve" nearly repeats exit s06-X106b (start at seven, count through eleven), against the plan's "keep these cases out" rule. | Use another start for F4, for example "Start at thirteen and count through eighteen". |
| docs/courses/math-kindergarten/s06.md:158 | SOFT | code mismatch | s06-X107 is coded K.CC.B.4b, but day 107's codes are K.CC.A.3; K.CC.B.5 (see For the layer above). | None in the unit plan; the U3 row mirrors items.csv. |
| docs/courses/math-kindergarten/s06.md:49 | SOFT | time | F1 on day 115 asks for eleven separately read numeral asks (0 and 11 to 20) in eight minutes, about 44 seconds each. | Allow unfinished cards to stay pending into day 116's revision, as the plan already allows. |
| docs/courses/math-kindergarten/s06.md:208 | SOFT | wording | U7 says day 114's written task needs an equation, while s06-X114's key says no equation is required. The equation belongs to Q114. | Say "Day 114's equation check (s06-Q114)". |

Counts: 1 FIRM, 4 SOFT.

For the layer above: days.csv day 107 has codes "K.CC.A.3; K.CC.B.5", but its goal (moving objects does not change the count) and its exit s06-X107 are K.CC.B.4b. Suggested change: codes "K.CC.A.3; K.CC.B.5; K.CC.B.4b" for day 107, or recode s06-X107 to K.CC.B.5 in items.csv.
For the layers below: items.csv s06-X107 code (as above). The F4 case could be refreshed in the u06-4 day file if it repeats X106b.

Checked:
- Day span 104 to 119, sections 6.1 to 6.4, kinds 9/5/1/1 and their shares (60, 33.33, 6.67) against days.csv.
- Codes per day, observe days 115 to 119, the response on days 120 and 121, and the returns on days 120, 141, 152 and 160.
- The retrieval tasks on day 104 (before the hook, matching the days.csv order).
- Every key: F1 (0 and 1 to 20), F2 (17 line, 16 as 2 x 8, 20 circle, 10 scattered, 18 circle, count out 11 from 20 leaving 9), F3 (11 = 10 + 1 through 19 = 10 + 9), Q114 (16 = 10 + 6), F4, 18 exits, error and transfer examples.
- Q114 timing (0.5 + 6 x 0.75 = 5 minutes), minute sums of every U6 row (all 60) and the 30-minute single-child path.
- Frame safety (crayon marks, no fingerprints, large pieces, no required fingers) and the practices (MP.7 day 109, MP.6 day 110).
- Sources against the ledger; `unitplan.py check`.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s06.md line 29: Focus now excludes 95 embedded minutes, giving 805 instructional minutes, all major, matching scope.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-kindergarten:6": {"docs/courses/math-kindergarten/s06.md": "240f87bb5d926329"}} -->
