STATUS: PASS
Line: unit science-grade-3 02 (trusted final read)

Read docs/courses/science-grade-3/s02.md in full, cold, against the frame's unit 2 row (its safety controls for the electromagnet, magnets and balloons), the planting and pollination lines, course-level check 1, the scope's unit 2 section, days.csv rows 17 to 36, the progression rows s3-magnet-static, s3-design-problem and s2-compare-designs, and the context files. Span, sections, kinds, codes, assessed days 31 and 32, the response on day 33, retrieval on days 17, 19 and 25, planting on day 18, pollination on days 27 and 29, and the weather days all match the layers above. The minutes for days 29, 30, 31, 32 and 33 add to 45. The 15 points and the 93 percent figure are right, and the magnet science is correct: steel is attracted by either end, and turning one magnet reverses magnet-to-magnet force. Three FIRMs were found: the scored day 32 item's meeting sample answered the wrong problem, and two safety controls set by the frame were missing or contradicted.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-3/s02.md:76 | FIRM | wrong key | The "meeting definition sample" for day 32's scored toy-car item describes a different problem: a supply box whose lid stays shut, held by attracting magnets. The cars need repulsion and no contact, so the scoring sample contradicts its own item and key (line 63). | Fixed: rewrote the sample for the toy cars: the need, no contact in three gentle approaches, the cars stay in the guide, the four-magnet, ten-minute and six-token limits, same marked ends facing so the cars push apart (a steel bumper would be pulled), stronger when closer, and a changed criterion for one-hand separation. |
| docs/courses/science-grade-3/s02.md:128 | FIRM | unsafe; contradicts frame | Field 8's day 24 electromagnet controls leave out the frame's limits: at most five seconds on then disconnect, at least one minute to cool, observers one meter back, wire ends taped, a normally open switch, eye protection for everyone, and a recorded fallback. The row also names a "current limiter" that the frame and days.csv do not list. | Fixed: the row now lists one D cell, insulated wire with taped ends on a nail, a normally open switch, impact-rated eye protection for everyone, teacher-only handling, at most five seconds on then disconnect, one minute to cool, stop if warm, observers one meter back, and recorded observations if the controls are unavailable. |
| docs/courses/science-grade-3/s02.md:16, :127 | FIRM | unsafe; contradicts frame | The anchor line said "Substitute a comb for latex", which implies a latex balloon. The field 8 static row did not require a latex-free balloon or a latex allergy check, both of which the frame requires. | Fixed: line 16 now names a latex-free, adult-inflated balloon with voluntary hair contact and a comb-and-cloth alternative. Line 127 now says any balloon is latex-free, an adult alone inflates it and removes fragments at once, and latex allergies are checked first. |
| docs/courses/science-grade-3/s02.md:68, :106 | SOFT | spelling | "centimetres" and "aluminium" break the US spelling rule. | "centimeters", "aluminum". |
| docs/courses/science-grade-3/s02.md:56 | SOFT | fact precision | "card 3's hung spoon" does not say what metal the spoon is. Many stainless spoons are barely magnetic. | "card 3's hung steel spoon (a spoon a magnet holds)". |
| docs/courses/science-grade-3/s02.md:66 | SOFT | timing | Day 29 gives 20 of its 28 free minutes to individual transfer records, leaving about 4 minutes, after return and repair, for the consensus model that is the day's goal, plus the exit. | Name the 20 minutes as the consensus-model work, or cut the lid brief to need, criteria and limits only. |
| docs/courses/science-grade-3/s02.md:74 | SOFT | wording | "Interaction score ... four points" then lists two more points (arrows), for six in all. The total of 15 is right. | "six points: four for the testable questions, one for the pull arrow, one for gravity and thread". |
| docs/courses/science-grade-3/s02.md:122 | SOFT | cost | About $25 is at the frame ceiling but above the scope's unit 2 allocation (up to 20). The day 18 set-up is charged to unit 3. | "Allow about $20 ...; day 18 planting stock is charged to unit 3." |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none required. Optional: the scope should say whether its per-unit cost allocations or the frame's ceiling bind a unit plan.
For the layers below:
- u02-2.md day 24 (Demonstration line) names a "current limiter" and lacks the frame controls: five seconds on then disconnect, one minute to cool, observers one meter back, taped wire ends, a normally open switch.
- u02-2.md day 23 Safety and set-up does not say the balloon is latex-free or that latex allergies are checked.

Checked:
- Header facts, sections, kinds (6/1/7/2/1) against days.csv; retrieval rows on days 17, 19 and 25; no readiness, as the frame says.
- Day 31 and 32 items, keys, wrong answers, scoring components (15), minute arithmetic against check_min; day 29 and 30 repair-evidence minutes; day 33 response (45).
- Section exit tickets for days 22, 28, 30 and 33, and the goal map against the days.csv exits.
- Field 8 against the frame's unit 2 safety and planting text and the days.csv supplies and safety; Fast Plants timing (about 14 days to flower, about 40 to seed under constant light).
- Storyline, model revision points, changed-needs element, washers not grams, no student circuits.
- unitplan.py check: PASS on s02.md.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s02.md:76: the day 32 meeting definition sample rewritten for the toy-car problem (repulsion, no contact, the item's limits, changed-user criterion).
2. s02.md:128: the day 24 electromagnet row now carries every frame control.
3. s02.md:16 and :127: the balloon is latex-free and adult-inflated, hair contact is voluntary, latex allergies are checked, and comb and cloth are the alternative.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-3:2": {"docs/courses/science-grade-3/s02.md": "b686272221e1f973"}} -->
