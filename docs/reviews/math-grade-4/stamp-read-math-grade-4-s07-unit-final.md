STATUS: PASS
Line: unit math-grade-4 07 (trusted final read)

I read s07.md in full against the frame's unit 7 row and lines naming the unit, the scope's unit 7 section, ledgers and checks, the days.csv rows for days 96 to 110, and the progression rows m4-patterns and m4-multiply-multidigit. Every worked number checks (2,306 x 4 = 9,224; 34 x 26 = 884; 608 - 249 = 359; the 460/780 ledger, 59.0 percent; day 109 minutes 8 + 7 + 20 + 10 = 45; day 110, 60). Kinds, practices, limits and the handoffs to units 8 and 9 match the layers above. Two FIRM faults as found: the Day list was stale for days 109 and 110, and the item 1 key accepted only one unstated feature.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:137-138 | FIRM | data mismatch | Day list notes for days 109 and 110 lack the days.csv "Full-count major minutes" sentences | Append the days.csv text (done) |
| s07.md:55 | FIRM | key | Item 1 key gives only parity, so another true unstated feature would be marked wrong | Accept any other true unstated feature with a reason (done) |
| s07.md:45-46 | SOFT | label | Retrieval rows for days 101 and 96 sit under "(days.csv)" though days.csv names no task | Mark them rule 2 retrieval |
| s07.md:21 | SOFT | alignment | MP8 on day 96 and MP7 on 99 match days.csv; the scope names 98 and 99 | Listed below |
| s07.md:23 | SOFT | wording | "supporting factor language" on day 104, whose codes are 4.NBT.B.5 and B.4 | Drop the sentence |
| s07.md:71-72 | SOFT | supplies | Days 97 and 98 practice uses tiles; days.csv lists no supplies | Paper squares or drawn arrays |
| s07.md:101 | SOFT | load | About 180 teacher minutes of scoring outside class | Taste |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: the scope's MP7/MP8 days (98 and 99) differ from the days.csv notes (96 and 99); section plans for days 97 and 98 should give a paper path for the tiles.

Checked: span, sections, kinds, goals, codes, assessed day 109 and respond day 110; the ledger arithmetic; every key and wrong answer; minutes on days 100, 109, 110; limits; handoffs; unitplan.py check.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Day list rows 109 and 110 now match days.csv.
2. The item 1 key now accepts any true unstated feature.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-4:7": {"docs/courses/math-grade-4/s07.md": "4b65829219e3f599"}} -->
