STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:17

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s17.md:53,106 | SOFT | The changed marking lines use the three-level scale ("shown", "shown with help", "not yet seen"), but days.csv and frame.md (and this file's copied appendix rows) say "seen" or "not yet". The terms map onto each other, so nothing contradicts; it is only a wording gap. It is unclear whether "shown with help" counts as "seen" for frame.md's move-up rule. | None here; listed for the layer above. |

The table header now reads "shown / not yet seen", and each cell's example pair still matches it (meets the look-for / still developing). The 400 minutes (3 + 20 + 5 + 2 = 30) are unchanged.

## Fixed and re-checked
none (no FIRM found)

## For the layer above
- Pipeline rule (docs/pipeline/briefs/section-write.md rule 9, kit grade notes) sets one marking scale: "shown", "shown with help", "not yet seen". days.csv Check and Respond notes and frame.md (entry-point move-up, line 95) still say "seen" or "not yet". The owner should align the wording, and say whether "shown with help" counts toward a move-up. Not failed: the new scale maps onto the old one ("shown" = seen, "not yet seen" = not yet), and the plan's appendix still copies days.csv word for word.

## For the layers below
- Records for 398 to 400 should use the three-level scale.

## Checked / not checked
Checked: the changed lines 53 and 106 in context, against days.csv 398 to 400. Not checked: unchanged lines and the day pages.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:17": {"docs/courses/english-language-development-grades-k-to-2/s17.md": "89ab93592dcb25e0"}} -->
