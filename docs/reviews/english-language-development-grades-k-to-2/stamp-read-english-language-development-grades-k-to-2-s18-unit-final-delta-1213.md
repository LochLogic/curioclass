STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:18

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s18.md:119,121 | SOFT | The changed marking lines use the three-level scale ("shown", "shown with help", "not yet seen"), but days.csv and frame.md (and this file's copied appendix rows) say "seen" or "not yet". The terms map onto each other, so nothing contradicts; it is only a wording gap. It is unclear whether "shown with help" counts as "seen" for frame.md's move-up rule. | None here; listed for the layer above. |

Line 121 groups by "not yet seen" cells, which matches days.csv 425's "not yet" cells in meaning. The 425 minutes (5 + 20 + 3 + 2 = 30) are unchanged. "Keep assisted retries separate" fits the new "shown with help" column.

## Fixed and re-checked
none (no FIRM found)

## For the layer above
- Pipeline rule (docs/pipeline/briefs/section-write.md rule 9, kit grade notes) sets one marking scale: "shown", "shown with help", "not yet seen". days.csv Check and Respond notes and frame.md (entry-point move-up, line 95) still say "seen" or "not yet". The owner should align the wording, and say whether "shown with help" counts toward a move-up. Not failed: the new scale maps onto the old one ("shown" = seen, "not yet seen" = not yet), and the plan's appendix still copies days.csv word for word.

## For the layers below
- Records for 423 to 425 should use the three-level scale.

## Checked / not checked
Checked: changed lines 119 and 121, against days.csv 423 to 425. Not checked: unchanged lines and the day pages.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:18": {"docs/courses/english-language-development-grades-k-to-2/s18.md": "dce61cf7c426c3db"}} -->
