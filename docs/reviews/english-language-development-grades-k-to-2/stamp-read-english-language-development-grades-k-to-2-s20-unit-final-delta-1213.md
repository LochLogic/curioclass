STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:20

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s20.md:128 | SOFT | The changed marking lines use the three-level scale ("shown", "shown with help", "not yet seen"), but days.csv and frame.md (and this file's copied appendix rows) say "seen" or "not yet". The terms map onto each other, so nothing contradicts; it is only a wording gap. It is unclear whether "shown with help" counts as "seen" for frame.md's move-up rule. | None here; listed for the layer above. |
| s20.md:63 | SOFT | The new visit budget is (30 + 25 + 10) s x 15 = 16 min 15 s of the 17-minute block. That leaves about 45 seconds for transitions and private checks with tellers, down from 2 minutes. It fits, but tightly. | Optional: trim the relay to 20 s, or move teller checks to 479's finishing time. |
| s20.md:52 | SOFT | "Collect both faces with item 1" and the next sentence "Collect item 1 and set aside the fable before item 2" repeat each other. | Optional: merge them. |
| s20.md:59 | SOFT | The 2 minutes for partner recounts (a minute each) now also hold marking and folding the strip. That is a quick act but is not counted. | Optional: name it in the 2 minutes. |

Changed content checked: 478 minutes still total 30 and 479 minutes still total 30. Item 4 still tests days.csv 478 (SI Narrate relay); the strip check adds a reference and removes nothing. 461 "after" attached to "the search began" in either order ("After the search began, we found it" / "We found it after the search began") is correct and still uses found and began, matching the days.csv 461 goal. Section 8 now matches section 5 (two faces split after "both stuck"; record and prompts kept apart). The marking-time minutes (15 + 15 + 15 + 15 + 10) are unchanged.

## Fixed and re-checked
none (no FIRM found)

## For the layer above
- Pipeline rule (docs/pipeline/briefs/section-write.md rule 9, kit grade notes) sets one marking scale: "shown", "shown with help", "not yet seen". days.csv Check and Respond notes and frame.md (entry-point move-up, line 95) still say "seen" or "not yet". The owner should align the wording, and say whether "shown with help" counts toward a move-up. Not failed: the new scale maps onto the old one ("shown" = seen, "not yet seen" = not yet), and the plan's appendix still copies days.csv word for word.

## For the layers below
- Day 478's print pack needs the fable on two faces split after "both stuck", folded teller strips for item 4, and the three-level record. Day 461 needs the three loose cards, including a separate "after".

## Checked / not checked
Checked: changed lines 52, 59, 63, 97, 128 and 134 in context; the minute sums; days.csv 461 and 477 to 480. Not checked: unchanged lines and the day pages.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:20": {"docs/courses/english-language-development-grades-k-to-2/s20.md": "f2232580e3ffd32e"}} -->
