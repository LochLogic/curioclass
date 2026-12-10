STATUS: PASS
Line: unit health-grades-k-to-2 2

I read the Unit 2 plan with its rendered facts, against the course frame, scope and sequence, day records, progression, standards and health guidance. The revised plan fits the six existing sessions, teaches and withdraws both cards before independent evidence, and checks both owned indicators in new situations. Two assessment faults were fixed and rechecked.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/health-grades-k-to-2/s02.md:50 | FIRM | Assessment evidence | The first version of item 4 gave the two colors in the prompt, then counted naming them as evidence. | Offer ungrouped pictures with several produce choices, including two of the same color. Ask the child to select two different colors and name the pair. |
| docs/courses/health-grades-k-to-2/s02.md:52 | FIRM | Assessment prompt and guide | The first version of item 6 scored how a habit helped the group but asked only for the habit. | Explicitly ask how the habit helps the group, then score the fact behind the child's separate choice for Sol. |

Counts: 2 FIRM, 0 SOFT. Both FIRM findings were fixed.

For the layer above: The kindergarten mid-year row in `frame.md:269` calls for sorting a new set into helps or hurts. `scope-and-sequence.md:180` and `days.csv:13` specify the different pick-one format on day 12, using unit 1's habits. Update the frame row to say “pick the one picture that hurts and say why.” Day 11 keeps the unit sort. Two generated read-view notes also need correction in the kit. In Field 2, the two tilde indicators are revisits of Unit 1. In Field 5, the day 11 note reserves the last five minutes for response. The five-minute figure is currently rendered as an item budget. Neither rendering appears in the written plan.

For the layers below: Carry the day 10 solo sort and habit choice through to the section and day plans. Keep the day 11 response boxes for items 1 and 2 easy to scan and provide pictured reasons or scribing where students need them. The later health expert, sensitivity, safety and key reads have their own scope.

Checked:

- Days 6 to 11, section 2.1, five Understanding sessions and the day 11 assessment. The saved day list exactly matches the generated table. Retrieval covers sleep on day 7 and washing and sleep on day 9. Day 10 rehearsal and feedback precede the card-free assessment.
- Day 10 fits 30 minutes, with the five-minute pair rehearsal and a separate solo exit. Day 11 has 3 minutes for setup, 19 for six parallel items, 3 for collection and a scan, and 5 for response. Full marking follows outside class. Day 13 uses the record to group further response.
- NHES indicators and HECAT modules checked at their source. The 2021 Food and Nutrition module includes PreK to 2 hunger and fullness (FN1.2.10). Health facts checked against the specific pages listed in Field 10. An inaccessible USDA web page was replaced with the accessible USDA preschool guide. No item relies on “browser check” or “from memory.”
- Picture-only food work covers the same task as optional tasting. Tasting depends on school clearance and private allergy checks. Water and movement have supervision and access controls. Scenarios and the bilingual home task use fictional characters.
- `python -X utf8 scripts/check_safety.py` reported all tools clean. UTF-8 with LF verified. The course gate is assigned to the runner.

Not checked: section plans, days, items. Local classroom conditions and student work were not observed.

The read found 2 FIRM. Fixed in the unit plan and re-checked:

1. Item 4 now asks students to choose and name two different produce colors without supplying a model answer.
2. Item 6 now asks for the group benefit the guide expects and asks separately for a reason grounded in a health fact.

unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-k-to-2:2": {"docs/courses/health-grades-k-to-2/s02.md": "9f1ea9fa859f457f"}} -->
