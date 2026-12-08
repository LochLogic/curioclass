STATUS: PASS
Line: section social-studies-grade-3 5.7 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-3/u05-7.md and its four pieces (cards-days113-116.md, cards-exits-113-116.md, key-exits-113-116.md, opener.md), judged against s05.md, the days.csv rows for days 113 to 116, items.csv and wrongs.csv rows s05-E113 to s05-E116 and the practice rows of those days, DEFAULTS.md, UNIT-PLAN.md and the social studies lens. Timing fits (113: 10+8+8+6+6+2; 114: 10+8+8+8+4+2; 115: 10+9+9+10+2; 116: 10+4+12+8+4+2; all 40). The Salem, Pembroke 1764, New Amsterdam 1624 and 1625, and triangle-caution facts are right and sourced. As found the read had five FIRMs: two teaching cards contradicted the keys of the items that use them; the triangle card never said that the enslaved Africans were carried to the Americas and sold, and never named the Triangular Trade; the E116 slip printed its own answer; and the plan's legend put people as a mark beside goods, against the piece. All five are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u05-7/cards-days113-116.md:14 | FIRM | key marks a right answer wrong; contradicts plan | The S repair card is tenants asking a landlord to fix a roof. The W113a and W113b keys answer "asking to be free", the plan and the unit plan want a freedom-petition detail, and a roof does not repair S. | Card now gives the 1774 request "that we may obtain our Natural right our freedoms" with its summary (U5Q), as d113 already does. Done. |
| cards-days113-116.md:31 | FIRM | key marks a right answer wrong; contradicts plan | The link card is a barrel maker, a packer and a seller, but the P113d key reads "A boat goes from the yard to Seth" and the plan asks for a builder, a fisher and a seller. | Card now "Fen Boat Yard builds boats. Seth fishes from a Fen boat. Dora sells his cod at the dock." Done. |
| cards-days113-116.md:39-43 | FIRM | goal gap | The day 114 goal is "the Triangular Trade that sold enslaved Africans". The cards say only "forced onto ships": they never say where people were carried or that they were sold, and they never use the name. | Added "carried across the Atlantic to the Caribbean and the mainland colonies, and sold. (U5AB.)" and "Historians call this simplified picture the Triangular Trade." Done. |
| courses/social-studies-grade-3/u05-7/cards-exits-113-116.md:35 | FIRM | answer printed | The E116 slip text says "An arrow labeled sugar runs north from Fennick Island to Marlow Quay", which is the key answer word for word, so the map-reading goal is bypassed. | The text is now marked "For the map maker, not printed or read aloud ... The slip shows the map only, with its place names and arrow labels." Done. |
| docs/courses/social-studies-grade-3/u05-7.md:57, 101, 102 | FIRM | section contradicts itself | The plan's legend marks "people carried by force" as a legend symbol; the card says people are named in words, never as a mark among goods. | Plan lines now match the card (circle for goods, arrow for a trip, people named in words). Done. |
| key-exits-113-116.md:34, 49-50 | SOFT | built key rows | Wrong rows do not fit the route asks: E114b "They chose to." (T); E116 "The shore alone explains it." and "Because it was near water." (W). | See For the layer above (wrongs.csv). |
| cards-exits-113-116.md:21 | SOFT | key coverage | The E114 card says "held ... against their will and never paid"; the key credits only "Enslaved people", and a child who answers in the card's words should be credited. | items.csv answer change above. |
| cards-exits-113-116.md:21, 24 | SOFT | weak item | E114b's answer is stated in the read-aloud card text (recall, not reasoning). | Leave, or have the slip show a route arrow for E114b. |
| cards-exits-113-116.md:28-31 | SOFT | weak item | E115 holds two asks; the card prints "sheltered water"; the two harbors are not set in two colonies (goal piece "in more than one colony"). | Next edit: name two colonies on the map. |
| opener.md:24 | SOFT | gloss | T is glossed "mixing up goods and people" and W "not seeing why people and goods gathered"; the register's T is "all movement voluntary" and W is "water alone built a port". | Use the register wording at the next edit. |
| u05-7.md:62-106 | SOFT | script baseline | plan.py shape-note FAIL on days 113 to 116 (baseline). | Later pass. |

Counts: 5 FIRM, 6 SOFT.

Items whose printed task or key changed: s05-W113a and s05-W113b (source card changed, stems and keys unchanged); s05-P113d (link card changed to match its key); s05-E116 (slip shows the map only; stem and key unchanged)
For the layer above: wrongs.csv s05-E114b: replace "They chose to." (T) with "From Bristow to Isle Corra." (B, the route reversed). wrongs.csv s05-E116: replace both W rows with "From Marlow Quay to Fennick Island." (B, the arrow read backward) and "From Marlow Quay to Fennick Island, with the cloth." (x, the cloth arrow read for the sugar). items.csv s05-E114 answer: add "or people held there by force and never paid", with steps "enslaved people, or held by force and unpaid".
For the layers below: d114 and d116 should carry "sold" and the Triangular Trade name; the E116 slip prints the map, not the description.

Checked:
- plan against s05.md and days.csv 113 to 116, items and wrongs E113 to E116 and the practice rows
- every piece, its facts and sources, invented ports and islands labeled
- exits: one ask, new case, not given away, kind fits the verb, key credits right answers
- sensitivity: the trade in people named plainly, people never listed as goods, no role play
- time for about 30 children

Not checked: day files (d113 and d116 were opened only to confirm the link card, the S repair and how the exit slip prints).

The read found 5 FIRM. Fixed and re-checked:
1. cards-days113-116.md: S repair now the 1774 freedom request.
2. cards-days113-116.md: link card is builder, fisher and seller.
3. cards-days113-116.md: "sold" and the Triangular Trade name added.
4. cards-exits-113-116.md: E116 description marked as a map maker's note, not printed.
5. u05-7.md: legend lines match the card.

Checks: unitplan.py PASS for u05-7.md; plan.py lines naming u05-7.md are only the baseline shape-note FAILs and notes; printday.py and keypages.py no FAIL; gate.py 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

## Re-check after the layer-above changes (small-change read)

RIPPLE: none

Small-change read of section 5.7 (days 113 to 116) against the layer-above diff: s05.md field 5 (Owner column now 5.8 for day 120; Q7 now a made-up diagram with Ports M, N and O, the Triangular Trade named on day 114), items s05-E114 (answer now also credits "people held there by force and never paid") and wrongs s05-E114b and s05-E116 (now B and x route-reading errors), and the one own-file change, the generated key block in key-exits-113-116.md. Days.csv rows 113 to 116 are unchanged. The key change is right: E114 now credits the card's own words (Isle Corra's indigo grown by people "held there against their will and never paid"); E114b's wrong is the reversed route, matching the card note on line 12; E116's two wrongs are the backward arrow and the cloth arrow, matching the plan's E116 line ("reads the cloth arrow, or the arrow backward") and cards-exits-113-116.md:35. All three layer-above notes from the full read are settled. Day 114 still teaches "carried ... by force, and sold" and names the Triangular Trade, which Q7 now leans on, and no teaching card uses Port X, Port Y or Ports M, N and O. One ownership line contradicted the unit plan and is fixed.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/u05-7.md:31 | FIRM (fixed) | Plan said the section owns Q6, Q7 and the T5.5a and D2.Geo.7 judged rows; s05.md field 5 now gives every day 120 row to section 5.8 (items.csv agrees). It also called Q7's source "A's trade diagram" without the new Ports M, N and O. | "Unit assessment items owned: none. This section teaches what section 5.8 scores on day 120 ... Q7 uses A's made-up trade diagram (Ports M, N and O)." |
| docs/courses/social-studies-grade-3/u05-7.md:35 | SOFT | The E114 line lists only the T wrong; E114b's key wrong is now B (route reversed), and field 4's table has no B row (B is the day 94 error from 5.2). | Add "From Bristow to Isle Corra (B)" to the E114 line. |
| courses/social-studies-grade-3/u05-7/key-exits-113-116.md:49-50 | SOFT | E116's two wrongs give the same route (Marlow Quay to Fennick Island), one tagged B and one x; a teacher cannot tell them apart from the answer alone. | Item-level, in wrongs.csv: keep one row, or make the x row name the cloth ("Cloth, from Marlow Quay to Fennick Island"). |

For the layer above: s05.md field 5 dossier A still lists "A Triangular Trade diagram labeled as a simplified network, with forced transport from Africa and Caribbean sugar", while the Q7 row now uses a made-up Ports M, N and O diagram; align the packet line with the Q7 row (section 5.8's packet).

Fixed and re-checked:
1. u05-7.md:31, ownership line rewritten and Q7's diagram named as in the Q7 row; re-read against s05.md field 5 Q6, Q7, T5.5a and D2.Geo.7 rows, now agrees.
Checks: `unitplan.py check social-studies-grade-3` PASS on every file including u05-7.md. `printday.py check social-studies-grade-3`: 8 FAIL lines, s05-S1 to s05-S8 (day 120) print on no piece; section 5.8 items added above, not this section's.

<!-- read-hashes {"section:social-studies-grade-3:5.7": {"courses/social-studies-grade-3/u05-7/cards-days113-116.md": "ac63eee028d93dbb", "courses/social-studies-grade-3/u05-7/cards-exits-113-116.md": "97209d9687c35cb1", "courses/social-studies-grade-3/u05-7/key-exits-113-116.md": "4ca4cac3c018e5a2", "courses/social-studies-grade-3/u05-7/opener.md": "4fc75284502f87fb", "docs/courses/social-studies-grade-3/u05-7.md": "55321f8b9627cfbf"}} -->
