STATUS: FAIL
Line: unit health-grades-9-to-12 13

I read docs/courses/health-grades-9-to-12/s13.md in full, with its facts rendered by plan_facts.py. I judged it against frame.md (the unit 13 row, the goal-slot and readiness lines, the sensitivity reads and the end-of-course check), scope-and-sequence.md (the unit 13 section, response time, the shorter path and sensitivity flags), the days.csv rows for days 47 to 54, the progression rows g9-s-decision-levels-barriers and g8-pa-decision-look-back plus one hop (g9-t-decision-views-process, g9-phw-factors-and-behavior), APPROACH.md, the health lens, DEFAULTS.md and UNIT-PLAN.md. The day span, kinds, codes, HECAT outcomes, retrieval on day 49, card withdrawal on day 50, self-checks, the response on day 50 (unit 12) and day 53 (this unit), the 30-minute sitting with unit 14's readiness check in the last ten minutes, the short path and the safety and loss controls all match the layers above. The six facts are accurate and sourced: the federal youth hours rule of three hours on a school day, Friday included, is right for ages 14 and 15. The arithmetic holds on all three days at 45 and at 40 minutes. As found, the plan had one FIRM: field 7 wrote its own unit 14 readiness item (Isa, tokens, 1 + 7 + 2 minutes), which contradicted the item that unit 14's field 4 owns (Nia, $5, 2 + 6 + 2 minutes). Fixed. The read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/health-grades-9-to-12/s13.md:95 | FIRM | plans of the layer contradict each other; item owned by the wrong unit | Field 7 gave a full readiness item for g6-fn-eating-patterns (Isa, tokens, 1 + 7 + 2) that differs from the item in s14.md field 4 (Nia, $5, 2 + 6 + 2), which owns it under UNIT-PLAN.md field 4. A teacher would not know which item to give on day 51. | Replace the paragraph with a pointer: "The last ten minutes, after self-check 2. The item, its key, its minutes and the day 52 reteach are unit 14's (s14.md, field 4); give that item as written there." (done) |
| docs/courses/health-grades-9-to-12/s13.md:103, 150 | SOFT | check case not fully unseen | The family note's home talk ("how a fictional teen could ask for help moving a table") and the day 50 model ("decline a solo table move") rehearse the same decision as the day 51 check case (Teo's heavy table), and F5 and V are also about tables. | Make the home talk a family driving agreement for a fictional new driver, and change the day 50 model to another strain hazard (for example, stacking chair carts). |
| docs/courses/health-grades-9-to-12/s13.md:51 | SOFT | one ask | Item 1 asks for compare, choose, plan, trace at five levels and check, all in one item. It is the decision skill as a performance task, so this is a matter of taste. | Split it into 1a (choose and plan, with the look-back) and 1b (trace at five levels). |
| docs/courses/health-grades-9-to-12/s13.md:141 | SOFT | time is tight | On day 50, F3 to F6 (licensing stages, burns, lifting, youth hours) and the judgment model share 9 minutes, about 2 minutes a fact. It can run, but it is tight. | Give F3 in the 5-minute family agreement opening and keep 9 for F4 to F6 and the model. |
| docs/courses/health-grades-9-to-12/s13.md:61 | SOFT | wording | "Offer impersonal edits to safety notices for the short items" is unclear. | "For the short items, a student may take a reworded case with no injury named; every question stays." |
| docs/courses/health-grades-9-to-12/s13.md:172 | SOFT | wording | The candidate line names "the school nurse's office as a place to arrange" first aid and CPR training. The frame asks for one line naming where a school can add training. | "On day 50, one line: a school can add first aid and CPR training through its nurse or a local training provider." |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (no section plans for unit 13 exist yet). The day 53 retry of unit 13's not-yet step sits in s14.md's day 53 row, as it should.

Checked:
- Header, day span 49 to 51, one section, kinds (understanding 2, check 1). The day list matches days.csv (unitplan.py PASS).
- Codes NHES.S5.12.5 and S5.12.7 by day. HECAT.S HBO1, 3, 4, 5, 6 and 8 by day. Standards in our own words only.
- Carried models: decision-steps and influence-check, held by the teacher on day 49, by pairs on days 49 and 50, withdrawn before E50, absent on day 51.
- Retrieval on day 49 (5 minutes) matches the days.csv retrieves column. No readiness check before the unit (correct).
- Frame and scope: the 30-minute sitting, unit 14's readiness in the last ten minutes, the goal slot moved to day 54, the first aid and CPR candidate kept on day 50, driver education left out, and the end-of-course check samples S5.12.5.
- Safety and sensitivity: no crash images, a way out for students affected by loss, disclosure steps, the nurse or counselor offered privately, no personal stories, the family note in English and Spanish with the 18-or-over rule.
- Facts F1 to F6 checked against my knowledge of the NHTSA teen driving and seat belt guidance, the OSHA restaurant eTool and the DOL Fact Sheet 2A (July 2010). All are accurate, with each source named.
- Check items: each part has an item, plus one facts-in-use item per fact and one valuing item scored on the fact. Every item has look-fors, a meeting sample and a miss with its error letter. Each is assessed after it is taught.
- Time: day 49 is 4+5+10+15+5+6=45; day 50 is 5+5+9+15+7+4=45; day 51 is 30+5+10=45. The short path is 40, with a 25-minute sitting, as the scope sets.
- The APPROACH fields are present: standards, outcomes, three objectives, one skill with steps, dated facts, scenarios, teacher-views note, help, words and frames, access.
- unitplan.py check: PASS.

Not checked: section plans, days, items. The source URLs could not be opened from this session (hosts refused by the network); the expert read opens them.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s13.md field 7 (line 95): the duplicate unit 14 readiness item was replaced with a pointer to s14.md field 4, which owns it.
unitplan.py check: 0 failures on s13.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-9-to-12:13": {"docs/courses/health-grades-9-to-12/s13.md": "66caccb768a8c43d"}} -->
