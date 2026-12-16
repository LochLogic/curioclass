STATUS: PASS
Line: section science-grade-5 4.5

Read u04-5.md in full, the pieces days 79 to 81 use (end-day79, end-day80, score-record, repair-components, fresh-retry, earlier-earth, opener; teacher-only-answer-keys by spot entry; the check2-* pieces belong to skipped days 82 to 84 and were not read), s04.md fields 5 and 7, and days.csv rows 79 to 81. Day 79: 3 + 12 + 12 + 12 + 4 + 2 = 45. Day 80: 3 + 20 + 20 + 2 = 45. Day 81: 5 + 20 + 15 + 5 = 45. Points: 16 + 20 = 36, matching field 5. Q keys solved cold (54/18/54 cm NW/N/NE; July 15/9 vs January 10/14; A 4/4/0/0, B 0/0/4/4; records 1 and 2; the sun as nearest star, 9 vs 1 units). As found, one FIRM: the plan called u04-4 the final teaching owner "despite copied placeholder cells". Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-5/u04-5.md:20 | FIRM | other (layer above) | "u04-4 owns final teaching" (and line 25, "Final teaching owner u04-4 despite copied placeholder cells"; section 11, "u04-4 ownership") contradict s04 field 5 (Q1 4.2/4.3, Q2 4.1, Q3 4.4). | Line 20 now names the field 5 owners; line 25 now reads "Owners are those in s04 field 5"; the section 11 plan point is updated. (done) |
| docs/courses/science-grade-5/u04-5.md:35 | SOFT | other | The Q2 Shape line says "select reliable rows ..., then argue common down", but the s04-Q2 stem only asks to select (see the days report FIRM). | Data fix below. |

Counts: 1 FIRM, 1 SOFT.
Items whose printed task or key changed: s04-Q2 (a directive line added under it on the d080 student page; stem and key unchanged)
Data fixes for the lead: s04-Q2 stem: append "Argue for one meaning of down at P and Q. Explain why each record you reject cannot show it." (s04 field 5 asks "Which records independently support ..., and how does a revised model explain them?"). After that, delete the matching added line on the d080 student page.
For the layer above: days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.
For the layers below: d080 Q2 printed task (fixed on the day page; data fix listed).
Checked / not checked:
- Read in full: the section plan, every piece of the section (key-unit-3/teacher-only-answer-keys checked only by spot entry), s03 or s04 in full, days.csv rows, item rows the plan copies, ENGINES.md, DEFAULTS.md, UNIT-PLAN rules and section-plan fields, LESSON-DAY teacher page/day shape/assessment sections, AGENTS read bullets.
- Each `## Day N` block checked against its day: parts, minutes, Show:, run/phase/engine lines, receiving slots.
- Not checked: SVG drawing geometry beyond its labels; printed side count (no Chrome); sources opened online.
The read found 1 FIRM. Fixed and re-checked: 1. u04-5.md:20, :25 and section 11 aligned to s04 field 5; re-ran checks.
Checks after fixes: clean (dayshape report --verbose and --plans --verbose name none of days 45 to 81; lesson.py check shows no FAIL or plan FAIL for this section).

<!-- read-hashes {"section:science-grade-5:4.5": {"courses/science-grade-5/u04-5/check2-day83-keys.md": "d5018b0d15de56d3", "courses/science-grade-5/u04-5/check2-day84-keys.md": "a959c232b1666287", "courses/science-grade-5/u04-5/check2-record.md": "8030aa0886f74187", "courses/science-grade-5/u04-5/check2-station.md": "2594d9e9bea541f8", "courses/science-grade-5/u04-5/check2-teacher-keys.md": "28445fc097927e59", "courses/science-grade-5/u04-5/earlier-earth.md": "b98338c24301c911", "courses/science-grade-5/u04-5/end-day79.md": "686bfc150bf4cc59", "courses/science-grade-5/u04-5/end-day80.md": "e00924cb19fdc1f0", "courses/science-grade-5/u04-5/fresh-retry.md": "529b514b1c11b645", "courses/science-grade-5/u04-5/opener.md": "2499881ad93b6dbe", "courses/science-grade-5/u04-5/repair-components.md": "4a5aee7b9d2f9a47", "courses/science-grade-5/u04-5/score-record.md": "f003b042bbd51f49", "courses/science-grade-5/u04-5/teacher-only-answer-keys.md": "55d904d9a2d1dd10", "docs/courses/science-grade-5/u04-5.md": "c63c769a5b2fc413"}} -->
