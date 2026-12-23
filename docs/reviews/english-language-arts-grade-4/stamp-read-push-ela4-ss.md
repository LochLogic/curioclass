STATUS: PASS
RIPPLE: yes. s04.md line 60 (field on teaching-day budgets) still describes the old skills block (ten word, five grammar, fifteen rereading, or twenty independent reading) for teaching days; days.csv and the frame's skills engine differ. s04.md is outside this read's edit list.
Nodes read: scope and sequence, english-language-arts-grade-4

Read in full against the frame's skills block and grade 4 ELA progression rows, days.csv (160 rows), source-map.csv, calendar.csv, the assessment tables and headers of s01 to s04, and the course check pages d078 to d080 and d157 to d160. As found, two hard faults: the text placements column had gone stale against days.csv, and the daily rhythm described a skills block the frame replaced. Both are fixed.

| file:line or item | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| scope-and-sequence.md:84 to 102, "Reads" days | FIRM | Thirteen rows' placement days contradicted days.csv (g4-u1-01, 02, 03, 05, 06, 07, 08, 09; g4-u2-01, 03, 04; g4-u3-01, 05). Example: g4-u1-01 listed 1 to 17; 29 to 33; 35; 37 to 38, days.csv reads it on 1 to 38; 60; 63. | Column rewritten from the days.csv "Reads:" notes. |
| scope-and-sequence.md:56 and :250 | FIRM | Described the old block (Monday, Wednesday and Friday 20 minutes independent reading; Tuesday and Thursday 5 grammar plus 15 rereading; 50/30/10/60 weekly split). The frame's skills engine and days.csv run warm-up, teaching, practice by need and an exit. | Reworded to the engine and pointed to the day rows for minutes. Shorter path keeps the whole block, still 150 minutes a week. |
| scope-and-sequence.md:139 | SOFT | "Within the 15-minute block" no longer names a part. | Now "within the block's practice minutes". |
| scope-and-sequence.md, fold table, day 32 | SOFT | Called unassessed, while days.csv marks day 32 "observe". No mid, end or course check sits there. | Not changed. Lead may note the observation. |
| scope-and-sequence.md, course text record | SOFT | The reserved check companions (such as g4-u1-lt, g4-u2-p74, g4-c1 and g4-c2 texts) are not listed in the record that calls itself the course record. | Not changed. One line pointing to ela-texts.csv would do. |

Counts: 2 FIRM, 3 SOFT.
CSV changes for the lead: none from this layer (one from section 1.4).
Fixed and re-checked: 1 placements (script compare now shows zero differences), 2 rhythm and shorter path (compared with days.csv minutes for all days that list them), 3 the block wording.
Checked / not checked: every grade 4 standard and lettered part has teaching days and at least one assessed day; every assessed day's codes in s01 to s04 match days.csv both ways; section ranges, unit day counts, check days, discussion and probe days, merges and cuts, calendar claims; course check days 78 to 80 and 157 to 160 match their pages in texts, minutes and records reused. Not checked: text rights, web sources, whether days.csv check_min being blank on 159 and 160 is intended.

<!-- read-hashes {"ss:english-language-arts-grade-4": {"data/plans/english-language-arts-grade-4/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "3e6885a3edec4b31", "docs/courses/english-language-arts-grade-4/scope-and-sequence.md": "261b44d4549f085c"}} -->
