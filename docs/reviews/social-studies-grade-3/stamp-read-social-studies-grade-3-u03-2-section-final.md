STATUS: PASS
Line: section social-studies-grade-3 3.2 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u03-2.md in full and all 10 pieces in courses/social-studies-grade-3/u03-2/: blank-day54-boxes, blank-day55-survey, blank-savings-ledger, cards-day53-trade, cards-day54-profit, cards-day54-walker, cards-exits-53-55, cards-local-record, key-exits-53-55 and opener. I judged them against s03.md, days.csv days 53 to 55, items.csv and sources.csv U3A to U3C and U3S. I checked the Walker facts against the National Park Service page. As found, the read was a FAIL with 3 FIRMs: a header that named the wrong exit cases; a Local Production Record from which a child could not name the natural resource that P55b asks for; and a Walker account that did not name racist exclusion plainly, as unit plan field 6 and the section's own limits line require (it never said she was African American and gave only the words "Jim-Crow city"). Profit arithmetic, the ledger sums and the minutes (40 each day) are right.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-2.md:5 | FIRM | plan contradicts pieces | Names "the farmer and tailor, soup and fruit, and the shoe repair shop". The cards are the farmer and bootmaker, the savings jar, stew and pears, and the clock repairer. | Changed to the actual cases (done) |
| cards-local-record.md:14,18 | FIRM | piece cannot be answered | The survey (P55b) asks for one natural resource from each card. The bakery names only flour, which is processed (3.1 teaches this). The bike stand names none. The card also spelled "tyres". | Added "flour, water and salt" and "water to find leaks"; changed to "tires" (done) |
| cards-day54-walker.md:10; u03-2.md:77; opener.md:18 | FIRM | sensitivity, contradicts layer above | The account never says Walker was African American and names exclusion only as "a Jim-Crow city" | Added sourced facts (NPS U3A, re-read 2026-12-08): she was African American; first African American woman in the US to found a bank; until 2009 the oldest bank in the US run by African Americans without a break. Added one plain line: Jim-Crow laws kept Black people apart from white people and treated them unfairly ("source to check"). Plan and opener updated to match. (done) |
| u03-2.md:77 | SOFT | layer drift | days.csv asks for "a local business owner". The plan goes straight to the Walker fallback without saying no documented local owner was found. | Add "where no documented local owner is found (historical society or town pages)" |
| cards-day54-walker.md | SOFT | goal fit | The account is about saving and lending. It does not show how she chose what to sell, which is the D2.Eco.7 goal. | Add one sourced sentence on what the bank offered, if a source supports it |
| cards-exits-53-55.md:24 | SOFT | one judgment twice | E54b's answer depends on E54's comparison (an error carries over). The exits are unscored practice. | Make E54b ask why a seller might choose the item, without repeating the comparison |
| u03-2.md:31-32 | SOFT | copy wording | The E54 ask 2 stem and the E55 answer are paraphrased, not copied from items.csv | Copy the item wording |
| items.csv P55a, P64a, P65b samples | SOFT | data | Samples say "makes soap", but the Local Production Record has a bakery and a bike stand | For the layer above |
| plan.py | SOFT | gate | "FAIL shape-note" for days 53 to 55 (course-wide) | Add when the course adopts it |

Counts: 3 FIRM, 6 SOFT.

Items whose printed task or key changed: none (the P55b and P54d to P54f stems and keys are unchanged; only the source cards changed)
For the layer above: in items.csv, change the samples of P55a ("Makes soap, a good"), P64a ("Local: a shop makes soap") and P65b ("The soap works make soap") to bakery or bike-stand details. In sources.csv U3A or U3C, add a source that plainly states the Jim Crow segregation of Black Richmond residents (for example an NPS Jim Crow or Jackson Ward page), so "source to check" can be cleared.
For the layers below: day 54 and 55 files that quote the Walker account or the Local Production Record may now differ in wording; recheck them at the day read.

Checked:
- Plan against s03.md and days.csv days 53 to 55, including the 3.NBT.A.2 bridge and made-up amounts
- Each exit against its built key; the profit and ledger arithmetic
- Walker facts against nps.gov (one fetch); the sensitivity lines (no reenactment, no disability story, no invented prices)
- Minutes for each day
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. u03-2.md header exit cases now match the cards.
2. cards-local-record.md now names a natural resource on each card and uses US spelling.
3. cards-day54-walker.md, u03-2.md day 54 and opener.md now name Walker as African American and say plainly what Jim Crow meant.
Checks: unitplan.py PASS for s03.md and u03-1 to u03-5; plan.py names this section only in course-wide "FAIL shape-note" lines (91 in the course, present before this read; listed as SOFT); printday.py and keypages.py no FAIL; gate.py against its stored baseline: 0 failing findings, 0 new note lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:3.2": {"courses/social-studies-grade-3/u03-2/blank-day54-boxes.md": "5571eb9bec563349", "courses/social-studies-grade-3/u03-2/blank-day55-survey.md": "e5a3ddcc1ad0ed40", "courses/social-studies-grade-3/u03-2/blank-savings-ledger.md": "d65407a6cc7a7004", "courses/social-studies-grade-3/u03-2/cards-day53-trade.md": "0a4c07c6b997a344", "courses/social-studies-grade-3/u03-2/cards-day54-profit.md": "79358bffc3249cfb", "courses/social-studies-grade-3/u03-2/cards-day54-walker.md": "21d58bd27181c007", "courses/social-studies-grade-3/u03-2/cards-exits-53-55.md": "3e88ba3d40a32ccd", "courses/social-studies-grade-3/u03-2/cards-local-record.md": "8ee92fee230ebeee", "courses/social-studies-grade-3/u03-2/key-exits-53-55.md": "c84bf2b6f5b6f1c8", "courses/social-studies-grade-3/u03-2/opener.md": "e4d35daa5307c304", "docs/courses/social-studies-grade-3/u03-2.md": "057533c5ca611563"}} -->
