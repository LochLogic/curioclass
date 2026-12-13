STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:16

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s16.md:113 | SOFT | The changed lines adopt the course DEFAULTS.md marking scale (“shown,” “shown with help,” “not yet seen”). The days.csv check notes copied into the plan’s appendix and frame lines 95, 112 and 251 still say “seen” or “not yet” (s16.md:163 and 165). The terms map onto each other (shown = seen, not yet seen = not yet), so nothing contradicts outright. But the plan never says which respond group a “shown with help” cell goes to on 378. | Add a clause saying “shown with help” cells join the group for their form on 378. Align the frame or days.csv wording (layer above). |

## Fixed and re-checked
none (no FIRM)

## For the layer above
- The frame (lines 95, 112, 251) and the days.csv notes for 376 and 378 use the two-word scale “seen” / “not yet”. The course DEFAULTS.md uses the three-level scale “shown, shown with help, not yet seen”. The owner could pick one wording.

## For the layers below
- Days 376 to 378 should use the three-level scale and leave unobserved cells blank, as the plan now says.

## Checked / not checked
Checked: the one changed hunk (section 7, Teacher marking) in context, against days.csv rows 376 to 378 (assess, note), the frame's check rules and DEFAULTS.md. The minutes are unchanged (30 + 5 outside class, 15 afterward). The parent diff is empty. Not checked: the unchanged parts of the plan.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:16": {"docs/courses/english-language-development-grades-k-to-2/s16.md": "aceae89825f969c1"}} -->
