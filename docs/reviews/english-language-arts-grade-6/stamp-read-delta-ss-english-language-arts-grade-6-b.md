STATUS: PASS
Line: delta ss:english-language-arts-grade-6
RIPPLE: yes (small: math dates on day 140 and the two-page typing wording; see "For the lower layers")

What changed: one sentence on day 65 in the text table of scope-and-sequence.md, and 32 rows of days.csv. The rows are grade 5 row ids in place of grade 4 ids, unit 1 notes brought into line with the written days 19 to 29 and 32, the day 65 evidence paragraph, unit 5 codes cut to literary ones, unit 6 codes cut to informational ones, and the math dates on day 140. No goal, kind, skill, assess value or day count changed. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| data/plans/english-language-arts-grade-6/days.csv, day 140 note | SOFT | The note now says "before math unit 8, about days 143 to 158". That agrees with frame.md line 194, but scope-and-sequence.md, Unit 6, says "Math data displays starts day 142", and the math grade 6 days.csv and scope put unit 8 on days 142 to 157 (day 158 is a math check). The old note was right. "About" covers one day and day 140 comes before either date, so nothing runs differently. | Old: "about days 143 to 158". New: "days 142 to 157". Change frame.md line 194 the same way first (see below). |
| days.csv, days 25 and 26 notes | SOFT | "Two-page" was dropped from both notes. The scope table still says "two-page keyboarding on 25 to 26", the day 11 note still says "Two-page typing retrieval on days 25 to 26", and the frame revisits the two-page target in unit 1 as unscored retrieval. The retrieves column still holds e5-writing-process, so the retrieval is placed but no longer named. | Day 25, old: "Begin the clean copy, typed or by hand, continued day 26;". New: "Begin the clean copy, about two pages, typed (unscored two-page retrieval) or by hand, continued day 26;". |
| days.csv, days 21, 29 and 32 notes | SOFT | The scope says four slots in two weeks reach 7, 8, 7 and 8 pupils. Day 21 now hears 6, and days 29 and 32 replace the rotation with card rereads. The minutes fit on each day, but the scope does not state the exception. | Scope, "The working period", after "This reaches all 30 pupils once, while the rest read and log." add: "On days 21, 29 and 32 private card rereads take the slot, as the CSV names." |
| days.csv, days 35 and 36 notes (unchanged rows) | SOFT | Day 28 sends six card readers to each of days 35 and 36. Days 29 and 32 now say those rereads replace the rotation, but 35 and 36 still name 8 and 7 conferences. Both together would take 19.5 and 18 minutes of a 15-minute slot. The day 35 and 36 pages already do it right (rereads and owed turns only). | Give days 35 and 36 the same sentence as days 29 and 32 when those rows are next edited. |

Counts: 0 FIRM, 4 SOFT.

For the layer above: frame.md line 194 says math unit 8 is "about days 143 to 158"; the math plan has days 142 to 157.

For the lower layers:
- s06.md, day 140 row, repeats "about days 143 to 158".
- s03.md and u03-1.md line 104 already carry the day 65 paragraph (Denver, 1991 to 2020 September average beside a September 24 forecast). Nothing to change there.
- s01.md line 77 still calls day 25 "two-page keyboarding retrieval".

Checked:
- All 32 old and new rows, compared column by column.
- Every new grade 5 id is in the scope's prerequisite table.
- Day 19 reads chapter 15 (1,628 words, about 11 minutes at 150 a minute); day 20 now reads all of chapter 16. The scope's eleven first-reading days still cover chapters 5 to 16.
- Day 20 page: 1,634 words read silently in 15 minutes, the last two paragraphs aloud.
- Day 21: 6 x 90 seconds = 9, plus 3 and 3 = 15 minutes. Drafts read: 12 on day 21 and 18 on day 22 = 30.
- Day 25: 8 x 90 seconds = 12 minutes, minutes 4 to 15.
- Day 26: 3 + 10.5 + 1.5 = 15 minutes of writing conferences, then 15 minutes of reading classmates' stories.
- Day 27 page: 30 language sheets at 32 seconds = 16 minutes inside a 17-minute block.
- Days 29 and 32: 6 x 75 seconds = 7.5 minutes; day 29 adds five stories at 80 seconds, about 14 minutes in all.
- Card readers: 6 on day 28, then 6 on each of days 29, 32, 35 and 36 = 30.
- Day 65 matches the frame's unit 3 text row and s03.md, and is one paragraph inside main work.
- Codes: unit 5 texts are all literary and days 137 to 141 and 145 are informational, so the cuts are right. RI.6.10, RI.6.1, W.6.9a and W.6.9b still have other days. No check day's codes changed.
- Notes and codes of all 32 rows match the unit plan rows word for word.

Not checked: the quality of the unit 1 pages, the page key answers, and unit 3 days, which are not written.

Fixed and re-checked: none. No file but this report was written.

<!-- read-hashes {"ss:english-language-arts-grade-6": {"data/plans/english-language-arts-grade-6/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "04a062c0c3f85279", "docs/courses/english-language-arts-grade-6/scope-and-sequence.md": "8bd1663dcbc462d4"}} -->
<!-- read-kind delta -->
