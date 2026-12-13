STATUS: PASS
RIPPLE: none

Line read: delta frame:english-language-development-grades-k-to-2

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/frame.md:96-97 | SOFT | The new mapping makes "seen" mean "shown" (unaided), and the move rule at lines 94-96 needs "seen". The 1-and-2 entry point keeps its picture word bank in the check (line 93). The frame does not say that an entry point's planned supports are part of the task and do not make a mark "shown with help". A strict reader could conclude that a level 1-2 student can never be "seen" and so never moves. The natural reading (planned supports are the task; "with help" means in-the-moment teacher help) holds, and lines 91-92 back it ("levels change the help, never the task"), so this is not a ladder gap. | Proposed: add "an entry point's own planned supports do not count as help". |
| docs/courses/english-language-development-grades-k-to-2/frame.md:97 | SOFT | The line runs far past the file's wrap width (style only). | Proposed: rewrap. |

The added line itself is correct. It names DEFAULTS.md's "One marking scale" word for word (shown, shown with help, not yet seen) and maps the frame's two marks onto it without a gap or overlap: seen = shown; not yet = shown with help + not yet seen. It contradicts nothing else in the frame:
- Move rule (lines 94-96): this needs "seen", which now means shown. That is the stricter, intended bar and is consistent with eld/STANDARD.md's own use of "seen".
- Respond (line 113): this reteaches "not yet", which now includes "shown with help". That is consistent with eld/APPROACH.md ("not yet secure"; Respond groups from "not yet" cells).
- Respond-day grouping (line 283): this groups by form and entry point, not by mark, so it is unaffected.
- No scores are kept: still true. The three marks are paper marks, not scores.

## Fixed and re-checked
none (no FIRM found)

## For the layer above
none

## For the layers below
- The unit plans mix the two wordings: about 62 uses of "seen"/"not yet" and about 45 of "shown with help" (for example s02:84, s03:138, s11:109, s15:74). With the new line, both read consistently, so nothing fails.
- A unit plan that sets a move or Respond rule on "seen"/"not yet" now inherits the mapping (a "shown with help" student goes to Respond). Its next read may confirm that this is what it intends.

## Checked / not checked
- Checked: the diff hunk (lines 94-98) and its context (lines 85-125, 278-285). Also every other "seen", "not yet" and "shown" use in frame.md, DEFAULTS.md, and the ELD subject STANDARD.md and APPROACH.md wording on the sheet. parent_diff is empty.
- Late leans: I ran `school_year.py pack english-language-development-grades-k-to-2`. None of its leans fall in the changed lines, and the delta touches no cross-subject row, so I did not re-judge them (they stand as the earlier full read left them).
- Not checked: the rest of frame.md (unchanged since the passing read), scope, days.csv, unit plans (beyond the grep above) and docs/reviews (per the brief).

<!-- read-kind delta -->

<!-- read-hashes {"frame:english-language-development-grades-k-to-2": {"docs/courses/english-language-development-grades-k-to-2/frame.md": "10ed2c39f9e1b8b6"}} -->
