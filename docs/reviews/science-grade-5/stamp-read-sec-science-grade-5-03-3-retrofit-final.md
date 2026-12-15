STATUS: PASS
Line: section science-grade-5 3.3

Read u03-3.md in full, its pieces (changed-appearance-reading, change-repair-cards, change-model, planning-sheet, shadow-record, trial-log, fallback-records, exits, opener), s03.md, days.csv rows 52 to 55 and the copied items. Days 52 to 55 run investigation; Day blocks match the days; E52 to E55 match items.csv. As found it had one FIRM (ownership); fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-5/u03-3.md:25 | FIRM | other (layer above) | "none; 3.4 owns Q3/Q4 teaching" contradicts s03 field 5 (Q3/Q4 owner "sections 3.3 and 3.4"). | Now: "Q3 and Q4 (day 60), with section 3.4, whole in s03 field 5; section 3.5 administers them." (done) |

Counts: 1 FIRM, 0 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.
For the layers below: d053 Teach modelled a wet baking soda pair on a dry day (fixed in that day; see the days report).
Checked / not checked:
- Read in full: the section plan, every piece of the section (key-unit-3/teacher-only-answer-keys checked only by spot entry), s03 or s04 in full, days.csv rows, item rows the plan copies, ENGINES.md, DEFAULTS.md, UNIT-PLAN rules and section-plan fields, LESSON-DAY teacher page/day shape/assessment sections, AGENTS read bullets.
- Each `## Day N` block checked against its day: parts, minutes, Show:, run/phase/engine lines, receiving slots.
- Not checked: SVG drawing geometry beyond its labels; printed side count (no Chrome); sources opened online.
The read found 1 FIRM. Fixed and re-checked: 1. u03-3.md:25 ownership aligned; re-ran checks.
Checks after fixes: clean (dayshape report --verbose and --plans --verbose name none of days 45 to 81; lesson.py check shows no FAIL or plan FAIL for this section).

<!-- read-hashes {"section:science-grade-5:3.3": {"courses/science-grade-5/u03-3/change-model.md": "7a7bafe282ad46d4", "courses/science-grade-5/u03-3/change-repair-cards.md": "834cef28fbd3bfc6", "courses/science-grade-5/u03-3/changed-appearance-reading.md": "bc4f5584988a9846", "courses/science-grade-5/u03-3/exit-52.md": "78d6f06e28ce9ec6", "courses/science-grade-5/u03-3/exit-53.md": "d91826a84a13bb4b", "courses/science-grade-5/u03-3/exit-54.md": "dcfa00e857899788", "courses/science-grade-5/u03-3/exit-55.md": "5aa4978e8896c9f9", "courses/science-grade-5/u03-3/exits-52-55.md": "b963530eb7f7fa77", "courses/science-grade-5/u03-3/fallback-records.md": "6da11fd96cd4c79c", "courses/science-grade-5/u03-3/opener.md": "798032b9233d9dda", "courses/science-grade-5/u03-3/planning-sheet.md": "4c7c190fa112dff4", "courses/science-grade-5/u03-3/shadow-record.md": "cfb4dd64dd8b260f", "courses/science-grade-5/u03-3/trial-log.md": "b1a9aa59eb63ddfb", "docs/courses/science-grade-5/u03-3.md": "f3698cca92590eb5"}} -->
