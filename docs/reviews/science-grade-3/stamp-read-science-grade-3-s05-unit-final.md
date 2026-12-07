STATUS: PASS
Line: unit science-grade-3 05 (trusted final read)

Read cold: docs/courses/science-grade-3/s05.md in full, against the frame (unit 5 row, seams, models, course-level check 3, cross-subject), the scope and sequence (unit 5 section, earlier-grade rows, checks, materials, shorter path), days.csv days 81 to 98, and progression rows s3-fossils and s3-environment-change-solution with one hop to sk-reduce-impact and s2-fast-slow-events. As found, the storyline (Svalbard fossil forest, Wadi Al-Hitan, layers, then one-change-at-a-time cases with unit 2 criteria), the day 81 readiness and day 83 support, the minutes on every teaching and check day, the item keys' arithmetic and the sources were sound. It failed on four FIRMs. Day 97 filled all 45 minutes with response and a unit 6 retrieval, and its field 4 row said "no readiness check", but the frame, scope and days.csv put the unit 6 readiness on sk-forecast-severe in day 97's last ten minutes. The generated day list row 97 was stale. The scoring components for products F and S, declared to score the day 95 and 96 fresh work, named only the practice cases' specifics (a former lake, all fish; water loss, side pool, path). All four are fixed in s05.md, and the verdict after fixes is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:53 | FIRM | contradicts layer above | Field 4 row 97: "unit 6 retrieves same-year log and criteria, no readiness check", with a three-minute retrieval on day 97; frame, scope and days.csv day 97 give unit 6 readiness on sk-forecast-severe in the last ten minutes | Row now names the day 97 readiness (unit 6 plan, field 4) and the unit 6 retrievals on days 98 and 109; no unit 5 retrieval on day 97 |
| s05.md:143 | FIRM | minutes | Day 97 response used 5 + 24 + 10 + 3 + 3 = 45 minutes, leaving none for the ten-minute readiness check days.csv places there | First 35 minutes: 5 return + 20 (four five-minute groups) + 7 transfer + 3 cleanup = 35; last ten minutes unit 6 readiness |
| s05.md:184 | FIRM | data mismatch | Generated day list row 97 note was stale against days.csv | Note replaced by hand with the days.csv text (plan.py tables would also rewrite s03) |
| s05.md:73 | FIRM | wrong key | Product F components "score the day 95 fresh case" but name "a former lake", "the whole region was lake", "all fish"; the day 95 case is freshwater shells and land tracks (nearby water and land), an extinct shell form | Components now name each case's evidence (lake for F; nearby water and land, track not body length, all shellfish for day 95) |
| s05.md:79 | FIRM | wrong key | Product S components "score the day 96 fresh case" but name water loss, frogs, side pool and path; the day 96 case is a cold spell, flowering, pollinator visits, low cover and height limit | Components now name each case's evidence (water loss / cold and flowering; side pool / low cover; path / height) |
| s05.md:73 | SOFT | spelling | "centimetres", "80-centimetre" (not US spelling) in the Meets sample | Fixed in the line already edited: "centimeters", "80-centimeter" |
| s05.md:75 | SOFT | minutes | Day 93 budget (5 + 8 + 29 + 3) names no exit minutes, though days.csv gives day 93 an exit (s05-X93) | Name the exit's minutes inside the 29 |
| s05.md:147 | SOFT | cost | $25 is at the frame's "under about 25 dollars" ceiling and well above the scope's planning allocation (zero beyond printing) | Trim contingency or say why |
| s05.md:79 | SOFT | item | Day 96 change is a cold spell, a short weather event, rather than a lasting environmental change; it serves 3-LS4-4 but leans toward unit 6's content | Consider a lasting change (for example, a pond drained or shaded) |

Counts: 5 FIRM, 4 SOFT.

For the layer above: none
For the layers below: s03.md day list row 58 is stale against days.csv (unit 4 readiness), for s03's own read. Section plans not opened.

Checked:
- Day span 82 to 97, sections, kinds, goals, codes, assessed days 95 and 96, respond day 97, weather days, day 86 candidate, against frame, scope and days.csv
- Readiness day 81 (sk-reduce-impact), support day 83, retrievals 82 and 87; the day 97 handoff to unit 6
- Storyline and model revisions (82, 85, 87 to 91, consensus 93), nature of science, one change at a time, the five kinds of change
- Every exit and assessment item: one ask, new case, key arithmetic (goal counts, tokens, heights), error letters
- Minutes for every day including shorter routes (all 45)
- Facts: Svalbard Devonian forest near the equator, Wadi Al-Hitan whales, Big Stump (12 feet across, 38 feet around), fish ladder, stream shade
- Safety (weather log; no collecting or hammering) and sensitivity (deep time stated plainly)
- unitplan.py check

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:
1. Field 4 row 97 now points to the day 97 unit 6 readiness and the unit 6 retrievals.
2. Response allocation: day 97 response fits the first 35 minutes; last ten given to unit 6 readiness.
3. Day list row 97 note set to the days.csv text.
4. Product F components carry both the F and day 95 case evidence; "centimetres" to "centimeters".
5. Product S components carry both the S and day 96 case evidence.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-3:5": {"docs/courses/science-grade-3/s05.md": "f628d5c8996e3111"}} -->
