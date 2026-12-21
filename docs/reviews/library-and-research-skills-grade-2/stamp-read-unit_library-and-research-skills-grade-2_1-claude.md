STATUS: PASS
Line: delta unit:library-and-research-skills-grade-2:1
RIPPLE: none

The Codex plan-fix rewrote two lines of docs/courses/library-and-research-skills-grade-2/s01.md: the "Builds on" paragraph (line 23) and the readiness lead line (line 31). Both drop "Review, planned only" and now point at the written grade 1 u01-1 lessons: the know and wonder sheet (`g1-what-i-know`) on grade 1 day 1 and the story-or-fact sort (`g1-story-or-fact-book`) taught on grade 1 day 3. I checked these claims against data/plans/library-and-research-skills-grade-1/days.csv. Row 1 is the day 1 show-me that models `g1-what-i-know`, and row 3 is the day 3 show-me for `g1-story-or-fact-book`. The day pages exist at courses/library-and-research-skills-grade-1/u01-1/d001.md (the modeled know and wonder sheet) and d003.md (the story or information book choice). The grade 2 retrieval days still agree with the readiness table and with grade 2 days.csv rows 2 and 3: day 2 retrieves `g1-what-i-know` for five minutes and day 3 retrieves `g1-story-or-fact-book` for two minutes. Both changed lines read cleanly with the unchanged lines around them, which keep "Model the inquiry routine and source line if unfamiliar", "Show each move if needed" and the day 1 think-aloud. The changed lines have no em dashes, no product names and no UK spellings. The parent diff is empty. `python -X utf8 scripts/unitplan.py check library-and-research-skills-grade-2` passes for s01.md and every other plan. I made no edits. Verdict: pass.

| File:line | Severity | What | Fix |
|---|---|---|---|
| docs/courses/library-and-research-skills-grade-2/s01.md:23 | SOFT | "two written lessons to draw on" could be read as grade 1 u01-1 having only two lessons. `g1-what-i-know` is also practiced on grade 1 days 2, 4, 5 and 6, so this is a wording point and a teacher would not hit it as a fault. | not fixed (SOFT) |

For the layer above: none.
Data fixes for the lead: none.

<!-- read-kind delta -->
<!-- read-hashes {"unit:library-and-research-skills-grade-2:1": {"docs/courses/library-and-research-skills-grade-2/s01.md": "71c3468b9b269c07"}} -->
