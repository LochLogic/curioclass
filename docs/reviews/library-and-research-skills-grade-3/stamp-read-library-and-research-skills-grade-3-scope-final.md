STATUS: PASS
Line: ss library-and-research-skills-grade-3 (trusted final read)

Read cold: docs/courses/library-and-research-skills-grade-3/scope-and-sequence.md in full and every row of data/plans/library-and-research-skills-grade-3/days.csv (scope columns only), against the frame (frame.md, frames.csv, course-list.csv), the nine grade 3 rows of data/progressions/library.csv (course-list rows = grade:3; library-excluded.csv excludes nothing at this grade), the library lens, STANDARD.md, APPROACH.md, library-edges.md and the AGENTS.md read rules, with each named AASL code grepped in aasl-2018.txt and aasl-words.txt, and grade 3 core weeks checked in data/plans/calendar.csv. The scope matches the frame on units, day spans, check and respond days, minutes, retrieval seams, safety controls and hosts. The read found two FIRM faults, both in days.csv. Each moved or left out a step the frame places on a set day. Both are fixed, so the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv days 3 and 5; scope-and-sequence.md:56-57, 199-200 | FIRM | contradicts frame | The frame's unit 1 day list puts the self-check on the respond day ("it opens with the pair shares of those answers and the self-check, about ten minutes"). days.csv had it on day 3 (inquiry) and left it off day 5. | Day 3 goal: drop "then the self-check". Day 3 note: drop the self-check sentence. Day 5 goal: "pairs share their day 3 answers with another pair, then the self-check (about ten minutes)". Day 5 note: the self-check sentence now opens it. Scope line 57: response time now names the self-check. Shorter-path fold-in 1 day 3 budget: now 25 minutes, without the self-check, "the self-check stays on day 5" |
| days.csv day 27; scope-and-sequence.md:136 | FIRM | frame element not carried | The frame's unit 4 respond step is "revise the product from them, ending with the product's look-back line". Day 27 left out the look-back line and ~AASL.I.D.4. | Day 27 goal: "..., ends with the product's look-back line, and hands in the revised product". Day 27 codes: add ~AASL.I.D.4. Scope arc: "day 27 revises from the notes, ending with the look-back line". Day 25's drafted look-back line stays as the draft |
| days.csv day 3 goal | SOFT | precision | The frame's inquiry day has the student write the found answer "in one line". The goal left this out. | Added "and written in one line" (same line as the FIRM fix) |
| days.csv day 17 note ("Every move was shown on days 15 and 16") | SOFT | wording | The caption-fit card (the media-accuracy candidate) is first met in day 17's sort. Days 15 and 16 do not show it. | None. Accepted: it is discussed, not marked, on day 17 and is a one-answer item on day 19 |
| scope-and-sequence.md:109-114; days.csv day 19 goal | SOFT | completeness | The day 19 sitting's item list leaves out the caption item (it is named only in Candidates and the day 19 note). That item, at about 2 minutes, takes the 27-minute sitting to about 29 working minutes, with no slack. | None. Accepted. The days layer should time it |
| scope-and-sequence.md:173 | SOFT | shorthand | "three know-it items" stands for the frame's "three know-it, look-it-up or nobody-can items" | None. Accepted |

Counts: 2 FIRM, 4 SOFT.

For the layer above: none. (One note: the frame's "long string of four unrelated words" is sound as the harder of the two invented passwords. Some federal pages suggest more words. It is not a false fact, so no change.)
For the layers below: the day 19 sitting must fit the caption-fit item inside its 29 working minutes (27 plus about 2); unit plans should keep unit 1's self-check on day 5 and unit 4's look-back line at the end of day 27.

Checked:
- 30 days: 5 + 7 + 6 + 8 = 26 unit days, check days 13 and 29, respond days 14 and 30. One 35-minute session a week (about 29 working minutes), 30 weeks. Matches frames.csv (4 units, 30 days, 35 minutes, 1 a week, 30 weeks).
- school_day = 5n for every day. (school_day - 1) // 5 + 1 = n, so check weeks 13 and 29 and respond weeks 14 and 30 are right. Day numbers run 1 to 30 with no gaps. Stretch and unit values and kinds are valid. sequence.py: 0 failures.
- Grade 3 core check weeks in calendar.csv: ELA 16 and 32; math 12, 23 and 31; science 9, 20 and 30; social studies 14, 25 and 28. The library checks in weeks 13 and 29 clash with none.
- Host weeks in calendar.csv: social studies unit 1, weeks 1 to 5; ELA unit 2, 8 to 16; science unit 2, 5 to 9; social studies unit 4, 15 to 18; science unit 4, 15 to 20; science unit 6, 25 to 30; ELA unit 3, 17 to 24; ELA unit 4, 24 to 32. All as stated.
- All nine grade 3 rows are placed and assessed after they are taught. The owned ids are owned here per the progression: I.A.1, VI.A.1, III.D.1, II.A.1, I.B.3, I.C.1 and I.C.2. Every `~` code belongs to another grade's row (IV.A.1, IV.A.3, IV.B.3 and I.D.4 to grade 5; IV.B.1 and IV.B.4 to grade 4; VI.B.2 to grade 2), and no `~` code is counted as completed. Every code exists in aasl-2018.txt. No AASL competency text is copied.
- Every grade 2 seam from the frame's table is retrieved where the frame puts it (days 2, 7, 16, 17, 22 and 23; never on a unit's day 1). The day-later retrieves agree with the scope's text (days 3, 10, 18 and 22).
- Minutes add up. Day 17: 3 + 8 + 6 + 3 + 7 = 27. Day 23: 7 teams x 3 = 21, plus 8 = 29. Day 26: 5 + 6 + 12 + 6 = 29. Day 28: 8 + 2 + 12 = 22. Day 30: 12 + 12 + 5. Shorter path: 23, 25, 26 and 26; folded day 3: 5 + 1 + 1 + 5 + 3 + 7 + 3 = 25 after the fix.
- No task form repeats within two weeks (unit 1 forms last in weeks 4 and 13, unit 2 in week 11, unit 3 in week 19). Library grade 1 unit 3's stand-alone question is about birds' nests, as day 4 says.
- Facts: the moon's far side gets as much sunlight as the near side, so "dark side" is a misnomer; "when thunder roars, go indoors" is the weather service's slogan.
- Safety controls match the frame and g3-safe-searching: stop rule, privacy, no real password, closed catalog, storm, pond and spider picture limits, the neutral social studies borrow, honest use handled privately, the teacher reading gallery slips first, and teams mixed by the teacher.

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. days.csv days 3 and 5: unit 1's self-check moved from day 3 to day 5, the respond day, as the frame places it. scope-and-sequence.md: the day 5 response-time line and the folded day 3 budget (now 25 minutes) were updated to match.
2. days.csv day 27: the goal now ends the revision with the product's look-back line, and ~AASL.I.D.4 was added to its codes. scope-and-sequence.md: the unit 4 arc line was updated to match.
SOFT fixes applied: day 3's answer is now "written in one line" (in the line already edited). Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS: PASS. 2 FIRM (both fixed), 4 SOFT (1 fixed). Files changed: /home/user/curioclass/data/plans/library-and-research-skills-grade-3/days.csv (days 3, 5 and 27) and /home/user/curioclass/docs/courses/library-and-research-skills-grade-3/scope-and-sequence.md (lines 57, 136 and 199-200). Fixes: unit 1's self-check moved to the respond day (day 5), and unit 4's revision day ends with the look-back line (~AASL.I.D.4), both as the frame places them. sequence.py check: 0 failures; frame.py: 0 failures for the course. Gate: 0 new failing lines against baseline d1d5da57c.

<!-- read-hashes {"ss:library-and-research-skills-grade-3": {"docs/courses/library-and-research-skills-grade-3/scope-and-sequence.md": "0900f0f1def86a34", "data/plans/library-and-research-skills-grade-3/days.csv": "5b7062e779467e60"}} -->
