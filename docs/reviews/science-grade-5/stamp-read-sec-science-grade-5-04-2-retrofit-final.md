STATUS: PASS
Line: section science-grade-5 4.2

Read u04-2.md in full, its pieces (S67, S68, D70, shadow-log, length-axes, lamp-sequence, screen-direction, daylight-axes, single-day-strip, exits, opener), s04.md, days.csv rows 67 to 70 and the copied items. Days 67 to 69 run investigation. Day 70 names `Engine: explicit` with a reason: Teach 5 + 5 plus Together 5 = 15, On your own 15, Partners 6. Day blocks match. As found, one FIRM (ownership) and one SOFT: E69 copies the data stem, whose shadow order reverses the unit plan's.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-5/u04-2.md:25 | FIRM | other (layer above) | "Assessment contribution: Q1a/b, final teaching ownership u04-4" contradicts s04 field 5 (Q1 owner "sections 4.2 and 4.3"). | Now: "Unit assessment items owned: Q1 (day 79), with section 4.3, whole in s04 field 5; this section teaches Q1a/b. Section 4.5 administers it." (done) |
| docs/courses/science-grade-5/u04-2.md:31 | SOFT | content | E69 ("16 cm eastward, then 30 cm northeastward") matches items.csv but reverses s04 field 5 ("16 cm northeastward ... later a 30 cm eastward"). At the unit's northern sites that order can't happen. The key (spin) still holds. | Data fix below; then copy the corrected stem here. |

Counts: 1 FIRM, 1 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: s04-X69 stem: change "A shadow is 16 cm eastward, then 30 cm northeastward." to "A shadow is 16 cm northeastward, then 30 cm eastward." (s04 field 5, day 69). The unit's sites are northern, and there an afternoon shadow turns clockwise (north, northeast, east) as it lengthens, so the data's east-then-northeast order can't happen. Then copy the stem into u04-2.md E69.
For the layer above: days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.
For the layers below: none (d067/d068 travel time is SOFT in the days report).
Checked / not checked:
- Read in full: the section plan, every piece of the section (key-unit-3/teacher-only-answer-keys checked only by spot entry), s03 or s04 in full, days.csv rows, item rows the plan copies, ENGINES.md, DEFAULTS.md, UNIT-PLAN rules and section-plan fields, LESSON-DAY teacher page/day shape/assessment sections, AGENTS read bullets.
- Each `## Day N` block checked against its day: parts, minutes, Show:, run/phase/engine lines, receiving slots.
- Not checked: SVG drawing geometry beyond its labels; printed side count (no Chrome); sources opened online.
The read found 1 FIRM. Fixed and re-checked: 1. u04-2.md:25 aligned to s04 field 5; re-ran checks.
Checks after fixes: clean (dayshape report --verbose and --plans --verbose name none of days 45 to 81; lesson.py check shows no FAIL or plan FAIL for this section).

<!-- read-hashes {"section:science-grade-5:4.2": {"courses/science-grade-5/u04-2/D70.md": "cf76cad6a0d4465d", "courses/science-grade-5/u04-2/S67.md": "1c71805723f24216", "courses/science-grade-5/u04-2/S68.md": "458fefee5c31f159", "courses/science-grade-5/u04-2/daylight-axes.md": "dfa21e3e629a5c80", "courses/science-grade-5/u04-2/exits.md": "a2698c7094aaee96", "courses/science-grade-5/u04-2/lamp-sequence.md": "195f32fe496fb6e8", "courses/science-grade-5/u04-2/length-axes.md": "6cc50abe4ae974ea", "courses/science-grade-5/u04-2/opener.md": "dc66f14ed0984dc3", "courses/science-grade-5/u04-2/screen-direction.md": "f4ddfbf02ce14d85", "courses/science-grade-5/u04-2/shadow-log.md": "18c52f882c332348", "courses/science-grade-5/u04-2/single-day-strip.md": "7dd2f40c6c3d0e4d", "courses/science-grade-5/u04-2/teacher-only-answer-keys.md": "5ef9dec6333d44fe", "docs/courses/science-grade-5/u04-2.md": "830a89a5c99d0414"}} -->
