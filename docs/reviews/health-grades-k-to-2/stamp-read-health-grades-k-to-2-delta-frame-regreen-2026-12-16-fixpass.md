STATUS: PASS
Line: delta frame:health-grades-k-to-2
RIPPLE: none

Three lines of frame.md changed, all the K-2 marking-scale switch from "met, partly, not yet" to the DEFAULTS.md scale "shown, shown with help, not yet seen": the assessment paragraph (line 73, now with a one-clause gloss that shown with help covers a step seen on some tries or only after a cue), the unit 6 row (the NHES.S7.2.2 routine record "marked shown, shown with help or not yet seen on the steps") and the kindergarten mid-year check row (the respond day re-rehearses each "not yet seen" step). Each sentence keeps its meaning and reads grammatically, and all three now agree with DEFAULTS.md. The parent diff only removes header-only lines from the progression keys, so no content changed. Nothing below depends on the old words in a way the switch breaks. The file matches the JSON "+" side, and no edit was made.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| frame.md:73 | SOFT | "shown with help covers a step seen on some tries or only after a cue" is the frame's own reading of the middle mark. DEFAULTS.md names the mark but does not define it. The reading is consistent, and scope-and-sequence uses the same words. | none needed |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- DEFAULTS.md line 11 gives "One marking scale: shown, shown with help, not yet seen", and all three changed lines use exactly those marks.
- frame.md has no "partly" left, and no "not yet" that lacks "seen". The only remaining "met" is line 59 ("Pressure is met in the snack ad"), which is not the scale.
- The unit 6 row is unchanged apart from the scale words: codes, day count 4 and the routine-record design are the same.
- The parent diff removes only CSV header lines (no rows), so no progression content changed.
Fixed and re-checked: none. sequence.py check: 0 failures. unitplan.py check: PASS.

<!-- read-hashes {"frame:health-grades-k-to-2": {"docs/courses/health-grades-k-to-2/frame.md": "877db8e489952e4f"}} -->
<!-- read-kind delta -->
