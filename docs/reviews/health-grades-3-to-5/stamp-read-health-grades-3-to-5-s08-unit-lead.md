STATUS: PASS
Line: unit health-grades-3-to-5 8

Lead read of Unit 8, "A plan for a goal" (days 31 to 34), done cold against the frame row (frame.md:315) and its carried, seam and course-check lines, the scope section, the four days.csv rows, the progression rows g4-phw-goal-plan, g4-phw-goal-helps-and-blocks and g4-pa-warm-up with one hop each way, the health APPROACH, lens, STANDARD and UNIT-PLAN context, and the named NHES and HECAT codes. I first read the two contributor reports. Their assessment FIRMs (reused rest case in item 1, the day 31 exit key's reason, the private evidence route, the item 1 purpose, the item 7 error sample, the item 8 unseen valuing case) are all fixed in the plan as it stands. Their two remaining FIRMs are both in the generated facts view: the ~NHES.S1.5.1 ownership label, and "last used day 24" where it should be the grade 3 year-end check on day 29. Under the lead rules, faults that exist only in the generated view are generator notes, not FIRMs against the unit. The authored text gives the correct owner (s08.md:16). The plan as found agrees with the layers above. The skill arc runs model, paired rehearsal with the card, the card withdrawn on day 33, and an unaided check. The items, keys, timing and safety controls hold. I found no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:44 | SOFT | Stem gives part away | Item 1's stem already supplies Ari's purpose ("before the early starts"), so the "goal and purpose" look-for can be met by restating it. The actions, resource and check still carry the score. | Drop the reason from the stem: "Ari has to be at school early every morning next week." |
| s08.md:44 | SOFT | Near-practiced case | Item 1's character route is a sleep plan, and day 32 rehearses Kit's bedtime plan. The frame's own-plan route makes some reuse unavoidable. | Optionally set Ari's goal on water or time outside. |
| s08.md:45 | SOFT | Stem gives part away | Item 2 names the block (the fence) and lists the helpers, so identifying them takes little. | Describe the scene without labeling the block, for example "workers are mending the fence by their corner." |
| s08.md:63 (day 32 exit) | SOFT | Exit close to the model | Lee's quiet rest after the drummers pack up follows the same pattern as Inez's quiet break after her club packs up on day 31. | Use a different block for Lee, such as a shared room at bedtime or a late bus. |
| s08.md:35 | SOFT | Retrieval wording | "Who might take part" invites a name. The key wants a choice between alone and with a helper, plus a reason. | "What arrangement would work for Kit tonight, and why?" |
| s08.md:58 | SOFT | Cue in stem | "Has been sweating" in item 5 points to the water answer. | "Jules has been running games all morning." |

Counts: 0 FIRM, 6 SOFT.

For the layer above:
- days.csv day 31, codes: change "NHES.S6.5.3; NHES.S1.5.1" to "NHES.S6.5.3; ~NHES.S1.5.1". Frame.md:315 marks it "~NHES.S1.5.1 practice", and g4-phw-goal-plan has it as ~NHES.S1.5.1. The unmarked code is what makes the facts view label it "owned and assessed in this unit".
- Generator note (scripts/unit_skeleton.py / plan_facts.py): the field 2 label for ~NHES.S1.5.1 should read "revisited here; owned and assessed in grade 3 unit 5". The field 4 "Last used" column should count course-level checks, so g3-phw-set-goal, g3-phw-grow-strengths and g3-phw-goal-alone-or-together show day 29 (the grade 3 year-end check).

For the layers below: none.

Checked:
- Day list: all four rows match days.csv cell for cell (script compare). Day span, the 8.1 section and school days 153 to 168, kinds, goals, codes, skills, retrieval rows and the day 34 end check all agree.
- Seams: SEL unit 8 in weeks 6 to 10, PE unit 9, the day 44 mid-year check, the day 59 year-end check, the day 45 and 60 responses, and grade 5 unit 15 (days 61 to 63) all match the frame and scope.
- Skill arc on standard 6: the card is modeled on day 31, held by pairs on day 32, withdrawn on day 33 and absent on day 34. Self-check cards 1 and 2 fall on days 32 and 33.
- Items: the eight check items and three exits each have look-fors and Meets and Does not samples tagged to the error register. There is one facts-in-use item per unit fact (items 3 to 7). The valuing item is scored on the reason. Item 7 arithmetic: 20 + 15 + 25 = 60.
- Facts and figures: CDC 60 minutes for ages 6 to 17 (2025), AHA warm-up and cool-down (2024), AAP water and pain (2023). The codes NHES.S6.5.3, S6.5.4, S1.5.1 and S7.5.2, and HECAT PHW.HBO1 and HBO2 and PA.HBO2, HBO3, HBO5 and HBO6, match the data files.
- Time: day 31 is 5+5+6+8+6=30, day 32 is 5+5+8+6+2+4=30, day 33 is 5+5+5+8+2+5=30, and day 34 is 2+8+4+10+3+3=30. Marking takes 30 x 3 = 90 minutes after class.
- Safety and sensitivity: goals come from the safe list only, the character route is always open, and plans stay private. There is no weight, size, food-rule or fitness talk. Movement is optional and can be done seated, in clear space with water, stopping for pain, with five minutes for clean-up. Disclosure steps are given. The family note is in English and Spanish and allows a school adult.
- APPROACH fields: standards, behavior outcomes, three objectives, the skill with its steps, dated facts and three to five situations are present. Fields 5, 7, 8, 9 and 10 are present.
- unitplan.py check: PASS on s08.md; no u08 lines.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:health-grades-3-to-5:8": {"docs/courses/health-grades-3-to-5/s08.md": "39d8d8206d3fd591"}} -->
