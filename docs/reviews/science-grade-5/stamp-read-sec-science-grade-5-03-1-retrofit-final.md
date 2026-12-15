STATUS: PASS
Line: section science-grade-5 3.1

Read u03-1.md in full, all fourteen pieces (key-unit-3.md by spot entry only), s03.md, days.csv rows 45 to 47 and the item rows the plan copies. The plan runs days 45 to 47 as one investigation run with Warm-up, Teach with `Show: boards`, Groups, On your own (11, 26 and 5 minutes; run 42 of 135, 31 percent) and Exit ticket; its Day blocks match the days. As found it had one FIRM: it said the section owns no unit assessment item and that 3.4 owns Q1 to Q4, against s03 field 5, which gives Q1/Q2 to sections 3.1 and 3.2. Fixed; the section now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-5/u03-1.md:27 | FIRM | other (layer above) | "Unit assessment items owned: none; section 3.4 owns Q1 to Q4" contradicts s03 field 5 (Q1/Q2 owner "sections 3.1 and 3.2"). | Now: "Q1 and Q2 (day 59), with section 3.2, whole in s03 field 5; section 3.5 administers them." (done) |
| docs/courses/science-grade-5/u03-1.md:29 | SOFT | other | E45's last sentences differed from the s03-X45 stem in items.csv (same task, different words). | Copied the stem: "Propose a tentative identification with the measurement needed to check it." (done) |
| courses/science-grade-5/u03-1/family.md:16 | SOFT | other | "Students aged 18 or older receive this note themselves" is boilerplate that doesn't fit a grade 5 family note. | Cut the sentence in the next pieces pass. |

Counts: 1 FIRM, 2 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages.
For the layers below: none
Checked / not checked:
- Read in full: the section plan, every piece of the section (key-unit-3/teacher-only-answer-keys checked only by spot entry), s03 or s04 in full, days.csv rows, item rows the plan copies, ENGINES.md, DEFAULTS.md, UNIT-PLAN rules and section-plan fields, LESSON-DAY teacher page/day shape/assessment sections, AGENTS read bullets.
- Each `## Day N` block checked against its day: parts, minutes, Show:, run/phase/engine lines, receiving slots.
- Not checked: SVG drawing geometry beyond its labels; printed side count (no Chrome); sources opened online.
The read found 1 FIRM. Fixed and re-checked: 1. u03-1.md:27 ownership line aligned to s03 field 5; re-ran dayshape and lesson.py.
Checks after fixes: clean (dayshape report --verbose and --plans --verbose name none of days 45 to 81; lesson.py check shows no FAIL or plan FAIL for this section).

<!-- read-hashes {"section:science-grade-5:3.1": {"courses/science-grade-5/u03-1/actual-fallback-log.md": "7c5cfcf144ca6c8d", "courses/science-grade-5/u03-1/exit-45.md": "3083b33a193f877d", "courses/science-grade-5/u03-1/exit-46.md": "29978a7e51674734", "courses/science-grade-5/u03-1/exit-47.md": "9e5b175e558f6b12", "courses/science-grade-5/u03-1/exits-45-47.md": "74ee446f187c91c9", "courses/science-grade-5/u03-1/family.md": "7a90ccfb617ccc21", "courses/science-grade-5/u03-1/jar-drawing.md": "796ac8f76e0a44d8", "courses/science-grade-5/u03-1/key-unit-3.md": "8755e35038694ea2", "courses/science-grade-5/u03-1/opener.md": "4f2b2ed297cf1ade", "courses/science-grade-5/u03-1/powder-cards.md": "5b1ee99c4ed8b22b", "courses/science-grade-5/u03-1/property-cards.md": "422bcd59af8a1b8a", "courses/science-grade-5/u03-1/property-table.md": "75e1396482ab8e0d", "courses/science-grade-5/u03-1/readiness.md": "6c8e43a481566b42", "courses/science-grade-5/u03-1/record.md": "40350c78e8c0dbd2", "courses/science-grade-5/u03-1/source-lined-notes.md": "9d0b9423373e50ed", "docs/courses/science-grade-5/u03-1.md": "4e37e2eb7432137b"}} -->
