STATUS: PASS
Line: ss economics (trusted final read)

I read docs/courses/economics/scope-and-sequence.md in full and all 80 rows of data/plans/economics/days.csv (scope columns only; the file holds no day-layer columns). I judged them against the frame (docs/courses/economics/frame.md, the frames.csv and course-list.csv rows), the 25 owned progression rows (prefix:econ-; nothing is excluded at this grade), the social studies lens, DEFAULTS.md and the named standard codes. Unit count, order, names, day spans, the course-level checks, the totals and the week arithmetic all agree with the frame. Every owned row and code is taught before it is assessed. The read found 5 FIRM faults where the scope's two files contradict each other or the frame: a readiness check placed where the frame and scope set a retrieval task, a targeted-support day named two ways, the day 42 / day 49 placement of D2.Eco.10's money supply part, how the unit 9 products are scored, and a missing family-money flag on the college aid day. All 5 are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 27 | FIRM | contradicts frame and scope | assess = readiness, with the note "Last ten minutes: unit 4's readiness check on wh2-great-depression (last used grade 10)". The frame's seam table and the scope's readiness table (line 17) both make wh2-great-depression a retrieval task (US History II unit 3 used it earlier the same year; days 29, 37 and 47). | assess cleared; note set to "The response time for the end-of-unit assessment, counted once here." |
| days.csv day 28 | FIRM | days.csv contradicts itself and the scope | The note says day 1's results name who gets targeted support "on day 29", but day 30 holds that support (day 30 note; scope line 51 "targeted support at the opening of day 30"). | "on day 29" changed to "on day 30" |
| scope-and-sequence.md:64 | FIRM | scope contradicts days.csv | It says D2.Eco.10's money supply part "is taught on day 49", but day 42's goal already explains money supply changes after the banking-crisis retrieval, as the frame and econ-business-cycles place it. | Changed to "D2.Eco.10's money supply part, met on day 42 after the banking-crisis retrieval, is developed on day 49 and checked on day 50, after unit 6 defines the money supply." |
| scope-and-sequence.md:97 | FIRM | scope contradicts days.csv | It says the day 69, 71 and 76 products are "scored on the same rubric" at day 77. Day 77's note (and days 69, 71 and 76) say those products are practice, fresh items assess them, and only the portfolio record is kept. | Changed to "with fresh items on the saving policies, not repaying, the services matrix and the goal plan (the day 69, 71 and 76 products are practice) and the portfolio record, after feedback on day 75 and revision on day 76, scored on the same rubric." |
| days.csv day 72 | FIRM | sensitivity control missing | Scope line 5 says days where families' money could come up carry a flag in the note. The frame says no student is asked about family income or debt. Day 72 compares college aid offers, which a grade 12 spring student is receiving at that time (frame), and its note had no flag. | Appended "No student is asked about family income or their own aid offers; every offer is made up." |
| days.csv day 43 | SOFT | code precision | Codes list D2.Eco.10.9-12 as if assessed in full, while the note says only the spending and production parts are checked there; the money supply part is checked on day 50. A `~` partial mark would be exact. | none (note already states it) |
| scope-and-sequence.md:27; days.csv days 2-3 | SOFT | reteach size | econ-scarcity-choice and econ-incentives call for a "one-lesson reteach" of ss8-public-budget for students who miss the check. The scope gives two ten-minute stations (days 2 and 3), plus targeted support in units 4, 8 and 9. The frame does not set the reteach size. | none; raised for the layer above |
| days.csv day 15 | SOFT | source credit | The credit is chapter 4 only. Principles of Economics 2e treats price ceilings and floors in chapter 3 (3.4); chapter 4 covers the minimum wage in labor markets. | none |
| days.csv days 47, 55 | SOFT | wording | "chapter 30 and 31", "chapter 29 and 23" | none |

Counts: 5 FIRM, 4 SOFT.

For the layer above:
- The progression rows econ-scarcity-choice and econ-incentives ask for a "one-lesson reteach" of ss8-public-budget. The frame and scope give two ten-minute stations plus later targeted support. An owner should confirm which is meant.
- scripts/sequence.py rule-2 counting (a note, not a failure) treats wh2-great-depression as last used in grade 10 for unit 4. The frame says US History II unit 3 used it earlier the same year. Before the day 27 fix, that wrongly placed readiness check satisfied the counter; after the fix the counter prints "note unit 4 (rule 2): wh2-great-depression (last used grade 10)". The counter does not know about the US History II use. The lead may want to reconcile the counter with the frame.

For the layers below:
- docs/courses/economics/s04.md:33 quotes the old day 27 note and builds unit 4's readiness check on wh2-great-depression on day 27. It should become a retrieval task (days 29, 37, 47), per the frame.
- docs/courses/economics/s03.md:169 and :214 put "unit 4's readiness check 10" into day 27's minutes and quote the old note. They need the same change.
- Unit 4 and unit 8 plans: check that any mention of targeted support on day 29 now says day 30.

Checked:
- Units: 9, in the frame's order and with its names. Days 8+10+9+7+8+7+7+9+11 = 76 in units, plus checks on days 35-36 and 79-80, for 80 in all.
- Day spans: U1 1-8, U2 9-18, U3 19-27, U4 28-34, C 35-36, U5 37-44, U6 45-51, U7 52-58, U8 59-67, U9 68-78, C 79-80.
- Days are numbered 1..80 with no gaps, and school_day = 80 + day throughout.
- Weeks = (sd-1)//5+1 for every unit boundary: 81 is week 17, 115 week 23, 159-160 week 32. This matches 16 weeks, 5 a week, 50 minutes (frames.csv).
- Each unit ends with an assessment day and then a respond day. Kinds are valid. No unit is over 25 days, so there is no mid-unit assessment.
- The frame's unit 7, 8 and 9 day budgets match days 52-58, 59-67 and 68-78. The tax return is day 64, as the frame and econ-earning-income set it.
- The informed action is on days 62-63, with the look back on day 80. School days 142 and 143 are not ELA 12 milestone days.
- All 25 owned rows are placed. Every code is taught before its assessment day. D2.Eco.10's money supply part is taught on day 49 before day 50.
- Readiness checks are on days 1, 18, 44 and 51. Retrieval tasks are on days 9, 19, 28, 29, 37, 47, 59 and 68. These match the frame's seams after the day 27 fix.
- Check-set additions: marginal thinking on day 2, costs on day 22, externalities on day 30, unemployment types on day 38, money creation on day 46, the pay stub on day 60 and college on days 72 and 76. One added day (the tax return) out of the 4 allowed.
- The writing thread days are 5, 16, 30, 49, 62-63, 69, 71 and 75.
- Personal finance area day lists (scope line 7) match the codes on those days.
- Codes exist in ma-hss-2018.txt and c3-indicators.txt (spot-checked T2.11, T6.5, T6.6, PFL.T1.3, PFL.T2.5, PFL.T3.10, D2.Eco.10, D2.Eco.15, D2.Geo.11).
- The 16th Amendment (1913) is correct.
- The Principles of Economics 2e chapter credits match the book's chapter topics, apart from the day 15 note above.
- Safety and sensitivity: made-up offers and brands, no family income or debt questions, the paper path, health content flagged on day 65, both lines of evidence on the minimum wage and trade, and countries never ranked. These match the frame.
- Starting state: sequence.py check economics 0 failures; frame.py check: economics 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 5 FIRM. Fixed in the scope and re-checked:
1. days.csv day 27: readiness assess and the wh2-great-depression readiness sentence removed (now a plain respond day).
2. days.csv day 28: targeted support "day 29" changed to "day 30".
3. days.csv day 72: family-money sensitivity flag added to the note.
4. scope-and-sequence.md line 64: D2.Eco.10 money supply part shown as met on day 42, developed on day 49 and checked on day 50.
5. scope-and-sequence.md line 97: unit 9 practice products now shown as assessed by fresh items, with only the portfolio record kept, matching days.csv day 77.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures, with 1 note (unit 4 rule 2, listed under the layer above). gate: 0 new failing lines (1 new note line, not blocking). Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 5 FIRM, 4 SOFT, all FIRM fixed. Changed: /home/user/curioclass/data/plans/economics/days.csv (days 27, 28 and 72) and /home/user/curioclass/docs/courses/economics/scope-and-sequence.md (lines 64 and 97). sequence.py: 0 failures, with one new rule-2 note on unit 4 (wh2-great-depression). That note appears because day 27's readiness check, which contradicted the frame, was removed; the counter does not know about the US History II use. Gate: 0 new failing lines, 1 new note, not blocking. Unit plans s03.md and s04.md still build on the removed day 27 readiness check and need their own fix.

<!-- read-hashes {"ss:economics": {"docs/courses/economics/scope-and-sequence.md": "531fe304dccd29c6", "data/plans/economics/days.csv": "e286497e551ffe3d"}} -->
