STATUS: PASS
RIPPLE: none

Line read: delta frame:social-and-emotional-learning-grades-k-to-2

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:15 | SOFT | "Pairs not yet seen going first in the Check" was written to mean pairs not yet watched. Now that "not yet seen" is also one of the three defined marks, it can also be read as pairs marked "not yet seen" only, leaving out "shown with help" pairs, which the new mapping counts as "not yet". Either reading still has every unshown pair rehearsed in the Check. This is ordering only, not an exclusion, so it is not a contradiction. | Proposed: "pairs not yet watched or not yet marked shown going first". |

The changed lines are correct:
- The Evidence line names DEFAULTS.md's "One marking scale" word for word (shown, shown with help, not yet seen) and maps it without a gap or overlap: seen = shown; not yet = shown with help + not yet seen.
- The Respond edit on line 14 changes "the step not yet seen" to "the step marked 'not yet'". It agrees with the mapping and with sel/APPROACH.md (Respond groups come from the sheet's "not yet" cells). It also removes what would otherwise have been a clash: the old wording would have left out "shown with help" steps.
- There is still no behavior rating of the child (STANDARD C). The three marks are on a step, not on a child.
- The keep-and-discard rules for the sheet, the calm-down column carried to the mid-year respond session, and the end-of-unit evidence rule are all unchanged and do not depend on the mark wording.
- No minutes or day kinds changed.

## Fixed and re-checked
none (no FIRM found)

## For the layer above
none

## For the layers below
- The unit plans mostly already use the three-mark wording (about 85 uses, for example s01:98, s04:106, s05:120, s09:124) and some use "seen"/"not yet" (about 26). With the new line both read consistently.
- s09:124 ("Rehearse missed or assisted steps") already treats "shown with help" as needing a reteach, which matches the mapping.

## Checked / not checked
- Checked: both diff hunks (lines 14 and 15) in full. Also every other "seen", "not yet", "shown" and "respond" use in frame.md, DEFAULTS.md, and the sel/APPROACH.md sheet and Respond wording. parent_diff is empty.
- Not checked: the rest of frame.md (unchanged since the passing read), scope, days.csv, unit plans (beyond the grep above) and docs/reviews (per the brief).

<!-- read-kind delta -->

<!-- read-hashes {"frame:social-and-emotional-learning-grades-k-to-2": {"docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md": "e4bce2f968599b5d"}} -->
