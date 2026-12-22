STATUS: PASS
Line: days math-grade-2 156-160

Read days 156, 157, 158, 159 and 160 in full (teacher page and student page) against the section plan, days.csv rows, items.csv, handbacks.csv, DEFAULTS.md and the ENGINES explicit floors. Each day teaches its row, in order; part minutes add to 60 (156-158: 5+5+10+30+5+5; 159: 5+12+4+24+5+5+5; 160: 10+5+10+21+9+5). Every day has real retrieval (items P15x-mix), a Show: line with a teacher move, On your own at or above 15 minutes (30, 30, 30, 34, 21), and an exit every child answers alone. One FIRM found (a day 160 instruction that contradicted the printed card), fixed; the card and key faults it hid are in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d160.md:20 | FIRM | other | Told the teacher to use a spoken 33-tag retry "in place of the printed tag card", because the printed card said 36/18/7 (47) while the data and the day's "52 first, 44 left" said 33/19/8. The page contradicted its own piece. | Card fixed to 33/19/8 (retry-cards.md); sentence now "Use the printed tag retry (33 tags, adds 19, puts 8 away)." |
| d156.md (Practice) | SOFT | one-adult | "Give back day 155's sample privately in one separate minute": 30 papers in one minute is a hand-out, not 30 private returns. | Treat as a hand-out only; no change. |
| d156.md (Practice) | SOFT | engine | Card E (take-change, 76 tags, 58 stay) shares the exit's removal shape (X156c); the plan says practice "shows visible removal", so allowed. | No change. |
| d157.md (Practice) | SOFT | timing | The ten separate minutes are conditional; the otherwise branch is vague ("test different questions"). Arithmetic: 5 + 10 + 15 = 30 fits. | No change. |

Counts: 1 FIRM, 3 SOFT (156: 2 SOFT; 157: 1 SOFT; 158: 0; 159: 0; 160: 1 FIRM fixed).
Per day: 156 0 FIRM 2 SOFT; 157 0 FIRM 1 SOFT; 158 0 FIRM 0 SOFT; 159 0 FIRM 0 SOFT; 160 1 FIRM 0 SOFT.
Items whose printed task or key changed: none.
Data fixes for the lead: none.
For the layer above: none.
Checked / not checked:
- Timing arithmetic: 159 Short prompts 4 + 24 = 28 min at 2 min a panel (Q1, Q2, then Q3-Q14); hearing six at 45 s = 4.5 min inside 5-minute slots; 160 recheck of ten questions at 30 s = 5 min; after-class 40 s x 30 = 20 min and 20 s x 30 = 10 min.
- Item keys and error cases for every X item, mix items, retries and banner; printed {tall} on d158 is a valid placeholder (lesson.py), not a fault.
- Handoffs: handbacks.csv rows 156-159 land in the named parts; each day's Tomorrow matches the next day's opening.
- Safety and dignity: no hazards, no family or money disclosure, levels private.
- Not checked: art; every Q solved (spot-checked, all right).
The read found 1 FIRM. Fixed and re-checked: (1) d160.md:20 reworded and retry-cards.md tag card aligned to the data.
Checks after fixes: clean (daycheck 0 FAIL for all five days).

<!-- read-hashes {"day:math-grade-2:156": {"courses/math-grade-2/u09-3/d156.md": "f09cb70209a1a2b2"}, "day:math-grade-2:157": {"courses/math-grade-2/u09-3/d157.md": "8919fb60dc294f6f"}, "day:math-grade-2:158": {"courses/math-grade-2/u09-3/d158.md": "fb8dd2da070161a7"}, "day:math-grade-2:159": {"courses/math-grade-2/u09-3/d159.md": "3ef933315f4475dd"}, "day:math-grade-2:160": {"courses/math-grade-2/u09-3/d160.md": "e8483ec05c96222f"}} -->
