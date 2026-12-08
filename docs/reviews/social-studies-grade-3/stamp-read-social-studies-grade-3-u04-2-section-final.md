STATUS: PASS
Line: section social-studies-grade-3 4.2 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u04-2.md in full and its 10 pieces (opener, three nation cards, legend card, fresh map, Penobscot teaching map, New England outline, chain strip, the day 76 summaries, exit cards and key), against s04.md, days.csv and the items.csv rows for days 75 and 76. As found, the plan's E75a, E75b and E76 did not match the item rows or the printed cards; E75b was described as a homeland-and-present-lands map, but it is a made-up park and town hall map. The printed E75a ask ("Write the names of the three nations marked") also differed from the item stem, while its key scores each dot matched, so a child answering the printed ask could lose credit. These are 2 FIRM, both fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-3/u04-2.md:31-33 | FIRM | plan contradicts its pieces and data | E75a, E75b and E76 texts differed from items.csv and the printed cards. E75b was described as homeland shading and a present-land square; the item and card are Pine Lake Park and a town hall. | Done: rewrote the three bullets to the item stems and keys. The stale field 11 sentence is updated to match. |
| courses/social-studies-grade-3/u04-2/cards-exits-75-76.md:24 | FIRM | key scores more than the stem asks | The printed ask was "Write the names of the three nations marked". The key requires each name matched to its dot. | Done: printed the item stem, "Write the name of the nation each numbered dot marks." |
| courses/social-studies-grade-3/u04-2/cards-exits-75-76.md:14-21 | SOFT | exit repeats practice | Panel 1 has the same dots, clue words and order as the day 75 outline practice sheet. The unit plan asks for an unused locator. | Redraw panel 1 in a new arrangement and order when the item next goes to a key read. |
| courses/social-studies-grade-3/u04-2/cards-exits-75-76.md:26-37 | SOFT | weaker exit; layer above | E75b (park and town hall) does not test the homeland versus present-lands distinction set by s04 field 5 row 75. Its T wrong is a stretch of the letter. | For the layer above. |
| courses/social-studies-grade-3/u04-2/blank-day75-penobscot-map.md:21 | SOFT | plan and piece wording | The map shades "the river area the Penobscots rely on (not the homeland's edge)". The plan says "homeland shading along the river". The piece is the more careful one. | Align the plan's day 75 wording when next edited. |
| courses/social-studies-grade-3/u04-2/cards-exits-75-76.md:10 | SOFT | label | "made up, for practice" is told for every card, including panel 1, which shows real nations. | Say "on the made-up cards". |

Counts: 2 FIRM, 4 SOFT.

Items whose printed task or key changed: s04-E75a (printed ask now matches the item stem).
For the layer above: s04.md field 5 row 75 and items.csv s04-E75b disagree. The unit plan says homeland shading versus a present-land marker; the item is a park and town hall map. The owner should choose one. items.csv s04-P75a's key ("where the nation's own page says its people have lived a very long time") does not match the key text on the day 75 maps: the fresh map's shading is marsh, and the Penobscot map's shading is the river area.
For the layers below: none.

Checked:
- Days, codes, exits and practice items against days.csv and items.csv.
- Nation card facts: Indian Island; Narragansett winter and summer homes; Aquinnah on Noepe, at least 10,000 years, lands at the southwestern end.
- The keys against the printed cards.
- Sensitivity: own names, present tense, no family questions.
- Minutes: 75 and 76 each total 40.
- The scripts.

Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u04-2.md field 3: E75a, E75b and E76 rewritten to the items. Field 11 is updated.
2. cards-exits-75-76.md Ask 1 now prints the item stem.

Checks: unitplan.py PASS. plan.py shows baseline shape-note lines only. printday and keypages show no FAIL. gate.py shows 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:4.2": {"courses/social-studies-grade-3/u04-2/blank-day75-fresh-map.md": "86069497e3623acc", "courses/social-studies-grade-3/u04-2/blank-day75-legend.md": "cb408383b88a1154", "courses/social-studies-grade-3/u04-2/blank-day75-new-england-outline.md": "409386e054ed0afe", "courses/social-studies-grade-3/u04-2/blank-day75-penobscot-map.md": "fdfca6da3034b7c2", "courses/social-studies-grade-3/u04-2/blank-day76-chain-strip.md": "3f04e6a742670fe9", "courses/social-studies-grade-3/u04-2/cards-day75-nations.md": "baba75025e394bba", "courses/social-studies-grade-3/u04-2/cards-day76-chains.md": "6342efd655fc33b6", "courses/social-studies-grade-3/u04-2/cards-exits-75-76.md": "3f18fd8a4e99d2d5", "courses/social-studies-grade-3/u04-2/key-exits-75-76.md": "4af042c5989a6ef0", "courses/social-studies-grade-3/u04-2/opener.md": "7d16a0dab6e7b270", "docs/courses/social-studies-grade-3/u04-2.md": "72985d7733bb5e73"}} -->
