STATUS: FAIL
Line: unit social-and-emotional-learning-grades-6-to-8 13

I read docs/courses/social-and-emotional-learning-grades-6-to-8/s13.md in full with its plan_facts view, and checked it against the frame (the unit 13 row, carried models, leave-out, evidence, cross-subject and career rows), the scope (unit 13 and the owned-codes table), the days.csv rows 129 to 138, the sel.csv rows, SEL STANDARD sections 1, 5 and 7, APPROACH, the lens and UNIT-PLAN fields 4, 5 and the goal map. The unit plan is sound: the day list matches days.csv word for word, retrieval rows and evidence points (RD1 and RD7 on 136; SA5, RD2, RD4, RD5 on 137) match the scope, and the skill arc runs model 129 and 133, pairs 130 to 131 and 134 to 135, withdrawn 132 and 136. As found, it had two FIRMs: the day 137 items were all given to section 13.2 although three test skills taught in 13.1, and the once-a-week check page put full three-part A1 and A2 items on a 12-minute page, against the frame's "one written part each". Both are fixed. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:63 | FIRM | item owner | "Section 13.2 owns all four items" on day 137, but items 1 (SA5), 3 (RD4) and 4 (RD5) test skills taught in section 13.1 (days.csv 129 to 132) | Now: "Section 13.1, which teaches SA5, RD4 and RD5, owns items 1, 3 and 4. Section 13.2 owns item 2 (RD2)." (fixed) |
| s13.md:93 | FIRM | time / frame | The once-a-week page held items 1, 2, 3 plus full A1 and A2 (three asks each), so 16 asks and about 300 words of cases in 12 minutes. The full path gives the same content 23 + 10 = 33 minutes. The frame says moved Application codes go on the shared page as "one written part each" | A1 and A2 are now one written part each, so 12 parts: about 2 minutes to read, then 10 minutes for 12 parts (fixed) |
| s13.md:81 | SOFT | item | 3d's look-for names "Dax's priority", but the card never states one; the Meets sample makes the model the priority while the 3c sample stays for training | Add to the card "Dax has not yet decided which matters more", or make the look-for "the priority named in 3c" |
| s13.md:56 | SOFT | case | "reserves the hall's remaining spaces" is unclear when the hall has only 16 usable spaces for 24 boards | Say "reserves the hall's 8 unusable marked spaces" or "reserves hall space for next month's club" |
| s13.md:150 | SOFT | family note | The leave-out line names short codes "marked ... in the plan", which a family cannot see; s14 lists the g8 ids | List g8-rds-careful-thinking, g8-sa-feel-think-link, g8-rds-think-ahead, g8-rds-ask-questions, g8-rds-check-facts and g8-rds-who-is-affected |
| s13.md:33 | SOFT | comes back | Leaves out unit 15's day 151 stop-think-choose retrieval | Add "Unit 15 retrieves stop-think-choose on 151" |
| s13.md:166 | SOFT | sources | The hotline numbers have no named source | Cite health APPROACH "If a student tells you something" for the two lines |
| s13.md:3 | SOFT | wording | "assessment 1" where the course's kind is Check | "check 1" |

Counts: 2 FIRM, 6 SOFT.

For the layer above: none
For the layers below: no section plans exist yet (u13-*.md). When written, section 13.1 owns day 137 items 1, 3 and 4, and section 13.2 owns item 2 and the day 136 slip.

Checked:
- Day list against days.csv (day, school day, kind, goal, codes, note): verbatim.
- Header, sections and kinds; school days 3 to 25 against frame line 315.
- Retrieval rows 129 to 136 against days.csv retrieves; the leave-out bridge for units 2 and 5.
- Evidence placement against the scope's owned-codes table; items assessed only after teaching; look-fors and two samples on each item.
- Arithmetic: teaching 5+8+12+5, 129 bridge 10+8+8+4, 136 5+7+10+4+4, 137 3+25+2 with 8 two-minute rounds for 15 pairs, 138 4+10+11+5, the 20-minute assessment 14 x 45 s + 2 min, the once-weekly sessions.
- Safety and sensitivity: invented rumor and school event, no real platform, timer never a race, disclosure steps, nothing personal scored. Cost ($9 and $4 for timers) matches the frame.
- APPROACH unit fields 2 to 10 are present; the family note is in English and Spanish; the error register is marked from memory.
- unitplan.py check: PASS for s13.md.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s13.md line 63: day 137 item ownership split between 13.1 (items 1, 3, 4) and 13.2 (item 2).
2. s13.md line 93: on the once-a-week path, A1 and A2 are one written part each, with the 12-minute page arithmetic stated.
unitplan.py check: 0 failures on s13.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-6-to-8:13": {"docs/courses/social-and-emotional-learning-grades-6-to-8/s13.md": "e8b2ef93f9c7266f"}} -->
