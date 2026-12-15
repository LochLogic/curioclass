STATUS: PASS
Line: section science-grade-5 3.4

Read u03-4.md in full, its pieces (controls-cards, magnetic-separation-diagrams, rust-records, separation-sequence with separation-picture.svg labels, exits, opener), s03.md, days.csv rows 56 to 58 and the copied items. Days 56 and 57 run investigation; day 58 (Fluency) runs explicit: Teach 5 plus Together 10 = 15, On your own 15, Partners 6. Day blocks match. As found, one FIRM: three statements said this section owns Q1 to Q4 and that the s03 owner cells "say 3.1" and are placeholders. In fact s03 field 5 gives Q1/Q2 to 3.1 and 3.2 and Q3/Q4 to 3.3 and 3.4. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-5/u03-4.md:25 | FIRM | other (layer above) | "Unit assessment items owned: Q1/Q2 (59), Q3/Q4 (60) ... The inherited Owner cells say 3.1; this explicit assignment supersedes those placeholders" contradicts s03 field 5 (Q1/Q2 "sections 3.1 and 3.2", Q3/Q4 "sections 3.3 and 3.4"). | Now: "Q3/Q4 (60), with section 3.3, whole in s03 field 5. Q1/Q2 (59) belong to sections 3.1 and 3.2; day 58 retrieves their properties." Same change at line 20 ("owned here despite old owner cells" now names the field 5 owners), and the closing "Plan points" no longer claims corrected ownership. (done) |

Counts: 1 FIRM, 0 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.
For the layers below: none
Checked / not checked:
- Read in full: the section plan, every piece of the section (key-unit-3/teacher-only-answer-keys checked only by spot entry), s03 or s04 in full, days.csv rows, item rows the plan copies, ENGINES.md, DEFAULTS.md, UNIT-PLAN rules and section-plan fields, LESSON-DAY teacher page/day shape/assessment sections, AGENTS read bullets.
- Each `## Day N` block checked against its day: parts, minutes, Show:, run/phase/engine lines, receiving slots.
- Not checked: SVG drawing geometry beyond its labels; printed side count (no Chrome); sources opened online.
The read found 1 FIRM. Fixed and re-checked: 1. u03-4.md:20, :25 and the section 11 plan points aligned to s03 field 5; re-ran checks.
Checks after fixes: clean (dayshape report --verbose and --plans --verbose name none of days 45 to 81; lesson.py check shows no FAIL or plan FAIL for this section).

<!-- read-hashes {"section:science-grade-5:3.4": {"courses/science-grade-5/u03-4/controls-cards.md": "16ccb742d602db29", "courses/science-grade-5/u03-4/exit-56.md": "dd65ead55d1e6b2b", "courses/science-grade-5/u03-4/exit-57.md": "7d9cb603e3a61d17", "courses/science-grade-5/u03-4/exit-58.md": "6fba78590d6fd695", "courses/science-grade-5/u03-4/exits-56-58.md": "dd4843fcfbd0ca0f", "courses/science-grade-5/u03-4/magnetic-separation-diagrams.md": "b7e439c4d2b8bf52", "courses/science-grade-5/u03-4/opener.md": "a0ec7ea3ff86e86f", "courses/science-grade-5/u03-4/rust-records.md": "e7aac763e35421a4", "courses/science-grade-5/u03-4/separation-sequence.md": "515f49f3382fbd46", "docs/courses/science-grade-5/u03-4.md": "e03dbd00ce61ccf2"}} -->
