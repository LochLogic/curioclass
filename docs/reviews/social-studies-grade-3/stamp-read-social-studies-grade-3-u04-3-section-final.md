STATUS: PASS
Line: section social-studies-grade-3 4.3 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u04-3.md in full and its 11 pieces (opener, the Penobscot, Cherokee, Menominee, Navajo and Makah cards, the day 82 chains, Midwest outline, compare table, exit cards and key), against s04.md, days.csv and the items.csv rows for days 77 to 82 and Q4 and Q6. As found, there were 3 FIRM, all fixed:
- The E80 locator drew the Four Corners states mirror-reversed (Colorado top-left, Arizona bottom-right) and had one dot, where the unit plan asks for one dot in each named state.
- The Choctaw exit card stated facts with no named source.
- The plan described its owned Q4 and Q6 as the Makah Summer Places Record, but the items and the packet use the invented Sugar Camp Record.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u04-3/cards-exits-77-82.md:37-41 | FIRM | wrong content; contradicts unit plan | Wrong state positions on the map, and a single dot where s04 says "one presence marker in each named state". | Done: Utah top-left, Colorado top-right, Arizona bottom-left, New Mexico bottom-right, with a dot in Utah, Arizona and New Mexico and the "presence only" label kept. The plan's E80 line is updated to match. |
| courses/social-studies-grade-3/u04-3/cards-exits-77-82.md:21 | FIRM | unsourced claim | The Choctaw card had no source line (the credit names only U4C, U4Q and U4S). | Done: credit to the Choctaw Nation of Oklahoma's and the Mississippi Band's own pages. "The number who stayed" is marked source to check. |
| docs/courses/social-studies-grade-3/u04-3.md:29 | FIRM | plan contradicts data and packet | The owned Q4 and Q6 were described as the Makah Summer Places Record. items.csv s04-Q4, Q4b, Q6 and Q6b and the packet use the Maple County Sugar Camp Record. | Done: described Q4 and Q6 from the Sugar Camp Record and noted the unit plan difference. |
| courses/social-studies-grade-3/u04-3/cards-exits-77-82.md:21 | SOFT | fact to check | "About 4,000 Choctaw people stayed": published counts vary (often 5,000 to 6,000). | Source to check on the Mississippi Band's page before printing. If it differs, change the item row s04-E78b. |
| courses/social-studies-grade-3/u04-3/cards-exits-77-82.md:19-24 | SOFT | layer above disagrees | E78 is a Choctaw Card (items.csv). days.csv day 78 note and s04 field 5 name a Cherokee Removal Exit Card. Error P's text is Cherokee-only. | For the layer above. |
| courses/social-studies-grade-3/u04-3/cards-exits-77-82.md:14 | SOFT | plan and piece | The plan says the card states that the herring live in these lakes and streams; the card does not. The key (harvest) still holds. | Add "They swim between these streams and lakes." when next edited. |
| courses/social-studies-grade-3/u04-3/cards-day80-navajo.md:14 | SOFT | fact precision | "Waters a large farm of more than 110,000 acres": that is the project's authorized area, not all farmed. | Say "is planned to water more than 110,000 acres", source to check. |

Counts: 3 FIRM, 4 SOFT.

Items whose printed task or key changed: s04-E80 and s04-E80b (the locator picture redrawn). Stems and keys are unchanged.
For the layer above:
- Update days.csv day 78 note and s04 field 5 row 78 to the Choctaw Card, or change the item.
- In s04 field 5's day 88 table, change Q4 and Q6 to the Sugar Camp Record as items.csv holds (or change the items).
- Widen register letter P to "every person of a removed nation left the homeland", or file s04-E78b's wrong under x.
For the layers below: none.

Checked:
- Five cases against the unit plan's sources and limits: removal said plainly, nothing sacred, each nation one example, Cherokee nations kept distinct.
- Facts: Keshena about 45 miles northwest of Green Bay; the 1991 three-branch reorganization; Deah is Neah Bay; Trail of Tears 1838, about one in four died.
- Exits E77 to E82 against items.csv and their keys.
- Minutes: 77 to 82 each total 40.
- The scripts.

Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. cards-exits-77-82.md E80 schematic redrawn.
2. cards-exits-77-82.md Choctaw credit line added.
3. u04-3.md field 3 Q4 and Q6 description, and the E80 description.

Checks: unitplan.py PASS. plan.py shows baseline shape-note lines only. printday and keypages show no FAIL. gate.py shows 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:4.3": {"courses/social-studies-grade-3/u04-3/blank-day79-midwest-outline.md": "cabab6d8c9b95bdf", "courses/social-studies-grade-3/u04-3/blank-day82-compare-table.md": "e37d8f5e5ab71e36", "courses/social-studies-grade-3/u04-3/cards-day77-penobscot.md": "5c20ebf013f64911", "courses/social-studies-grade-3/u04-3/cards-day78-cherokee.md": "25fde61fe7c32df5", "courses/social-studies-grade-3/u04-3/cards-day79-menominee.md": "b84be038e3b14441", "courses/social-studies-grade-3/u04-3/cards-day80-navajo.md": "681ab12cb56a2993", "courses/social-studies-grade-3/u04-3/cards-day81-makah.md": "0caad03dd444cbe5", "courses/social-studies-grade-3/u04-3/cards-day82-compare.md": "e9909f8eb69dfb35", "courses/social-studies-grade-3/u04-3/cards-exits-77-82.md": "b8a7f628920509bf", "courses/social-studies-grade-3/u04-3/key-exits-77-82.md": "32fc4df77db5e3f8", "courses/social-studies-grade-3/u04-3/opener.md": "d9186f3bb06a257f", "docs/courses/social-studies-grade-3/u04-3.md": "0aa62241868ff450"}} -->
