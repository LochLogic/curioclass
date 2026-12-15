STATUS: PASS
Line: section social-studies-grade-2 1.2

Read cold: docs/courses/social-studies-grade-2/u01-2.md in full and all 9 pieces in courses/social-studies-grade-2/u01-2/ (opener, the credit and photograph cards, the statement cards, the old-map transcripts, the three-question card, the token sets, the day 6 to 8 exit cards and their key). I judged them against s01.md, the days.csv rows for days 6 to 8, sources.csv rows 1A and 8A, and the items, wrongs and handbacks rows. The plan runs `sources` on all three days in role order. Day 8 has no Teach, which the engine allows. Each Together carries `Show:` (fingers, then mark the page twice) with a reteach move. On your own runs 12 to 15 minutes, with the R3, F and L, and credit groups from the readiness page and the last exits. Each block is 35 minutes and agrees with its day file. The three places on a source (where it was made, what it shows, who keeps it) are kept apart on every card and key. The Boulder transcript's bottom margin matches the check note in sources.csv 1A, and the Pickaway imprint matches 8A. No FIRM was found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-2/u01-2.md:30 (and courses/social-studies-grade-2/u01-2/cards-exits-6-8.md:33) | SOFT | other | The day 8 window card prints an invented photographer, "Dana Whitfield ... (invented for practice)". s01.md field 5, the day 8 row, asks for "the actual photographer's name, date and making place". The card is honestly labeled, so this is not a deception, but it does differ from the unit plan. | Either print the card's real credit ("Photograph by Curio Class, 2026, made in a school lobby") with a data change to s01-X8's answer, or change the unit plan's wording. See "For the layer above". |
| courses/social-studies-grade-2/u01-2/transcripts-old-maps.md:30 | SOFT | other | The quoted Pickaway title block includes "From surveys and county records." That phrase is not in the sources.csv 8A check note (which lists the title-block imprint only). It is shown as printed words. | Confirm the phrase on the full image, or cut it from the quotation. |

Counts: 0 FIRM, 2 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: s01.md field 5, daily evidence row for day 8, says "carrying the actual photographer's name ... Make the card from an actual room with that feature". The section uses an invented credit marked "invented for practice", so the maker differs from the Curio Class credits on T1 to T3 and the exit tests reading rather than recall. If the lead keeps that design, change the row to "carrying a printed photographer's name (an invented credit, printed "invented for practice"), date and making place". Otherwise the card and the s01-X8 answer row change to the real credit.
For the layers below: none
Checked / not checked:
- Checked: the E6 to E8 exits against the unit's rows; errors D, E, F, J, L and M with their repair days against field 6 and handbacks.csv (6 to 8 E in the Warm-up, 7 to 8 L in On your own, 8 to 9 in the Warm-up); the credit-card sort key (s01-P6-1, s01-P8-4); the privacy lines (no child pictured, no home sources).
- Not checked: the Boulder and Pickaway full images (not opened; the transcripts were taken as the sources.csv check notes give them).
The read found 0 FIRM. Fixed and re-checked: none
Checks after fixes: clean (`lesson.py check`: 0 failures on every u01-2 file; `dayshape.py` names no u01 day)

<!-- read-hashes {"section:social-studies-grade-2:1.2": {"courses/social-studies-grade-2/u01-2/blank-three-question-card.md": "651d69e39bd42543", "courses/social-studies-grade-2/u01-2/blank-token-sets.md": "089324116b1fce68", "courses/social-studies-grade-2/u01-2/cards-credits-and-photographs.md": "1b243d2ee99577d5", "courses/social-studies-grade-2/u01-2/cards-exits-6-8.md": "e8628c46e7431126", "courses/social-studies-grade-2/u01-2/cards-statements.md": "f04417fb3f30880b", "courses/social-studies-grade-2/u01-2/key-exits-6-8.md": "0615cb08150eccf7", "courses/social-studies-grade-2/u01-2/opener.md": "1a359269a6844166", "courses/social-studies-grade-2/u01-2/transcripts-old-maps.md": "2540418353eb04b8", "docs/courses/social-studies-grade-2/u01-2.md": "63539e6286785f32"}} -->
