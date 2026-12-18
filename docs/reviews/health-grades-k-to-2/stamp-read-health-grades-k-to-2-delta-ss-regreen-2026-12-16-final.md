STATUS: PASS
Line: delta ss:health-grades-k-to-2
RIPPLE: none

The change is the marking-scale wording switch in the scope layer: scope-and-sequence.md line 27 (end-of-unit assessments: "scored shown, shown with help or not yet seen on the skill steps (shown with help covers a step seen on some tries or only after a cue)", response time on the step "most often marked not yet seen" and "other not-yet-seen steps"), and the days.csv scope columns (goal, note) of every check day (5, 11, 18, 24, 32, 38, 45, 50, 61, 66, 74, 78: "the step most often not yet seen"), every respond day (13, 28, 40, 56, 68, 84: each "not yet seen" step) and day 29's NHES.S7.2.2 doing record ("shown, shown with help or not yet seen on the steps"). No day number, code, kind, unit, assess value or minutes changed. Every switched sentence keeps its meaning and grammar and agrees with DEFAULTS.md and frame.md. Verdict: PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| days.csv day 5 note | SOFT | "scored on the steps with a guide, shown, shown with help or not yet seen" stacks commas; "scored with a guide on the steps as shown, shown with help or not yet seen" would read more easily. | none (SOFT) |
| days.csv days 11, 18, 24... notes | SOFT | "the step most often not yet seen" omits "marked" (day 5 and scope say "most often marked not yet seen"); meaning is clear. | none (SOFT) |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none.
For the lower layers: none (unitplan.py check passes, so unit plans that quote days.csv notes still match).
Checked:
- DEFAULTS.md line 11 scale "shown, shown with help, not yet seen" matches scope-and-sequence.md line 27 and all changed days.csv cells; frame.md lines 74, 248, 269 carry the same wording.
- Word-level diff of every changed line: only the scale words changed; no codes, kinds, day numbers, assess values or school_day values moved.
- Current days.csv projected onto the scope columns equals the JSON "+" side for every changed row; scope-and-sequence.md line equals the "+" line (no later fix-pass edits).
- No remaining "met, partly", "partly" or bare "not yet" scale wording in days.csv, scope-and-sequence.md or frame.md.
- Day 29 doing record agrees with frame unit 6 row (washing and own cup daily; elbow cough marked when seen, not required).
- sequence.py check health-grades-k-to-2: 0 failures; unitplan.py check health-grades-k-to-2: all PASS.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"ss:health-grades-k-to-2": {"data/plans/health-grades-k-to-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "19d54a85f3a5a1e7", "docs/courses/health-grades-k-to-2/scope-and-sequence.md": "4165f200bb7b2719"}} -->
<!-- read-kind delta -->
