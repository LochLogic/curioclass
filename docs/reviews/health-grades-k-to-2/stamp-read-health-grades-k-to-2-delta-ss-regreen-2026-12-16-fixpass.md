STATUS: PASS
Line: delta ss:health-grades-k-to-2
RIPPLE: none

Every change is the marking-scale switch to DEFAULTS.md's "shown, shown with help, not yet seen". In scope-and-sequence.md the stated-once paragraph on end-of-unit assessments (line 27) now reads "scored shown, shown with help or not yet seen on the skill steps (shown with help covers a step seen on some tries or only after a cue)", and the response sentence now refers to "not yet seen" steps. In days.csv the notes or shows of 19 rows changed: the check days 5, 11, 18, 24, 32, 38, 45, 50, 61, 66, 74 and 78 (row 5 also changes "met, partly or not yet" to the new scale), the respond days 13, 28, 40, 56, 68 and 84, and Understanding day 29 (the unit 6 routine record). In each one "not yet" became "not yet seen" and "not-yet" became "not-yet-seen". No day number, unit, code, kind, assess value or minutes changed. Every changed sentence stays grammatical and keeps its meaning. The text agrees with the frame (lines 73, the unit 6 row and the mid-year check row, which use the same words) and with DEFAULTS.md. The current scope columns match the JSON "+" side; the rows now also carry filled lower-layer columns, which are outside this node. No edit was made.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| days.csv day 5 notes | SOFT | "the step most often marked not yet seen; each child's not-yet-seen steps" is a little heavy for a note, but it is correct. | none needed |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- DEFAULTS.md gives the scale as shown, shown with help, not yet seen. scope-and-sequence.md and the scope columns of days.csv contain no "partly", no scale use of "met", and no bare "not yet". The "met" at line 103 ("standard 3 is met in mental health") is not the scale.
- Word-level diff of all 20 changed lines: only the scale words changed. Day numbers, codes, kinds, assess values and minutes are untouched.
- The middle-mark gloss in scope (line 27) uses the same words as frame.md line 73.
Fixed and re-checked: none. sequence.py check: 0 failures. unitplan.py check: PASS (all files).

<!-- read-hashes {"ss:health-grades-k-to-2": {"data/plans/health-grades-k-to-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "19d54a85f3a5a1e7", "docs/courses/health-grades-k-to-2/scope-and-sequence.md": "4165f200bb7b2719"}} -->
<!-- read-kind delta -->
