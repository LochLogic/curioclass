STATUS: PASS
Line: section social-studies-grade-1 6.2 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-1/u06-2.md and its twelve pieces in courses/social-studies-grade-1/u06-2/ (opener, pictures-hazel-town-and-timeline, readaloud-cherokee-nation, strip-holly-run-and-sort-cards, sheet-strip-our-town and its key, cards-rowan-town-and-tansy-town and its key, sheet-claim-frame-unit6 and its key, cards-exits-59-61, cards-repairs-section-6-2). I judged them against s06.md, days.csv days 59 to 61, items.csv s06-X59 to s06-X61, sources.csv 59A to 61C, DEFAULTS.md and UNIT-PLAN.md. As found, the read was FAIL on six FIRMs. Both known drifts were present: the strip in the plan, and the follow-up ask on the s06-X60 card. The plan also named teaching towns and day 61 cases that the pieces and the unit plan's goal map do not use. One plan sort card previewed the held exit passage, and the opener's minutes disagreed with the plan. The Cherokee Nation read-aloud is respectful, in the present tense, and names the removal plainly in two sentences from 60B. All six FIRMs are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-2.md:32 | FIRM | copy of data | The E60 strip said "neighbors born in another town" with the answer "many were born in another town". items.csv s06-X60 and the card say "speak Spanish at home", six of ten shaded. | Changed to "neighbors who speak Spanish at home ... Answer: six of the ten neighbors speak Spanish at home and four are not shaded". Done. |
| cards-exits-59-61.md:15 | FIRM | printed task differs from item | The follow-up asked "What happened to the Cherokee people's homelands long ago?". s06-X60 and the plan ask "by choice or by force?". | Changed to "How did the Cherokee people leave their homelands long ago, by choice or by force?". Done. |
| u06-2.md:40, :62 | FIRM | plan contradicts itself and its pieces | The plan named Birch Town (59) and Oak Town and Maple Town (61). The day rows and pieces use Hazel Town, Holly Run and Dell Run, and Rowan Town and Tansy Town. | Changed the town names to match. Done. |
| u06-2.md:44, :45, :91, :92; cards-repairs-section-6-2.md:27 | FIRM | plan contradicts pieces and the layer above | The day 61 model was a park ("English and Spanish ... same park") and Tansy Town was a bus stop. The piece and the s06.md goal map use a Rowan crossing rule with different songs, and a Tansy market with two stalls and a board. The G and M examples and the M repair card used the park. | Rewrote the model, the Tansy row, the G and M examples and the M repair line to the crossing rule and songs, and the market. Done. |
| u06-2.md:81 | FIRM | gives an exit answer away | A day 60 sort card read "a school the nation runs". That previews the reserved 60C exit passage ("immersion classes the nation runs"; sources.csv use: exit). It also contradicts the piece ("the nation's language department"). | Changed to "the nation's language department". Done. |
| opener.md:9 | FIRM | piece contradicts plan | Gave day 59 as teaching 7 and supported work 10. The plan says 8 and 9. | Changed to 8 and 9. Done. |
| u06-2.md:13 | SOFT | stale | Says "Constitution Day appears only in the exit". No exit uses it. | Delete the sentence. |
| u06-2.md:127 | SOFT | stale | Says "no sources.csv yet" and lists the removal year and the immersion line as from memory. 60A to 60C are checked. | Point the line at those rows. |
| readaloud-cherokee-nation.md:8 | SOFT | sourcing | "The nation keeps a list of its citizens (60A)" is not in 60A's checked note. | Mark "source to check", or cite the nation's registration page. |
| readaloud-cherokee-nation.md:3 | SOFT | sourcing | The reservation outline is said to be "drawn from Natural Earth", which has no reservation boundaries. | Name the nation's own map (source to check). |
| cards-exits-59-61.md:15 | SOFT | sourcing | The Eastern Band teacher note is accurate but unsourced. | Add "source to check" or a row. |
| u06-2.md:43, :81 | SOFT | wording | L's right example says "it counts birthplaces" while the teaching strip counts languages, and the "Holly Run ... Dell Run is the second strip" wording is muddled. | Say "it counts languages or birthplaces"; name Dell Run as the pairs' strip. |

Counts: 6 FIRM, 6 SOFT.

Items whose printed task or key changed: s06-X60. The card's follow-up ask now prints the item's own words; the item row is unchanged.

For the layer above:
- handbacks.csv rows 171 and 172 route one repair (C) twice, once for each item row. plan.py reads this as 10 minutes in a 5-minute part. Count it once.

For the layers below:
- d060:31 has the Dell Run strip as "born in another town", which is fine. d059 to d061 name sixes under the old rotation; see 6.1's new record order (59 fourth, 60 fifth, 61 first).

Checked:
- Plan fields 1 to 11 against s06.md and days.csv (goals, codes, the T3.1 parts, retrieval on 59, sensitivity notes on 60).
- E59 to E61 against s06-X59, s06-X59b, s06-X60 and s06-X61 and their wrongs.
- Facts against 59A, 59B and 60A to 60C (1776 and 1787, the 1838 removal, three branches, the language department).
- Some/many against the strip counts.
- Minutes: days 59, 60 and 61 each total 30.
- No child asked about background, beliefs or birthplace; invented towns labeled; no reenactment.

Not checked: day files (only grepped to confirm findings).

The read found 6 FIRM. Fixed and re-checked:
1. u06-2.md:32: E60 strip and answer now match s06-X60.
2. cards-exits-59-61.md:15: the follow-up ask now matches s06-X60.
3. u06-2.md:40 and :62: town names fixed.
4. u06-2.md:44, :45, :91, :92 and cards-repairs-section-6-2.md:27: the Rowan and Tansy cases fixed.
5. u06-2.md:81: the sort card no longer previews the exit.
6. opener.md:9: minutes fixed.

Checks: unitplan.py PASS for u06-2.md. plan.py shows notes only for days 59 and 60 (goal pieces shown only by end items, and the day 60 double-counted hand-back) plus the course-wide pre-existing "FAIL shape-note" lines for days 59, 60 and 61. printday.py and keypages.py clean. gate.py: 0 failing findings, 0 new orphans, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:6.2": {"courses/social-studies-grade-1/u06-2/cards-exits-59-61.md": "e44095297e774ff5", "courses/social-studies-grade-1/u06-2/cards-repairs-section-6-2.md": "cc084124a4e5eba4", "courses/social-studies-grade-1/u06-2/cards-rowan-town-and-tansy-town.md": "d0836f01a209e450", "courses/social-studies-grade-1/u06-2/key-cards-rowan-town-and-tansy-town.md": "e713cdc3bfc5028b", "courses/social-studies-grade-1/u06-2/key-sheet-claim-frame-unit6.md": "d4f935e65141a3e1", "courses/social-studies-grade-1/u06-2/key-sheet-strip-our-town.md": "e5d81b804d328e62", "courses/social-studies-grade-1/u06-2/opener.md": "3c9269c9d24e4d33", "courses/social-studies-grade-1/u06-2/pictures-hazel-town-and-timeline.md": "bad7b2742028da9d", "courses/social-studies-grade-1/u06-2/readaloud-cherokee-nation.md": "f1ffc3e579a908a7", "courses/social-studies-grade-1/u06-2/sheet-claim-frame-unit6.md": "96bd53fa8dcd7524", "courses/social-studies-grade-1/u06-2/sheet-strip-our-town.md": "e71d29b666941bf2", "courses/social-studies-grade-1/u06-2/strip-holly-run-and-sort-cards.md": "00e0967e8d0b1aa5", "docs/courses/social-studies-grade-1/u06-2.md": "8103513a9a6d0a74"}} -->
