STATUS: PASS
Line: section social-studies-grade-1 6.3 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-1/u06-3.md and its seven pieces in courses/social-studies-grade-1/u06-3/ (opener, cards-symbols-day-62, pictures-statue-of-liberty-day-63, cards-motto-and-pledge-day-64, cards-songs-day-65, cards-exits-62-65, cards-repairs-section-6-3). I judged them against s06.md, days.csv days 62 to 65, items.csv s06-X62 to s06-X65, sources.csv 62A to 65F, DEFAULTS.md and UNIT-PLAN.md. As found, the read was FAIL on six FIRMs. Two plan exits did not match their item rows, and on E62 the plan's "made-up town's paper" would make the keyed meaning "a country" wrong. Three plan practice lines contradicted their pieces and the unit plan's goal map. The plan contradicted itself on printed music, and the pieces' "no score is printed" contradicted s06.md field 8. The facts are correct and sourced:
- 13 stripes and 50 stars
- Great Seal 1782, olive branch and arrows
- bald eagle national bird law, December 23, 2024
- Statue dedicated in 1886
- Lazarus poem, 1883, with its lines quoted correctly
- the 1882 Chinese Exclusion Act
- 4 U.S.C. 4 text of the Pledge
- Barnette, 1943
- Bates, 1893; Key, 1814; the anthem law, 1931

The Pledge is read as a text and saying it stays a choice. All six FIRMs are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-3.md:33 | FIRM | copy of data; wrong key | E62's seal was "on a made-up town's paper". s06-X62 and the card use "an official paper from the United States government". A town's seal would not stand for "a country", so the plan's key would be wrong. | Changed to the item's words. Done. |
| u06-3.md:34 | FIRM | copy of data | E63 said "seen from a boat", with choices "a hope of welcome written in a poem" and "a rule on a ship". s06-X63 and the card say "from the ground below her base", "a hope of welcome" and "a rule on a sign". | Changed to the item's words. Done. |
| u06-3.md:72 | FIRM | plan contradicts piece and the layer above | Day 62 pairs "place a symbol with its meaning". The piece and the s06.md goal map have pairs sort six statement cards into two bins. | Rewritten to three symbol cards and six statement cards sorted into "the record says" and "people say", pointing to the part the record tells about. Done. |
| u06-3.md:84 | FIRM | plan contradicts piece and the layer above | Day 63 pairs "match torch and poem to a meaning card and a limit card". The piece and the goal map have pairs draw the torch with a label. | Rewritten to "draw the statue's torch with a one-word label and say one limit with the teacher's limit cards". Done. |
| u06-3.md:106 | FIRM | plan contradicts piece | Day 65 pairs "match title to phrase and a meaning picture". The piece says pairs draw the detail of each taught phrase and do not match: the exit does that. | Rewritten to drawing each phrase's detail with the title and phrase cards in front of the pair. Done. |
| u06-3.md:106; opener.md:20; cards-songs-day-65.md:3 | FIRM | contradicts itself and the layer above | The plan said "from memory (no printed music)" while field 5, Holds and Two rooms use printed music. The pieces said "No score is printed in this course". s06.md field 8 says "An adult can hum tunes from printed music". | All three now read "from the public-domain printed music (still to make) or from memory". Done. |
| u06-3.md:143 | SOFT | stale | Says "no sources.csv yet" and lists the olive branch, the bird law, the White House and Bates as from memory. Rows 62A, 62C, 62D and 65A are checked. | Point the line at those rows. |
| u06-3.md:16 | SOFT | stale | White House "source card to make ... to read". 62C is checked. | Cite 62C. |
| cards-symbols-day-62.md:23 | SOFT | weak detail | For the White House, pointing to "the front door and flag" is not what the record says (home and office of the president). | Point to the building as the president's home and office. |
| cards-repairs-section-6-3.md:11 | SOFT | sort fit | In the K retry, "The torch stands for liberty" fits neither the "a hope" bin nor the "not equal for all" bin. | Replace it with a hope statement. |
| u06-3.md:142 | SOFT | sensitivity study owed | The Ellis Island oral histories are still unread before days 63 and 67 (s06.md field 10). | Carry it into production. |

Counts: 6 FIRM, 5 SOFT.

Items whose printed task or key changed: none. The plan copies now match s06-X62 and s06-X63; the cards are unchanged.

For the layer above:
- sources.csv 65C note "No score is printed; the adult hums" contradicts s06.md field 8 and field 10 (printed music, public-domain scores). Owner call. The section now follows the unit plan, with memory as the fallback.
- handbacks.csv rows 179 and 180 route one repair (K) twice, once for each item row. plan.py reads this as 10 minutes in a 5-minute part. Count it once.

For the layers below:
- d062 to d065 name sixes under the old rotation; see 6.1's new record order (62 second, 63 third, 64 fourth, 65 fifth).

Checked:
- Plan fields 1 to 11 against s06.md and days.csv (codes T3.2a to T3.2c, held-out phrases, retrieval on 62).
- E62 to E65 against their items and wrongs.
- Facts against 62A to 65D (including the lyric phrases in each first stanza).
- Barnette and religious-wording handling.
- Minutes: days 62 to 65 each total 30.
- No arrival role play; Lena labeled invented.

Not checked: day files (only grepped to confirm findings).

The read found 6 FIRM. Fixed and re-checked:
1. u06-3.md:33: E62 seal now matches s06-X62.
2. u06-3.md:34: E63 view and choices now match s06-X63.
3. u06-3.md:72: day 62 practice fixed.
4. u06-3.md:84: day 63 practice fixed.
5. u06-3.md:106: day 65 practice fixed.
6. u06-3.md:106, opener.md:20 and cards-songs-day-65.md:3: printed music made consistent with s06.md.

Checks: unitplan.py PASS for u06-3.md. plan.py shows notes only (the day 63 set-up goal pieces, the day 64 double-counted hand-back) plus the course-wide pre-existing "FAIL shape-note" lines for days 62 to 65. printday.py and keypages.py clean. gate.py: 0 failing findings, 0 new orphans, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:6.3": {"courses/social-studies-grade-1/u06-3/cards-exits-62-65.md": "5e6e635640fd67f9", "courses/social-studies-grade-1/u06-3/cards-motto-and-pledge-day-64.md": "65bd7e2d830bcdc3", "courses/social-studies-grade-1/u06-3/cards-repairs-section-6-3.md": "3cae13356aff0c28", "courses/social-studies-grade-1/u06-3/cards-songs-day-65.md": "b38f5d64f8ac8108", "courses/social-studies-grade-1/u06-3/cards-symbols-day-62.md": "430a159261da9ea7", "courses/social-studies-grade-1/u06-3/opener.md": "6f5dae483599c9b3", "courses/social-studies-grade-1/u06-3/pictures-statue-of-liberty-day-63.md": "2c0e8fd392a2c06a", "docs/courses/social-studies-grade-1/u06-3.md": "85c5e41215c675f4"}} -->
