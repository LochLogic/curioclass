STATUS: PASS
Line: delta frame:physical-education-grades-k-to-2
RIPPLE: none

Three wording changes in frame.md: the Assessment bullet's baseline scale changes from "met, partly, not yet" to DEFAULTS.md's "shown, shown with help, not yet seen", with a gloss that the middle mark covers both partial and prompted performance in K to 2. The respond-day fallback and unit 20's row now say "not yet seen" cue and tactic. The parent diff only records the progression rows' file keys moving and changes no row content. Each switched sentence keeps its meaning and grammar and now matches DEFAULTS.md's one marking scale, so the read passes.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| frame.md:67-68 | SOFT | The gloss "shown with help covers both partial and prompted performance in K to 2" goes a little past DEFAULTS.md, which names the scale only. It is consistent with it and with s01's marking line. | none needed |
| frame.md:81, 250 | SOFT | The respond and instant-activity fallback targets only the "not yet seen" cue. Children marked "shown with help" get no named practice. This mirrors the old "not yet" meaning, so nothing changed. | optional: "the 'not yet seen' or 'shown with help' cue" |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none (scope-and-sequence.md and days.csv already use the new scale; s01.md's marking line uses the same three marks and the same partial-or-prompted gloss)
Checked:
- DEFAULTS.md line 11: "One marking scale: shown, shown with help, not yet seen." The frame now uses exactly these three marks.
- No "met", "partly" or bare "not yet" is left in frame.md (grep).
- Unit 20's row still gives no respond day and hands its tactic to unit 21's instant activity. This matches scope-and-sequence.md lines 66-67 and 255 and days.csv day 218's note.
- The parent diff (progression csv keys) changes no row, codes or grades, so no coverage claim moves.
Fixed and re-checked: none. No edit was made, so no check was needed (for the record, sequence.py check reports 0 failures and unitplan.py check reports PASS for every file).

<!-- read-hashes {"frame:physical-education-grades-k-to-2": {"docs/courses/physical-education-grades-k-to-2/frame.md": "27189e2024dfbdf7"}} -->
<!-- read-kind delta -->
