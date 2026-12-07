STATUS: PASS
Line: unit economics 04 (trusted final read)

Read docs/courses/economics/s04.md in full, cold, against the frame (unit 4 row, seams, models, checks, teacher background), the scope and sequence (unit 4 section, readiness table, writing thread, check 1), days.csv days 27 to 36, the progression rows econ-government-role and econ-taxes-budgets (one hop: ss8-public-budget, wh2-great-depression), the social studies lens, the STANDARD check set, DEFAULTS and the MA and C3 codes named. As found, the read FAILS on four FIRMs: field 4 ran a readiness check on wh2-great-depression in day 27's last ten minutes that days.csv (day 27: no assess, no readiness note) and the scope ("Readiness: none"; the row opens as retrieval tasks) do not hold, and it misquoted day 27's days.csv note to support it, with field 3 and the day 29 retrieval resting on it; the generated day list misquoted day 28's note (targeted support "day 29"; data says day 30); and the assessment table gave section 4.1 as owner of items 7 to 10, whose days (31, 32) are section 4.2 by the plan's own header. Content, arithmetic and tax-rate facts checked out (assessment keys 8 to 10 and exits 31 and 32 recomputed; 1950, 1960, 1980 and 2026 joint-filer rates and the FY2024 federal funding shares agree with the named sources); times fit (day 33: 40 + 10; day 34: 5 + 15 + 20 + 10). All four FIRMs are fixed in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/economics/s04.md:33 (was 33 to 43) | FIRM | contradicts layer above; misquotes data | A readiness check on wh2-great-depression "given day 27, the last ten minutes (days.csv day 27: kind Respond, assess = readiness)" with three items and a day 28 warm-up reteach. days.csv day 27 has an empty assess and no readiness note; scope: unit 4 "Readiness: none", wh2-great-depression opens as retrieval tasks (days 29, 37, 47) | Replaced the readiness block with "Retrieval only: days.csv holds no readiness check before this unit ..." (the s05 pattern); the day 28 and 29 retrieval tasks stay as the before-teaching evidence |
| docs/courses/economics/s04.md:28, 40 | FIRM | rests on the removed check | Handoffs and the day 29 retrieval row depended on "day 27's readiness results" | Handoffs now read on day 28 and 29 retrievals; "Now follows day 27's readiness result." removed from row 29 |
| docs/courses/economics/s04.md:204 (day list, day 28) | FIRM | generated table wrong against data | Note reads "targeted support on day 29"; days.csv day 28 says day 30 (and day 30's note and the scope agree) | Changed to "day 30" |
| docs/courses/economics/s04.md:94-97 | FIRM | self-contradiction | Items 7 to 10 (T4.2, T4.5, T4.7, PFL.T1.3; taught days 31, 32) owned by "section 4.1"; header puts days 31 to 34 in section 4.2 | Owner changed to "section 4.2" |
| docs/courses/economics/s04.md:120-124 | SOFT | exit shape | Every exit carries two or three asks ((a), (b), "Then ...") | Section plan: one ask per exit, move the second to practice |
| docs/courses/economics/s04.md:134 | SOFT | goal map verb | Day 30 verb "show" while the exit asks the student to evaluate a rule | "evaluate" |
| docs/courses/economics/s04.md:40 | SOFT | repair slot size | Depression retrieval misses get day 31's opening ten minutes; DEFAULTS cap a warm-up repair at 5 minutes | Section plan: 5-minute warm-up, rest in practice time |
| docs/courses/economics/s04.md:16 | SOFT | load | Day 32 holds deficits and debt, the 1950-to-today rate reading, the 16th Amendment and two community voices; minutes not shown here | Section plan to time day 32 and confirm it fits 50 |
| docs/courses/economics/s04.md:78, 123 | SOFT | source to check | 1950 and 1980 middle rates, 1960 rates and the Colorado extract are from memory (flagged); 1950 23.66% and 1960 26%/91% look right on reconstruction | Check against the named schedules before production, as the plan says |
| docs/courses/economics/s04.md:192 | SOFT | check set | Tennessee not yet compared (frame asks each unit plan to compare it) | Compare when the 2024 PDF is read by hand |

Counts: 4 FIRM, 6 SOFT.

For the layer above: none. (plan.py check prints a note, unit 4 rule 2, wh2-great-depression last used grade 10; the scope's readiness table already settles it as a retrieval row because US History II unit 3 uses it the same year. No change needed.)
For the layers below: s03.md (another unit) shows day 27's days.csv note with an added "Last ten minutes: unit 4's readiness check on wh2-great-depression" sentence and plans that 10-minute slot on day 27 (s03.md lines 161, 169, 214); days.csv day 27 holds no such slot, so s03's day 27 should give those ten minutes back to its response. Section plan u04: one-ask exits; time day 32.

Checked:
- Day span 28 to 34, sections 4.1 (28 to 30) and 4.2 (31 to 34), kinds, goals, codes per day, assess days 33 and 34 against days.csv and scope.
- Retrieval days 28 (ss8-public-budget, targeted support day 30) and 29 (wh2-great-depression); handoffs and progression rows.
- Compelling question, supporting questions, closing claim; tax fairness and policy cases with more than one backed view; frame check-set add (externalities on the graph, day 30); no family disclosure.
- Assessment items 1 to 10 and exits 28 to 32: one code each, new cases, keys recomputed (items 8, 9, 10; exits 31, 32).
- Facts: Sherman and Clayton Acts, 16th Amendment 1913, Rev. Proc. 2024-40 and 2025-32, FY2024 funding shares, historical marginal rates, Census table shares sum to 100.
- Minutes: days 33 and 34.
- unitplan.py check economics.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Field 4: invented day 27 readiness check replaced with a retrieval-only statement.
2. Field 3 handoffs and the day 29 retrieval row no longer rest on that check.
3. Day list, day 28 note: "day 29" corrected to "day 30" as in days.csv.
4. Assessment table: items 7 to 10 owner corrected to section 4.2.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:economics:4": {"docs/courses/economics/s04.md": "15a52feaeaab2097"}} -->
