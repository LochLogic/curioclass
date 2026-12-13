STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:18

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s18.md:119 | SOFT | The changed lines adopt the course DEFAULTS.md marking scale (“shown,” “shown with help,” “not yet seen”). The days.csv check notes copied into the plan’s appendix and frame lines 95, 112 and 251 still say “seen” or “not yet” (s18.md:168 and 170). The move-up rule at s18.md:78 still says “seen”. | Wording only. Optionally change line 78 to “shown”. |
| docs/courses/english-language-development-grades-k-to-2/s18.md:121 | SOFT | The 425 groups come from “not yet seen” cells only, so a child marked “shown with help” gets no named group. | Optional: let “shown with help” cells join the pairs rehearsal or the group for that form. |

## Fixed and re-checked
none (no FIRM)

## For the layer above
- The frame and days.csv 423 to 425 say “seen” / “not yet” (425: groups from the “not yet” cells). DEFAULTS.md uses the three-level scale. The owner could align the wording.

## For the layers below
- Days 423 to 425 should use the three-level scale. The 425 groups come from “not yet seen” cells.

## Checked / not checked
Checked: both changed paragraphs (marking time and response time) in context, against days.csv 423 to 425 and DEFAULTS.md. The 425 minutes re-add to 5+20+3+2 = 30, unchanged. The rest of the response line is unchanged. The parent diff is empty. Not checked: the unchanged parts.

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:18": {"docs/courses/english-language-development-grades-k-to-2/s18.md": "dce61cf7c426c3db"}} -->
