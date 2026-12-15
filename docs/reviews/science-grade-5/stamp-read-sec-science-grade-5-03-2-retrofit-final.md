STATUS: PASS
Line: section science-grade-5 3.2

Read u03-2.md in full, its pieces (property-records, mineral-records, temperature-records, exits, opener), s03.md, days.csv rows 48 to 51 and the copied items. Days 48 to 50 run investigation, day 51 (Fluency) explicit as the explain day: Teach 5 plus Together 6 = 11, On your own 13. Day blocks match the days. As found it had one FIRM (ownership against s03 field 5) and one wording drift; both fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-5/u03-2.md:25 | FIRM | other (layer above) | "none; 3.4 owns teaching for Q1/Q2" contradicts s03 field 5 (Q1/Q2 owner "sections 3.1 and 3.2"). | Now: "Q1 and Q2 (day 59), with section 3.1, whole in s03 field 5; section 3.5 administers them." (done) |
| docs/courses/science-grade-5/u03-2.md:32 | SOFT | other | E49's question sentences differed from the s03-X49 stem. | Copied the stem: "Identify the matching hardness reference, including what the unknown's 4 cm measures." (done) |

Counts: 1 FIRM, 1 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.
For the layers below: none
Checked / not checked:
- Read in full: the section plan, every piece of the section (key-unit-3/teacher-only-answer-keys checked only by spot entry), s03 or s04 in full, days.csv rows, item rows the plan copies, ENGINES.md, DEFAULTS.md, UNIT-PLAN rules and section-plan fields, LESSON-DAY teacher page/day shape/assessment sections, AGENTS read bullets.
- Each `## Day N` block checked against its day: parts, minutes, Show:, run/phase/engine lines, receiving slots.
- Not checked: SVG drawing geometry beyond its labels; printed side count (no Chrome); sources opened online.
The read found 1 FIRM. Fixed and re-checked: 1. u03-2.md:25 ownership aligned to s03 field 5; re-ran checks.
Checks after fixes: clean (dayshape report --verbose and --plans --verbose name none of days 45 to 81; lesson.py check shows no FAIL or plan FAIL for this section).

<!-- read-hashes {"section:science-grade-5:3.2": {"courses/science-grade-5/u03-2/exit-48.md": "0d148c84a60af142", "courses/science-grade-5/u03-2/exit-49.md": "0bc7cfd5bc3a1807", "courses/science-grade-5/u03-2/exit-50.md": "4d564f3f8a93a18c", "courses/science-grade-5/u03-2/exit-51.md": "bc89ff0dc7bce58b", "courses/science-grade-5/u03-2/exits-48-51.md": "eef49048a74a6193", "courses/science-grade-5/u03-2/mineral-records.md": "dd163f1279cc7ab5", "courses/science-grade-5/u03-2/opener.md": "72bf3b3aae45fe79", "courses/science-grade-5/u03-2/property-records.md": "a550a4ca923d05e7", "courses/science-grade-5/u03-2/temperature-records.md": "8b4abdbe22f523e9", "docs/courses/science-grade-5/u03-2.md": "e88bcab7e537124a"}} -->
