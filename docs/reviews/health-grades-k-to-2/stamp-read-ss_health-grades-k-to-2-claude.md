STATUS: PASS
Line: delta ss:health-grades-k-to-2
RIPPLE: none

The frame diff changes the teacher's marking words (met, partly or not yet becomes shown, shown with help or not yet seen, with the shown-with-help rule), the "not yet" respond-day wording, and settles unit 12's dental-checkups candidate (inside day 59, 0 days). The scope-and-sequence already carries the new marking terms and the shown-with-help rule (line 27, end-of-unit assessments), says day 59 teaches the doctor-or-nurse visit (line 135), and has no old marking words left (grep for met/partly/not yet). Unit 6's doing record is described without old terms. unitplan.py check passes for the course. Verdict: nothing in the frame diff breaks it.

No faults.

Counts: 0 FIRM, 0 SOFT.
Fixed and re-checked: none
For the layer above: none

<!-- read-kind delta -->
<!-- read-hashes {"ss:health-grades-k-to-2": {"data/plans/health-grades-k-to-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "19d54a85f3a5a1e7", "docs/courses/health-grades-k-to-2/scope-and-sequence.md": "4165f200bb7b2719"}} -->
