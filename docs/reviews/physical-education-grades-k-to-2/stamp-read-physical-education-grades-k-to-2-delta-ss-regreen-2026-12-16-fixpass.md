STATUS: PASS
Line: delta ss:physical-education-grades-k-to-2
RIPPLE: none

scope-and-sequence.md's Baseline bullet, Respond-days bullet and unit 20 section switch to "shown, shown with help, not yet seen" / "not yet seen" tactic, matching the frame and DEFAULTS.md. In days.csv the same switch runs through the check-day notes (days 2, 11, 12, 22, 32, 33, 41, 57, 58, 66, 79, 89, 99, 100, 110, 111, 121, 134, 145, 146, 159, 169, 179, 189, 199, 211, 218, 224, 238, 239) and the respond-day goals ("not yet seen", days 13, 45, 70, 80, 125, 150, 160, 180, 203, 228, 240; day 219's instant activity). One lane edit: day 10 (unit 1's last Fluency day, closure watch) gains assess = observe. All switched sentences read correctly ("shown, shown with help or not yet seen against the child's own baseline, never a rank"). Verdict: PASS, no edit.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| days.csv day 10, assess | SOFT | "observe" is a valid K to 2 value (sequence.py ASSESS) and fits a closure watch where conduct marks are recorded, but it is the only "observe" in the course: other closure-watch days (21, 31, 40, 56, 120, 178, 210) stay blank, so the tag is used unevenly. Unit 1 already has end days 11 and 12, so nothing depends on it. | Optional: tag the other closure-watch days alike or clear day 10's; not required. |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none (unit and section plans quote the new wording; unitplan.py check passes every file and no old-scale wording remains in the course's docs).
Checked:
- DEFAULTS.md:11 scale matches scope lines 51-52 and every switched days.csv cell.
- Cell-by-cell diff of days.csv: only note/goal wording and day 10's assess changed; no day number, unit, kind, code or minutes changed.
- Unit 20 has no respond day in frame, scope (line 256) and days 218/219 alike, all naming the "not yet seen" tactic.
- Day 10 is kind Fluency, last before unit 1's checks; observe does not add a score on a first-teaching day.
- Every "+" line of the JSON diff is present unchanged on disk; no em dashes in scope-and-sequence.md.
Fixed and re-checked: none. sequence.py check: 0 failures; unitplan.py check: PASS (all files).

<!-- read-hashes {"ss:physical-education-grades-k-to-2": {"data/plans/physical-education-grades-k-to-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "1f3e9834b4483fac", "docs/courses/physical-education-grades-k-to-2/scope-and-sequence.md": "be925f3d66e27d61"}} -->
<!-- read-kind delta -->
