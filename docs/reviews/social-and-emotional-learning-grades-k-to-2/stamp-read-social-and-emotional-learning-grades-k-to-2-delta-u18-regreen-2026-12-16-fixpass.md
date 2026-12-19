STATUS: PASS
Line: delta unit:social-and-emotional-learning-grades-k-to-2:18
RIPPLE: none

The change makes the day 190 snag a real scarcity: the card shows only one shared clip, spare sets stay closed until the team agrees, and item 4 opens only the teaching pieces. It splits item 5 (RD1) into a question ask and a separate "What will Val do now?" after the helper's reply, and rewrites the marking line to the DEFAULTS scale with the day 192 timing unchanged. Keys, codes, owners and minutes all hold. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/social-and-emotional-learning-grades-k-to-2/s18.md:41 | SOFT | "For item 4 open only the teaching pieces, paper strips, envelopes and labels" reads as four items, though "teaching pieces" means those three. | Optional: "open only the teaching pieces (paper strips, envelopes and labels)". |
| s18.md:101 | SOFT | "read seven answers per page" is clear, but the line no longer says to mark each step on the class sheet after reading. | Optional: add "and mark each step". |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none (u18-2 and u18-3 already name the single accessible clip and the closed spare sets).
Checked:
- Day 190: 5 turns x (30 + 5 x 24 + 6) s = 780 s = 13 min; 4 + 13 + 3 = 20. Unchanged.
- Day 191 page: 2 x 4 (items 5, 8, 9, 10) + 2.5 + 1 + 1.5 = 13. The split ask on item 5 fits its 2 minutes.
- Day 192: 4 + 4 x 3 + 4 = 20.
- Marking scale matches DEFAULTS.md. days.csv rows 190 and 191 (codes, kinds, goals) still match. Item 3's single clip now makes "Two packers reach for the same clip" a real snag.
Fixed and re-checked: none. unitplan.py check: PASS (s18.md, not edited).

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:18": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s18.md": "de75817db355fa62"}} -->
<!-- read-kind delta -->
