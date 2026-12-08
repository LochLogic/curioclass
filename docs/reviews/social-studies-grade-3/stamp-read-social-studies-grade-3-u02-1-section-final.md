STATUS: PASS
Line: section social-studies-grade-3 2.1 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u02-1.md in full and all fifteen pieces of courses/social-studies-grade-3/u02-1/ (blank-day25-table, blank-day26-record, blank-local-record-teaching, cards-draft-questions, cards-exits-25-27, cards-four-levels, cards-oakridge-people, cards-oakridge-picnic, cards-repair-day26, cards-retrieval-26-27, cards-why-rules, family, key-exits-25-27, opener, readiness, record). I judged them against s02.md, the days.csv rows for days 24 to 27, the items.csv rows s02-R1 to s02-T27 and s02-P25a to P26f, UNIT-PLAN.md and DEFAULTS.md. As found, the plan contradicted its own pieces on two teaching cases. In day 25 the plan had market-crossing people with a crossing rule, but the piece and items P25a and P25b use the Oakridge Pond leash rule. In day 27 the plan had an Elm Street light and a "same coins" card, but the piece has Birch Street and national defense. The unit record sheet also set the shown / with help / not yet scale for Q1 to Q8, but the unit plan scores every part 2, 1 or 0. All three are now fixed. Timing fits (40 minutes each day), the exits are fresh cases, the keys credit right answers, and the safety and family limits hold.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-3/u02-1.md:66 | FIRM | plan contradicts its piece and items | Day 25 cards were "Oakridge people near the market crossing" (shop owner, crossing guard, delivery driver), but cards-oakridge-people.md, s02-P25a and the unit goal map use the Oakridge Pond path and leash rule. | Rewrote the part to the six pond cards and the "A pond rule matters to the runner because ..." model (done). |
| docs/courses/social-studies-grade-3/u02-1.md:95 | FIRM | plan contradicts its piece | The need cards in the plan were "a streetlight out on Elm Street ... the same coins and bills across the country (source to check)". The piece has Birch Street and "Keeping the whole country safe from attack". | Changed to the piece's cards, and dropped "the money cue on day 27" from field 11 (done). |
| courses/social-studies-grade-3/u02-1/record.md:13,15 | FIRM | scoring contradicts unit plan | The one scale "shown, shown with help, not yet seen" read as covering Q1 to Q8, but unit plan field 5 scores each part 2, 1 or 0. | The scale is now for exits only, and Q1 to Q8 join Q9 to Q19 on the 2, 1, 0 cells (done). |
| data/plans/social-studies-grade-3/items.csv:120-127 | SOFT | data | Readiness items s02-R1 to R8 are all coded D1.1.3-5. The unit plan codes them ss1-leaders, ss1-voting and ss1-group-roles (MA.1.T1.3 to T1.6, D2.Civ.6.K-2). | For the layer above. |
| docs/courses/social-studies-grade-3/u02-1.md:10-14 | SOFT | rule 15 | The text in quotation marks as "the verb, quoted" is a paraphrase, not the C3 wording. | Drop the quotation marks or quote the publisher wording. |
| courses/social-studies-grade-3/u02-1/cards-retrieval-26-27.md:21 | SOFT | retrieval | The slip says the countries "are on the map" and never asks the child to find them, but the unit plan key wants the locations. | Ask: "Find Mexico and the United States on the map." |
| courses/social-studies-grade-3/u02-1/record.md:19 | SOFT | consistency | "Exits are heard from the day's six", but the plan sets up to 5 at the side table and every child writes. | Say "up to 5 heard; every child writes". |
| docs/courses/social-studies-grade-3/u02-1.md:86 | SOFT | wording | The shared-shape line says the plant corner repair shares E26's shape. It does not. | Name only the Oakridge Picnic and pond cards. |
| data/plans/social-studies-grade-3/items.csv:267 | SOFT | practice key | s02-P26f ("protects a ___ to speak") accepts only "freedom", but "right" also fits. It is a practice item with no key page. | Add "right" to the answer (layer above). |

Counts: 3 FIRM, 6 SOFT.

Items whose printed task or key changed: none (record sheet scale wording only)
For the layer above: items.csv s02-R1 to s02-R8: set code to each item's unit plan field 4 code (R1-R3 MA.1.T1.3; R4-R6 MA.1.T1.5; R7-R8 D2.Civ.6.K-2). s02-P26f: answer "Freedom (right is also right)." with steps "writes freedom or right".
For the layers below: d025 (check the pond cards, not market crossing, are used); d027 (Birch Street and defense need cards, not Elm Street or coins).

Checked:
- Days 25 to 27 rows, kinds, codes, exits E25, E26, E26b, E26c, E27 against items.csv and the key page (word for word)
- Each exit is a new case, gives nothing away, keys credit the range of right answers
- Readiness items and the day 26 repair against unit plan field 4; retrieval slips
- Minutes: 7+13+9+8+3, 10+6+6+6+9+3, 8+13+10+6+3, all 40
- Safety and sensitivity: no home, family, money or immigration questions ("nobody asks where they come from"); invented cases labeled
- Family note matches unit plan field 9, both languages under 150 words
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. u02-1.md day 25: pond people cards, matching the piece and P25a.
2. u02-1.md day 27 and field 11: need cards match cards-four-levels.md, and the "source to check" money cue was removed.
3. record.md: the exit scale and the 2, 1, 0 scale for Q1 to Q19 are separated.
Checks: unitplan.py PASS u02-1.md; plan.py no line names u02-1; printday.py and keypages.py no FAIL; gate.py 0 new failing lines, no "changed upstream". Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:2.1": {"courses/social-studies-grade-3/u02-1/blank-day25-table.md": "5c9bf49162f81df5", "courses/social-studies-grade-3/u02-1/blank-day26-record.md": "16dc084fd5ae68de", "courses/social-studies-grade-3/u02-1/blank-local-record-teaching.md": "869183bde558f586", "courses/social-studies-grade-3/u02-1/cards-draft-questions.md": "7aee783a891d503c", "courses/social-studies-grade-3/u02-1/cards-exits-25-27.md": "adae130bbfd174a8", "courses/social-studies-grade-3/u02-1/cards-four-levels.md": "360f6073b597a4ca", "courses/social-studies-grade-3/u02-1/cards-oakridge-people.md": "04542d40d2010c73", "courses/social-studies-grade-3/u02-1/cards-oakridge-picnic.md": "98003733ad1a50d6", "courses/social-studies-grade-3/u02-1/cards-repair-day26.md": "408eadd0228e9084", "courses/social-studies-grade-3/u02-1/cards-retrieval-26-27.md": "24c93654aaeac365", "courses/social-studies-grade-3/u02-1/cards-why-rules.md": "35ff783950bcc4ec", "courses/social-studies-grade-3/u02-1/family.md": "f1a7029c3137fea6", "courses/social-studies-grade-3/u02-1/key-exits-25-27.md": "cf3409b79350b5b7", "courses/social-studies-grade-3/u02-1/opener.md": "7117765da2d9e223", "courses/social-studies-grade-3/u02-1/readiness.md": "1605273e860b469c", "courses/social-studies-grade-3/u02-1/record.md": "84745799b002d015", "docs/courses/social-studies-grade-3/u02-1.md": "6ba8f6370e7a30bf"}} -->
