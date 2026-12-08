STATUS: PASS
Line: section social-studies-kindergarten 3.4 (trusted final read)

Read the section plan docs/courses/social-studies-kindergarten/u03-4.md in full. Read its pieces: cards-address-strips.md, cards-day30-tables.md, cards-exit-27-28-30.md, maps-state-and-street.md, opener.md, response-rows.md and school-garden.md, plus the course-check pieces filed in this folder (cards-day31-32.md, key-cards-31-32.md, cards-day33-fresh-tries.md and key-cards-33.md, against items sc1-*). The layers above were s03.md (all of field 5, field 7 and field 10), days.csv days 27 to 33, items.csv s03-X27 to X30e and s03-E1 to E7, sources.csv 27A and 27B, the progression row ssk-my-address, DEFAULTS.md, UNIT-PLAN.md and the lens. Verdict as found: FAIL, with six FIRMs. The main one: day 29 and day 30 moved the closing claim (item 7) to day 30. s03.md says it is "not moved to day 30", and days.csv puts it on day 29. The same rows dropped the item 3 path explanation heard from every child, which left day 30 needing about 10 minutes of claims plus fresh tries in 10 minutes. E30's other parts also contradicted the cards and items, and a table key was wrong. The capitol addresses check out (24 Beacon Street, Boston; 416 Sid Snyder Ave SW, Olympia), and no home address is asked anywhere. All six FIRMs are fixed; PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u03-4.md:79-81 (and :23) | FIRM | contradicts s03.md field 5 and days.csv day 29 | Day 29 sent item 7 to day 30. The hearing did not take item 3's path explanation from every child. The picture responses left out item 3's key part. The wonder wall close had no partner claims or scribing. | Day 29 rows rewritten to the unit plan. Picture responses now cover items 1, 2, 5 and 6 plus item 3's key part. In the hearing, every child says how the pond affects the path, about 15 seconds each (30 x 15 s = 7.5 of 8 minutes). At the wonder wall close, each child gives a partner claim and the teacher scribes the rotating six (item 7, not moved to day 30), with the 30-minute extension. Field 3's summary line updated. Done. |
| docs/courses/social-studies-kindergarten/u03-4.md:90 | FIRM | cannot run in its minutes | The 10 fresh-try minutes on day 30 also had to hear every child's closing claim: 30 x about 20 s = 10 minutes, leaving no time for fresh tries. | Day 30 now finishes unheard day 29 explanations only for absent children and communicators (s03.md). Done. |
| docs/courses/social-studies-kindergarten/u03-4.md:29 | FIRM | contradicts data and piece; rule 4 | Item 1 (drum, cup, hat), item 4 (cups and spoons, the story of E25's card) and item 6 ("a new Lake Town pair", reusing E28) did not match s03-X30a, X30c and X30e or cards-exit-27-28-30.md. | Rewritten to match the data: sock, bell and hat; plates and no forks; Heron State, Mill Town and Elm Street. Done. |
| docs/courses/social-studies-kindergarten/u03-4.md:60, :70 | FIRM | contradicts the layer above (assessment gap) | Days 27 and 28 did not hear item 2's revised comparison in the rotating groups of days 24 to 28. | Added it to the rotating group's hearing on both days. Done. |
| courses/social-studies-kindergarten/u03-4/cards-day30-tables.md:38 | FIRM | key wrong | The Table 3 key gave "two plate pictures", but the Table 3 card shows two hats and no scarves. | The key now reads "two hat pictures in the hat row and no marks in the labeled scarf row". Done. |
| courses/social-studies-kindergarten/u03-4/opener.md:16; cards-day30-tables.md:34 | FIRM | piece contradicts the plan and the unit plan | Both said the closing claims are heard on day 30. | Both now match the fixed day 29 and day 30 rows. Done. |
| courses/social-studies-kindergarten/u03-4/opener.md | SOFT | length | 766 words, long for an opener (the gate notes it without failing). | Trim the "How the days run" paragraph. |
| docs/courses/social-studies-kindergarten/s03.md field 10 vs sources.csv 27A | SOFT | source naming | The unit plan cites mass.gov; the piece and sources.csv 27A cite usa.gov (a federal page). The pieces are internally consistent. | Listed for the layer above. |
| data/plans/social-studies-kindergarten/items.csv s03-X30a | SOFT | one ask | plan.py one-ask: two questions (data). | Listed for the layer above. |

Counts: 6 FIRM, 3 SOFT.

Items whose printed task or key changed: none. No item stem or key changed: the plan lines now copy the existing items, and the Table 3 card is not an item.
For the layer above: items.csv s03-E7 stem, "The teacher scribes the answer beside its evidence on day 30": change it to "on day 29, at the wonder wall close". It conflicts with s03.md field 5 ("not moved to day 30") and days.csv day 29. s03.md field 10: name usa.gov (sources.csv 27A) as the Massachusetts address source, or re-source 27A to mass.gov. items.csv s03-X30a: two asks (plan.py one-ask).
For the layers below: d029. Its hearing is "the six, 80 seconds each" with E3, E2d and E2e. Change it to every child's pond-and-path explanation (s03-E3b), about 15 seconds each. Add item 7 (s03-E7) at the wonder wall close, scribing the rotating six. Its Tomorrow line ("Each claim is heard, s03-E7") should move to day 29. d030: "Hear six closing claims, a minute each (item 7)" should finish only absent children and communicators. d027 and d028: hear item 2's revised comparison in the rotating group.

Checked:
- Days 27 to 30, kinds, codes and notes (own-state method, practice versus scored location, extension not assessed) against days.csv and s03.md.
- E27, E28 and E30 and the day 29 rows against items, cards and keys.
- Address facts against sources.csv; sc1 card pieces against the sc1 items.
- Errors E, F and G against the register.
- Sensitivity: never a home address, invented addresses labeled, the school as the shared case, private response, time for communicators.
- Minutes: days 27 and 28 run 2/6/10/2, day 29 runs 2/8/8/2 with the arithmetic shown, day 30 runs 2/8/10.
- unitplan.py PASS; gate.py 0 new failing.
Not checked: day files.

The read found 6 FIRM. Fixed and re-checked:
(1) u03-4.md day 29 rows and field 3 now follow s03.md field 5.
(2) u03-4.md day 30 fresh tries no longer hear every claim.
(3) u03-4.md E30 other parts now match s03-X30a, X30c and X30e and the card.
(4) u03-4.md days 27 and 28 hear item 2 in the rotating group.
(5) cards-day30-tables.md Table 3 key: hats and scarves.
(6) opener.md and cards-day30-tables.md now carry day 29 and day 30 as fixed.
Checks: unitplan.py PASS for u03-4.md; plan.py has no new lines for this file (shape-note for days 27, 28 and 30, the day 28 and day 30 notes, and one-ask s03-X30a were there before this read); gate.py reports 0 new failing findings and no "changed upstream" lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:3.4": {"courses/social-studies-kindergarten/u03-4/cards-address-strips.md": "76b9ecdccc4852ba", "courses/social-studies-kindergarten/u03-4/cards-day30-tables.md": "f9e767414615a627", "courses/social-studies-kindergarten/u03-4/cards-day31-32.md": "26a902c4c00a2a6b", "courses/social-studies-kindergarten/u03-4/cards-day33-fresh-tries.md": "0a8c4b06cc6e71c3", "courses/social-studies-kindergarten/u03-4/cards-exit-27-28-30.md": "db386ebf8c40cb14", "courses/social-studies-kindergarten/u03-4/key-cards-31-32.md": "a8aeefd74a0b6ccd", "courses/social-studies-kindergarten/u03-4/key-cards-33.md": "f22fdf623521de82", "courses/social-studies-kindergarten/u03-4/maps-state-and-street.md": "c094a3c32769439c", "courses/social-studies-kindergarten/u03-4/opener.md": "f6a37a7675b100d7", "courses/social-studies-kindergarten/u03-4/response-rows.md": "5665c71259ced399", "courses/social-studies-kindergarten/u03-4/school-garden.md": "0fba33c04b0c87ee", "docs/courses/social-studies-kindergarten/u03-4.md": "dae687984502740b"}} -->
