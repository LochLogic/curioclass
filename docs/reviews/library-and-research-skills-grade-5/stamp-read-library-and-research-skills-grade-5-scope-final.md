STATUS: PASS
Line: ss library-and-research-skills-grade-5 (trusted final read)

Read cold: docs/courses/library-and-research-skills-grade-5/scope-and-sequence.md in full and the scope columns of every row of data/plans/library-and-research-skills-grade-5/days.csv (days 1 to 30), against the frame, its frames.csv and course-list.csv rows, the nine grade 5 rows of data/progressions/library.csv (none excluded), the library lens, STANDARD.md/APPROACH.md, library-edges.md, CALENDAR.md and data/plans/calendar.csv. The scope and days.csv agree with each other and with the frame on units, days, minutes, checks, respond days, retrievals, seams and safety controls; every owned row is taught before it is assessed. One FIRM was found: day 8's note dated health's source-check card "the week before" (week 7), but calendar.csv places health grade 5 unit 16's card days in weeks 5 and 6. It is fixed. Verdict: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 8 (note) | FIRM | fact / claim the source does not support | "runs its source check card ... on invented claims the week before". Health grade 5 unit 16 is days 65 to 69 on school days 23 to 43 (weeks 5 to 9, one a week). The card runs on days 65 and 66 (weeks 5 and 6), not in week 7 | "the week before" changed to "in weeks 5 and 6, before this day" |
| scope-and-sequence.md:124 | SOFT | dangling reference | "(For the lead, item 2)" points to a For the lead section that now reads "None open" | drop the parenthesis (left for the next pass) |
| scope-and-sequence.md:43 | SOFT | precision | The candidate-day list (2, 4, 7, 9, 15, 17, 18, 23, 26) leaves out day 10, which also carries the comprehensiveness tick (lines 102 to 103) | add 10 |
| days.csv day 23 (note) | SOFT | wording | Talk turn card quoted as "say back"; SEL STANDARD section 7 reads "say back what you heard" | use SEL's exact words |

Counts: 1 FIRM, 3 SOFT.

For the layer above: none
For the layers below: none (no unit plans exist yet for this course)

Checked:
- Days: 25 unit days (6, 6, 6, 7) + 2 checks + 3 respond = 30. 1 x 35 minutes a week for 30 weeks, about 29 working minutes. This matches frames.csv (4 units, 30 days, 35 min, 1 a week, 30 weeks).
- Days are numbered 1 to 30 with no gaps, and school_day = 5n, so the week is n. Checks fall on days 13 and 28 (weeks 13 and 28), and respond days on 14, 29 and 30. These match the frame and CALENDAR.md line 153. Neither check week falls in a grade 5 core check week (ELA 17, 32; math 11, 22, 31; science 10, 21, 30; SS 16, 29).
- Sitting minutes: 8+10+8=26, 12+15=27, 13+12=25 and 12+8=20, with mid-year at 25. Year-end is 5+8+12+2=27. Day 2's split is 5+9+3+7+5=29. Day 4's is 15+8+6=29. Day 29 is 12+12+5=29. The shorter path folds day 29 into 10+10+9=29 and day 11 into 11+15=26. Saving about 58 minutes leaves 28 days. The share is 10 groups x 90 s, about 20 minutes.
- Nine owned rows are placed and assessed after teaching. The six owned ids and twelve ~ ids match the frame. No ~ code is counted as completed. ~AASL.IV.B.1 and ~AASL.II.B.2 stay off the sittings, as the scope says. All 18 codes exist in aasl-2018.txt.
- Retrievals follow the frame seam table: day 2 (narrow-and-plan), day 3 (more-kinds, own-question), day 8 (primary-secondary), day 16 (evidence-notes), day 17 (honest-use), day 22 (class-survey, asking-others), day 25 (revise-from-advice). The stop rule is modeled on day 8, retrieved on day 9 and asked on day 11. g3-safe-searching is used in library grade 4.
- Host weeks match calendar.csv: science 5 unit 1 weeks 1 to 4, unit 5 weeks 21 to 25, unit 6 weeks 25 to 30; ELA 5 unit 2 weeks 9 to 16, unit 3 weeks 17 to 25; SS 5 unit 3 weeks 6 to 9; health unit 16 weeks 5 to 9.
- Facts: most but not all bats echolocate (many fruit bats rely on sight and smell). The lateral card maps to the grades 9 to 12 routine card the same way as the 6 to 8 and 9 to 12 scopes. The SEL talk turn card is in SEL STANDARD section 7. The grades 6 to 8 day 4 follow-up exists.
- Safety and sensitivity: everything runs on paper with no device or account. Invented pages name no real site. The stop rule is on every search day in units 1 and 2. Case sets are neutral. The audience is inside school, and no student is asked about home. Groups are mixed by the teacher. Honest use is handled without shaming. These match the frame.
- sequence.py check: 0 failures. frame.py check: library-and-research-skills-grade-5 has 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 1 FIRM. Fixed in the scope and re-checked:
1. days.csv day 8 note: "the week before" changed to "in weeks 5 and 6, before this day". The edit used the csv module, and exactly one row changed.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failure(s). Gate: 0 new failing lines (no baseline was stored, so one was taken from the committed file before the edit was reapplied). Result after fixes: PASS.

<!-- read-hashes {"ss:library-and-research-skills-grade-5": {"docs/courses/library-and-research-skills-grade-5/scope-and-sequence.md": "37fadde5b51dc717", "data/plans/library-and-research-skills-grade-5/days.csv": "5d845917a4804053"}} -->
