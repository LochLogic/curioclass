STATUS: PASS
RIPPLE: none

Line read: delta frame:english-language-development-grades-k-to-2

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/frame.md:97 | SOFT | The added sentence leaves line 97 far longer than the file's wrapped lines (about 160 characters against about 118). Layout only. | Proposed: rewrap lines 96 to 98 the next time the frame is edited. |

No FIRM. The added mapping (frame.md:96-97) copies DEFAULTS.md:10 word for word ("shown, shown with help, not yet seen"). It maps "seen" to shown and "not yet" to shown with help or not yet seen. Checked against every other use of the two marks in the frame:
- Entry-point move (frame.md:94-96): a student moves on "seen" in the end-of-unit assessment and one course-level check. "Seen" now means shown, so a look-for shown only with help does not count toward a move. That fits the same bullet's rule that help is withdrawn before the check, and it fits bar item 7. No contradiction.
- Day kinds (frame.md:113): Respond reteaches the forms the sheet shows "not yet". Under the mapping that includes shown with help. That is consistent, and it is the stricter reading.
- Kindergarten mid-year check row (frame.md:252): "seen" or "not yet" feeds the respond groups and any move. Consistent with both rules above.
- frame.md:60 ("made reachable with help") is about content and has nothing to do with the scale.

## Fixed and re-checked
none

## For the layer above
none

## For the layers below
- Unit plans s01 to s20 already record "shown", "shown with help" or "not yet seen" in their response sections, and they group Respond days from the sheet's "not yet" cells. The mapping makes these agree. Nothing to change. s01 marks emerging English evidence "not yet seen" without marking the home language wrong; that still holds.

## Checked / not checked
Checked: the diff hunk in context (frame.md:88-116); DEFAULTS.md (the full file); every occurrence of "seen", "not yet", "shown" and "with help" in frame.md; how s01 and s10 use the marks, as a sample of the layer below. The parent diff is empty.
Not checked: the frame rows the change did not touch; docs/reviews and git history (cold read, as briefed).

<!-- read-kind delta -->

<!-- read-hashes {"frame:english-language-development-grades-k-to-2": {"docs/courses/english-language-development-grades-k-to-2/frame.md": "10ed2c39f9e1b8b6"}} -->
