STATUS: PASS
Line: section social-studies-grade-3 7.3 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-3/u07-3.md in full and its nine pieces (card-day152, cards-exits-149, cards-exits-150-152, key-exits-149, key-exits-150-152, notes-day150, opener, sheet-day149, template-day151), against s07.md, days.csv rows 149 to 152 and 159, items.csv s07 rows and the course rules. As found the read failed on one FIRM: field 3 lists E150, E151 and E152 as exit questions (items.csv rows are exits, the cards print them, days.csv shows them), but the day rows for 150, 151 and 152 gave them no minutes and field 11 called them "evidence entries, not exits". Fixed in the plan by naming the exit inside each day's last part, as the days already run it. The keys are right (E151 B, A, C for 1880, 1890, 1900; E152 C), the choice list is open to women and men of many backgrounds, no family member is required, and the printed card carries a first name only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-3/u07-3.md:77, 89, 101, 132 | FIRM | plan contradicts itself; exits with no minutes | Days 150 to 152 each sum to 40 with no exit part, while field 3 and the printed cards make E150 to E152 exits; field 11 said they are not exits | Fixed: 150 "Partner check and exit" (1 minute, then E150); 151 "Revise one line and exit" (2 plus 1); 152 "Exit and sheets" (E152 while the teacher initials); field 11 now says they are short exits and the records are retained evidence |
| cards-exits-149.md:10 and cards-exits-150-152.md:10 | SOFT | label wording | Cards print "made up, for practice"; plan header says "invented for practice" | Align one to the other |
| key-exits-150-152.md:20 (built); u07-3.md:32 | SOFT | wrong row and letter misfit | E150 built wrong "Yes, they are two pages" (I) does not answer the ask; letter I (opinion or titles as argument) does not describe mixing up which source gave a detail | Layer above: wrongs.csv s07-E150 |
| u07-3.md:63, 75 | SOFT | pieces still to make | The 8 to 10 choice cards with two sources each and the Tomas Reyes sources are not written; days 149 to 151 cannot run without them | Write them as section pieces (rights logged) |
| u07-3.md:120 | SOFT | content note | "Choice cards that name enslavement ... plainly" depend on cards not yet written | Re-read when the cards exist |
| u07-3.md days 149 to 152 | SOFT | plan.py shape-note FAIL | No "Shared shape" note per day (course-wide baseline) | Add when the course takes the rule |

Counts: 1 FIRM, 5 SOFT.

Items whose printed task or key changed: none.
For the layer above: (1) wrongs.csv s07-E150: replace "Yes, they are two pages" with "1912, she opened a bakery; the town museum." filed unlettered or under a new letter, since no register letter describes a source mix-up. (2) s07 field 5 rows 150 to 152 say "Retained evidence, not an exit" while the Goal map, days.csv shows and items.csv give exits E150 to E152: say "exit on a new card; the record is retained evidence".
For the layers below: none (d150 to d152 already run the exits in the last part).

Checked:
- Day minutes (40 each) before and after the fix; the exit placements match d150 to d152.
- E149 to E152 against items.csv and the built keys; one ask each, new cases, no giveaway.
- Reserved transfer cards kept off the choice list; two sources with different makers required.
- Sharing to an outside listener without home disclosure, with a school adult fallback.
- printday.py and keypages.py check: no FAIL.

Not checked: day files (d150 to d152 opened only to confirm where the exits run).

The read found 1 FIRM. Fixed and re-checked: (1) u07-3.md days 150, 151, 152 and field 11 give E150 to E152 their minutes and call them exits.
Checks: unitplan.py PASS for u07-3.md; plan.py lines for u07-3.md are baseline shape-note and existing goal-piece notes; gate.py: 0 new failing lines. Result after fixes: PASS.

## Re-check after the layer-above changes (small-change read)

RIPPLE: none

Delta read of section 7.3 against the layer-above changes. s07 now gives 7.3 the D2.His.3.3-5, D4.2.3-5 and D4.3.3-5 rows (Q3, P1 and P2, same text as before). Its exit rows 150 to 152 now say "exit on a new card; the record is retained evidence" and carry E150 (Source Pair Card), E151 (Mara Card, B, A, C) and E152 (Sharing Card, C). The changed wrongs row is s07-E150. Also read the own-file change in key-exits-150-152.md. The plan's exits, keys and "retained evidence" wording already match the new unit plan rows and items.csv, so the earlier "layer above" note (2) is settled. The key change is right: the new E150 wrong (Source 1's detail and maker) answers the ask and fits the printed card, and it clears the earlier SOFT. Owned items (Q3, P1, P2, with the group and continuity questions from the day 150 notes, items.csv R4) still agree with s07 and items.csv. No FIRM.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/u07-3.md:32 | SOFT | The plan files E150's wrong (the Source 1 detail or maker) under I; the built key now files it unlettered (x). Repair routing is not changed (day 151 repairs E) and nothing scored differs | At the plan's next edit, drop "(I)" or write "(unlettered)" |
| docs/courses/social-studies-grade-3/u07-3.md:84 | SOFT | Day 151's repair "E (from E150)" is the biography-link error, while E150 tests which source gave a detail. This was there at the full read | Route E150 misses to a source-sorting repair, or keep E as written |

No fixes made; no edits, so the checks were not re-run for this section (the unit's runs after the 7.1 and 7.2 edits: unitplan.py PASS on every file; printday.py FAIL lines only s05-S1 to s05-S8, unit 5).

<!-- read-hashes {"section:social-studies-grade-3:7.3": {"courses/social-studies-grade-3/u07-3/card-day152.md": "b3a1d4bf4c83ff5a", "courses/social-studies-grade-3/u07-3/cards-exits-149.md": "2476afe80015a5fe", "courses/social-studies-grade-3/u07-3/cards-exits-150-152.md": "82d9374effb6d2f1", "courses/social-studies-grade-3/u07-3/key-exits-149.md": "e734db55c356b1ce", "courses/social-studies-grade-3/u07-3/key-exits-150-152.md": "d3a94c1f40d35281", "courses/social-studies-grade-3/u07-3/notes-day150.md": "f14de5601b9b36d8", "courses/social-studies-grade-3/u07-3/opener.md": "2aee8c1c1f61d17f", "courses/social-studies-grade-3/u07-3/sheet-day149.md": "802c3df8b6080818", "courses/social-studies-grade-3/u07-3/template-day151.md": "3e2ad0a62ea14a5a", "docs/courses/social-studies-grade-3/u07-3.md": "beb5aa8b5c67307b"}} -->
