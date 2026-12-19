STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:14
RIPPLE: none

The change switches the marking scale on day 159, day 160 and in the days rows to shown, shown with help and not yet seen. It also splits item 2 into two asks (game, then place) and adds a private compose-and-confirm routine for item 2 to the day 159 timing. The scale sentences keep their meaning and match DEFAULTS.md and days.csv rows 159 and 160, including the "not yet seen" cue on day 160. The day 159 minutes still add up, item 2's key is unchanged and correct, and splitting the stem follows the DEFAULTS rule that each ask is spoken on its own. No FIRM. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s14.md:47 | SOFT | "45 seconds per name in order" could be misread as 45 seconds for each child (22.5 minutes, which cannot fit in warm-up). The sensible reading, 45 seconds for each of the two names (game, then place), takes 90 seconds and fits. | "allow 45 seconds for the game name, then 45 for the place". |
| s14.md:47 | SOFT | The sentence "six seconds to repeat paper prompts and 14 to switch" is a run-on. | "...25 seconds, six seconds to repeat the paper prompts and 14 to switch". |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 159 minutes: 2+3+18+2+3+2 = 30. Per group: 35 + 5 x 25 + 6 + 14 = 180 s, and 6 x 3 min = 18. The water slot is 90 + 30 = 120 s, which equals its 2 minutes.
- Day 160 minutes: 2+4+18+3+3 = 30.
- The scale matches DEFAULTS.md:11, frame.md:68 and scope-and-sequence.md:51. days.csv row 159 (Check, four codes, school day 318) and row 160 ("not yet seen" cue, SHAPE.S4.2.7) match the unit's rows.
- Item 2's key (Doña Blanca with Mexico, Mugunghwa with Korea) is correct and was taught on days 151 and 153. Composing without lists or matched options keeps the item from being gamed.
Fixed and re-checked: none. unitplan.py check: PASS (s14.md, no edit).

<!-- read-hashes {"unit:physical-education-grades-k-to-2:14": {"docs/courses/physical-education-grades-k-to-2/s14.md": "1b985ed624b891d7"}} -->
<!-- read-kind delta -->
