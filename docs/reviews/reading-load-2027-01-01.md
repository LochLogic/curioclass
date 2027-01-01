# Reading load: how many days pass the cap (2027-01-01)

Each course has a daily cap on what one student reads alone. The check in scripts/lesson.py counts the student page and its questions only. This count adds the sheets, cards, slips and exit ticket. It changes nothing and fails nothing. Run it again with `python -X utf8 scripts/reading_load.py`.

## Totals

| | Days | Surely over | Over in hand | Maybe over | Not over |
|---|---|---|---|---|---|
| Math, English, science, social studies | 5,058 | 32 | 495 | 3,372 | 1,654 |
| Other courses | 1,432 | 8 | 81 | 845 | 579 |
| Retired pilot (math-4) | 48 | 1 | 4 | 25 | 22 |
| All | 6,538 | 41 | 580 | 4,242 | 2,255 |

- **Surely over:** what the files show every student reading alone is above the cap (the low number).
- **Over in hand:** the low number plus what every student is newly handed that day but hears read aloud is above the cap. These days are also counted in one of the two columns beside it.
- **Maybe over:** only the high number, everything printed for students that day, is above the cap.
- **Not over:** even the high number fits. These days are safe unless the day uses a text the header does not name.

Four points matter most.

1. Surely over is a strong sign, not proof. The lead opened US History I day 139 and it is a false hit: its sheet says "Read your row", so each student reads one row and not the 471 words counted. Open a day before calling it over. The list also misses days, and this count cannot say how many.
2. Maybe over does not mean likely over. The high number adds every route, repair, shared card and earlier sheet. Most students read a small part of it.
3. Kindergarten to grade 2 has no surely over day, by rule. Any sign that the teacher reads aloud takes that day's print out of the low number. Look at over in hand there.
4. With the present check's count (page and questions only), no day is over. Every surely over day comes from what is added to the page.

Without the reading passages, maybe over falls from 4,242 to 3,923.

## The ten furthest over

| Course | Day | Cap | Low | High |
|---|---|---|---|---|
| english-language-arts-grade-5 | 80 | 350 | 823 | 11646 |
| english-language-arts-grade-5 | 38 | 350 | 576 | 1971 |
| english-language-arts-grade-5 | 137 | 350 | 523 | 3415 |
| career-exploration-grades-6-to-8 | 87 | 400 | 596 | 3421 |
| us-history-i | 139 | 450 | 655 | 1073 |
| science-grade-8 | 78 | 400 | 558 | 834 |
| english-language-arts-grade-4 | 32 | 350 | 478 | 11477 |
| english-language-arts-grade-5 | 157 | 350 | 477 | 2377 |
| career-exploration-grades-6-to-8 | 83 | 400 | 543 | 2022 |
| english-language-arts-grade-4 | 18 | 350 | 472 | 11553 |

English grade 4 has the most, 13 days. The usual cause is an unseen text of about 200 words at the exit, on top of a page with 200 to 290 words.

## By course: math, English, science, social studies

Bold days are surely over. The other days listed are only the highest high numbers.

| Course | Cap | Days | Surely over | Over in hand | Maybe over | Worst five days (low / high) |
|---|---|---|---|---|---|---|
| english-language-arts-grade-4 | 350 | 160 | 13 | 17 | 147 | **day 32 (478 / 11477)**, **day 18 (472 / 11553)**, **day 3 (464 / 9138)**, **day 7 (462 / 9316)**, **day 2 (434 / 11108)** |
| english-language-arts-grade-5 | 350 | 160 | 5 | 14 | 153 | **day 80 (823 / 11646)**, **day 38 (576 / 1971)**, **day 137 (523 / 3415)**, **day 157 (477 / 2377)**, **day 41 (399 / 1368)** |
| science-grade-6 | 400 | 160 | 4 | 15 | 93 | **day 147 (530 / 816)**, **day 155 (461 / 721)**, **day 121 (419 / 512)**, **day 141 (414 / 596)**, day 89 (37 / 1246) |
| math-grade-6 | 400 | 160 | 2 | 7 | 24 | **day 104 (467 / 542)**, **day 129 (432 / 518)**, day 157 (160 / 2444), day 117 (235 / 2255), day 141 (109 / 794) |
| world-geography-and-ancient-civilizations-i | 400 | 160 | 1 | 41 | 122 | **day 130 (455 / 832)**, day 54 (247 / 2096), day 113 (164 / 2049), day 142 (176 / 1999), day 84 (141 / 1990) |
| us-history-i | 450 | 139 | 1 | 37 | 98 | **day 139 (655 / 1073)**, day 71 (30 / 5309), day 88 (219 / 3212), day 76 (155 / 3115), day 68 (102 / 2963) |
| english-language-arts-grade-6 | 400 | 160 | 1 | 27 | 156 | **day 59 (446 / 2766)**, day 71 (209 / 12371), day 68 (332 / 10602), day 37 (267 / 9925), day 38 (44 / 9780) |
| world-history-i | 450 | 137 | 1 | 27 | 102 | **day 108 (459 / 1806)**, day 27 (335 / 3714), day 44 (251 / 3355), day 89 (329 / 3146), day 42 (300 / 2937) |
| social-studies-grade-4 | 350 | 160 | 1 | 21 | 123 | **day 131 (424 / 1327)**, day 83 (234 / 4736), day 120 (116 / 1145), day 16 (109 / 921), day 119 (170 / 853) |
| science-grade-8 | 400 | 160 | 1 | 19 | 80 | **day 78 (558 / 834)**, day 76 (316 / 2059), day 26 (85 / 1590), day 74 (282 / 1423), day 104 (249 / 1292) |
| world-history-ii | 450 | 72 | 1 | 9 | 60 | **day 15 (455 / 1567)**, day 26 (92 / 2598), day 37 (24 / 1664), day 56 (88 / 1621), day 13 (64 / 1521) |
| social-studies-grade-5 | 350 | 160 | 1 | 8 | 88 | **day 13 (378 / 452)**, day 126 (51 / 1086), day 71 (60 / 1004), day 95 (52 / 987), day 63 (124 / 967) |
| math-grade-1 | 100 | 160 | 0 | 37 | 96 | day 126 (0 / 537), day 147 (0 / 432), day 124 (0 / 353), day 127 (0 / 307), day 67 (0 / 304) |
| english-language-arts-grade-1 | 100 | 160 | 0 | 31 | 145 | day 31 (0 / 1318), day 32 (0 / 1104), day 21 (0 / 995), day 30 (0 / 993), day 29 (0 / 934) |
| math-kindergarten | 60 | 160 | 0 | 28 | 135 | day 52 (0 / 434), day 84 (0 / 380), day 59 (0 / 338), day 83 (0 / 334), day 61 (0 / 310) |
| science-grade-7 | 400 | 160 | 0 | 24 | 49 | day 40 (383 / 1144), day 160 (86 / 899), day 68 (112 / 884), day 39 (232 / 868), day 10 (0 / 849) |
| social-studies-grade-3 | 350 | 160 | 0 | 21 | 96 | day 85 (46 / 1037), day 88 (56 / 982), day 23 (50 / 873), day 87 (60 / 857), day 136 (44 / 854) |
| math-grade-2 | 150 | 160 | 0 | 17 | 71 | day 57 (0 / 813), day 160 (0 / 599), day 144 (0 / 563), day 145 (0 / 561), day 90 (0 / 557) |
| science-grade-3 | 350 | 120 | 0 | 13 | 97 | day 29 (293 / 1101), day 78 (126 / 971), day 54 (99 / 874), day 83 (143 / 832), day 118 (315 / 769) |
| social-studies-grade-2 | 150 | 96 | 0 | 11 | 95 | day 84 (0 / 8272), day 70 (0 / 2057), day 62 (0 / 1935), day 54 (0 / 1925), day 69 (0 / 1914) |
| english-language-arts-grade-2 | 150 | 160 | 0 | 10 | 155 | day 37 (0 / 4431), day 33 (0 / 3439), day 32 (0 / 3158), day 31 (0 / 3097), day 30 (0 / 3094) |
| world-geography-and-ancient-civilizations-ii | 400 | 86 | 0 | 9 | 57 | day 51 (0 / 2455), day 25 (8 / 2345), day 62 (10 / 2333), day 86 (175 / 1641), day 35 (101 / 1575) |
| civics-government-and-civic-life | 400 | 99 | 0 | 8 | 40 | day 76 (16 / 1733), day 63 (75 / 1416), day 92 (24 / 1405), day 91 (14 / 1390), day 87 (49 / 1385) |
| english-language-arts-grade-3 | 350 | 160 | 0 | 8 | 155 | day 109 (121 / 16199), day 104 (118 / 15757), day 102 (150 / 15721), day 101 (76 / 15601), day 103 (142 / 15414) |
| english-language-arts-kindergarten | 60 | 160 | 0 | 7 | 136 | day 31 (0 / 968), day 100 (0 / 844), day 83 (0 / 821), day 96 (0 / 784), day 101 (0 / 766) |
| science-kindergarten | 60 | 64 | 0 | 5 | 59 | day 17 (0 / 1689), day 25 (0 / 1487), day 19 (0 / 1232), day 28 (0 / 1201), day 15 (0 / 1195) |
| social-studies-grade-1 | 100 | 96 | 0 | 5 | 96 | day 49 (0 / 1962), day 60 (0 / 1920), day 23 (0 / 1742), day 15 (0 / 1739), day 67 (0 / 1736) |
| math-grade-4 | 350 | 160 | 0 | 4 | 34 | day 95 (73 / 1117), day 127 (69 / 1111), day 149 (74 / 1035), day 154 (72 / 982), day 156 (67 / 887) |
| chemistry | 450 | 41 | 0 | 2 | 29 | day 41 (0 / 1541), day 37 (127 / 1245), day 29 (151 / 1240), day 24 (0 / 1153), day 31 (84 / 1044) |
| science-grade-2 | 150 | 76 | 0 | 2 | 69 | day 52 (0 / 1956), day 56 (0 / 1923), day 49 (0 / 1592), day 48 (0 / 1488), day 50 (0 / 1352) |
| science-grade-4 | 350 | 120 | 0 | 2 | 56 | day 38 (126 / 1131), day 93 (135 / 1098), day 84 (182 / 1080), day 91 (164 / 1018), day 117 (134 / 927) |
| science-grade-5 | 350 | 120 | 0 | 2 | 59 | day 61 (0 / 863), day 113 (164 / 837), day 110 (179 / 833), day 81 (67 / 808), day 97 (147 / 795) |
| social-studies-kindergarten | 60 | 64 | 0 | 2 | 64 | day 30 (0 / 3557), day 49 (0 / 2644), day 51 (0 / 2370), day 48 (0 / 2238), day 28 (0 / 2159) |
| biology | 450 | 160 | 0 | 1 | 91 | day 137 (117 / 1972), day 138 (208 / 1677), day 112 (216 / 1468), day 140 (0 / 1444), day 136 (83 / 1371) |
| english-language-arts-grade-11 | 450 | 5 | 0 | 1 | 2 | day 4 (406 / 1168), day 3 (98 / 901), day 5 (167 / 450), day 2 (217 / 375), day 1 (85 / 361) |
| english-language-arts-grade-7 | 400 | 86 | 0 | 1 | 85 | day 31 (167 / 8820), day 59 (30 / 8441), day 30 (86 / 6815), day 20 (203 / 6649), day 21 (155 / 6597) |
| math-grade-3 | 350 | 160 | 0 | 1 | 15 | day 91 (59 / 899), day 148 (17 / 773), day 38 (23 / 743), day 133 (0 / 577), day 132 (81 / 474) |
| math-grade-5 | 350 | 160 | 0 | 1 | 61 | day 56 (63 / 1683), day 109 (66 / 1394), day 90 (67 / 1271), day 149 (0 / 1160), day 107 (59 / 1146) |
| algebra-ii | 450 | 5 | 0 | 0 | 2 | day 1 (263 / 545), day 5 (303 / 467), day 2 (215 / 406), day 4 (163 / 379), day 3 (221 / 336) |
| math-grade-7 | 400 | 44 | 0 | 0 | 9 | day 44 (97 / 745), day 12 (367 / 728), day 33 (249 / 647), day 22 (139 / 469), day 32 (45 / 459) |
| science-grade-1 | 100 | 68 | 0 | 0 | 68 | day 34 (0 / 1645), day 58 (0 / 1473), day 21 (0 / 1337), day 61 (0 / 1226), day 57 (0 / 1206) |

## By course: the others

| Course | Cap | Days | Surely over | Over in hand | Maybe over | Worst five days (low / high) |
|---|---|---|---|---|---|---|
| career-exploration-grades-6-to-8 | 400 | 96 | 5 | 9 | 88 | **day 87 (596 / 3421)**, **day 83 (543 / 2022)**, **day 60 (498 / 1120)**, **day 67 (475 / 1036)**, **day 90 (403 / 937)** |
| computer-science-grade-4 | 350 | 18 | 1 | 4 | 15 | **day 1 (363 / 391)**, day 18 (48 / 846), day 6 (115 / 742), day 7 (69 / 694), day 12 (299 / 632) |
| library-and-research-skills-grade-5 | 350 | 27 | 1 | 3 | 19 | **day 18 (361 / 741)**, day 7 (131 / 1094), day 20 (88 / 1021), day 14 (345 / 892), day 4 (81 / 871) |
| library-and-research-skills-grade-4 | 350 | 30 | 1 | 2 | 18 | **day 15 (393 / 2798)**, day 13 (32 / 1748), day 6 (66 / 1092), day 21 (34 / 901), day 28 (15 / 723) |
| health-grades-k-to-2 | 60 | 84 | 0 | 13 | 43 | day 66 (0 / 567), day 45 (0 / 420), day 50 (0 / 328), day 23 (0 / 225), day 21 (0 / 218) |
| english-language-development-grades-k-to-2 | 60 | 400 | 0 | 12 | 298 | day 278 (0 / 643), day 196 (0 / 551), day 190 (0 / 543), day 194 (0 / 536), day 189 (0 / 534) |
| social-and-emotional-learning-grades-k-to-2 | 60 | 147 | 0 | 10 | 63 | day 146 (0 / 857), day 147 (0 / 594), day 50 (0 / 212), day 135 (0 / 207), day 49 (0 / 176) |
| computer-science-kindergarten | 60 | 32 | 0 | 5 | 10 | day 22 (0 / 148), day 6 (0 / 115), day 9 (0 / 113), day 10 (0 / 106), day 5 (0 / 90) |
| computer-science-grade-1 | 100 | 32 | 0 | 4 | 21 | day 6 (0 / 275), day 28 (0 / 264), day 5 (0 / 262), day 4 (0 / 235), day 3 (0 / 201) |
| computer-science-grade-2 | 150 | 32 | 0 | 3 | 26 | day 6 (0 / 464), day 20 (0 / 343), day 4 (0 / 307), day 32 (0 / 276), day 8 (0 / 264) |
| computer-science-grade-3 | 350 | 32 | 0 | 3 | 14 | day 30 (0 / 648), day 31 (79 / 570), day 6 (112 / 540), day 21 (0 / 533), day 32 (103 / 532) |
| library-and-research-skills-grade-2 | 150 | 29 | 0 | 3 | 27 | day 4 (0 / 724), day 23 (0 / 714), day 26 (0 / 683), day 20 (0 / 655), day 24 (0 / 574) |
| career-pathways-grades-9-to-12 | 450 | 96 | 0 | 2 | 92 | day 39 (134 / 10568), day 14 (181 / 4085), day 22 (156 / 3938), day 32 (13 / 3799), day 23 (140 / 3765) |
| library-and-research-skills-grade-1 | 100 | 30 | 0 | 2 | 21 | day 23 (0 / 331), day 22 (0 / 267), day 4 (0 / 248), day 17 (0 / 180), day 6 (0 / 167) |
| library-and-research-skills-grade-3 | 350 | 30 | 0 | 2 | 16 | day 12 (0 / 1115), day 10 (0 / 1025), day 20 (186 / 875), day 5 (2 / 704), day 14 (0 / 598) |
| library-and-research-skills-kindergarten | 60 | 30 | 0 | 2 | 20 | day 16 (0 / 141), day 23 (0 / 140), day 11 (0 / 124), day 12 (0 / 116), day 10 (0 / 112) |
| physical-education-grades-k-to-2 | 60 | 240 | 0 | 2 | 43 | day 118 (0 / 202), day 119 (0 / 202), day 122 (0 / 202), day 115 (0 / 199), day 120 (0 / 195) |
| english-language-development-grades-3-to-5 | 350 | 21 | 0 | 0 | 7 | day 21 (25 / 617), day 17 (106 / 411), day 15 (55 / 403), day 1 (157 / 394), day 9 (138 / 384) |
| health-grades-3-to-5 | 350 | 4 | 0 | 0 | 3 | day 4 (45 / 1147), day 2 (41 / 707), day 3 (33 / 541), day 1 (0 / 338) |
| physical-education-grades-3-to-5 | 350 | 22 | 0 | 0 | 1 | day 2 (0 / 352), day 22 (66 / 344), day 3 (0 / 329), day 6 (0 / 327), day 11 (0 / 295) |

The retired pilot, math-4 (cap 350): 48 days, 1 surely over (day 11, 378 / 538), 4 over in hand, 25 maybe over.

Courses with no written days are not listed.

## How good the count is

**Building the rules.** About 20 days across 13 courses and every grade band were read and counted by hand. The first version said 536 days were surely over. Reading a sample of those days showed many were wrong: the teacher reads the sheet, or each student gets one strip. The rules were tightened in rounds until such mistakes were rare.

**Ten fresh days,** picked at random after that, two from K to 2, three from 3 to 5, three from 6 to 8 and two from high school. The hand counts are estimates.

| Day | Cap | Hand | Low | High |
|---|---|---|---|---|
| English language development K to 2, day 316 | 60 | 0 | 0 | 123 |
| Math kindergarten, day 120 | 60 | 0 | 0 | 71 |
| Science grade 5, day 57 | 350 | 240 | 202 | 418 |
| English grade 3, day 39 | 350 | 150, or about 550 with the article | 39 | 1,846 |
| Science grade 3, day 50 | 350 | 295 | 293 | 479 |
| World geography II, day 65 | 400 | 334 | 334 | 334 |
| Math grade 6, day 102 | 400 | 145 | 154 | 298 |
| English grade 6, day 70 | 400 | about 1,450 | 229 | 8,937 |
| Career pathways, day 8 | 450 | 370 | 188 | 1,214 |
| US History I, day 13 | 450 | 160 | 38 | 277 |

- Low was never more than 9 words too high. It was within 10 words on five days and 38 to 182 words short on three. On the two English days it was 111 and about 1,200 short.
- High was never too low. On six of the ten days it was more than 100 words too high, and on the two English days by thousands.
- English grade 6 day 70 is truly over the cap, and the count only calls it maybe over. It gives three long leaves, about 1,000 words, that the page calls by a name the script does not match.

**The surely over days** were checked apart, because they matter most. Eight were drawn at random and read. Six were clearly over, and two sat within 4 words of the cap. Reading more of the list then found two plain mistakes: World History I day 40, where each row reads one account, and math grade 6 day 124, where a retry sheet is only for some students.

Rules were added for these after the ten fresh days, so the ten are not a test of the last rules. The late rules only take words out of low, and low and high did not change on any of the ten. Of the eight, seven are still on the list. Career exploration day 90 (403 words, cap 400) may just fit. Expect a few more near misses among the 41.

**Known cases.** Final reads had already found career pathways day 13 and World History I days 14 and 29 over the cap. The count calls all three maybe over. It does not prove them, because parts are read aloud or the page does not say who gets a sheet.

## What it cannot see

- How much of a sheet one student reads, when each takes one row, one card or one route.
- Who reads a passage: alone, in pairs or aloud. Passages are never in low, so English days are undercounted most.
- A text in a trade book, on a screen or on a sheet that the day's header does not name.
- A read-aloud that the page does not call one.
- Whether a sheet from an earlier day is read again. It is in high only.

## Suggestions for a later rule

These are ideas only.

1. Say what counts. Most DEFAULTS.md files cap the student page, and the career pathways one caps what one student must read alone, all pieces added together. One wording for all courses would settle read-aloud text, assessment days and English passages.
2. Add one header line to each day that lists what one student reads alone, such as `reads_alone: student page; sources-38.md; exit`. Mark either/or sheets and read-aloud sheets there. A check could then add up that line exactly, with no guessing.
3. Start that line in new days only. For written days, use this report as a reading list: the 41 surely over days first, then the days over in hand.
4. Keep the script as a report. The gap between low and high is too wide for a check that stops work.
5. Consider a separate cap for English days that use a passage, in minutes instead of words.
