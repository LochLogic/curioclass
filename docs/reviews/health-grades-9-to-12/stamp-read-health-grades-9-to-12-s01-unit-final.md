STATUS: PASS
Line: unit health-grades-9-to-12 1

This was a cold read of docs/courses/health-grades-9-to-12/s01.md in full, with the facts filled in from the data (plan_facts.py). I checked it against the frame (the unit 1 row, seams, models carried, goal thread, course-level checks, sensitivity reads), the scope and sequence (unit 1, response time, the earlier-grade rows, the shorter path) and days.csv days 1 to 4. I also checked the progression rows g9-phw-strengths-wellness-links and g9-phw-goal-assess-write, with one hop to g8-phw-factors-shape-health, g8-phw-goal-monitor and g8-phw-goal-effect. Context came from APPROACH.md, the health lens, STANDARD.md, UNIT-PLAN.md and DEFAULTS.md. The day list matches days.csv word for word on all four days. The kinds, codes, retrieval rows (8 minutes on day 1, Omar's count on day 3) and the step card all agree with the layers above. The card is modeled on days 1 and 2, held by pairs on days 2 and 3, and withdrawn after the day 3 rehearsal. The self-checks fall on days 2 and 4, and the response re-try comes on day 6. Every check item is new, owned by 1.1, teacher-judged, and has look-fors and two sample answers. There is one facts-in-use item per fact and one valuing item, and the valuing item is scored on its reason. The own goal sheet is checked for its parts only, as the frame sets it. Days 1 to 4 and the grade 10 to 12 readiness path each add up to 45 minutes. Safety and sensitivity controls are in place: private goals, the safe list, nothing on weight, shape or food, the disclosure steps, the family note in English and Spanish, and direct sending to students 18 or older. Verdict as found: no FIRM; PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:16 | SOFT | fact wording | F1 says "For ages 13 to 17". From memory, CDC's About Sleep table gives teens as 13 to 18 years (source to check at the expert read). The claim is still true, since 13 to 17 is a subset of that range. | "For teens 13 to 18, the recommended amount is 8 to 10 hours of sleep a day" once the page is rechecked. |
| s01.md:76 | SOFT | item | Item 4 asks for two things (show the start, explain the fit). The case line "Two crew members want to help" also points toward "together". | Drop "Explain the fit." and score the reason inside "show how", or make the case neutral about help. |
| s01.md:173 | SOFT | exit load | The day 3 exit asks for a full plan in 6 minutes: need, support, barrier, process and reason, goal, dated step, backup, trade-off, check date, benefit and a changed factor. | Ask for steps 1 to 3 plus one changed factor, and leave the dated steps to P. |
| s01.md:84 | SOFT | scoring rule | P is drafted on day 3, which is the day S6.12.1 to S6.12.3 are first taught. UNIT-PLAN field 5 treats work from that day as practice only. The frame and days.csv set the presence-only check, and the plan adds written feedback and a revision before day 4, so this is no fault. | None needed in the plan; noted for the lead. |
| s01.md:142 | SOFT | field shape | Field 9 holds the full note text. UNIT-PLAN field 9 asks for a one-to-two-sentence summary, with the note itself kept in family.md. | Keep a two-sentence summary here and move the note text to family.md when that file is written. |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none
For the layers below: the section-level day pages must hold day 6's 5-minute unit 1 re-try inside unit 2's 35 minutes; s02.md now times it. The family.md note text should come from field 9.

Checked:
- Day list against days.csv, word for word (script and unitplan.py), and the header counts
- Codes per day, kinds, the assessed day, the retrieval rows and minutes, and the readiness rule (unit 1 has no readiness rows; the grade 10 to 12 path is placed after the hook)
- Step card timing against the frame and days.csv; self-checks; response timing against the scope's response-time rule
- Each field 5 item and the U3 exits: new cases, one owner, look-fors, two samples, error letters, verbs matching the goal map
- Time arithmetic for days 1 to 4, the day 4 sitting, pair rotation and the alternative path
- Facts F1 and F2 against their named CDC pages (from memory; no web search)
- The APPROACH.md fields: standards in our words, HBO1, HBO2 and HBO7, three objectives, the skill steps, dated facts, situations, 8 words with frames, the teacher's-views note, family note and sources
- unitplan.py check

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-9-to-12:1": {"docs/courses/health-grades-9-to-12/s01.md": "5ffba906fbb6d1e6"}} -->
