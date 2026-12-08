STATUS: PASS
Line: section social-studies-grade-3 5.6 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-3/u05-6.md and its four pieces (cards-days111-112.md, cards-exits-111-112.md, key-exits-111-112.md, opener.md), judged against s05.md, the days.csv rows for days 111 and 112, items.csv and wrongs.csv rows s05-E111, E111b, E112 and the practice rows of those days, DEFAULTS.md, UNIT-PLAN.md and the social studies lens. Timing fits (111: 5+4+8+8+8+5+2; 112: 10+7+9+6+6+2; both 40). The 1774 petition clauses, its date and recipients, the 1619 arrival, Virginia's 1662 law and the Jack and Acton record are right and sourced. As found the read had five FIRMs: an error gloss was wrong; E111's printed second ask did not match its key; the day 111 goal ("by the 1750s all thirteen British mainland colonies permitted slavery") was deliberately left untaught; the cards never said that Africans were enslaved in Boston or that the made-up free and enslaved people were Black or African; and the day 112 goal piece "building families" had no content, while the plan's line on faith contradicted the opener. All five are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u05-6/opener.md:24 | FIRM | wrong content | "AB ... a child's own home." The register says AB is home and work taken as the same then as now. | Now "thinking schooling, or home and work, were the same then as now (a change and a thing that stayed are named)". Done. |
| courses/social-studies-grade-3/u05-6/cards-exits-111-112.md:17 | FIRM | key marks a right answer wrong | The printed ask is "Say why.", but the E111b key requires "names Jack or Acton". A child who answers "Charlestown is in the North" answers the printed ask and fails the key. | Printed ask now the item stem: "Use one potter's name to explain your answer." Done. |
| cards-days111-112.md:27; opener.md:16; u05-6.md:40, 48, 59 | FIRM | contradicts layer above and itself | The days.csv day 111 goal is "by the 1750s all thirteen British mainland colonies permitted slavery". The opener reworded it away to two colonies, and Q5 then scores it. The plan also contradicts itself: line 48 has a five-colony table and line 59 two colonies, and line 40's "Boston and Plymouth too" is unsourced. | The card now says "By the 1750s slavery was legal in all thirteen British colonies on the mainland, North and South (source to check)." The opener and the plan's lines 40, 48 and 59 were changed to match. Done. |
| cards-days111-112.md:31, 35-36 | FIRM | contradicts layer above | The unit plan says day 111 names who was enslaved: "African and Native people". The card names only Native Americans. The made-up Mira and Tomas are never said to be Black or African, so the R point ("Africans ... were both") has no support. | Added "In Boston both African and Native American people were enslaved."; Mira is now "a Black woman" and Tomas "an African man". Done. |
| cards-days111-112.md:62; u05-6.md:73; opener.md:20 | FIRM | goal gap and self-contradiction | The days.csv day 112 goal includes "building families". No piece gives it, the plan claims "families ... and faith", and the opener forbids faith and family claims. | Venture Smith reminder: "after he bought his own freedom, he bought freedom for his wife and children (his 1798 narrative; source to check)". The plan line now drops "faith", and the opener now matches. Done. |
| u05-6.md:30 | SOFT | plan copy | E111 is written as one ask, but it is two items (E111, E111b), and the plan says "Boston" where the card says Charlestown, near Boston. | Align the wording at the next edit. |
| cards-days111-112.md:25 | SOFT | precision | Massachusetts (Boston) "Began 1620 and 1630" runs Plymouth and Massachusetts Bay together. | "1630 (Massachusetts Bay; Plymouth 1620)". |
| u05-6.md:47 | SOFT | plan | "Each colony on the strip gets a mark, slavery legal here (source to check for each)" is broader than the two-colony table. | Mark Virginia and Massachusetts, plus the all-thirteen line. |
| u05-6.md:13 | SOFT | standard quote | The quoted standard ("all the European colonies") differs from the unit plan's and days.csv's "all thirteen British mainland colonies by the 1750s". | Check the quote against the Massachusetts file. |
| u05-6.md:54-75 | SOFT | script baseline | plan.py shape-note FAIL on days 111 and 112 (baseline). | Later pass. |

Counts: 5 FIRM, 5 SOFT.

Items whose printed task or key changed: s05-E111b (printed ask now matches the item stem; key unchanged)
For the layer above: (1) s05.md field 10 says "reserve family lines for assessment", but no day 120 item uses the 1774 petition's family lines. Drop that line or add an item. (2) The "all thirteen by the 1750s" fact is still "source to check" in s05.md and on the cards. DEFAULTS.md says sources are checked once at plan data, so add a checked sources.csv row (the Georgia chronology that d120 credits can serve).
For the layers below: d111 needs the all-thirteen line, the African and Native enslaved line and the Black and African labels on Mira and Tomas; d112 needs the Venture Smith family line; the day 111 exit slip prints Ask 2 as the E111b stem.

Checked:
- plan against s05.md and days.csv 111 and 112, items and wrongs E111, E111b, E112
- every piece, the petition clauses and dates, sourcing, invented people labeled
- exits: one ask, new case, kind fits the verb, key credits right answers, printed ask matches key
- sensitivity: plain naming of slavery, "enslaved people" and "enslavers", no role play, family lines withheld, lives not only suffering
- time for about 30 children

Not checked: day files.

The read found 5 FIRM. Fixed and re-checked:
1. opener.md: AB gloss.
2. cards-exits-111-112.md: E111b printed ask.
3. cards-days111-112.md, opener.md, u05-6.md: the all-thirteen goal taught; the plan's table rows and right example made consistent.
4. cards-days111-112.md: African and Native enslaved people named; Mira and Tomas identified.
5. cards-days111-112.md, u05-6.md, opener.md: the families content from Venture Smith; the faith claim removed.

Checks: unitplan.py PASS for u05-6.md; plan.py lines naming u05-6.md are only the baseline shape-note FAILs and notes; printday.py and keypages.py no FAIL; gate.py 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:5.6": {"courses/social-studies-grade-3/u05-6/cards-days111-112.md": "d27c80340baf408c", "courses/social-studies-grade-3/u05-6/cards-exits-111-112.md": "21f9542804fafdf1", "courses/social-studies-grade-3/u05-6/key-exits-111-112.md": "0c27daf09359126a", "courses/social-studies-grade-3/u05-6/opener.md": "a8ba4788672aab4a", "docs/courses/social-studies-grade-3/u05-6.md": "5d11eb28fba6b102"}} -->
