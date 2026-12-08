STATUS: PASS
RIPPLE: yes (day 121 Group C now has a fresh port record for its written move; d121.md may name it)
Line: section social-studies-grade-3 5.8 (trusted final read)

Read cold, in full: the section plan docs/courses/social-studies-grade-3/u05-8.md and all 13 pieces in courses/social-studies-grade-3/u05-8/. Four of the pieces serve the course-level days 122 to 124 housed here (packet-check2, key-check2, cards-day124, key-exits-124). I judged them against s05.md (fields 2, 5 and 6), the days.csv rows for days 116 to 125, the items.csv and wrongs.csv rows they claim, and the scope lines for check 2. Day files were opened only to confirm one finding. Days 117 to 121 each add up to 40 minutes. On day 120: 3 + 8 + 2 + 14 (7 x 2) + 6 + 5 + 2 = 40.

The owner's answers are applied correctly here. Card A8 carries rum, enslaved Africans, and sugar and molasses, and says the Triangular Trade is real with made-up port names. The check 2 timeline uses real events: Boston 1630, the Cherokee removal 1838, and Olmsted and the Fens 1878.

Facts checked and right: Massachusetts 1641; Georgia's ban ended in 1751; Atkins, 1645 to 1705, bought a house in 1670; the 1646 treaty north of the York River with Necotowance; Waterhouse 1622; the Neah Bay treaty, 31 January 1855, $30,000, ratified 1859, fishing, whaling and sealing rights kept. Native nations are named by their own names, in the present tense.

The read found 3 FIRM, all fixed in the plan and pieces.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| cards-day117-sources.md:14 | FIRM (fixed) | The day 117 repair card printed "Pike Cove: a long beach, a market and a boat yard". That contradicts items.csv s05-W117a ("Quill Cove record. Fill the three blanks: creek, loft, market."), handbacks.csv and the day file. | The card now prints Quill Cove: a tidal creek, a net loft and a Saturday market, with the item's three blanks. The item row is unchanged. |
| cards-day121-fresh.md (Group C) | FIRM (fixed) | The Group C written move says "Connect harbor, labor and trade on the fresh port record", but no port record existed among the day 121 cards. The W repair could not run as written. | Added a made-up Fern Harbor port record under Group C (not in any dossier or teaching piece). |
| u05-8.md:37-38 | FIRM (fixed) | The plan's quoted E119 and E121 each joined two items into one ask, which goes against its own "One ask in each". The E121 wording matched neither items.csv nor the card. | Listed E119 and E119b, and E121 and E121b, with the items.csv stems word for word. |
| u05-8.md:80 | SOFT | "Day 117's Smith and Massachusett details may also be used" loosens s05.md's closing, which names two colonies (Winslow for Plymouth, Pamunkey for Jamestown). | Say they are extra support only, beside one source per colony. |
| packet-day120.md:42 | SOFT | A8's first leg carries rum (taught on days 114 to 116, as the owner's answer directs), while s05.md field 5 still says "tools on one leg". | For the layer above, below. |
| key-check2.md:57 (sc2-E4) | SOFT, borderline | The key answer for "what did the Makah want to keep" prints only the fishing and whaling rights. Source A also says "a piece of land is kept for the tribe", and that answer is not shown as credited. The steps in items.csv ("a claim that answers") would credit it. | For the blind key reader: the sc2-E4 answer should read "such as ...". Not changed here. |
| written-moves-day121.md:26 | SOFT | Group D's move asks for one change and one thing that stayed, but its fresh passage gives no then-and-now evidence. | Drop that line, or add a present-day line to the card. |
| u05-8.md:106 | SOFT | On day 120, Q1, Q2, Q5 and Q6 each pair two asks with a card read aloud, all in 2 minutes. This is tight and comes from s05.md. | Watch it when taught; the unit plan already allows shortening dossier text. |

Counts: 3 FIRM, 5 SOFT.

Items whose printed task or key changed: none. The W117a card text now matches its unchanged row. The Group C port record is a new card for the written move, not an item.

For the layer above:
- s05.md field 5, dossier A: change "tools on one leg" to "rum on one leg" to match the owner-directed A8 and days 114 to 116.
- s05.md field 5, the day 117 daily evidence row (garden "access times") disagrees with s05-E117 (beds). Align it to the item.
- items.csv sc2-E4 answer, as in the table.

For the layers below:
- d121.md: name the Group C port record if the day lists the cards.

The read found 3 FIRM. Fixed and re-checked:
1. cards-day117-sources.md: the repair card is now Quill Cove, per s05-W117a.
2. cards-day121-fresh.md: added the Group C fresh port record.
3. u05-8.md: the E119 and E119b, and E121 and E121b, stems now match items.csv.

Checks:
- unitplan.py: PASS u05-8.md.
- plan.py: 3 shape-note lines name u05-8 (days 117, 119 and 121). They were already in the baseline and are not new.
- gate.py --course social-studies-grade-3: 0 failing findings against the baseline, notes only, and no "changed upstream" line.

Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:5.8": {"courses/social-studies-grade-3/u05-8/blank-day118-claim-sheet.md": "737c95413a09a279", "courses/social-studies-grade-3/u05-8/cards-day117-sources.md": "d7c07298790ccdbe", "courses/social-studies-grade-3/u05-8/cards-day121-fresh.md": "a3449bc9e20cec49", "courses/social-studies-grade-3/u05-8/cards-day124.md": "3c27421967c200e9", "courses/social-studies-grade-3/u05-8/cards-exits-117-119.md": "b84a42f2a77066da", "courses/social-studies-grade-3/u05-8/key-check2.md": "843953d9e77af4ce", "courses/social-studies-grade-3/u05-8/key-day120.md": "531d00251ce03ca9", "courses/social-studies-grade-3/u05-8/key-exits-117-121.md": "dc8861f408d62b17", "courses/social-studies-grade-3/u05-8/key-exits-124.md": "a50ff89cb529be0f", "courses/social-studies-grade-3/u05-8/opener.md": "eaee3a14da07d1e1", "courses/social-studies-grade-3/u05-8/packet-check2.md": "88ca051242a80623", "courses/social-studies-grade-3/u05-8/packet-day120.md": "4431a898a8d36e52", "courses/social-studies-grade-3/u05-8/written-moves-day121.md": "c0640b125f2a9077", "docs/courses/social-studies-grade-3/u05-8.md": "fda78e53d7c26e3d"}} -->
