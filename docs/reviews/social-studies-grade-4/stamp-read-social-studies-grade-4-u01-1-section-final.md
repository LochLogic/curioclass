STATUS: PASS
Line: section social-studies-grade-4 1.1 (trusted final read)

Read cold: docs/courses/social-studies-grade-4/u01-1.md in full and its 21 pieces (opener, family, record, four-part-map-card, maps-a-b, trail-map, question-strips, question-board, practice-water, symbol-arrow-slips, landform-cards, silhouette-cards, mountain-belts, exit-01 to exit-04, key-01 to key-04), against s01.md, days.csv days 1 to 4, the s01 items.csv rows and UNIT-PLAN.md. The days, kinds, goals, codes, minutes (40 each, matching days.csv opens), exits (X1, X1b, P2-E, X2, X3, X3b, P4-E, X4) and their keys agree with the unit plan and data. Facts on the cards are right: Navajo Nation lands in Utah, Arizona and New Mexico; Cherokee Nation based in Tahlequah, Oklahoma; Inuit Nunangat with Nunavut as one region and also a territory; the Hualapai reservation south of the Colorado River in the western Grand Canyon, with the 1874 removal, the 1875 return and the 1883 reservation order. Native nations are shown in the present, with no sacred content or role play. The rendered maps place every feature correctly: trail map arrow left so page-up is east; Sierra Madre Occidental and Mojave patches; Shield and Basin regions; Rockies and Andes belts. Verdict as found: no FIRM, six SOFT.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-4/u01-1/maps-a-b.md:11-14; practice-water.md (Map A) | SOFT | piece | Map A prints no legend, but s01-F2-1 and s01-P2-4 ask for "Map A's key". The day 2 page prints it; the shared piece does not. | Under Map A in both pieces add: "Legend: solid line = river. Enclosed diagonal hatch = lake." |
| docs/courses/social-studies-grade-4/u01-1.md:23 | SOFT | plan | The owned line names only Q1. s01 field 5 also gives this section D1.1 (s01-A4c) and D1.2 (s01-A4c-interpretation). A4c is covered only as a Shape note at line 48, and A4c-interpretation's shape sits in u01-4. | Read: "Q1 labels, key and direction, jointly with u01-2; Q4 part two, s01-A4c (D1.1) and s01-A4c-interpretation (D1.2), on day 15 in s01 field 5." |
| courses/social-studies-grade-4/u01-1/key-04.md:370 | SOFT | key (built) | s01-P4-4's wrong answer is filed under error "x", which is not a register letter. | wrongs.csv row (see For the layer above). |
| items.csv s01-K3-1 / landform-cards.md | SOFT | piece | The K3-1 stem says "Rocky Mountains patch on Map A", but the patch is drawn on the landform-cards map. Map A in maps-a-b.md has no mountains. | Name the landform map in the stem, or label the landform-cards map "Map A, landform view". |
| courses/social-studies-grade-4/u01-1/mountain-belts.md (SVG) | SOFT | picture | The "North America" label runs over the R belt, and the letter R sits on the belt. | Move "North America" left or down and set R beside the belt. |
| docs/courses/social-studies-grade-4/s01.md:90 | SOFT | above | UK spellings "traveller" and "favourite" in a Meets and Does-not sample. | For the layer above. |

Counts: 0 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above: (1) s01.md line 90: "traveller" becomes "traveler"; "favourite" becomes "favorite". (2) wrongs.csv: refile s01-P4-4's "Both maps show every landform." from error x to N.
For the layers below: (1) d004 Side 2 Exit Hemisphere Map prints "North America" and "South America" beside regions 1 and 2, so s01-X4 can be answered by copying the nearest label. Drop the continent labels from the exit map. (2) d002 Side 2 index text ("Lake Winnipeg is the long inland water southwest of the inlet") nearly locates P2-E for the child. Name the features only.

Checked:
- Plan fields 1 to 11 against s01 fields 2 to 10, the day list, the goal map and the error register (letters J, M, A, B, Q, F, K, E, C).
- Day minutes: days 1 to 4 each total 40 and match days.csv opens.
- Every exit stem in exit-01 to exit-04 matches items.csv. Keys credit the plan's alternatives (Hualapai spellings, Hwal'bay).
- Sensitivity: present tense, homeland versus reservation caption, no disclosure, the key-03 note on the disputed river line.
- Pictures: the SVG-heavy pieces (maps-a-b, landform-cards, mountain-belts, silhouette-cards, exit-03 inset) were too large for the Read tool. I extracted their labels and rendered each map in a headless browser to look at it.
- Family note: English and Spanish, no private information asked.

Not checked: day files (opened only d002 Side 2 to confirm the Exit Water Map legend).

The read found 0 FIRM. Fixed and re-checked: none
Checks: unitplan.py: PASS for s01.md and u01-1.md. plan.py: no failing line names unit 1. Its notes for days 7, 11 and 16 are SOFT-level questions on other sections. printday.py and keypages.py: no FAIL. gate.py: 0 failing findings against the baseline, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:1.1": {"courses/social-studies-grade-4/u01-1/exit-01.md": "d192ac748f4e385f", "courses/social-studies-grade-4/u01-1/exit-02.md": "e05f7002ee40ded4", "courses/social-studies-grade-4/u01-1/exit-03.md": "7bce451f6dcab1cf", "courses/social-studies-grade-4/u01-1/exit-04.md": "eaf13214457fd136", "courses/social-studies-grade-4/u01-1/family.md": "f2ab23e8c582e1ca", "courses/social-studies-grade-4/u01-1/four-part-map-card.md": "536b2172ad3bf6dc", "courses/social-studies-grade-4/u01-1/key-01.md": "ff0a316125b9dc28", "courses/social-studies-grade-4/u01-1/key-02.md": "4fb4c92ad228091d", "courses/social-studies-grade-4/u01-1/key-03.md": "e3ccd25551156391", "courses/social-studies-grade-4/u01-1/key-04.md": "a6bd75c347e89e0d", "courses/social-studies-grade-4/u01-1/landform-cards.md": "de1e7dd0dbf3fb8f", "courses/social-studies-grade-4/u01-1/maps-a-b.md": "5a41aad9b1442542", "courses/social-studies-grade-4/u01-1/mountain-belts.md": "cecf6dd49a083145", "courses/social-studies-grade-4/u01-1/opener.md": "e9a79d2208f9774c", "courses/social-studies-grade-4/u01-1/practice-water.md": "f55eb1a233f6330e", "courses/social-studies-grade-4/u01-1/question-board.md": "22535cc9a1648376", "courses/social-studies-grade-4/u01-1/question-strips.md": "cd864ee5e4db5f37", "courses/social-studies-grade-4/u01-1/record.md": "20c0a4ab68d8ccab", "courses/social-studies-grade-4/u01-1/silhouette-cards.md": "10aca3bcc444dc0d", "courses/social-studies-grade-4/u01-1/symbol-arrow-slips.md": "343dcc6851ff9911", "courses/social-studies-grade-4/u01-1/trail-map.md": "ff177483975848c0", "docs/courses/social-studies-grade-4/u01-1.md": "4ac8acc78dde5c51"}} -->
