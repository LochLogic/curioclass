STATUS: PASS
Line: section social-studies-grade-4 7.4 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-4/u07-4.md in full and all eleven pieces in courses/social-studies-grade-4/u07-4/ (cards-151 to cards-154, evidence-sheet, exit-152-record, exit-masters, opener, policy-headings, repair-cards, teacher-key), judged against s07.md, the days.csv rows 151 to 154, and the items.csv and wrongs.csv rows the section and its key page claim. Day 152 was opened only to confirm one finding. Days, kinds, goals, codes, minutes (40 on each day), exits E151, E152, C152 (X152b), E153 and E154, the RET152 retrieval, the teaching days 151, 152 and 154, the 152 policy stages, safety and sensitivity all agree with the unit plan. The Florida (Andrew 1992, 1996 commission, 1998 adoption, 2000 authorization, 2002 code), Japan 2013 and federal aid card facts are right and have sources. One FIRM was found: the plan's ownership line contradicted s07's Owner column, which gives P1 to 7.4 and P2 to 7.4 and 7.5. It is fixed. The verdict as found was FAIL. After the fix it is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-4/u07-4.md:17 | FIRM | contradicts layer above | Said the section owns only M2b and that "7.5 owns their last teaching" for P1/P2. s07 field 5 gives P1 to section 7.4 and P2 to sections 7.4 and 7.5. | Now reads: "Unit assessment items owned: M2b, the distant-effects component of M2; P1; P2, shared with 7.5, which owns the revised proposal evidence." (done) |
| courses/social-studies-grade-4/u07-4/teacher-key.md:34 | SOFT | key error letter (built) | P152's wrong answer "One source establishes every authority and stage" is tagged error I (one occupation for a whole people). The letter does not fit. P152 is unscored practice, so no score changes. | wrongs.csv s07-P152 row: change error I to O, or drop the letter (For the layer above). |
| courses/social-studies-grade-4/u07-4/cards-152.md:29 | SOFT | piece incomplete | The P152 key and K152-1 use a "Request" card (a letter asking for a warning sign). cards-152 does not have it; only day 152's Side 2 prints it. | Add a "Request" card: "Made up: A town clerk receives a letter asking for a new warning sign." |
| courses/social-studies-grade-4/u07-4/repair-cards.md:13 | SOFT | piece incomplete | The generic feature table does not carry the plan's repair records (Reed Flats, Larch Rooms, library committee, parks office, reading garden and footpath). Those print only from items K151-R to F154 inside the days. | List those item ids in the piece, or say that the days print them. |
| courses/social-studies-grade-4/u07-4/exit-masters.md:47 | SOFT | layout | X152b comes after day 154, away from X152, which shares its record and half-slip. | Move the X152b block under X152. |
| docs/courses/social-studies-grade-4/u07-4.md:25-28 | SOFT | weak exit (aligned up) | E151, E152 and E153 can mostly be answered by reading the effects, roles or stages back out of the printed stem. The wording is s07's. | None in the section. A stronger, less copyable stem is the unit plan owner's call. |
| docs/courses/social-studies-grade-4/u07-4.md:29 | SOFT | key breadth (aligned up) | The X154 steps look for a funding challenge. A student who names the flood closure as the challenge has a defensible answer, but the key does not mention it. | Item-row note: "accept another supported challenge, such as the flood closure." |

Counts: 1 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above: wrongs.csv s07-P152: error letter I does not fit; use O or none. Optional, items.csv s07-X154 steps: accept another supported challenge.
For the layers below: day 152 prints its own Side 2 cards, including the Request card, and allows 3 minutes for the two exits where the plan gives 4. Neither is a section fault.

Checked:
- Days 151 to 154 against days.csv: kinds, goals, codes, check_min minutes, shows ids.
- Every exit and practice item in the plan and the key page against items.csv and wrongs.csv: one ask, taught before it is assessed, key credits.
- Rule 4: no exit reuses a model's or practice's story.
- Card facts: Florida code history, Japan 2013 report, federal aid eligibility, tribal authority via GOV152.
- Sensitivity and safety: no disclosure, no reenactment, invented cases labeled.
- Minutes for 30 children, including the pair and speaker rounds.
- unitplan.py, plan.py, printday.py, keypages.py and gate.py.

Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. u07-4.md line 17: the ownership line now matches s07 (M2b, P1, and P2 shared with 7.5).

Checks: unitplan.py PASS for u07-4.md; plan.py prints no lines for u07-4.md; printday.py and keypages.py show no FAIL; gate.py has 0 new failing lines against the baseline and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:7.4": {"courses/social-studies-grade-4/u07-4/cards-151.md": "882560e20ded99e2", "courses/social-studies-grade-4/u07-4/cards-152.md": "a16fb19233c74b13", "courses/social-studies-grade-4/u07-4/cards-153.md": "e91e1143b9b51818", "courses/social-studies-grade-4/u07-4/cards-154.md": "62a331699878cdce", "courses/social-studies-grade-4/u07-4/evidence-sheet.md": "7b259b17695ee828", "courses/social-studies-grade-4/u07-4/exit-152-record.md": "78e8e40822d97638", "courses/social-studies-grade-4/u07-4/exit-masters.md": "9ddd916b4b14a7a1", "courses/social-studies-grade-4/u07-4/opener.md": "fc1b30c1f537be7f", "courses/social-studies-grade-4/u07-4/policy-headings.md": "8d3a740e02a1cf5a", "courses/social-studies-grade-4/u07-4/repair-cards.md": "2b31515688d87028", "courses/social-studies-grade-4/u07-4/teacher-key.md": "d40e23163a9c84ec", "docs/courses/social-studies-grade-4/u07-4.md": "33089358c3a56367"}} -->
