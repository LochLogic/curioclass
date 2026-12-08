STATUS: PASS
Line: section social-studies-grade-4 7.1 (trusted final read)

Read cold: docs/courses/social-studies-grade-4/u07-1.md in full and all 18 pieces of the node (cards-137 to cards-141, end-record, evidence-sheet, exit-137-record, exit-masters, family, group-record, locator, opener, question-board, record, repair-cards, teacher-key, town-pictures). Judged against s07.md, days.csv rows 137 to 141, the items.csv rows the section claims (X137a, X137b, X138 to X141, RET137, P137, P137-questions, P137-evidence, F138 to F141, C1-1 to C4-5, A2a, A2b), DEFAULTS.md, UNIT-PLAN.md and AGENTS.md. The days, kinds, codes, exits, owned items (C1 to C4, A2), minutes (each day 40) and safety and sensitivity controls agree with the unit plan and days.csv. Exits are one ask each, new cases, keyed fairly, and kept out of practice. One FIRM was found: the plan taught 1822 Irish canal builders as the "early European-settler" example. That is a historical category error: they are the later-immigrant example, and the early settlers on the day 138 card are the English at Plymouth. It is fixed in the plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-4/u07-1.md:99, 157, 162 | FIRM | wrong content | 1822 Irish canal laborers (IR-T) were called the early European-settler example and the source of "a supported European-settler contribution". They are later immigrants. The early settlers on cards-138 are the English at Plymouth (MW-T, 1620). | Fixed: MW-T's Plymouth card is now the early European-settler record (settlement on Wampanoag land, named plainly, never praised). IR-T is the later-immigrant example in the day 138 block, the field 11 table and the closing note. |
| docs/courses/social-studies-grade-4/u07-1.md:141 (field 4 table, B row) | SOFT | weak model | B (choice and force) is shown on 138 "from BOS", but the BOS card (abolition meetings) holds no choice or force evidence. | Show B on 138 with the E138-free repair-cards Choice line, or move it to 139 with F139. |
| courses/social-studies-grade-4/u07-1/cards-141.md:25; data/plans/.../items.csv s07-P141 | SOFT | fact to check | The NIX card gives Lawrence A. Nixon's arrival in El Paso as 1907. Other accounts give 1910. A web search did not settle it. | Source to check: open the TSHA page (s07-NIX) and correct the card and the P141 answer if the page says 1910. |
| docs/courses/social-studies-grade-4/u07-1.md:126, 132 | SOFT | clarity | "Adult context" for the Buffalo Soldiers' warfare against Apache nations reads as teacher-only, but the unit plan says "Teach both". The day file does tell the class after the exit. | Write "after collecting E141, tell the class..." in place of "separate adult context". |
| docs/courses/social-studies-grade-4/u07-1.md:83 to 124 | SOFT | prep | The "Before class" lines name cards and the evidence sheet but not exit-masters or exit-137-record. The opener and days cover this. | Add "and today's exit master (137: exit-137-record)". |
| courses/social-studies-grade-4/u07-1/family.md:35 | SOFT | spelling | "imagenes" is missing its accent. | "imágenes". |
| data/plans/.../items.csv s07-C2-1 | SOFT | wording | The key calls Sequoyah a "Cherokee scholar". He was a silversmith who created the syllabary. | Item row owner: "Sequoyah, a Cherokee silversmith: Cherokee syllabary" (not scored differently). |

Counts: 1 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above: none required. Optional: items.csv s07-C2-1 answer wording (SOFT above). wrongs.csv gives X139's wrong answer under I, while the plan uses A. Both letters are in the unit plan, so nothing needs to change.
For the layers below: d138 should name the English at Plymouth as early European settlers and the Irish as later immigrants, if it labels them.

Checked:
- Day rows 137 to 141: goals, kinds, codes, minutes (40 each), shows ids, retrieval (ss3-community-history), Return and repair routing.
- Exits E137a, E137b and E138 to E141 against s07 field 5 daily evidence and the items rows: wording, keys, wrong answers and goal-map shapes. The exits are not given away by the practice cards.
- Owned items C1 to C4 and A2 against unit field 5. The strips are sealed, and no reserved contribution appears in cards-137 to cards-141.
- Card facts: Mashpee deed 1665 and 1685, Plymouth 1620, African Meeting House, Lowell 1822, St. Augustine 1565, Tampa 1902 club, College of Menominee Nation institute 1993, Ida B. Wells 1913, Santa Fe 1610, Dona Ana 1843, Mescalero Tribe members. Living nations are named in the present.
- Sensitivity: forced labor named plainly, no disclosures, no role play, no sacred material. The family note matches unit field 9.
- Built teacher-key block untouched. printday.py and keypages.py checks: no FAIL.
Not checked: day files (only d137 and d141 were opened, to confirm findings).

The read found 1 FIRM. Fixed and re-checked:
1. u07-1.md, day 138 Regional evidence line, field 11 day 138 row and closing note: early European settlers = English at Plymouth (MW-T); IR-T = later immigrants.
Checks: unitplan.py PASS for u07-1.md; plan.py no lines naming the section; gate.py 0 new failing lines (the first edit's mention of "1620" raised one note, and the wording was changed to clear it). Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:7.1": {"courses/social-studies-grade-4/u07-1/cards-137.md": "1f3eff70432b02da", "courses/social-studies-grade-4/u07-1/cards-138.md": "b71b834dd90f3179", "courses/social-studies-grade-4/u07-1/cards-139.md": "5f46b5739b03404b", "courses/social-studies-grade-4/u07-1/cards-140.md": "dc56d54dc252c81c", "courses/social-studies-grade-4/u07-1/cards-141.md": "84004b74258c1762", "courses/social-studies-grade-4/u07-1/end-record.md": "9feed37ad9d2ef09", "courses/social-studies-grade-4/u07-1/evidence-sheet.md": "e6e6b9f9743d4196", "courses/social-studies-grade-4/u07-1/exit-137-record.md": "0de52f17c8a473ab", "courses/social-studies-grade-4/u07-1/exit-masters.md": "b9e0391785b235b5", "courses/social-studies-grade-4/u07-1/family.md": "d48556b7992db1c8", "courses/social-studies-grade-4/u07-1/group-record.md": "fcbcf36ea61a6169", "courses/social-studies-grade-4/u07-1/locator.md": "ce7ac14257944af2", "courses/social-studies-grade-4/u07-1/opener.md": "a7ba221eb700fa27", "courses/social-studies-grade-4/u07-1/question-board.md": "44b5c370123d8088", "courses/social-studies-grade-4/u07-1/record.md": "cdff527f376e0224", "courses/social-studies-grade-4/u07-1/repair-cards.md": "840f899249a12df8", "courses/social-studies-grade-4/u07-1/teacher-key.md": "20081b8d426cfafa", "courses/social-studies-grade-4/u07-1/town-pictures.md": "b6ce6066cf1942a8", "docs/courses/social-studies-grade-4/u07-1.md": "629cfcb94994c871"}} -->
