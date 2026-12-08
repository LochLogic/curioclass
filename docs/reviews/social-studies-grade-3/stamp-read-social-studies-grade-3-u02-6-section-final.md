STATUS: PASS
Line: section social-studies-grade-3 2.6 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u02-6.md in full and all ten pieces of courses/social-studies-grade-3/u02-6/ (two blanks, three card pieces, two key pages, the day 47 packet, the written moves and the opener). I judged them against s02.md (fields 5 and 7), the days.csv rows for days 44 to 48, the items.csv rows s02-E44 to s02-F48h and Q1 to Q19, UNIT-PLAN.md and DEFAULTS.md. As found, there were four faults:
- The plan's day 44 oral model was "Brindle's park bench", but its own shared-shape line and the piece use the band shell.
- The opener marked Q1 to Q8 on the shown / with help / not yet scale, against the unit plan's 2, 1, 0 for every part.
- The day 48 written moves left out the repairs for letters B, E, N, Z, P, I, T, U, W and X, which unit plan field 7 assigns to its four groups.
- The day 47 Town model printed "The state has a governor. The country has a President.", which gives away Q2d (match mayor, governor and President to town, state and country).
All four are now fixed. Day 46 fits 5+25+8+2 and day 47 fits 5+30+5 (Q minutes sum to 30). Day 48 fits 5+20+5+10.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-3/u02-6.md:69 | FIRM | plan contradicts itself and its piece | The model is "Brindle's park bench", but line 76 and cards-day44-45.md use the band shell. | Changed to "Brindle's band shell" (done). |
| courses/social-studies-grade-3/u02-6/opener.md:27 | FIRM | scoring contradicts unit plan | Q1 to Q8 were "marked ... shown, shown with help or not yet seen", but unit plan field 5 scores each part 2, 1 or 0. It also said "Eleven records (days 26 ... 44)", which lists nine records. | Q1 to Q8 are now scored by part 2, 1, 0, and the text names "the eleven record rows Q9 to Q19" (done). |
| courses/social-studies-grade-3/u02-6/written-moves-day48.md:12-15 | FIRM | contradicts unit plan field 7 | The group letters left out B, E, N, Z, P, I, T, U, W and X, and moved S, so scored zeros in D2.Civ.6, D2.Civ.11, the Menominee row and D1 had no written move. | Set each group's letters to field 7 and added one move phrase for the added letters (done). |
| courses/social-studies-grade-3/u02-6/packet-day47.md:26 | FIRM | page prints an item's answer | "The state has a governor. The country has a President." printed Q2d's match. | Removed the two sentences; Q2d is now answered from the levels taught (done). |
| courses/social-studies-grade-3/u02-6/packet-day47.md:18 | SOFT | versus unit plan | The State card leaves out the unit plan's "attributed note on the national plan (delegates 1787, states ratified)". Adding it would print Q7b's answer. | For the layer above (keep it left out). |
| courses/social-studies-grade-3/u02-6/packet-day47.md:26 | SOFT | versus unit plan | The Town model is Thistle Town (as items.csv Q2b says), but unit plan field 5 names Harborbrook with a legislature and governor. | For the layer above. |
| courses/social-studies-grade-3/u02-6/packet-day47.md:14 | SOFT | source line | The Amherst sample has no maker, date or link. | Add them, or mark it "sample, replace before use". |
| data/plans/social-studies-grade-3/items.csv:214 | SOFT | item versus unit plan | s02-E44 (code D1.4) asks for the detail and its record, not how the answer helps (the link). The unit plan E44 asks for the link. | For the layer above. |
| data/plans/social-studies-grade-3/items.csv:263 | SOFT | sample | The Q19 sample answer reuses the E44 exit case (the Cedarbank dock count). | For the layer above. |

Counts: 4 FIRM, 5 SOFT.

Items whose printed task or key changed: s02-Q2d (its packet source no longer prints the match; stem and key unchanged)
For the layer above:
- s02.md field 5, Town model: drop "the governor carries them out; the President carries out national laws" (or keep it and make Q2d recall only), and rename Harborbrook to Thistle Town to match items Q2b.
- s02.md field 5, State card: drop "Add an attributed note on the national plan ..." because it prints Q7b's key.
- items.csv s02-E44: ask "How does that answer help decide who should make the dock's rules?" to match the unit plan's D1.4 exit, or recode it D3.4.
- items.csv s02-Q19 sample: use a case other than the Cedarbank exit.
For the layers below: d044 (band shell model, not park bench); d047 (if it prints the Town model, drop the governor and President lines); d048 (written moves letters).

Checked:
- Days 44 to 48 against days.csv and unit plan fields 5 and 7
- Exits E44 to E46, redo F48a to F48h and day 47 Q1 to Q19 against items.csv and the key pages
- The packet against the field 5 withheld-packet spec; checked for giveaways
- Minutes on each day, including the day 47 item minutes
- Sensitivity: no party, officeholder or family facts; Class record has no names
Not checked: day files.

The read found 4 FIRM. Fixed and re-checked:
1. u02-6.md day 44: band shell model.
2. opener.md: the scoring scale and the record-row count.
3. written-moves-day48.md: letters and moves aligned with unit plan field 7.
4. packet-day47.md: the Town model no longer prints Q2d's match.
Checks: unitplan.py PASS u02-6.md; plan.py lists only the baseline day 48 "no exit" lines (template point, unchanged); printday.py and keypages.py no FAIL; gate.py 0 new failing lines, no "changed upstream". Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:2.6": {"courses/social-studies-grade-3/u02-6/blank-day44-record.md": "e43abcba17132fa5", "courses/social-studies-grade-3/u02-6/blank-day45-claim.md": "df91a8f80d8c45c0", "courses/social-studies-grade-3/u02-6/cards-day44-45.md": "ef3732befec3a66c", "courses/social-studies-grade-3/u02-6/cards-exits-44-46.md": "4c4294c1c171239d", "courses/social-studies-grade-3/u02-6/cards-redo-day48.md": "dcb4f1cb1ee300c8", "courses/social-studies-grade-3/u02-6/key-day47.md": "cc73d51b7f289622", "courses/social-studies-grade-3/u02-6/key-exits-44-46.md": "75faf0b1d493a30b", "courses/social-studies-grade-3/u02-6/opener.md": "9af9d7a2c0bc30ca", "courses/social-studies-grade-3/u02-6/packet-day47.md": "1c7d53da507a99da", "courses/social-studies-grade-3/u02-6/written-moves-day48.md": "382daf091af99539", "docs/courses/social-studies-grade-3/u02-6.md": "b7fa4454f91ff427"}} -->
