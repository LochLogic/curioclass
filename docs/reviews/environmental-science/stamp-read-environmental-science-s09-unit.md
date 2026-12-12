STATUS: PASS
Line: unit environmental-science 09

I read s09.md in full with its rendered facts, the relevant frame and scope, all 20 calendar rows, the three progression rows and their four direct prerequisites, named standards and science planning guidance. The plan initially failed on field controls, two unsupported details and a unit error. The investigation, design and public decision form a coherent project. All four hard faults were repairable within the plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s09.md:184 | FIRM | Field controls | Days 140 and 141 require the controls of the sampling method reused. Avoiding plants and checking plans omit Unit 1's pre-count hazard identification, action on allergies and no-tasting rule. | Show local stinging or blistering plants before counting, follow private allergy plans including bee and plant allergies, and forbid tasting. |
| s09.md:67,97 | FIRM | Spatial test | Subtracting 30 from 110 gives 80 square feet. A 4 by 20 strip also has that area and cannot hold the keyed 6 by 10 bed. The example never establishes the assumed 8 by 10 rectangle. | Give an 11 by 10 foot strip and reserve a 3-foot band along a 10-foot edge. |
| s09.md:88 | FIRM | Units | Item 1 measures runoff in square feet. The criterion measures contributing roof area. | Say “divert runoff from at least 200 square feet of roof.” |
| s09.md:29 | FIRM | Source date | The [city evaluation, table 2-1](https://water.phila.gov/wp-content/uploads/files/gccw-year-10-eap.pdf#page=12) gives conditions through December 2021. It does not support saying the city reported those results by then. | Date the report May 2022 and the modeled progress December 2021. |
| s09.md:138 | SOFT | Exit evidence | Day 147's selection alone leaves the distinction between predicted effects and legal authority implicit. Item 10 checks it later. | Ask students to select the route whose stated rationale separates a prediction from a binding rule. |

Counts: 4 FIRM, 1 SOFT.

For the layer above: none
For the layers below: none

Checked:
- All 20 day-list rows match days.csv word for word. Sections span 7, 3 and 10 days. Kinds total 4 understanding, 14 application, 1 check and 1 respond. Retrieval only, including the grade 11 supports. Check 3 does not rescore this unit.
- Reviewed the anchor, model revisions, design cycle, new access overlay, 18 exit shapes, 13 scored prompts, owners, look-fors, paired samples, error moves and the feedback and revision sequence. The report is scored on 151, presentations on 153 and both get one response on 155.
- Day 139 takes 5 + 10 + 7 × 3 + 9 + 5 = 50 minutes. Field days take 8 + 20 + 7 + 5 + 10 = 50 in parallel. Day 153 covers 5 × 4 + 2 × 5 = 30 students. Each slot takes 90 + 60 + 5 × 35 + 35 = 360 seconds, and 4 + 7 × 6 + 4 = 50 minutes.
- Checked the city plan, greened acre and modeled annual overflow figures, [sizing worksheet](https://www.clemson.edu/extension/raingarden/files/rain-garden-manual.pdf#page=13), [residential cost range](https://www.fairfaxcounty.gov/soil-water-conservation/rain-garden-myths), field precautions, privacy, supplies, cost and partial credit limits for supplied data.
- Before and after edits, unitplan.py returned PASS docs/courses/environmental-science/s09.md and no u09 section lines.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Field 8, line 184 carries the reused sampling controls into both visits.
2. Field 5, line 67 leaves (11 − 3) × 10 = 80 square feet. The 60-square-foot bed at $600 fits. The 100-square-foot bed at $1,000 fails the new space limit.
3. Field 5, line 88 attaches the area to the roof, matching the design brief.
4. Field 2, line 29 separates the reporting date from the modeled period and retains the annual figures of 3,080 and 2,044 million gallons.
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.
<!-- read-hashes {"unit:environmental-science:9": {"docs/courses/environmental-science/s09.md": "5dc59be1df22ec39"}} -->
