STATUS: PASS
Line: section science-grade-5 4.3

Read u04-3.md in full, its pieces (N71, visibility-key, orbit-locator, earth-sun-moon-pieces, component-tags, exits, opener), s04.md, days.csv rows 71 to 74 and the copied items (E71 to E74 match). Days 71 to 73 run investigation; day 74 (Fluency) runs explicit: Teach 5 plus Together 10, On your own 17, Partners 4. The E72 key is right: Earth right of the sun faces right, toward K, at midnight. As found, one FIRM (ownership). Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-5/u04-3.md:27 | FIRM | other (layer above) | "Assessment contribution: Q1c/d and Q1a/b links; final teaching ownership u04-4" contradicts s04 field 5 (Q1 owner "sections 4.2 and 4.3"). | Now: "Unit assessment items owned: Q1 (day 79), with section 4.2, whole in s04 field 5; this section teaches Q1c/d and the Q1a/b links. Section 4.5 administers it." (done) |

Counts: 1 FIRM, 0 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.
For the layers below: none
Checked / not checked:
- Read in full: the section plan, every piece of the section (key-unit-3/teacher-only-answer-keys checked only by spot entry), s03 or s04 in full, days.csv rows, item rows the plan copies, ENGINES.md, DEFAULTS.md, UNIT-PLAN rules and section-plan fields, LESSON-DAY teacher page/day shape/assessment sections, AGENTS read bullets.
- Each `## Day N` block checked against its day: parts, minutes, Show:, run/phase/engine lines, receiving slots.
- Not checked: SVG drawing geometry beyond its labels; printed side count (no Chrome); sources opened online.
The read found 1 FIRM. Fixed and re-checked: 1. u04-3.md:27 aligned to s04 field 5; re-ran checks.
Checks after fixes: clean (dayshape report --verbose and --plans --verbose name none of days 45 to 81; lesson.py check shows no FAIL or plan FAIL for this section).

<!-- read-hashes {"section:science-grade-5:4.3": {"courses/science-grade-5/u04-3/N71.md": "5e90a7e7ec572fdc", "courses/science-grade-5/u04-3/component-tags.md": "4046f77389ef9e81", "courses/science-grade-5/u04-3/earth-sun-moon-pieces.md": "2a0626fe2bbcbbcd", "courses/science-grade-5/u04-3/exits.md": "a2c97931a163adbd", "courses/science-grade-5/u04-3/opener.md": "3a3e2dbf1f3631f3", "courses/science-grade-5/u04-3/orbit-locator.md": "4b90a6e3db85f168", "courses/science-grade-5/u04-3/teacher-only-answer-keys.md": "c4dbe753c3aee769", "courses/science-grade-5/u04-3/visibility-key.md": "6cd8c68ae68cc63c", "docs/courses/science-grade-5/u04-3.md": "c0bf57cfb61de2ab"}} -->
