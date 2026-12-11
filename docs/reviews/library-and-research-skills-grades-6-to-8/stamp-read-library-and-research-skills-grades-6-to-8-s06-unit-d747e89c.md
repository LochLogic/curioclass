STATUS: FAIL
Line: unit library-and-research-skills-grades-6-to-8 6

I read s06.md and its rendered facts against the grade 7 frame, scope and sequence, day rows, progression and library guidance. The cafeteria records support a complete inquiry before the science host begins. The as-found plan had four hard faults. Two were in the directions for collecting and scoring student work. Two remain in the facts displayed with the plan, even though the curriculum sources give the correct ownership and safety coverage.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:92 (rendered line 144) | FIRM | Sensitivity coverage | The generated list directs the sensitivity reader to day 30 alone. The day 32 and 33 rows explicitly carry the food flag forward. The scope, lines 151 to 152, applies it every day. | Render the food and meals flag for days 30 through 34, including flags carried forward from another day. |
| s06.md:6 (rendered lines 14 and 18) | FIRM | Standards ownership | The generated field says III.A.2 and I.C.3 begin here and are owned later. The frame's unit 6 row and the progression place ownership in grades 6 and 4 respectively. Field 2's written limits already give the correct grades. | Label III.A.2 as review from g6-team-product and I.C.3 as review from g4-revise-from-advice. Derive the timing from the owning row. |
| s06.md:76 | FIRM | Assessment after a unit is skipped | A class following the unit 5 leave-out bridge on line 35 would still receive the unit 5 comparison and citations on day 35. Scope lines 270 to 271 say to drop a skipped unit's items. | Omit each skipped unit's items. If unit 6 was skipped, retain only the samples from earlier units the class studied. |
| s06.md:12 | FIRM | Individual assessment evidence | Item 1 requires each writer to credit a prior edit. Five writers could follow the group drafting directions by contributing five independent first entries. Saving the assembled page would give the teacher no earlier edit that any of the five built on. | Have each writer pass a coded first entry one place, build on the entry received, credit its editor and retain both versions. |
| s06.md:76 | SOFT | Marking time | The estimate covered the unit 6 products and written item. It omitted marking the earlier-unit samples that also place students into day 36 groups. | Allow two additional minutes per student for those samples. The full check then takes an estimated 180 minutes to mark for 30 students. |

Counts: 4 FIRM, 1 SOFT.

For the layer above: The frame, scope, day rows and progression need no edits. Two shared rendering changes are needed. Show the earlier owning grade for each carried standard in field 2 and the full five-day food-sensitivity span in field 10.

For the layers below: none.

Checked:

- All five day-list rows match days.csv word for word. Days 30 through 34 belong to section 6.1, with three Understanding and two Application days. I checked the skills and codes by day, the four owned codes, both carried codes, the six AASL phrases and the handoffs in both directions. Days 31 and 32 hold the retrievals. Day 29 has no readiness check.
- The four invented May 8 records identify their makers and distinguish counted portions from a hypothesis about timing. Students search, judge, cite, share with the office and reflect. The packet includes student and staff voices. I checked the closed search, device stop rule, adult response, private editor codes, anonymous poll and disclosure procedure. No real site or individual case is assigned.
- The full card comes away on day 32 and the response strip halfway through day 33. All five unit 6 assessment entries have look-fors and meeting and nonmeeting samples. Four use individually attributable work drafted before feedback and revision. The fifth asks for an individual proposal supported by an unseen rehearsal record. The three show-me exits use fresh cases. The inquiry days collect the writer's revision and contribution to the shared product.
- With six groups of five working in parallel, day 32 uses 10 + 3 + 18 + 5 + 3 = 39 working minutes. Day 35 uses 10 minutes for the written unit 6 item, 25 for earlier-unit samples and 4 for directions and transitions. Three minutes at either end bring each session to 45. Day 36 assigns response by missed step before the grade 8 reflection.
- I checked the subject's unit fields, including the bilingual family note, the print path, source-set voices and the logic-model reference. The course has no DEFAULTS.md. The checker returned `PASS docs/courses/library-and-research-skills-grades-6-to-8/s06.md` and no line naming a u06 section file.

Late leans:

- (d) Stands as written. g7-group-solutions uses the cafeteria records from week 22 through day 32 in week 25. The optional science host, s7-human-impact-design, starts in week 26. The class can use its findings on days 33 and 34 or finish with the same cafeteria records.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Field 2, day 32, now gives all five writers in each group a peer edit to build on and saves the evidence item 1 scores.
2. Field 7, day 35, now drops skipped-unit items. The same line includes the marking allowance for earlier-unit samples.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL. The two generated fields still contradict their sources.

<!-- read-hashes {"unit:library-and-research-skills-grades-6-to-8:6": {"docs/courses/library-and-research-skills-grades-6-to-8/s06.md": "d747e89c23c75d69"}} -->
