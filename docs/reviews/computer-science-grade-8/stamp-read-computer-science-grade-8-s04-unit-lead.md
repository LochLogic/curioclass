STATUS: PASS
Line: unit computer-science-grade-8 4

I read unit 4, "AI under test," in full with its generated facts (plan_facts.py), against frame.md (row 4, the readiness, retrieval, models-carried, cross-subject and sensitivity lines), the scope-and-sequence unit 4 section and course-level checks, days.csv rows 41 to 53, the four owned progression rows with their assumes and hands_on rows, the four named CSTA codes, APPROACH.md, UNIT-PLAN.md fields and the computer science lens. As the lead read, I first opened the two contributor reports (stamp-read-computer-science-grade-8-s04-unit.md and -570f109c.md). Of their FIRMs, ten were already fixed in the current file: the day 52 table and error key, the day 53 retry slips, the benefit-risk chart through day 48, the vocabulary, the day 50 opener, the day 45 card and the repair note. Both reports kept one FIRM open: the day 43 note says "math grade 8 teaches it on school days 93 to 115, before this day." That one does not stand. Math grade 8 meets daily, so its course day equals its school day (frames.csv: 160 days, 5 a week). Its days.csv places m8-function-define on days 93 and 94, with related work on days 95 and 96. Students meet the definition before school day 107, as frame.md:314 requires ("Met before these days if math teaches it early in its unit 6"). The unit plan also keeps the in-words bridge. The span wording upstream is loose, so I list it under "For the layer above" as a wording note, not a fault against the unit. The cold read found no FIRM. Verdict as found: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:173 (day list, day 43 note) | not a FIRM (contributor FIRM withdrawn) | Cross-subject timing | The note gives the whole math unit span (93 to 115) and says "before this day." The math ledger shows the definition is taught on days 93 and 94, so the claim holds for the skill. | None in sNN.md (verbatim row). See wording note under "For the layer above." |
| s04.md:26 | SOFT | Cross-subject precision | "The class may still be studying it on school day 107" is true of the unit but hides the fact that functions are defined on math days 93 and 94. | "Math defines a function on school days 93 and 94, inside a unit that runs to day 115; if a school's math runs late, on day 43 show one input going to one output in words." |
| s04.md:148 | SOFT | Tool reference | `[Course tool asks](TOOL-ASKS.md)` has no file in docs/courses/computer-science-grade-8/. Other computer science units use the same pattern. | Keep the link and add "(planned)" until the course page exists. |
| s04.md:45 | SOFT | Retrieval depth | Day 42's opener gives both counts and asks only which pile stays apart. | Ask what the change from 5 to 7 on the same ten held-out cards shows. |
| s04.md:98 | SOFT | Wording | "Using a fixed shuffled order of H, B, F, ... after closing seats H, B and F" is hard to read. | "Drawing at closing in the fixed shuffled order H, B, F, D, I, C, A, J, G, E seats H, B and F." |
| s04.md:63 | SOFT | Item context | The item 1 Meets answer names a "return desk," but the prompt names no setting. Students can still name a place to avoid, so this is not a giveaway. | Add "It will be used in a library" to the card. |

Counts: 0 FIRM, 5 SOFT.

For the layer above: wording only, not a FIRM against the unit. In frame.md:294 (Why), change "and after math grade 8's function unit (see Cross-subject)" to "and after math grade 8 defines a function early in its unit 6 (see Cross-subject)". In scope-and-sequence.md:178 and the day 43 note in data/plans/computer-science-grade-8/days.csv, change "math grade 8 teaches it on school days 93 to 115, before this day" to "math grade 8 defines it on school days 93 and 94 of its unit 6 (days 93 to 115), before this day". Then refresh the copied day 43 row in s04.md.
For the layers below: none (unitplan.py printed no unit 4 section-file lines).

Checked:
- Day list: all 12 rows match days.csv word for word in all six columns (script compare). Section 4.1 owns days 42 to 53 and all four items. Kind counts are 6/1/3/1/1. Skills and codes per day, the assessed days 52 and 53, readiness on days 41 and 53, and the retrieves column (days 42, 43, 44, 46, 47, 48, 49 and 50) match field 4's table.
- Frame row 4 and scope: arc, Out list, end-of-unit parts, the Candidate on day 53, the models carried (benefit-risk chart on days 46 to 48, flowchart, pseudocode, named-box, trace-table, test-table, data-table, training-set), device days 43, 44, 47, 50 and 51, day 63 sampling and the day 58 retrieval.
- Safety and sensitivity: fruit drawings only, invented applicants, talk about the rule only, and a teacher-only day 48 tool with no student accounts or typing (part met without a tool). Also cords, closed devices and staff handling batteries.
- Traced all program and data claims. Fruit: 20/25, one false positive and four false negatives. Lottery: A, B, C, then H, B, F. tide/tent: 3 positions, 2 distinct letters. Day 49: [2] + 6. Day 50: Pine, Oak, Elm and Ash on both tests. Item 1: 24/32. Item 3: 3, 5, 8 gives 1 vs 2. Item 4: owl + map, with the repair. Slips 1 to 4: thin breaks, J/K/L tickets, elm/dune/crane gives 2 vs 1, [1,0,0] gives 3 vs 1.
- Items: one ask each, new cases, taught before assessed, and look-fors with a Meets and a Miss for every teacher-judged item and slip.
- Time: day 41 readiness 1 + 8 + 1 = 10. Device day 3 + 3 + 30 + 5 + 4 = 45. Stations: 3 x 5 rounds = 15 pair slots. Day 52 3 + 35 + 5 + 2 = 45, items 8 + 9 + 7 + 11 = 35. Marking 30 x 2 = 60 minutes after class. Day 53 5 + 7 + 20 + 3 + 10 = 45.
- APPROACH fields 2, 5, 6, 8 and 10. Vocabulary: six words with two meanings and both sentence frames. Mitchell and others 2019 (arXiv 1810.03993) is teacher background, marked "source to check". No defaults or lens line is claimed, and there is no DEFAULTS.md. US spelling, no em dashes, no product names.
- unitplan.py check: PASS docs/courses/computer-science-grade-8/s04.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:computer-science-grade-8:4": {"docs/courses/computer-science-grade-8/s04.md": "570f109c0f9dc12e"}} -->
