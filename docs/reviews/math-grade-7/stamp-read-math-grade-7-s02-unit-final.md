STATUS: PASS
Line: unit math-grade-7 02 (trusted final read)

Read docs/courses/math-grade-7/s02.md in full, cold, against the frame (unit 2 row, seams, models, science 7 lean), the scope and sequence (unit 2, prerequisites, checks, focus), days.csv rows 13 to 33, and progression rows m7-proportional-tables, m7-proportional-equations and m7-proportional-graphs with their assumes, plus the shared context. Every key, exit and error example is arithmetically correct. The table, equation and graph sequence and the science bridge on day 24 match the layers above. As found, the read failed on three FIRMs:
- The mid-unit and end-of-unit items were produced and revised inside teaching days 19, 20, 25 and 27 to 31. That displaced the 45 taught-and-practiced major minutes days.csv gives those days, and left the 40-minute assessment sittings unscored.
- A scored 7.G.A.1 item (G) sat in the day 32 window, whose codes are 7.RP.A.2 only.
- Two lines said section 2.1 runs throughout and completes 7.RP.A.2a to d, which contradicts the plan's own section list and days.csv.
All three are fixed in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:56, 65, 224-237, 26 | FIRM | contradicts days.csv | M1 to M3 (24 minutes on day 19, revised 8 on day 20) and E1 to E4 (36 minutes on days 28 to 30, revised 10 on day 31) were made in the teaching cores. Those cores are days.csv's "45 of 50 minutes ... taught and practiced". The 40-minute sittings on days 21 and 32 were unscored practice. | M1 to M3 are now made in day 21's 40 minutes (18 + 14 + 8) and E1 to E4 in day 32's 40 minutes (10 + 12 + 8 + 10), both scored after class. The cores of days 19, 20 and 27 to 31 are restored to teaching. Marking and Focus are recomputed: 762 of 850 teaching minutes, 89.6 percent (done). |
| s02.md:75 (old) | FIRM | contradicts days.csv | Item G scored 7.G.A.1 inside the day 32 window, whose codes are 7.RP.A.2 and a to d. It was made on day 25 and revised on day 27, inside teaching cores. | Removed G, its scoring and its sample. Day 25 and day 27 cores restored (done). |
| s02.md:7, 28, 61-74 | FIRM | self-contradiction; contradicts days.csv | "Field U6 retains the recorded section 2.1 throughout", "Section 2.1 completes 7.RP.A.2a to d" and every owner "section 2.1", while line 5 and days.csv give sections 2.1 to 2.5. | Deleted the line 7 sentence, changed line 28 to "This unit completes", and set owners to 2.2, 2.1, 2.1, 2.5, 2.4, 2.4, 2.2 and 2.4 (done). |
| s02.md:26 | SOFT | accounting | The scope records 765 for unit 2. The plan's day 25 exit spends 3 minutes on geometry, giving 762. | An exit on rates only would restore 765. Owner's taste. |
| s02.md:189 | SOFT | exit | The day 13 exit uses "unit rates" on the informal first day. That is grade 6 language, but it is heavy for a hook day. | Optional: ask "meters each second". |
| s02.md:199 | SOFT | exit | The day 31 exit is long (two parts with several sub-asks). | Trim part (a) to the fit decision. |
| s02.md:130 | SOFT | response groups | Groups I and J (scale errors) now come only from the day 25 exit, not from the assessment record. | Optional: drop "I and J reconstructs scale drawings" from day 33. |
| s02.md:42-44 | SOFT | layout | The "Earlier rows" lead-in has an empty generated table. | None needed if the facts view renders it. |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none required. Optional: the scope's unit 2 numerator (765) is 3 minutes above what the plan's day 25 exit leaves (762); either keep that exit on rates only or record 762.
For the layers below: no section or day files exist yet. When they are written, days 21 and 32 are fresh scored sittings, and no assessment is produced on teaching days.

Checked:
- Days 13 to 33, sections 2.1 to 2.5, kinds (9 U, 2 F, 6 A, 2 check, 2 respond) and codes against days.csv.
- Retrieval rows and days against the scope (m6-ratio-language, m6-equivalent-ratios and m6-unit-rate on day 13; m6-dependent-variables on day 17; m6-four-quadrants on day 26).
- MP2 on day 14 and MP4 on days 24 and 31. The science bridge on day 24 uses supplied data. The 10-minute extension across different units sits inside day 30.
- Minutes add to 50 on every day. The focus arithmetic is correct.
- All arithmetic: M1 to M3, E1 to E4, exits 13 to 33, the error register and retrieval keys.
- Item timing is assessed only after teaching (tables on days 13 to 16, equations on 17 and 18, graphs on 26 to 29).
- Paper path, no calculator demand, water data supplied (no survey).
- unitplan.py check.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s02.md field 5, U6 days 19 to 32, U3 days 21 and 32, U10, closing claim, Focus and Marking: the assessments moved into the day 21 and day 32 sittings, and the teaching cores were restored.
2. s02.md field 5: the 7.G.A.1 item G and its scoring and sample removed.
3. s02.md lines 7 and 28 and the owner column: the false "section 2.1 throughout" claims corrected.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-7:2": {"docs/courses/math-grade-7/s02.md": "13f4aae3feb324b5"}} -->
