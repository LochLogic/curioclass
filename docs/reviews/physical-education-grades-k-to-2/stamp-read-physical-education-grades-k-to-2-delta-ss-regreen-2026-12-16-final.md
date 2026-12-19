STATUS: PASS
Line: delta ss:physical-education-grades-k-to-2
RIPPLE: none

Scope changes. scope-and-sequence.md's baseline bullet switches to "shown, shown with help, not yet seen", with the same partial-or-prompted gloss as the frame. The unit 20 respond lines (lines 67 and 255) now say "not yet seen" tactic. In days.csv's scope columns, every check-day note "met, partly or not yet" becomes "shown, shown with help or not yet seen" (days 2, 11, 12, 22, 32, 33, 41, 57, 58, 66, 79, 89, 99, 100, 110, 111, 121, 134, 145, 146, 159, 169, 179, 189, 199, 211, 218, 224, 238, 239). Respond-day goals and notes now say "not yet seen" (days 13, 45, 70, 80, 125, 150, 160, 180, 203, 219, 228, 240). One non-wording change: day 10's assess goes from blank to "observe". All switched sentences read grammatically, keep their meaning and match DEFAULTS.md and the frame. The read passes.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| days.csv day 10, assess | SOFT | "observe" appears on unit 1's closure-watch day only. The other 21 closure-watch Fluency days (21, 31, 40, 56, ... 237) stay blank, including those carried as marks (21, 31, 40, 56, 120, 178, 210). It is a valid value (sequence.py ASSESS), it contradicts nothing in the frame (no score on a first-teach day; conduct recorded during practice), and it matches s01's "Keep day 10's watches". But the tag is used unevenly. | optional: tag the carried closure-watch days the same way, or leave day 10 blank |
| days.csv days 13, 180, 228, 240 | SOFT | Respond goals name only the "not yet seen" cue, so "shown with help" children get no named respond practice. This is the old meaning carried over. | optional |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none (s01.md quotes day 10's note word for word, and its marking paragraph already uses the three DEFAULTS.md marks)
Checked:
- DEFAULTS.md's one scale, "shown, shown with help, not yet seen", is matched in scope lines 50-51 and in every changed days.csv cell. No "met", "partly" or bare "not yet" is left in any days.csv cell (regex over all rows) or in scope-and-sequence.md.
- Unit 20: one check day (218), no respond day, and unit 21's day 1 (219) instant activity takes the "not yet seen" tactic. Scope lines 66-67 and 255, days 218 and 219, and frame row 20 all agree.
- Day 10 is unit 1's last Fluency day (Fluency, not a first-teach day), so an observe tag breaks no "no score on a first-teach day" rule. Unit 1 still has its end checks on days 11 and 12 (assess = end).
- Check-day arithmetic is unchanged by the edit: six groups of five at 2 to 3 minutes each is 12 to 18 minutes of a 30-minute day.
- sequence.py check: 0 failures. unitplan.py check: PASS for every s and u file.
Fixed and re-checked: none. No edit was made, so no check was needed (for the record, sequence.py check reports 0 failures and unitplan.py check reports PASS).

<!-- read-hashes {"ss:physical-education-grades-k-to-2": {"data/plans/physical-education-grades-k-to-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "1f3e9834b4483fac", "docs/courses/physical-education-grades-k-to-2/scope-and-sequence.md": "be925f3d66e27d61"}} -->
<!-- read-kind delta -->
