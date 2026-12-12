STATUS: FAIL
Line: unit health-grades-9-to-12 2

This was a cold read of docs/courses/health-grades-9-to-12/s02.md in full, with the facts filled in from the data (plan_facts.py). I checked it against the frame (the unit 2 row, seams, the influence-check model, the PE and SEL cross-subject rows, the mid-course and end-of-course checks), the scope and sequence (unit 2, response time, the goal thread) and days.csv days 5 to 8. I also checked the progression row g9-phw-factors-and-behavior, with one hop to g8-phw-factors-shape-health. The day list matches days.csv word for word. The kinds, codes, behavior outcomes (HBO6 and HBO7), the five-level case, the card withdrawal on day 7, the self-checks on days 7 and 8 and the return of marked sheets on day 10 all agree with the layers above. All ten check items are new and teacher-judged, with look-fors and two sample answers. They cover every part of the three codes, with one facts-in-use item per fact (F1 item 8, F2 item 9, F3 item 2) and a valuing item scored on its reason. The day 8 sitting adds up to 45 minutes. Two FIRMs were found, both about minutes. Day 5 gave 5 minutes to both the survey opening and the retrieval task, but days.csv sets the retrieval alone at 5 minutes. Day 6 had no minutes for the 5-minute unit 1 re-try that days.csv (day 4 note) and the scope's response-time rule place on the next unit's second day. Both are fixed in s02.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:155 | FIRM | minutes | Day 5 gives "5 survey and retrieval", but days.csv day 5 sets the retrieval task alone at 5 minutes, and the survey opening needs time of its own. That puts at least 5 + 5 = 10 minutes into a 5-minute slot. | "5 survey opening, 5 retrieval, 10 teacher model, 15 guided links and fact practice, 10 individual (5 + 5 + 10 + 15 + 10 = 45)" |
| s02.md:156 | FIRM | minutes, response | Day 6 (10 + 3 + 5 + 17 + 10 = 45) leaves no time for unit 1's 5-minute re-try on the returned sheets. That re-try is required on the next unit's second day (days.csv day 4 note; scope "Response time"), and s01.md field 7 also places it here. | "10 private goal slot, 5 unit 1 re-try on the returned sheets, 3 Sam's options, 5 model, 14 pair sort and feedback, 8 individual (10 + 5 + 3 + 5 + 14 + 8 = 45)" |
| s02.md:60 | SOFT | error letter | Item 3's miss ("Feeling better afterward is the support") calls a benefit a support. It is filed under B, whose text describes the reverse ("Calls free access a benefit of moving"). | Reword B as "Swaps an enabler and a result", or add a letter for a benefit called a support. |
| s02.md:65 | SOFT | code tag | Item 8 tests the limits of the survey figure (F1) but is coded .6 (factors at many levels). | Tag it as the F1 facts-in-use item under .7 or as unit fact only. |
| s02.md:138 | SOFT | exit wording | In E6 it is unclear which option the school lunch slot belongs to, so the "help and block by level for each" is hard to read. | "Lee could instead chat with a mentor in a school lunch slot, but a friend wants that time." |
| s02.md:30 | SOFT | returns | "17 day 61 (advocacy)" is not among the scope's returns for the five-level map (units 3, 7, 13 and 15), and day 61 does not retrieve the row. | Drop it, or keep it as "levels used again in unit 17". |
| s02.md:13 | SOFT | source date | F2 is cited "(CDC, 2025)", the date of the CDC page. The guidance is the 2018 second edition, which field 10 explains. | "(Physical Activity Guidelines, 2018, CDC page 2025)". |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: the day 5 and day 6 day pages should use the corrected minutes. Day 6 holds the unit 1 re-try (5 minutes, outside the goal slot) inside the unit's 35 minutes. Unit 3's day 10 must hold this unit's 5-minute re-try.

Checked:
- Day list against days.csv, word for word, and the header counts
- Codes per day, kinds, the check day, the retrieval rows (day 5 levels; day 6 goal slot as practice of unit 16's codes), and that there is no readiness check
- The influence-check steps and frames; card modeled on day 5, held on days 6 and 7, withdrawn on day 7; no card on day 8
- Course-level sampling (day 35: S1.12.6, S1.12.7; day 79: S1.12.7) and the SEL and PE handoffs
- The ten check items and exits E5 to E7: new cases, one owner, look-fors, samples, error letters, verbs matching the goal map
- Time arithmetic for days 5 to 8 and the sitting (4 + 9 + 6 + 9 + 6 + 4 + 2 + 5 = 45)
- Facts F1 to F3 against the YRBS 2025 page and the federal activity guidelines (from memory; no web search)
- The APPROACH.md fields: HBO6 and HBO7, three objectives, skill steps, dated facts, situations, 9 words, the assumptions note, disclosure steps, the family note in two languages, sources
- unitplan.py check before and after the fixes

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s02.md U6 day 5 row: the survey opening (5) and the retrieval (5) are now timed separately, and guided practice goes from 20 to 15 minutes; the row adds up to 45.
2. s02.md U6 day 6 row: added the 5-minute unit 1 re-try on the returned sheets; pair sort goes from 17 to 14 and the individual exit from 10 to 8; the row adds up to 45.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-9-to-12:2": {"docs/courses/health-grades-9-to-12/s02.md": "aa7dd15dfbb04c46"}} -->
