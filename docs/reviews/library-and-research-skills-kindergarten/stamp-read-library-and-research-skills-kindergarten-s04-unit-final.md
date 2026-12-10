STATUS: FAIL
Line: unit library-and-research-skills-kindergarten 4

Read cold: s04.md in full with its facts from data (plan_facts.py), against the frame's unit 4 row, seams (g1-group-helpers, g1-author-and-title), the year-end check, the ELA and social studies leans and the safety lines; the scope and sequence unit 4 section, the year-end check and its codes-sampled paragraph; days.csv days 20 to 30; progression rows k-talk-in-group, k-who-made-book and one hop to the grade 1 rows; APPROACH.md, the lens, STANDARD.md, UNIT-PLAN.md, the AGENTS.md read bullets, and aasl-words.txt for III.D.1, II.A.1, VI.B.2, I.B.3 and I.C.1 (no DEFAULTS.md exists, and the plan does not claim one). The day list, kinds, codes, skill card (teacher on days 20 and 21, groups on day 22, withdrawn on day 23, put away on day 25), ELA host and stand-alone question, check form and the day 25 and 26 minutes (3+15+2+2+3 and 3+5+12+2+3) match the layers above. As found there was one FIRM. Day 20's retrieval ("Where is the rabbit?" with "It sits under a bush") repeats unit 3's day 17 exit case (a rabbit resting under a bush). That breaks APPROACH's "tried once on a new case" for returning practice, and it contradicts s03's rule that the day 20 retrieval passage stays separate from unit 3's set. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:37 | FIRM | retrieval case / same-layer contradiction | Day 20 retrieval reuses unit 3's day 17 exit case (rabbit, under a bush, where it rests), so it is not a new case, and s03.md:110 says this passage stays separate from unit 3's set | Fixed: "Where is the deer?" Read "The deer has long legs. It lies down in tall grass." Pause at "in tall grass." (a plant eater, as the frame's Tools cell asks; deer is used nowhere else in the course) |
| s04.md:98 | SOFT | family note | The English sentence is a writer instruction, and the left-out ids appear only after the Spanish | "If the school leaves out this unit, these ids are not claimed this year: ~AASL.III.D.1, ~AASL.II.A.1, ~AASL.VI.B.2, ~AASL.I.B.3, ~AASL.I.C.1." |
| s04.md:102 | SOFT | sources | "The kindergarten library course page holds the logic model": no such page or logic model is in the repository yet (APPROACH says each course will have one) | Point to APPROACH.md "Evidence and sources", as s01 to s03 do |
| s04.md:100-106 | SOFT | sources | Field 10 does not say what, if anything, is from memory (APPROACH unit field 10) | Add "Nothing here is from memory." or name what is |
| s04.md:11-13 | SOFT | time | Days 20 to 23 give no minute budget. Day 23 (cycle card, fact-book choice, two sets, a spread, drawing, exit) is the fullest of these days in 19 working minutes | Add a one-line budget per day, as s03 does |
| s04.md:13 | SOFT | days.csv drift (mild) | days.csv day 23 has "the group naming the book's maker". The plan keeps the cover with the drawing but names the maker only on day 24 | Add "each group says who made its book" to day 23 |
| s04.md:3, 45-46 | SOFT | wording | A leftover skeleton instruction comment (line 3), a duplicated skeleton line run into the next paragraph (45), and "practice credits" for credits that are check-only (46) | Delete the comment and the duplicate line, and change "practice credits" to "printed credits" |
| s04.md:52 | SOFT | item | The maker item is a choice between two names, so it is passable by a guess half the time | Accept as K form; the day 26 fresh try on a different cover confirms |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none
For the layers below: none (no section plan, days or items files exist for this unit yet)

Checked:
- Header, day span, kinds and the day list against days.csv (by the gate and by eye)
- Codes per day and on day 25 (~III.D.1, ~II.A.1, ~VI.B.2), with I.B.3 (day 23) and I.C.1 (day 24) as teaching-day evidence only, as the scope's codes-sampled paragraph sets; own-words phrases against aasl-words.txt; later owners against library.csv
- Field 4 retrieval only, with days 20, 21 and 22 matching days.csv retrieves; no readiness check, as the frame says
- Skill card wording and its hold and withdraw days; the cycle card on day 23
- End-of-unit items: three, one ask each, a new picture set and new cover (*After the Rain*), look-fors and meets and misses samples, error letters A to C; the time arithmetic for day 25 (10 trios x 90 s = 15 min, plus a 2-minute scan) and the day 26 groups
- Goal map verbs and kinds; exits on fresh cases
- APPROACH fields: ELA host and stand-alone task, product and audience (day 24 circle), builds on, leads to and comes back (days 27, 28, 30; g1 rows), error register, response allocation (teacher-judged, by move missed), print supplies with counts, family note in English and Spanish, whose voices, sources
- Safety: honest use without shaming (private repair), teacher-mixed groups, pass/point/whisper, closed print set, stop rule, disclosure steps, no personal data
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s04.md:37 (field 4, day 20 retrieval row): the rabbit-under-a-bush passage replaced with a new plant-eater case, "Where is the deer?" / "The deer has long legs. It lies down in tall grass."
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

As read, the unit failed on 1 FIRM (the day 20 retrieval reused unit 3's day 17 exit case). The fix is filed separately as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:library-and-research-skills-kindergarten:4": {"docs/courses/library-and-research-skills-kindergarten/s04.md": "4e9f005d529be7d9"}} -->
