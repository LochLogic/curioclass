STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:5

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| s05.md:108 | SOFT | Record scale now “shown,” “shown with help” or “not yet seen” (matches DEFAULTS.md), while days.csv notes for the Check days and frame.md (entry-point moves, line 95; course checks, line 251) say “seen” or “not yet”. A refinement, not a hard fault: “not yet seen” cells still feed the respond groups, but the sheet does not say whether “shown with help” counts as “seen” for a move. The copied days.csv rows at lines 151 and 153 still read "seen" / "not yet". | Listed for the layer above. |
| s05.md:54 | SOFT | The sample table headers are now "Shown | Not yet seen", but the line above still calls them "the first sample meets the look-for and the second shows what to listen for next". | Proposed: none needed, or echo the new headers in that line. |

Checked and fine: the marking time is still 30 min for 30 papers (one a child), unchanged in substance. Day 135's minutes are untouched: 3 + 4 × 6 + 3 = 30. Parent diff is empty.

## Fixed and re-checked
none (no FIRM)

## For the layer above
- Scale: days.csv notes (Check and Respond days) and frame.md lines 95 and 251 use “seen”/“not yet”; DEFAULTS.md and the unit plans now use “shown / shown with help / not yet seen”. Owner to reconcile, ideally by saying in the frame which value counts as “seen” for a move between entry points and which cells feed the respond groups.

## For the layers below
- u05-1 record sheet: three-value scale; leave unobserved cells blank.

## Checked / not checked
Checked: both hunks in context (s05.md sections 5 and 7), against days.csv days 133 to 135, frame.md and DEFAULTS.md. Not checked: unchanged lines, and the section and day files.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:5": {"docs/courses/english-language-development-grades-k-to-2/s05.md": "78713f2d3eac08d1"}} -->
