STATUS: PASS
Line: ss social-studies-grade-2 (trusted final read)

I read the whole of docs/courses/social-studies-grade-2/scope-and-sequence.md and the scope columns of all 96 rows of data/plans/social-studies-grade-2/days.csv. I checked them against the frame, the frames.csv and course-list.csv rows, the 18 grade 2 progression rows, the excluded list, DEFAULTS.md, the lens and the cited MA and C3 codes. Unit count, order, names, day spans, check and respond days, school days, weeks and pins all agree. Every owned row is taught and then assessed, and the `assumes` and model orders hold. Facts and sensitivity controls are right. The read found 8 FIRM faults. Seven were places where the scope and days.csv contradicted each other: which days are a readiness check, which evidence each end-of-unit assessment scores, and another course's check week. The eighth was a missing unit 5 first-day retrieval that the frame requires. All 8 are fixed in the scope's home, and the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:27 | FIRM | scope and days.csv contradict | "No unit holds a readiness check", but days.csv day 1 has assess `readiness` (the start-of-year check, lead rule in sequence.py) | Now: no unit after unit 1 holds one; day 1 alone carries the start-of-year readiness check in its last ten minutes, after the hook; each unit opens with a retrieval task inside its first day |
| days.csv day 58 | FIRM | frame not carried | The frame says a unit that assumes a grade 1 row opens with a retrieval task inside its first day. Unit 5 (ss2-nation-of-immigrants assumes ss1-citizens and ss1-united-diverse) has none on day 58; it first comes on day 63. This also made scope line 28 false | Day 58 note now opens with "Retrieval task: grade 1's citizens and united-and-diverse (ss1-citizens, ss1-united-diverse), used again on day 63." |
| scope-and-sequence.md:75 | FIRM | scope and days.csv contradict | The unit 2 assessment was said to use observation of days 17 to 27, including the two changes. Day 28 says first placements (days 18 to 20) are practice, revised records from days 21 to 27 are scored, and change is scored from an unseen Change Pair B at the sitting | Now: change at two dates comes from an unseen pair of sources at the sitting, with the revised location records of days 21 to 27 (days 18 to 20 are practice) |
| scope-and-sequence.md:102 | FIRM | scope and days.csv contradict | Disaster evidence was "observation of days 33 to 36". Day 44 scores only the revised explanations from days 35 and 36 | Now names the revised explanations of days 35 and 36, with days 33 and 34 as practice |
| scope-and-sequence.md:128 | FIRM | scope and days.csv contradict | "Day 55's written answer scored". Days 55 and 56 say day 55 is practice and day 54's revised comparison is scored | Now: day 54's revised comparison of two countries is scored; day 55 is practice with feedback |
| scope-and-sequence.md:177 | FIRM | scope and days.csv contradict | "Observation of the interviews (days 73 to 76) and of days 77 and 78". Day 80 says days 73, 74, 77 and 78 are practice; day 75 interviews and day 79 revisions are scored | Now names the day 75 interviews and day 79 revised records, with days 73, 74, 77 and 78 as practice |
| scope-and-sequence.md:201 | FIRM | scope and days.csv contradict | "Source choices of days 84 to 87 scored". Days 84 and 92 say day 84 is practice and days 85 to 87 are scored after day 89 revision | Now: days 85 to 87, after day 89's revision (day 84 practice) |
| scope-and-sequence.md:220 | FIRM | wrong fact, contradicts the frame | The stagger line says science's grade 2 check falls in "17 and 28". `frame.py calendar` and the frame give science weeks 20 and 28 | "science 20 and 28" |
| scope-and-sequence.md:141; days.csv day 61 | SOFT | precision | The frame's unit 5 control names the Cherokee Nation and the United Keetoowah Band in Oklahoma and the Eastern Band; the scope and day 61 name only the Cherokee Nation and the Eastern Band (matching the progression row) | Accepted; could add the United Keetoowah Band |
| scope-and-sequence.md:54 | SOFT | precision | "With the maps made on days 13 and 14": day 15 scores day 14's revised map; day 13's drafts are practice | Accepted |
| scope-and-sequence.md:5; days.csv day 46 | SOFT | precision | The pin is said to be "in scripts/frame.py"; it is stored in course-list.csv `pins` (46:68) and read by frame.py | Accepted |
| scope-and-sequence.md:118; days.csv day 52 | SOFT | wording | D2.Eco.14's services part (the row's translator example) is taught only implicitly ("skills") at scope level; unit plan s04 teaches it on day 52 and scores it on day 56 | Accepted |
| days.csv day 70 | SOFT | wording | The assessment goal says chosen and forced moves are identified "on two practice cards" | Accepted |

Counts: 8 FIRM, 5 SOFT.

For the layer above: none

For the layers below:
- s05.md: add the day 58 retrieval task (ss1-citizens, ss1-united-diverse) that days.csv now carries; the unit plan says the retrieval comes on day 63 only.

Checked:
- Units: 7 in the frame's order and names. Day spans 1-16 (16), 17-29 (13), 30-45 (16), 48-57 (10), 58-71 (14), 72-81 (10), 82-93 (12): 91 unit days. Check days 46, 94 and 95, and respond days 47 and 96: 96 days in all, matching frames.csv (7 units, 96 days, 30 to 40 minutes, 3 a week, 31 weeks).
- Days are numbered 1 to 96 with no gaps; stretch and unit values match; kinds and assess values are valid. sequence.py check gives 0 failures before and after the edits.
- school_day matches calendar.csv for every unit and check. Day 46 is on school day 68 (pin 46:68, week 14, school days 66 to 70) and day 47 on school day 70. Check 2 is on school days 152 to 155 (week 31). Unit week ranges in the scope headings agree. Before the pin, 47 days over 14 weeks (about 3.4 a week); after it, 49 days over 17 weeks (about 2.9).
- frame.py calendar for grade 2: social studies weeks 14 and 31; ELA 15, 16 and 32; math 18, 19 and 29; science 20 and 28. No week is shared.
- All 18 grade 2 rows are placed, taught before the day that assesses them, and assessed on an `end` day. MA.2.T5.4 to MA.2.T5.9 are excluded to grade 1 and are not claimed. Every code in days.csv exists in ma-hss-2018.txt or c3-indicators.txt; no `~` codes.
- Model and `assumes` order: map-scale (day 4) comes before projections (day 9); sourcing (days 6 to 8) before claim-sources (day 26) and two-accounts (day 68); region (day 23) before units 3 and 4; cause-effect chain (day 59) and perspective (day 67) before unit 6.
- Informed action falls on days 34 to 36 and 42 (school days 54 and 63, about two weeks apart). It is the class's choice, checked against published advice.
- Facts: Mercator (local shapes kept, Greenland looks as large as Africa); Peters keeps area; Africa has more than 50 countries; five oceans; Cherokee removal in the 1830s, with the Cherokee Nation in Oklahoma and the Eastern Band in North Carolina; Angel Island detentions of weeks to months, up to two years for some, under the exclusion law.
- Controls match the frame and rows: no role play or simulation of capture, removal or flight; no family story asked; no question on immigration status; any trusted adult may be interviewed; disasters told calmly; no brands named; disputed borders not taught; Ghana, Canada and Mexico left off the menu; a paper path with one shared device.
- Gate: 0 new failing lines against the stored baseline.

Not checked: unit plans, section plans, days, items.

The read found 8 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md:27: the readiness paragraph now names day 1's start-of-year readiness check.
2. days.csv day 58 note: the unit 5 first-day retrieval task is added.
3. scope-and-sequence.md:75: the unit 2 assessment evidence matches day 28.
4. scope-and-sequence.md:102: the unit 3 disaster evidence matches day 44.
5. scope-and-sequence.md:128: the unit 4 scored evidence matches days 55 and 56.
6. scope-and-sequence.md:177: the unit 6 scored evidence matches day 80.
7. scope-and-sequence.md:201: the unit 7 source choices are days 85 to 87, matching day 92.
8. scope-and-sequence.md:220: science's check weeks are now 20 and 28.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:social-studies-grade-2": {"docs/courses/social-studies-grade-2/scope-and-sequence.md": "d5f7dd989c8a1805", "data/plans/social-studies-grade-2/days.csv": "71fc56b0824a21fd"}} -->
