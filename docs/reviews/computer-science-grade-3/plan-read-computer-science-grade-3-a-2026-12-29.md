# Whole-plan cold read: Computer Science, Grade 3 (2026-12-29, reader a)

Read in full: DEFAULTS.md, scope-and-sequence.md, s01 to s05 and u01-1 to u05-1 (all under docs/courses/computer-science-grade-3/), and the 19 grade 3 statements in data/standards/csta-2026-statements.txt. Read in part: frame.md (standards and unit rows), the two 2026-12-25 plan reads, and days 5, 9, 12, 15, 18, 20, 26 and 27, only to test a finding. No outside source was opened. Nothing was run with children or on a device.

## Verdict in brief

The course is sound. All 19 codes are taught before they are scored, and each is scored at least once. Trace, modify and make come in order in units 2 and 3. No FIRM fault was found. The largest soft risk is marking time, which is set well below the course's own rate on three assessment days.

## Findings, most serious first

Lines are in docs/courses/computer-science-grade-3/ unless a full path is given.

| # | Mark | File and line | Evidence | Smallest exact fix |
|---|---|---|---|---|
| 1 | SOFT | u01-1.md:250-251 and s01.md:99 (day 5, 45 min); u03-1.md:293-294 and s03.md:114 (day 20, 90 min); s04.md:131 (day 26, 75 min) | Unit 5 prices marking at 15 seconds a decision (s05.md:85), and day 11 fits that rate (about 8 decisions in 2 minutes). By my count day 5 has about 21 decisions a paper (4 sorts and 4 fields, then 5, 4, 2 and 2) in 90 seconds, with a cue and station to write as well. Day 20 has about 20 in 3 minutes, including running each build on both paths. Day 26 has about 20 in 2 minutes. At the 15 second rate these need about 5 minutes a paper. Many are quick glances, so the true time is likely lower, but the printed budgets are not honest. | Day 5: 90 minutes, 3 a paper. Day 20: 120 minutes, 4 a child. Day 26: 105 minutes, 3 a paper plus the 15 for cues. Change `mark_min` and the matching sentence in the plans and in d005, d020 and d026. The week between sessions leaves room, so no lesson minute moves. |
| 2 | SOFT | u02-1.md:157 (day 9), against s02.md:12 and :41 | On day 9 one partner drafts the start, steps and repeat, and the other drafts the question and both moves. Day 8 changes one card. So no child has drafted all four structures alone before day 11 scores exactly that (E3-ALG-PS-01). The plan says day 11 is "the first build alone". The pair does join, run and repair the whole set, so the code is taught. | In the same 8 minutes have each child rough out all four kinds of card for the pair's idea, then let the pair choose the best of each when joining. Children in the missing-path repair do the question and both moves in their 5 minutes, and the start and repeat in the remaining 3. |
| 3 | SOFT | s04.md:62 and :109 (days 26 and 27, item 5), against s03.md:14 and u03-1.md:257 | Unit 3 limits score traces to additions, and every day 18 and day 20 trace only adds. The year-end item subtracts twice (9, 5, 11, 8) and its retry once. The only earlier subtraction is one line of the day 23 warm-up (s04.md:44), given 45 seconds. A miss could show a new operation, not a lost value. | On day 18 replace "Then they swap the five for a four and trace both again" with "Then they change the last add one to take away one and trace the first run again. Check for 3, 8, 8, 7." In s03.md:14 write "additions and subtractions within 20". Keep the check items. |
| 4 | SOFT | scope-and-sequence.md:18-19; s03.md:129 and :133; data/plans/computer-science-grade-3/tool-asks.csv | E3-PRO-PD-04 is met in full only with `code-editor`, which is spec only. Until it is built every class takes the paper path and records "part met without a device". The days say so (d015, d020), but the scope and sequence reads as if only rooms without devices are affected. The course's tool-asks.csv lists neither `code-editor` nor `bar-graph`. | Add to scope-and-sequence.md:19 "Until the block editor is built, every class records E3-PRO-PD-04 as part met." Add the two missing rows to tool-asks.csv. |
| 5 | SOFT | scope-and-sequence.md:97-99, s03.md:57 and s04.md:141, against u04-1.md:130-134 and :263 | For one-screen rooms the unit plans promise 5, 3, 5 and 5 solo builds in class on days 22 to 25. The section and days fit 4, 3, 4 and 4, with three more in separate supervised time. A teacher planning from the unit page would not know that extra time is needed. | In s03.md:57 and s04.md:141 write "4, 3, 4 and 4 turns in class on days 22 to 25, and three more in separate supervised five-minute turns". |

## What was checked and holds

- **Taught, then assessed.** Unit 1's five codes: days 1 to 4, then day 5. E3-ALG-PS-01 and E3-ALG-IM-03: days 7 to 10, then day 11. Unit 3's five codes: days 13 to 19, then day 20. Unit 4's four codes: days 22 to 25, then day 26. Unit 5's three codes: days 28 to 30, then day 31. Each has a respond day with a fresh form.
- **Order.** The choice comes before its blocks, the trace-table before debugging, the benefit-risk-chart before the two-rule comparison, and the scaled graph after math's. The nested repeat and choice is taught on day 13 before it is scored.
- **Handoffs.** Day 9 sets reach day 15, day 12 returns reach day 20, late builds reach days 22 to 25, and day 25 results reach day 26. The receiving pages name them.
- **Keys.** Recounted and correct: weather table (4 of 4 windy, 2 of 6 calm), toy cars (4 of 6, 2 of 6), planes (2 of 6 each), sorter (7 then 9 of 10), the combined-bug totals, and the Lantern, stars, gems and score traces.
- **Minutes.** The scripted teaching, check and respond days add to 40.
- **Online safety.** Pretend pages only, no child's own details, only the teacher searches, public reach is taught as wider than friends, the prize pop-up goes to a trusted adult, and location harms are never tied to a classmate. The disclosure steps match the health approach.
- **Materials and handling.** Paper paths, cords, two hands, no loose batteries and cleared routes are all stated.
- **Repeats.** No two units are needless repeats. Unit 3 codes what unit 2 plans on cards. The maps on days 4, 10 and 30 ask three different questions (help and harm, who a rule suits, why it was built).
- **Children with no misses.** Days 6, 12, 27 and 32 each give them other work.

## For the layer above

The base files and their third-party rights are still unchecked (L149), as the plans already say. Finding 4 rests on the editor build, which is an owner call.

FIRM: 0. SOFT: 5.

Verdict: pass
