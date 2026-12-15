STATUS: PASS
Line: section science-grade-5 4.4

Read u04-4.md in full, its pieces (L75, L76, light-log, light-path-card, travel-card, equal-disks, grain-position-card, mechanism-locators, exits, opener), s04.md, days.csv rows 75 to 78 and the copied items (E75 to E78 match). Days 75 to 77 run investigation; day 78 (Fluency) runs explicit: Teach 5 + 5 plus Together 5, On your own 13, Partners 4, exit 8. Facts are right: doubling distance gives a quarter per patch (16/4, 8/2) and half the image width; the next star is 4.3 light-years away; 1 cm for the Earth-sun gap puts the next star at about 2.7 km, so "beyond 2 km". As found, one FIRM: the plan claimed Q1a-d, Q2 and Q3 and called the 4.1 owner cells placeholders. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-5/u04-4.md:27 | FIRM | other (layer above) | "Unit assessment items owned: Q1a-d, Q2, Q3 ... Copied section 4.1 owner cells are placeholders" (and line 22, "Final teaching ownership: Q1a-d/Q2/Q3") contradict s04 field 5 (Q1 "sections 4.2 and 4.3", Q2 "section 4.1", Q3 "section 4.4"). | Now: "Unit assessment items owned: Q3 (day 80), whole in s04 field 5. Q1a-d belong to sections 4.2 and 4.3 and Q2 to section 4.1." Line 22: "This section owns Q3; day 78 retrieves Q1 and Q2." The section 11 plan point is updated. (done) |

Counts: 1 FIRM, 0 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.
For the layers below: none
Checked / not checked:
- Read in full: the section plan, every piece of the section (key-unit-3/teacher-only-answer-keys checked only by spot entry), s03 or s04 in full, days.csv rows, item rows the plan copies, ENGINES.md, DEFAULTS.md, UNIT-PLAN rules and section-plan fields, LESSON-DAY teacher page/day shape/assessment sections, AGENTS read bullets.
- Each `## Day N` block checked against its day: parts, minutes, Show:, run/phase/engine lines, receiving slots.
- Not checked: SVG drawing geometry beyond its labels; printed side count (no Chrome); sources opened online.
The read found 1 FIRM. Fixed and re-checked: 1. u04-4.md:22, :27 and section 11 aligned to s04 field 5; re-ran checks.
Checks after fixes: clean (dayshape report --verbose and --plans --verbose name none of days 45 to 81; lesson.py check shows no FAIL or plan FAIL for this section).

<!-- read-hashes {"section:science-grade-5:4.4": {"courses/science-grade-5/u04-4/L75.md": "f2a276f02fa93313", "courses/science-grade-5/u04-4/L76.md": "16bceb4fe85f9016", "courses/science-grade-5/u04-4/equal-disks.md": "e4d8f03b99bf334b", "courses/science-grade-5/u04-4/exits.md": "d5e1b57509317316", "courses/science-grade-5/u04-4/grain-position-card.md": "83cc8aca70e56494", "courses/science-grade-5/u04-4/light-log.md": "be0c78453793b0ce", "courses/science-grade-5/u04-4/light-path-card.md": "375da326fcb2675c", "courses/science-grade-5/u04-4/mechanism-locators.md": "4faa3ef52417b3ec", "courses/science-grade-5/u04-4/opener.md": "068479053068a555", "courses/science-grade-5/u04-4/teacher-only-answer-keys.md": "7c564a0848842f05", "courses/science-grade-5/u04-4/travel-card.md": "e5f48710541667f8", "docs/courses/science-grade-5/u04-4.md": "757423e3c059f2b9"}} -->
