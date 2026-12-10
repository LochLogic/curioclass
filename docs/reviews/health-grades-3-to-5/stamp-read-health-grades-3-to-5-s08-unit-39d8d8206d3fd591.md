STATUS: FAIL
Line: unit health-grades-3-to-5 8

I read the written and rendered unit plan against the frame, scope and sequence, day rows, progression handoffs, named standards and health planning guidance. The cold read found four hard faults. Two affected assessment and were fixed in the plan. Two remain in its generated facts. Both can be seen by running `plan_facts.py health-grades-3-to-5 s08.md` on the revised plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:8 (rendered line 14) | FIRM | Indicator ownership | The generated field says NHES.S1.5.1 begins here and is assessed later. Grade 3 unit 5 owns it, day 24 assesses it, and day 29 samples it again. The written day 34 objectives give the correct owner. | Render “practiced here, owned and assessed in grade 3 unit 5” for NHES.S1.5.1. Keep the later-owner wording for NHES.S7.5.2, which belongs to grade 5 unit 15. |
| s08.md:26 (rendered lines 51 to 53) | FIRM | Prior use | The “Last used” column gives day 24 for the goal sentence, growing a strength and the alone-or-together choice. The required grade 3 year-end check on day 29 explicitly asks all three. | Show day 29 as the last scheduled whole-class use for these three skills. Keep the retrieval placements on days 31 and 32. |
| s08.md:44 and 49 | FIRM | Reused assessment case | Day 31 already offers Inez a quiet break after her club packs up. Item 1 changed the club to a garden, but its meeting example still used a quiet break when the tools were put away. A student could carry the practiced plan straight into the check. | Fixed. Ari now plans for enough sleep during a week of early school greetings. The new key demonstrates actions, a resource and a progress check in that setting. |
| s08.md:73 | FIRM | Exit key | The day 31 prompt asks why the reminder fits. A response naming a timed action, reminder and check could meet every original look-for while omitting the reason required on an Understanding day. | Fixed. The key now requires a reason linking the chosen reminder to the screen break. |
| s08.md:35 | SOFT | Retrieval wording | “Who might take part” invites a name. The key expects a choice about working alone or with help and a reason. | Ask “What makes working alone or with someone a good fit for Kit tonight?” |

Counts: 4 FIRM, 1 SOFT.

For the layer above: The lead should correct the generated ownership note for NHES.S1.5.1 and the three last-use dates in field 4. Use frame.md lines 312 and 315 for ownership and days.csv lines 25 and 30 for evidence of assessment. Include course-level checks when determining last scheduled use. The frame, scope and progression already identify the intended content.

For the layers below: none.

Checked:

- All four printed day rows match the six displayed CSV columns word for word. Section 8.1 owns days 31 to 34 and all eight check items. The retrieval days, assessed codes, course checks on days 44 and 59, response days, and grade 5, SEL and PE handoffs agree.
- Day 31 models the goal-plan steps. Day 32 gives pairs the card and time for feedback. Day 33 withdraws it before independent application. Day 34 keeps the card and worked examples out of sight. The day 34 goal calls for “the student's own plan (or a character's) scored on the plan steps,” and the frame asks for “a goal plan with actions, resources and a way to check progress.” The revised item retains that demand.
- Checked the three exits, eight assessment prompts, look-fors and meeting and nonmeeting samples. The valuing item scores the reason. The daily-activity key needs at least 25 additional minutes because 20 + 15 + 25 = 60.
- The four 30-minute lessons use simultaneous individual or pair work. Day 34 uses 2 + 8 + 4 + 10 + 3 + 3 = 30 minutes, including two minutes per short fact item. Marking follows class at 30 × 3 = 90 minutes. One response step uses the day 35 exit.
- Checked the six HECAT outcomes and four named NHES indicators, the character option, private plans and self-checks, clear movement space, water, stopping for pain, seated participation, five-minute cleanup and the bilingual family task with a school-adult option. Unit 8 is core and assumes no sensitive unit.
- Checked the cited dates and activity claims against the [CDC child activity guideline](https://www.cdc.gov/physical-activity-basics/guidelines/children.html), the [American Heart Association warm-up and cool-down guidance](https://www.heart.org/en/healthy-living/exercise-and-physical-activity/fitness-basics/warm-up-cool-down) and the [American Academy of Pediatrics injury-prevention guidance](https://www.healthychildren.org/English/health-issues/injuries-emergencies/sports-injuries/Pages/Sports-Injuries-Treatment.aspx).

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Replaced the practiced rest situation in day 34 item 1 and matched its sample answer to the new case (s08.md lines 44 and 49).
2. Required the reason for the reminder in the day 31 exit key (s08.md line 73).

unitplan.py check: 0 failures on s08.md. Result after fixes: FAIL. The checker printed `PASS docs/courses/health-grades-3-to-5/s08.md` and no unit 8 section lines. The two generated factual discrepancies remain.

<!-- read-hashes {"unit:health-grades-3-to-5:8": {"docs/courses/health-grades-3-to-5/s08.md": "39d8d8206d3fd591"}} -->
