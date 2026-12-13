STATUS: PASS
RIPPLE: none

Line read: delta unit:physical-education-grades-k-to-2:5

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| s05.md:100 | SOFT | The day 49 "Look-for" cell is now an instruction ("Record contact, lane direction and tally separately. Count every actual hit.") rather than a look-for like the other rows. | Proposed: "Counts every actual contact; tally matches." |

The worked example is correct: one hit down the lane, one off line and one miss give two contacts and one in-lane send, and the child marks two. It fits the days.csv day 49 goal ("the child counting contacts privately") and the goal-map exit ("three turns, keeping a private tally"). The miss example (counts three contacts for three air swings) is still a valid miss.

## Fixed and re-checked
none (no FIRM)

## For the layer above
none

## For the layers below
Day 49 page: the closure watch should record contact, lane direction and the tally separately, as in the example.

## Checked / not checked
Checked: the changed row (line 100) against the days.csv day 49 row, the goal map row 49 and the item 1 key (contacts tallied). Parent diff empty. Not checked: unchanged sections.

<!-- read-kind delta -->

<!-- read-hashes {"unit:physical-education-grades-k-to-2:5": {"docs/courses/physical-education-grades-k-to-2/s05.md": "d720c2ac23060fec"}} -->
