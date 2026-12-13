STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:15

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s15.md:65,67,107 | SOFT | The changed marking lines use the three-level scale ("shown", "shown with help", "not yet seen"), but days.csv and frame.md (and this file's copied appendix rows) say "seen" or "not yet". The terms map onto each other, so nothing contradicts; it is only a wording gap. It is unclear whether "shown with help" counts as "seen" for frame.md's move-up rule. | None here; listed for the layer above. |
| s15.md:102 | SOFT | The 354 exit now packs a drawing, written steps and a back-of-slip explanation into one exit line. It still meets the days.csv goal ("Make alone: write the steps of a new problem"), but it is long for an exit. | Optional: trim to one ask at the day layer. |

Changed content checked: 353 "51 plus 24, I got to 55. Then I added two tens to get 75". The skipped action is adding four ones (51 + 4 = 55, 55 + 20 = 75), and the 122 look-for "Add the four ones to 51 to get 55 first" matches. 354: one counter moved from 35 to 29 gives 34 + 30 = 64, which is correct, and the 123 look-for matches. Both stay within 100 and still test the days.csv goals for 353 ("spot a step it skips") and 354 (write the steps).

## Fixed and re-checked
none (no FIRM found)

## For the layer above
- Pipeline rule (docs/pipeline/briefs/section-write.md rule 9, kit grade notes) sets one marking scale: "shown", "shown with help", "not yet seen". days.csv Check and Respond notes and frame.md (entry-point move-up, line 95) still say "seen" or "not yet". The owner should align the wording, and say whether "shown with help" counts toward a move-up. Not failed: the new scale maps onto the old one ("shown" = seen, "not yet seen" = not yet), and the plan's appendix still copies days.csv word for word.

## For the layers below
- Day pages 353 and 354 should use the new worked examples (51 + 24 via 55; 35 + 29 by moving one counter) and the three-level marking scale.

## Checked / not checked
Checked: every changed hunk (lines 65 to 67, 101 to 102, 107, 122 to 123) in context; the arithmetic; days.csv rows 353, 354 and 356; frame.md's move-up rule. Not checked: lines that did not change, and the day pages.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:15": {"docs/courses/english-language-development-grades-k-to-2/s15.md": "c9d0a4bd655def97"}} -->
