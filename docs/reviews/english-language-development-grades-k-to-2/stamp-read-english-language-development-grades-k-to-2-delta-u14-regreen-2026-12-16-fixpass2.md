STATUS: PASS
Line: delta unit:english-language-development-grades-k-to-2:14
RIPPLE: yes

The change spreads the talk task (items 3 and 4) over 336, 337 and 338, about ten children a day, each for up to 1 minute 45 seconds. It needs no small-group heard part, because the talk task uses the *School Library* map and center cards, not the heard paragraph. It also adds 336 table rows, a per-visit time breakdown and new day timings, revises the item 2 key samples, changes the 326 and 336 goal-map exits, switches to the DEFAULTS.md scale and mirrors the new days.csv notes. The arithmetic holds and the day list matches days.csv. One FIRM was introduced by the change: the respond-day grouping in field 7 was narrowed to "not yet seen" marks. The frame defines the sheet's "not yet" as shown with help or not yet seen (frame.md line 97), and days.csv 339 groups from the "not yet" cells, so the unit dropped children marked shown with help from the repair groups. Fixed with the smallest edit. STATUS: FAIL so the lead runs another pass.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s14.md:137 | FIRM | "Group by form and entry point from “not yet seen” marks" contradicts frame.md line 97 ("not yet" means shown with help or not yet seen) and the days.csv 339 note (groups from the sheet's "not yet" cells). Children marked shown with help would get no repair group. | Now reads "from “shown with help” and “not yet seen” marks." |
| s14.md:137 | SOFT | "At home listen, model the miss and retry" replaced the one-child case ("For one child, take the listener's turn..."). The single-child setting is now unclear. | none |
| s14.md:143 | SOFT | "Have the third listener turn in place" was dropped, while 336 still runs three-child "tell, answer, retell" rounds. | none |
| s14.md:19 | SOFT | The unit overview no longer says that each child reports to the teacher once. The talk task appears only in field 5. | none |
| s14.md:118 | SOFT | The 336 practice now rehearses a help question about an unclear object, while item 4 asks about a missing place. Both were taught on 327 and 328, so this is not a gap. | none |

Counts: 1 FIRM, 4 SOFT.
For the layer above: days.csv 336 codes list only ~WIDA.ELD-SI.K-3.Inform, but the frame and the 336 note have the teacher hear the full talk task there, and the unit's 336 row carries ~WIDA.ELD-LA.2-3.Inform.Expressive (item 3). Owner call: add the code to 336 or accept it as a check-carryover.
For the lower layers: section 14.1 (u14-1.md) and days 336 to 338 need a look for the three-day schedule, the 1 minute 45 second visit, the new 326 exit sentence ("easels") and the 336 practice shape. The respond-day grouping on 339 should include shown-with-help marks (RIPPLE).
Checked:
- Visit: 5 + 40 + 40 + 10 + 10 = 105 s, with item 4 at 10 + 15 + 15 = 40. Without the check-back at levels 1 to 4 a visit is 95 s.
- Ten visits take 1050 s = 17.5 min, which fits the 18-minute blocks.
- 336: 3 + 18 + 6 + 3 = 30. 337: 2 + 6 + 2 + 18 + 2 = 30. 338: 2 + 18 + 8 + 2 = 30. 339: 3 + 20 + 5 + 2 = 30.
- About ten a day over three days covers about 30 children once each. The talk task does not draw on the heard paragraph, so the children heard on 336 take items 1 and 2 at first hearing on 337, which is consistent with frame lines 280 to 283.
- The item 2 key samples are present tense with a link (C) or without one, and the closing is present or missing (D) as stated.
- The marking scale matches DEFAULTS.md line 11, and the day list rows match days.csv (script comparison).
- Every changed line in the JSON's "+" side is present unchanged in the current file.
Fixed and re-checked:
1. s14.md:137: "from “not yet seen” marks" now reads "from “shown with help” and “not yet seen” marks". Re-checked against frame.md line 97 and the days.csv 339 note.
unitplan.py check: PASS (s14.md).

Filed by the lead as a fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader, so the text as it now stands passes; an independent final read follows.

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:14": {"docs/courses/english-language-development-grades-k-to-2/s14.md": "c541fe9f712e44c6"}} -->
<!-- read-kind delta -->
