STATUS: PASS
Line: section social-studies-grade-3 5.4 (trusted final read)

Read cold, in full: docs/courses/social-studies-grade-3/u05-4.md and its pieces in courses/social-studies-grade-3/u05-4/ (opener.md, cards-days100-103.md, cards-exits-100-104.md, key-exits-100-104.md, packet-day105.md, key-day105.md), against s05.md (day 105 table and its run, exit rows 100 to 104, field 10), days.csv days 100 to 105, items.csv s05-E100 to E104b, P100a to P104e, M1 to M8, sources.csv U5E, U5G, U5I, U5J, U5K, U5L, U5P, U5U, U5Y, U5AD, U5AF, U5AJ. Day 105 is on per-child sheets. M5b and M6 are scored from the day 104 cue answers, which matches the unit plan. Found 3 FIRM; all are fixed in the section.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u05-4.md:107; cards-days100-103.md:105 | FIRM | goal not taught | days.csv 103 asks for "the 1621 harvest from the record and from Wampanoag people today". s05.md:234 assigns U5AJ (Earl Mills Sr.). The section said no Wampanoag page tells it, and taught nothing from Wampanoag people today. | Done: inside the 8-minute harvest part, Earl Mills Sr. (Chief Flying Eagle), chief of the Mashpee Wampanoag, 2021: his people give thanks for everything every day, and "we're still here" (NPR, U5AJ). Only that phrase is quoted. |
| u05-4.md:37 | FIRM | copy differs from data | The E101 copy ("These men signed ... Write what self-government means", "forty-one men") differs from s05-E101 and s05.md:117, and U5P says "forty-one names", not men. | Done: the item stem copied word for word; the card says forty-one names. |
| cards-exits-100-104.md:27 | FIRM | contradicts layer above | The Winter Care Card printed "four in a family fall sick. One is left to gather wood, carry water and care". s05.md:118 sets the card as sickness keeping adults from wood, a child carrying water and a caregiver tending the sick, which is the V check (women's and children's work). The printed card gave no role. | Done: "in a cold winter, sickness keeps the grown-ups from gathering wood. A child helps carry water. A caregiver tends the sick." The key still fits (fewer people; a job named). |
| u05-4.md:106,163 | SOFT | stale pointer | The 1621 mutual-help terms "belong to dossier A and day 117". U5U cuts them in every day and in dossier A. | Say "cut (U5U refused)". |
| opener.md:19 | SOFT | source note | Prints "16 March 1621". U5K says print March 1621 only. | "March 1621". |
| u05-4.md:70,71,81 | SOFT | stale marks | Passenger groups, the route and the Compact year are "to check", but U5J, U5L and U5P source them. | Drop "to check". |
| cards-days100-103.md:80 | SOFT | piece gap | P102c (Wick), P102d (Dunn) and the M7 sample (Dunn's flour) name records that are not on the section cards (Hale, Pruitt, Moss). | Add the Wick and Dunn records to the cards, or rename them in the day. |
| cards-days100-103.md:54 | SOFT | weak transfer | E101's key is nearly the swim-club definition taught that day (recall). | None needed. |

Counts: 3 FIRM, 5 SOFT.

Items whose printed task or key changed: s05-E102 (its card's text).
For the layer above: none.
For the layers below: d103 (the Earl Mills line; gate note "names 25, 2021"); d102 (if it prints the Winter Care Card, use the new text).

Checked:
- M1 to M3 against s05.md:55-57 and the packet. Keys M1 to M8 against items, and that the scoring sources are revised records.
- Day 104 revisions list (93, 95, 96, 100 to 103) and its minutes (5+25+8+2). Day 105 minutes (3+10+10+10+5+2).
- Days 100 to 103 at 40 each.
- No reenactment; the harvest is not called the first Thanksgiving; nations in the present tense; no family or religion disclosure.
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked: (1) U5AJ added on day 103 (u05-4.md, cards-days100-103.md); (2) E101 copy (u05-4.md); (3) Winter Care Card text (cards-exits-100-104.md).
Checks: unitplan.py PASS (u05-4.md). plan.py: only the pre-existing baseline shape-note lines (days 100 to 104). printday.py and keypages.py: no FAIL beyond the known s05-S1..S8. gate.py: no new failing lines, no "changed upstream". Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:5.4": {"courses/social-studies-grade-3/u05-4/cards-days100-103.md": "0d755aa8deb495d8", "courses/social-studies-grade-3/u05-4/cards-exits-100-104.md": "38ba8e2afa2bb7a8", "courses/social-studies-grade-3/u05-4/key-day105.md": "ef94b805c4a0bcc5", "courses/social-studies-grade-3/u05-4/key-exits-100-104.md": "e57dca5a95df7af0", "courses/social-studies-grade-3/u05-4/opener.md": "fea951e37f1330f0", "courses/social-studies-grade-3/u05-4/packet-day105.md": "aae17f2852d8b9c2", "docs/courses/social-studies-grade-3/u05-4.md": "eb773d51a1ea10a9"}} -->
