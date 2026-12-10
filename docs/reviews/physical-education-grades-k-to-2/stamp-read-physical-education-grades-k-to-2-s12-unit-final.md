STATUS: FAIL
Line: unit physical-education-grades-k-to-2 12

Read s12.md in full with its plan_facts output, against the frame's unit 12 row, its seams (math counting lean, health K to 2 unit 9 in the same weeks), handoffs and the grade 1 year-end check, the scope and sequence's unit 12 section and shorter path, the days.csv rows for days 126 to 135, and the progression rows g1-heart-muscle and g1-feet-and-tools with their assumes and hands_on. The plan is sound: the day list matches days.csv word for word, retrieval rows and days match, the check holds one watched try of each skill, the four knowledge prompts the frame names and the S3.2.7 conduct mark from day 133, heart facts match the named NHLBI and CDC sources (the NHLBI "Move to the Beat" resource was confirmed to exist), pulse counts stay private with a breath option, swing space and kick direction are set, and days 133, 134 and 135 each sum to 30 minutes (six groups x (20 + 5 x 28 + 20) seconds = 18 minutes). As found, one FIRM: the plan put the whole unscored baseline ("one try of each task") on day 128, where days.csv places the kick and tap baseline on day 127 and the tee-hit baseline on day 128. Fixed in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:10 | FIRM | contradicts days.csv (baseline days) | "On day 128 ... Watch one try of each task in six groups of five for the unscored baseline" moves the kick and tap baseline off day 127. | Now: day 127 "Watch one kick and one short stretch of taps in six groups of five for the unscored baseline"; day 128 "Watch one tee hit in each group for the unscored baseline." Done. |
| s12.md:3 | SOFT | wording | Days by kind says "assessment 1"; days.csv's kind is Check. | Say "check 1". |
| s12.md:8 | SOFT | layers above (loose) | Children "count beats quietly"; days.csv day 126 has the count said with the teacher, children clapping the beats. | Lead the count aloud with clapping as the default. |
| s12.md:87 | SOFT | item security | Each group hears the four knowledge questions together, so later children can hear earlier answers; 12 seconds for four answers is tight. | Ask each child privately at the tee mark, or vary the dancer case per child. |
| s12.md:87 | SOFT | time (tight) | 16 seconds for a kick, a short tap run and a tee hit per child, with the tee reloaded by the teacher. | Preload the balls at each mark. |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none
For the layers below: the section plan u12-*.md and the day pages for 127 and 128 should hold the kick and tap baseline on day 127 and the tee-hit baseline on day 128.

Checked:
- Day list against days.csv (verbatim, by script); span, kinds, codes, skills, retrieves, assessed day.
- Frame row and seams, handoffs (K units 4, 5, 6; units 15, 17, 19; grade 3), year-end check 148 and 149.
- Scope section and 64-session and 10-days-short folds (129, 131, 132; drawing into 133).
- Skill arc, first tries watched, cue card away on day 133, baseline cue repeated at the check.
- Items: one ask, new case (the brisk dancer), look-fors and two samples, taught before assessed.
- Facts and sources (heart is a muscle, faster beat in play, regular activity strengthens heart and bones); one web search.
- Safety (swing space, one swinger, kick direction, substitutions, heat, wet, pain or dizziness stop), body-talk privacy, APPROACH fields, family note in two languages.
- unitplan.py check: PASS on s12.md before and after.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Field 2 ("Questions to move with"): the baseline watch is split, kick and taps on day 127, tee hit on day 128.
unitplan.py check: 0 failures on s12.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:12": {"docs/courses/physical-education-grades-k-to-2/s12.md": "353113d63d193b70"}} -->
