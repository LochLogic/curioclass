STATUS: PASS
Line: unit social-studies-grade-3 05 (trusted final read)

Read cold: docs/courses/social-studies-grade-3/s05.md in full, against the frame's unit 5 row, seams, models, check 2 and cross-subject lines, the scope and sequence's unit 5 section and course-level checks, days.csv days 90 to 124, the progression rows ss3-timeline, ss3-first-meetings, ss3-early-colonies, ss3-colonial-daily-life, ss3-slavery-colonies and ss3-sea-trade, the social studies lens, STANDARD.md, DEFAULTS.md and the cited MA and C3 codes. As found the plan failed on four FIRMs: day 120 gave the first-half codes "no new prompt" where days.csv and the scope say they return as one short prompt each; day 120's claim (Q8) was built on the 1621 Mourt's Relation terms and the Seloy card, both taught (days 97, 103, 118), where days.csv asks for sources not seen before; the generated day list had drifted from days.csv on days 98, 104 and 119; and the plan never placed the progression row's "African and Native people were enslaved". All four are fixed in the plan; the arc, safety controls, day span, sections, kinds and codes otherwise agree with the layers above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:64, 68-75 | FIRM | contradicts layer above | Day 120 said the first-half codes "get no new prompt"; days.csv day 120 goal and note and the scope say they return as one short prompt each (and the timeline with overlapping developments) | Added S1 to S8, one new invented case per first-half code (D2.His.1, MA.3.T3.1 to 3, MA.3.T4.1, a, b, c), and re-timed the day: 2 + 8 + 27 (Q1 to Q7 3 each, Q8 6) + 1 + 2 = 40 |
| s05.md:86, 97, 98, 100 | FIRM | contradicts layer above / not a new case | Q8 used the 1621 Mourt's Relation terms (taught 103, 117, 118) and the Seloy card (taught 90, 97; the food-dependence detail was day 97's exit) in a task days.csv says is "from two sources not seen before" | Q8 now uses dossier A's fresh Waterhouse passage and dossier B's fresh Pamunkey passage; the two taught cards removed from the dossiers; line 100 says why |
| s05.md:265, 271, 286 | FIRM | mechanical field wrong against data | Day list (marked "from days.csv, do not edit") differed: day 98 goal "Wahunsenaca" (data: Wahunsonacock) and its note lacked the ss2-nation-of-immigrants retrieval; days 104 and 119 notes lacked "compressible (shorter block)" | Rows corrected by hand to the data (plan.py tables not run, so no other unit is touched) |
| s05.md:17 | FIRM | progression row not placed | ss3-slavery-colonies: "African and Native people were enslaved, and some Africans lived free"; the plan named only Africans | Added: day 111 names African and Native people as enslaved (before 1700 most enslaved people in Boston were Native American, Boston slavery exhibit), with some Africans free |
| s05.md:97 | SOFT | source | "All thirteen by the 1750s" law summary had no named source (true: Georgia, 1751) | In the line already edited: Massachusetts 1641 credited to the Boston exhibit; the thirteen marked "source to check" |
| s05.md:83 | SOFT | item gives answer away | Q7's diagram is captioned "forced transport from Africa ... sugar made by forced labor", so the caption answers the question | Keep the caption off the student diagram; put it in the teacher key |
| s05.md:80 | SOFT | item gives answer away | Q5's law card states the answer ("all thirteen ... including Massachusetts") | Ask Q5 from the Atkins and a northern labor record, with the law card read afterward |
| s05.md:88-89 | SOFT | extra codes | Day 120 table scores D1.1 and D1.4, which days.csv does not list on day 120 | Mark them as unit-rubric evidence, not day 120 codes |
| s05.md:106, 147-153 | SOFT | wording | Goal map rows for 90 ("dock card") and 117 (names two sources) describe different exits from the exit table (Seloy importance; Inquiry Link Card); day 111 card called "Charlestown" in one table, "Northern" in the other | Align the goal map to the exit table |
| s05.md:106 | SOFT | exit reuses hook case | Day 90 exit stem restates the Seloy hook | Use a fresh settlement detail |
| s05.md:27 | SOFT | handoffs | Returns name units 6 and 7 only, not the frame's grade 4 and 5 receivers (ss4-exploration, ss4-choice-and-force, ss5-slavery-colonies) | Add one clause naming them |

Counts: 4 FIRM, 7 SOFT.

For the layer above: none
For the layers below:
- items.csv day 120 (s05-Q*, s05-R*) has no first-half short prompts; add S1 to S8 as now in the plan.
- items.csv s05-Q8/Q8b and u05-8 must use dossier A's fresh Waterhouse passage and dossier B's fresh Pamunkey passage, not Mourt's 1621 terms or the Seloy card; drop those cards from the packets.
- u05-8 day 120 timing must follow 2 + 8 + 27 + 1 + 2.
- u05-6 day 111 should name Native as well as African enslaved people.
- items.csv s05-Q1b calls the Native leader "Captain U ... she"; the plan has "Sachem U" (check which is meant).

Checked:
- Day span 90 to 121, eight sections and their days, kinds (19/3/7/2/1), codes per day, assessed days 105 (mid) and 120 (end), respond 121, retrieval days 90, 91, 98, 113, against days.csv and the scope.
- Frame safety: no reenactment, role play or simulation; slavery legal and cruel, enslaved people named as people, own words (1774 petition); conversion told without judging religion; King Philip's War named briefly on 106; sensitivity read noted.
- Inquiry arc: compelling question answerable more than one way; supporting questions co-written on 90; 1622 war from both sides; harvest from the record and from Wampanoag sources.
- Exits and check items for one ask, new case, kind and timing; day 104, 105, 119 and 120 minute arithmetic.
- Facts: Seloy 1565, Jamestown 1607, Plymouth 1620, Champlain 1608 to Quebec, Cabot 1497, Samoset Abenaki, Waterhouse 1622 title, Smith 1616, Atkins 1670, Massachusetts slavery law 1641, Georgia 1751, 25 May 1774 petition, century arithmetic.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. s05.md:64, 68-75: day 120 re-timed; S1 to S8 added for the first-half codes.
2. s05.md:86, 97, 98, 100: Q8 moved to the unseen Waterhouse and Pamunkey passages; taught cards removed from the dossiers; law summary sourced.
3. s05.md:265, 271, 286: day list rows set to days.csv.
4. s05.md:17: Native and African enslaved people named for day 111.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-grade-3:5": {"docs/courses/social-studies-grade-3/s05.md": "1d64331653fd5ce0"}} -->
