STATUS: PASS
RIPPLE: none

Line read: delta unit:social-and-emotional-learning-grades-k-to-2:14

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| s14.md:121 | SOFT | The list "Mark shown, shown with help, not yet seen" reads awkwardly without "or" or quotes. | Proposed: "Mark each step shown, shown with help or not yet seen". |

The changed line only switches the marking from two levels to three and adds handling rules. It counts "shown with help" with "not yet seen" as not yet independent, so the day 147 reteach of the step "most marked not yet" (days.csv) still has a clear basis. No minutes changed (10+40+5 outside class, as before). The private sheet and the discard rules are unchanged.

## Fixed and re-checked
none (no FIRM found)

## For the layer above
none

## For the layers below
none

## Checked / not checked
Checked: the one changed hunk, read in context (section 7), against the days.csv rows for days 146 and 147. The parent diff is empty. Not checked: unchanged lines.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:14": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s14.md": "231c242dada0855a"}} -->
