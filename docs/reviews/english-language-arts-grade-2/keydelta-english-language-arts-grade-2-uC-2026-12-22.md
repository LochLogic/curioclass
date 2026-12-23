STATUS: PASS
RIPPLE: none
Nodes read: day:english-language-arts-grade-2:75, day:english-language-arts-grade-2:76, day:english-language-arts-grade-2:158, day:english-language-arts-grade-2:159, day:english-language-arts-grade-2:160, section:english-language-arts-grade-2:2.9, section:english-language-arts-grade-2:4.10

Read: the whole diff, both section plans, days 75, 76, 158, 159 and 160 in full, the check cards of both windows, the exit cards of 2.9 and 4.10, the changed parts of days 73, 154 and 157, page 6 of The Mark in the Stone, and the item and wrongs rows behind them. One FIRM was found. It is in a CSV, so it is listed here and not fixed. The pass rests on the lead landing it.

| Place | Severity | What | Exact fix |
|---|---|---|---|
| data/plans/english-language-arts-grade-2/wrongs.csv, item s04-X157b, wrong J "We should set a shallow water dish because it is round." (section 4.10) | FIRM, closed by the CSV change | The facts were swapped on this card, so the round dish is now fact A and the safe place to sip is fact B, the right fact. This note still says "fact B given as the reason", so it contradicts the key. The matching row for s04-X157 was updated; this one was missed. | `{"item_id": "s04-X157b", "file": "wrongs.csv", "old": "fact B given as the reason", "new": "fact A given as the reason"}` |
| courses/english-language-arts-grade-2/u02-9/cards-exits-69-74.md, header | SOFT | The page calls itself a teacher copy but has no `audience: teacher` line. cards-exit-157 and both check card pages now have it. The unit 2 exit card pages of sections 2.1 to 2.4 and 2.6 to 2.8 lack it too. | Add `audience: teacher` after `credit: ours`, on all of them together. |
| docs/courses/english-language-arts-grade-2/s02.md, exit rows for days 71 and 72 | SOFT, layer above, not in this diff | They print other cases (the Ripon letter; the caption beside the drawing) than s02-X71 and s02-X72, which the section plan, cards and items share. | Lead's call; the row for day 73 already matches. |

Counts: 1 FIRM (CSV change listed), 2 SOFT.

## What was checked, and holds

- **Minutes.** Days 75, 76, 158, 159 and 160 each add to 120. Conference asks add to 240 seconds on days 75 and 76, and to 255 on days 158 and 159. The day 76 station adds to 20. R5 with five words still fits its 45-second turn.
- **Copies agree.** Every changed word list, the dictated words, the narrative prompt with "Use time words", the choice card, the oars card and the radish card match between card page, item row and day page. E71, E72, E73 and E157 match between section plan, exit cards and items. None of the replaced words is left in either section.
- **True.** The page 6 picture shows Dr. Lee kneeling and Amara rocking on her toes, and the page 6 words say neither.
- **Nothing given away.** The new check words stand on no other grade 2 page. Meadow, cheek, acorn and gravel stand only in teacher notes, and the added entries go in among others. The home words on days 76 and 159 are no longer words from the check cards.
- **Not easier than the goal.** E72 now asks for a choice of the child's own, which is harder. E71 only says the lamp has one owner. E73 now asks for a detail the picture really shows, which is what RL.2.7 asks. The fact swaps move the right answer and nothing else.
- **Language.** Plain American English, no em dash in the changed pages.

Fixed: none. No page or plan was edited.

## Not checked

Day 77's page (not in the node list), the drawn look of any card or picture, reuse outside grade 2, and the parts of the other days in 2.9 and 4.10 that did not change.
