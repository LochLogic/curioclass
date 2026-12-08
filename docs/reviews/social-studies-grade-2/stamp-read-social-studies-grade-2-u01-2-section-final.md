STATUS: PASS
Line: section social-studies-grade-2 1.2 (trusted final read)

I read the section plan docs/courses/social-studies-grade-2/u01-2.md in full and all 8 of its pieces: the opener, the three-question card, the token sets, the credit and photograph cards, the statement cards, the old-map transcripts, and exit cards 6 to 8 with their built key. I judged them against s01.md, the days.csv rows for days 6 to 8, the s01 rows of items.csv and wrongs.csv, and UNIT-PLAN.md. The exits, the error letters D, E, F, J, L and M, and the minutes (35 a day) all agree with the unit plan. The Library of Congress catalog confirms the Pickaway map as Kellogg and Randall, publishers, Philadelphia, 1858 (https://www.loc.gov/item/2012592241/). Two FIRM faults were found. The day 8 transcript taught that the publishing city is where the Pickaway map was made, but the unit's day 15 key (s01-E17) scores that exact idea as an error. The plan said pairs place tokens on day 7, while the statement-card piece and its routine say they use a pencil tip and keep the tokens for the exit. Both are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-2/u01-2/transcripts-old-maps.md:34 | FIRM | wrong content; contradicts the layer above | "Where was it made? Philadelphia." The title block gives only the place of publication. The unit's item 5, and s01-E17 with its sample wrong answer, treat "drawn in the city because the publisher had an office there" as wrong. | Now reads: the title block prints where it was published, Philadelphia; it does not print where it was drawn, so for that the record does not say. Done. |
| docs/courses/social-studies-grade-2/u01-2.md:73; u01-2/opener.md:16 | FIRM | files contradict each other | The plan's day 7 pairs work and the opener say pairs place check and opinion tokens. cards-statements.md says pairs do not use tokens: one child puts a pencil tip on the proof, and the tokens are kept for the exit. | Plan and opener now describe the pencil-tip routine, with the tokens kept for the exit. Done. |
| courses/social-studies-grade-2/u01-2/cards-exits-6-8.md:26; wrongs s01-X8 | SOFT | wrong that cannot occur | The X8 key lists "the label that says where it is kept is circled" (E), but the day 8 card has no keeper label. | See For the layer above. |
| cards-exits-6-8.md:26; plan line 5 | SOFT | credit pattern | The plan says photograph cards credit Curio Class, but the X8 card credits an invented "Dana Whitfield" on a photograph. The unit plan asks for the actual photographer. The card also shows "a classroom wall" made "in a school lobby", which is hard to picture for a photograph. | Either credit Curio Class, or print the X8 card as a drawing. Show the wall as part of the lobby. |
| docs/courses/social-studies-grade-2/u01-2.md:82,114 | SOFT | stale | Day 8 says the second old map is "to be chosen", and field 11 still lists "the old map for day 8" as to make. The transcript piece already uses the Pickaway County map of 1858. | Name the Pickaway map in both places. |
| docs/courses/social-studies-grade-2/u01-2.md:10 | SOFT | process note | The plan says "the skeleton lists it under section 1.3 as well". | Delete it. |
| docs/courses/social-studies-grade-2/u01-2.md:5 | SOFT | consistency | The plan says photograph credits read "made in a school room (or hallway)", but Room Photograph A reads "made in a school doorway". | Add "doorway". |

Counts: 2 FIRM, 5 SOFT.

Items whose printed task or key changed: none (the Pickaway "where" answer is a teacher transcript line, not an item; P8-1 and P8-3 are unchanged)
For the layer above: items.csv s01-X8 stem: after the credit line, add "A tag at the card's edge reads: Kept in the office file." Then the E wrong in wrongs.csv ("The label that says where it is kept is circled") can happen, and the card piece adds the same tag. Room Photograph A already has a tag of this kind. Make the same change to s01-X16 and s01-X16b (section 1.4), whose card has no keeper label either.
For the layers below: none

Checked:
- Agreement with s01.md field 5 (daily evidence for days 6 to 8, items 5 and 6) and field 6 (letters), and with days.csv days 6 to 8.
- Keys X6 to X8d: answers match the printed credits, and nothing is given away.
- Photograph cards T1 to T3 and the credit slips: P6-1 and P8-2 match their keys.
- The Boulder and Pickaway transcripts. The Pickaway publisher, place and year were checked against the LOC catalog. The Boulder margin wording was taken as read on 2026-11-20 and not re-read.
- No child pictured; no child sources anything from home.
- Minutes: 35 each day, and the heard-group arithmetic is about 15 seconds a stem.

Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. transcripts-old-maps.md: the Pickaway "where was it made" answer now separates where it was published from where it was drawn (record does not say).
2. u01-2.md day 7 pairs work and opener.md: the pencil-tip routine now matches cards-statements.md, with the tokens kept for the exit.

Checks: unitplan.py passes for u01-2.md. plan.py: only the baselined "shape-note" FAIL lines name u01-2.md (days 6 to 8). printday.py and keypages.py report no FAIL. gate.py shows no new failing line and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:1.2": {"courses/social-studies-grade-2/u01-2/blank-three-question-card.md": "651d69e39bd42543", "courses/social-studies-grade-2/u01-2/blank-token-sets.md": "52173b47987b26f0", "courses/social-studies-grade-2/u01-2/cards-credits-and-photographs.md": "72ea73ed8f2293c1", "courses/social-studies-grade-2/u01-2/cards-exits-6-8.md": "b1c070278e96743c", "courses/social-studies-grade-2/u01-2/cards-statements.md": "64ffc38e995360c0", "courses/social-studies-grade-2/u01-2/key-exits-6-8.md": "e3b425a7629998ce", "courses/social-studies-grade-2/u01-2/opener.md": "75041e71c6047ff4", "courses/social-studies-grade-2/u01-2/transcripts-old-maps.md": "323b32f8e1088a08", "docs/courses/social-studies-grade-2/u01-2.md": "1dd9be73b18cab09"}} -->
