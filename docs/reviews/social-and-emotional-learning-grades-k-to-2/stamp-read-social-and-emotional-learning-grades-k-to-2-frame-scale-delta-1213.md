STATUS: PASS
RIPPLE: none

Line read: delta frame:social-and-emotional-learning-grades-k-to-2

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:14 | FIRM | The added line (frame.md:15) makes "not yet seen" the name of one mark on the course scale, and maps "not yet" to shown with help or not yet seen. Respond in Kinds of day still read "a short reteach for the step not yet seen". Read with the new mapping, Respond reteaches only the not-yet-seen mark and leaves out steps shown with help. That contradicts the Evidence line, which counts those steps as "not yet". The changed line contradicts another line of the same file. | Made: "a short reteach for the step marked \"not yet\"". Respond now reteaches the whole "not yet" group (shown with help plus not yet seen). No test is lowered. |
| docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md:15 | SOFT | "pairs not yet seen going first in the Check" means pairs not yet watched, but it now reads close to the scale mark "not yet seen". | Proposed: "pairs not yet watched going first". Left alone because it is a schedule phrase, not a mark, and the unit plans use the same wording. |

The added mapping itself is right. It matches DEFAULTS.md:10 word for word ("shown, shown with help, not yet seen"). It sits after "the step marked "seen" or "not yet"" and touches nothing else: there is no move rule in this frame, and the rules that a sheet is not a rating of the child and that sheets are thrown away still stand.

## Fixed and re-checked
- frame.md:14, Respond: changed "for the step not yet seen" to "for the step marked "not yet"". Re-checked:
  - The rest of the line is unchanged, and the edit appears once in the file.
  - No minutes, ids, codes or days are touched.
  - It fits Evidence (frame.md:15) and DEFAULTS.md:10.
  - It fits the layer below: s01 says "Route shown with help and not yet seen to practice", s09 says "Rehearse missed or assisted steps", and both Respond rows say "Reteach the step most marked "not yet"".

## For the layer above
none

## For the layers below
- The unit plans already match the mapping and the fix (s01, s09 sampled). The phrase "pairs not yet seen" in the unit plans' check rows (s01 day 7, s09) means not yet watched. Optional rewording only; not a fault.

## Checked / not checked
Checked: the diff hunk in context (frame.md:13-17); DEFAULTS.md (the full file); every occurrence of "seen", "not yet", "shown" and respond-session wording in frame.md (lines 8, 14, 15, 165-175); s01 and s09 as a sample of the layer below. The parent diff is empty.
Not checked: untouched frame rows and tables; docs/reviews and git history (cold read, as briefed).

<!-- read-kind delta -->

<!-- read-hashes {"frame:social-and-emotional-learning-grades-k-to-2": {"docs/courses/social-and-emotional-learning-grades-k-to-2/frame.md": "e4bce2f968599b5d"}} -->
