# Whole-plan cold read: Computer Science, Grade 2 (2026-12-29, reader b)

Read in full: DEFAULTS.md, frame.md, scope-and-sequence.md, s01 to s05 and u01-1 to u05-1 (all under docs/courses/computer-science-grade-2/), day pages 3, 4, 5, 6, 11, 12, 24, 26 and 29, the grade 2 lines of data/standards/csta-2026-statements.txt, days.csv (every column for those nine days, the timing and supply columns for the rest) and materials.csv. Of the printed pages: lamp, music, boat, accounts, seats, lanes, views and the unit 5 key, the unit 4 keys, and the record page of all five units. Read in part: errors.csv, items.csv (prompts and answers for the nine days, day 10 and day 19) and the labels only of the day 24 examples, paths and signals, Periods and Visitors. Not opened: the other day pages, except a line to test a finding, and the other printed pages. Printed pages were read as source, not looked at as printed pictures. No outside source was opened. Nothing was run with children or on a device.

## Verdict in brief

The course is sound. All 16 codes are taught before they are scored, and each is scored at least once. Every child has a drawn record, so no score waits on a talk turn that cannot fit. No FIRM fault was found. The largest soft risk is marking time on the assessment days, set at a third to a half of what 15 seconds a decision needs.

## Findings, most serious first

Lines are in docs/courses/computer-science-grade-2/ unless a full path is given. Day pages are in courses/computer-science-grade-2/.

| # | Mark | File and line | Evidence | Smallest exact fix |
|---|---|---|---|---|
| 1 | SOFT | Day 5: s01.md:85, u01-1.md:250, u01-1/d005.md:53. Day 11: s02.md:83, u02-1/d011.md:53. Day 19: u03-1.md:267, u03-1/d019.md:12, u03-1/record.md. Day 26: s04.md:90, u04-1/d026.md:11 and :86, u04-1/record.md. Day 31: s05.md:88, u05-1.md:177, u05-1/d031.md:11, u05-1/record.md | At 15 seconds a decision for 30 children, by my count: day 5 has 13 decisions, about 98 minutes, and is given 25. Day 11 has 6 (start, order and repeat apart), about 45, given 20. Day 19 has 14, about 105, given 40. Day 26 has 9 on the sheet and 1 on the drawing, about 75, given 30. Day 31 has 7, about 53, given 25. Picture cues come on top. Clear right answers go faster, but not three times faster. A tired teacher will skip the cues that days 6, 12, 20, 27 and 32 depend on. | Write 95, 45, 105, 75 and 50 minutes in those places, each "over two or more sittings", and change `mark_min` on days 19, 26 and 31 to match. |
| 2 | SOFT | u01-1/d003.md:93, u01-1/d004.md:93, s01.md:85, u05-1/d029.md (Tomorrow) and its `mark_min: 10` | The same fault on teaching days. Day 3 gives 20 seconds for a chart with three answers, and 20 for a lamp sheet with three jobs to record. Day 29 gives 20 seconds for two bands and two purposes. | Day 3, "45 seconds each, 35 minutes". Day 4, "45 seconds each, 12 minutes". Day 29, "30 x 60 seconds" and `mark_min: 30`. Change s01.md:85 to 35 and 12. Or say these are a quick sort only, and mark the lamp and music sheets with the day 6 returns. |
| 3 | SOFT | u04-1/d024.md, On your own, and :86; u04-1.md:244 | Children not flagged on day 23 get all 10 minutes for 16 yes or no marks and one comparison, straight after rebuilding both splits with the class. Many will finish in five or six. The only extension, "Extend by trying beak first", sits under Shorter or longer. | Add to the end of that 10-minute block in both files: "Early finishers draw a new bird or leaf on scrap and trace it down the beak path." |
| 4 | SOFT | u02-1.md:159 (day 10) | The exit has 2 minutes, with the rule read twice and all three tests asked for (items.csv s02-X10). That leaves about 90 seconds to show three ideas. Day 11 asks for one test in 7 minutes. The home path gives 3. It is unscored, but its cues steer day 12. | Take one minute from Clean-up: "3 min. Exit ticket" and "3 min. Clean-up", in u02-1.md, d010 and days.csv. |
| 5 | SOFT | u01-1.md:262, u01-1/d006.md:48 (day 6) | A child who missed all of item 1 has 3 minutes for four Tickets prompts: three labels, three jobs, the path and each part's job along it. Path and jobs repeat what was just asked. | Add to both lines: "If all four are assigned, ask for the path and jobs first. Do the labels in the spare Ribbon or Puzzle time, or mark them not yet seen." |
| 6 | SOFT | u01-1.md:239, against u01-1/d003.md:93 and u01-1/d004.md:93 | The plan says "Hear anyone still unclear at a quiet time before day 6." The day pages hear three and stop. A fourth unclear child is left with an unclear sheet, though day 6 does give everyone a retell. | Add to both day page lines: "Hear anyone still unclear at a quiet time before day 6." |
| 7 | SOFT | data/plans/computer-science-grade-2/days.csv, supplies column, days 13 to 21 (also 8, 9 and 10) | The day pages and materials.csv agree with each other, but days.csv leaves out things children need: program exit sets on days 13 to 18, the robot mat on 14, 15 and 17, the block kit on 16, 18 and 20, the pencil on 13 to 20. The other way, "game check strip" (days 3 and 4) has no materials.csv row of its own, only a note under game cards. | Copy each day page's `materials:` line into the supplies cell for days 8 to 10 and 13 to 21. Add a materials.csv row "game check strip", days 3 and 4. |
| 8 | SOFT | scope-and-sequence.md:131-133; days.csv line 30 (day 29 note) | Both still say khipu is worded as the Smithsonian page words it, and that page is an unopened browser check. The day uses Museo de Arte de Lima and Peru Ministry of Culture sources instead (s05.md:116, u05-1.md:204, d029.md:102, views.md). A later editor could "correct" the day back to a page nobody opened. | In both places replace the Smithsonian words with "Museo de Arte de Lima (2020, 2021) and Peru Ministry of Culture (2019), as listed in s05.md field 10". |
| 9 | SOFT | s04.md:88 | The day splits no longer match the days. Day 23 is written 3 + 7 + 11 + 5 + 4 and runs 3 + 4 + 4 + 10 + 3 + 6. Day 25 is written 3 + 7 + 9 + 7 + 4 and runs 3 + 3 + 5 + 12 + 7. | Replace both splits with the running ones. |

## What was checked and holds

- **Taught, then assessed.** E2-SYS-HW-11 on days 1 and 2, then days 3, 4 and 5. E2-SYS-IM-13 on day 3 and E2-SYS-SE-12 on day 4, then day 5. E2-ALG-PS-01 on days 7 to 9 and E2-ALG-IM-03 on day 10, then day 11. The four program codes on days 13 to 18, then days 18 and 19. E2-DAT-DC-08, E2-DAT-DI-09, E2-DAT-IM-10 and E2-ALG-ML-02 on days 21 to 25, then days 23, 25 and 26. The three society codes on days 28 to 30, then day 31. Each has a respond day with a fresh form.
- **Order.** Parts before posts, step-cards before blocks, one-picture graph before questions, a matching sorter before an uneven one.
- **Handoffs.** Lamp and music sheets reach day 6, day 9 plans reach day 17, the day 17 job sheet is mended and scored on day 18, bookmark and cover questions transfer once to day 26, and day 31 papers return on day 32. The receiving plans name them.
- **Keys.** Worked again and correct: the lamp, music and print paths; the fence (flag up, repeat 3 [post, rail]); the fixed seats; the Dot and Ring boards at 3 and 5 and at 4 and 4; the day 24 width and beak rows against the printed order of the eight cards; the day 25 guesses; every day 26 item; the day 12 retries; the exhibit bands. The strip prints Braille on top and Abacus below, and the key says so.
- **Minutes.** Every day's blocks add to 30. The nine day pages match the plans and days.csv. The 25-minute forms of the check days add up.
- **Talk turns.** On days 5, 11, 19 and 26 and on day 31 every child draws first. Partners tell for 45 seconds each while up to seven children are heard at 60 seconds each inside 7 minutes. Thirty sheets at 12 seconds is 6 minutes, inside the 7 for drawing. Those who wait draw an unscored step card.
- **Online safety.** Pretend posts only, no real names, photos or accounts, passwords kept private, no questions about home, and permission before sharing a picture. The disclosure steps are on every record page.
- **Devices.** Every day can be done with paper. Day 1 and 2 use one offline device if there is one.
- **People and cultures.** Khipu is shown as record keeping and as living practice, braille as made by a blind teenager from an earlier code, and no child acts blind.

## Reader a's findings, checked after mine were written

- **1 (FIRM, short scored turns on days 3, 4, 5 and 11): closed.** The drawn sheet is now the record, private turns are 60 seconds, and frame.md and scope-and-sequence.md no longer carry the exception.
- **2 (FIRM, five bands on the day 29 exit): closed.** The Andes bands are printed. Children draw two.
- **3 (SOFT, tell a grown-up): closed.** The line is on days 4 and 6 (d004.md:37, d006.md:44).
- **4 (SOFT, every first-wrong-block item is a wrong repeat count): still there.** Days 19, 20 and 26 and the day 27 retry (u04-1.md:135, u04-1/key-retry.md) all fault the count. I had not seen it myself. I agree with it and with reader a's fix for day 27. It is not in my count below.
- **5 (SOFT, day 24 solo time): closed.** Only flagged children redo the seats. My finding 3 is the other side of that change.
- **6 (SOFT, day 26 paper part): closed.** The flag letters and symbols are read in Set-up (d026.md, second minute).
- **7 (SOFT, day 31 timeline): still there.** The page still reads six ticks in the six minutes (u05-1/d031.md, item 2).

## For the layer above

Finding 1 is a course-wide pattern (the grade 3 read found it too), so one ruling on the marking rate would settle both. The base lessons are still unchecked (L149), as the plans say.

FIRM: 0. SOFT: 9.

Verdict: pass
