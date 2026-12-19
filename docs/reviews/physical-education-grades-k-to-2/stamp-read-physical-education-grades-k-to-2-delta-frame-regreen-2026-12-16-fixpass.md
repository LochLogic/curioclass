STATUS: PASS
Line: delta frame:physical-education-grades-k-to-2
RIPPLE: none

The frame's Assessment bullet switches the baseline scale from "met, partly, not yet" to DEFAULTS.md's "shown, shown with help, not yet seen" and adds that "shown with help" covers both partial and prompted performance in K to 2; the respond-day sentence and unit 20's Ends now say the "not yet seen" cue/tactic. Each switched sentence keeps its meaning and grammar and agrees with DEFAULTS.md line 11. No leftover old-scale wording in the frame. The parent diff (progression rows) holds only a header-line artifact, no content change. Verdict: PASS, no edit.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| frame.md:68-69 | SOFT | The gloss "shown with help covers both partial and prompted performance" is now a course rule; it sits only in the baseline sentence though it also governs the check marks. | Optional: none needed. |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none (scope-and-sequence.md, days.csv and all unit and section plans already use the new scale; grep for "met, partly", "partly or not yet" and a bare "not yet" cue finds nothing in the course's docs).
Checked:
- DEFAULTS.md:11 "One marking scale: shown, shown with help, not yet seen" matches frame lines 68-69 word for word.
- frame.md:81 and the unit 20 row (line 250) say "not yet seen", matching scope-and-sequence.md lines 68 and 256 and days.csv days 218 and 219.
- Every "+" line of the JSON diff is present unchanged in the current file; no later fix-pass edits.
- No em dashes in frame.md.
Fixed and re-checked: none. sequence.py check: 0 failures; unitplan.py check: PASS (all files).

<!-- read-hashes {"frame:physical-education-grades-k-to-2": {"docs/courses/physical-education-grades-k-to-2/frame.md": "27189e2024dfbdf7"}} -->
<!-- read-kind delta -->
