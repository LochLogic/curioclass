STATUS: PASS
Line: section social-studies-grade-2 5.2 (trusted final read)

Read in full: the section plan u05-2.md and its nine pieces (blank-world-map-62, cards-cherokee-today, cards-day-62, cards-exits-60-62, cards-repairs-61-63, cards-smith-life, cards-statements-day-60, key-exits-60-62, opener), judged against s05.md, the days.csv rows for days 60 to 62, the items.csv rows s05-X60 to X62b and s05-P60 to P62, DEFAULTS.md, UNIT-PLAN.md and the social studies lens. Days run 35 minutes (5+3+9+4+4+7+3 twice; 5+9+9+8+3+1). The hard history is told plainly and with care: no role play, no pictures of chains, "enslaved people" and "enslavers", living nations named in the present tense. Smith Life was checked against the 1798 narrative compilation, which gives about twenty-five years enslaved and says he freed his wife and children. The Library of Congress blog confirms his land and the order in which he freed his family. As found: four FIRM. Two field 3 copies did not match items.csv, and one (X60) named the answer in its stem. The X61b exit card added a second, leading ask. A plan line gave Smith a wish the card does not support. All four are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-2/u05-2.md:29 | FIRM | copy of data / give-away | X60's copy read "Smith bought his freedom, then owned land by a river. Circle ...: owned land by a river, ...". This differs from the item row, and the stem states the answer. | Replaced with the row's words: "Smith bought his freedom; the card tells what came later." (done) |
| docs/courses/social-studies-grade-2/u05-2.md:32 | FIRM | copy of data | X61b's copy ("The Seminole families were forced west.") differed from the item row. | Replaced with the row's stem: "The Seminole Nation of Oklahoma tells this history on its own website today. Is the Seminole Nation gone, or here today?" (done) |
| courses/social-studies-grade-2/u05-2/cards-exits-60-62.md:26 | FIRM | printed task differs from the key | The spoken ask began "Who tells this history today?", a second ask that the row and key do not hold and that leads to the answer. | Set the ask to the row's stem word for word. (done) |
| docs/courses/social-studies-grade-2/u05-2.md:66 | FIRM | unsupported claim | "what Smith wanted (to go home, to be free)": no Smith Life line says he wanted to go home. The piece (cards-smith-life.md:27) says "to be free, to look after his family". | Changed to "(to be free, to look after his family)". (done) |
| courses/social-studies-grade-2/u05-2/cards-exits-60-62.md:15 | SOFT | weak exit / source | The X60 card line "Later he owned land by a river" uses the same words as the right choice, so the mark is a word match. The Library of Congress says "a waterfront compound", not a river. | At layout, word the card from the source (for example "land by the water") and keep the option in the child's words. |
| wrongs for s05-X62 (key-exits-60-62.md:43) | SOFT | error filing | "An arrow runs from Syria to Luxembourg only" is filed under I (route reversed), but it is a missed stop, not a reversal. | Refile it in wrongs.csv (layer above). |
| docs/courses/social-studies-grade-2/u05-2.md:131 | SOFT | stale line | "Omar's route, held for the day 62 exit": the item row and the exit card now use an invented Route Card. | Write "the invented Route Card, held for the day 62 exit". |
| courses/social-studies-grade-2/u05-2/opener.md:23 | SOFT | sourcing | Cites "source rows 62A and 62B", but the plan says no sources.csv exists yet. | Align when sources.csv exists. |
| courses/social-studies-grade-2/u05-2/cards-statements-day-60.md:21 | SOFT | key detail | The key points card 5 ("Men put Smith on a ship") to paragraph one, which says "brought across the ocean" and never mentions a ship. | Accept paragraph one for the crossing, or add "on a ship" to paragraph one at layout. |

Counts: 4 FIRM, 5 SOFT.

Items whose printed task or key changed: s05-X61b (exit card spoken ask now matches its row; the key is unchanged)
For the layer above: (1) s05.md field 5 owners of items 1, 3 and 4 differ from items.csv (E1 to E4 are unit 5.4, E7 to E12 are 5.2). Set the owner cells to match the rows. (2) s05.md says Omar's route card, a real UNHCR case, is for the day 62 exit. s05-X62 is invented. Update the unit plan's day 62 line. (3) wrongs.csv: refile X62's "Syria to Luxembourg only" away from I.
For the layers below: none

Checked:
- days, codes, kinds, minutes and limits against days.csv and s05.md; sensitivity flags for days 60 to 62 named
- X60 to X62b: copies now match the rows, one ask each, new cases, keys fair
- Smith facts against the NHC narrative PDF and the LOC blog; Cherokee figures and the three governments against the plan's sources (as cited); the Eastern Band living in its homeland; the Seminole Florida note
- no role play, no chains pictured, refugees never asked about
Not checked: day files.

The read found 4 FIRM. Fixed and re-checked:
1. u05-2.md field 3, X60: copy set to the item row (the stem no longer names the answer).
2. u05-2.md field 3, X61b: copy set to the item row.
3. cards-exits-60-62.md: the X61b spoken ask set to the row's stem, with the extra ask removed.
4. u05-2.md day 60, "Whose wish": Smith's wants set to what the card supports.
Checks: unitplan.py PASS u05-2.md; plan.py reports no line naming u05-2.md; printday.py and keypages.py report no FAIL; gate.py reports 0 new failing findings and no "day changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:5.2": {"courses/social-studies-grade-2/u05-2/blank-world-map-62.md": "8391c970ed881b03", "courses/social-studies-grade-2/u05-2/cards-cherokee-today.md": "cac0f30418cdaf18", "courses/social-studies-grade-2/u05-2/cards-day-62.md": "55be25a159784e2d", "courses/social-studies-grade-2/u05-2/cards-exits-60-62.md": "d8336fb5da2d73a5", "courses/social-studies-grade-2/u05-2/cards-repairs-61-63.md": "a33af2b7818c9df9", "courses/social-studies-grade-2/u05-2/cards-smith-life.md": "0c7c8a1fe004ed30", "courses/social-studies-grade-2/u05-2/cards-statements-day-60.md": "23d3d59d4968197e", "courses/social-studies-grade-2/u05-2/key-exits-60-62.md": "9710af5f180219ee", "courses/social-studies-grade-2/u05-2/opener.md": "97f2ead01cc12aea", "docs/courses/social-studies-grade-2/u05-2.md": "42271cb54249a0b8"}} -->
