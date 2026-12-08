STATUS: PASS
Line: section social-studies-grade-1 1.2 (trusted final read)

Read cold: docs/courses/social-studies-grade-1/u01-2.md in full and its pieces in courses/social-studies-grade-1/u01-2/ (cards-belonging-sort, cards-exits-3-5, cards-families, cards-groups, cards-rules-purpose, key-exits-3-5, opener, strips-class-rules), judged against s01.md, days.csv days 3 to 5, items.csv, wrongs.csv and handbacks.csv rows, DEFAULTS.md and UNIT-PLAN.md. The section agrees with the unit plan on its days, goals, codes, owned items (3 and 4, run on days 8 and 9), the day 3 retrieval, and the five fictional family kinds with their no-disclosure lines. Exits X3, X4, X5 and X5b match items.csv, and the built key matches the data. All three days add up to 30 minutes. The repair slots match handbacks.csv. Found two FIRMs. Field 11 claimed that both community references "refused an automated read", but the unit plan's field 10 records them as read. The day 3 row's family wording ("a foster child") contradicted the cards and field 11 ("a child in foster care"). Both fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/u01-2.md:105 | FIRM | contradicts layer above | The plan said both community pages "refused an automated read". s01.md field 10 says COLAGE's "mission and own-voice purpose read" and FosterClub's "youth accounts read". | The unsupported clause is removed. The line now reads: "The cards say 'a foster parent and a child in foster care' and 'an adoptive family' plainly; the sensitivity read still decides the wording." (done) |
| docs/courses/social-studies-grade-1/u01-2.md:51 | FIRM | section contradicts itself and its piece | The day 3 row said "a foster parent and a foster child". Field 11, cards-families.md and the opener say "a child in foster care". | Changed to "a foster parent and a child in foster care" (done). |
| docs/courses/social-studies-grade-1/u01-2.md:26 | SOFT | broken pointer | X4 begins "As the table above", but this plan has no table above it. The mark is not written out. | "Mark, read aloud: 'Which picture shows a rule that helps the puzzle club finish? The pieces kept on a mat, or a grown-up pointing at pieces on the floor.'" |
| docs/courses/social-studies-grade-1/u01-2.md:73 | SOFT | count mismatch | The observed table has five children, but it is called "the day's fifth six", and X5's spoken part is "for the six at the observed table". One child of the fifth six goes unheard. | "the five at that table and one child of the fifth six from the next table". |
| docs/courses/social-studies-grade-1/u01-2.md:25 | SOFT | item stem gives a cue (for above) | X3's read-aloud describes the wrong option as people "who do nothing together", under the ask "doing a job together". | items.csv s01-X3 stem: "people in matching shirts standing in a row, or members cooking together". |
| docs/courses/social-studies-grade-1/u01-2.md:60 | SOFT | warm-up load | Day 4's Return and repair holds two 3-minute repairs (6 minutes). DEFAULTS says a warm-up holds one repair of at most 5 minutes. handbacks.csv routes both here (s01-R2 B, s01-X3 D). | Route s01-R2's B bridge to a small group during day 4's pairs sort (handbacks.csv `where`). |

Counts: 2 FIRM, 4 SOFT.

Items whose printed task or key changed: none
For the layer above: (1) items.csv s01-X3 stem: drop "who do nothing together" from the read-aloud option. (2) s01.md field 5 exit table, day 5, says a puppet club, but items.csv s01-X5/X5b (printed) is a telescope club. Make the unit plan read "a telescope club: taking turns at the telescope, or keeping the telescope in a high cupboard". (3) handbacks.csv: move s01-R2's B bridge out of day 4's warm-up, so the warm-up holds one repair.
For the layers below: the day 5 file should hear the six from the observed table plus one more child, if it copies the table-of-five wording.

Checked:
- Days 3 to 5 against days.csv: kinds, goals, codes, the retrieval and sensitivity notes.
- Owned items 3 and 4 (E3, E3b, E4, E4b, E4c), which sit on days 8 and 9.
- Exit wording against items.csv and wrongs.csv; the built key block (not edited).
- Minutes: 7+7+5+6+5, 6+7+6+6+5 and 4+6+10+5+5, each 30. Turns: 6 x 40 s = 4 min; six tables x 40 s = 4 min.
- Family cards: the unit plan's kinds (one parent, same-gender parents, grandparent, foster, adoptive), no ranking, no disclosure, the teacher's script when a child volunteers. Class rule strips never record a child.
- Swim team and pool are pictures only, so there is no physical risk.
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked: (1) u01-2.md field 11: the unsupported "refused an automated read" claim removed. (2) u01-2.md day 3: "a foster child" changed to "a child in foster care".
Checks: unitplan.py PASS (u01-2.md); plan.py shows only the course-wide shape-note FAIL lines for days 3 to 5 (in the stored baseline); printday.py and keypages.py report no FAIL; gate.py reports no new failing lines and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:1.2": {"courses/social-studies-grade-1/u01-2/cards-belonging-sort.md": "1d9fa960aab1cf9b", "courses/social-studies-grade-1/u01-2/cards-exits-3-5.md": "4b7bbf347fe76d9f", "courses/social-studies-grade-1/u01-2/cards-families.md": "0d8ea9263f5b6738", "courses/social-studies-grade-1/u01-2/cards-groups.md": "41225e63cd2e0fe5", "courses/social-studies-grade-1/u01-2/cards-rules-purpose.md": "0b709f488d13c699", "courses/social-studies-grade-1/u01-2/key-exits-3-5.md": "5f01e9e8662ee7d8", "courses/social-studies-grade-1/u01-2/opener.md": "cad9e68360b67d18", "courses/social-studies-grade-1/u01-2/strips-class-rules.md": "8c183e934c62a9f2", "docs/courses/social-studies-grade-1/u01-2.md": "759e43388aa2e949"}} -->
