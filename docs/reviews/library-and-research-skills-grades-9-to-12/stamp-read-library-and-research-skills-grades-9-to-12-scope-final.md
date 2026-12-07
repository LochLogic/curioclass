STATUS: PASS
Line: ss library-and-research-skills-grades-9-to-12 (trusted final read)

Read cold: scope-and-sequence.md in full and every row of days.csv in its scope columns (day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves), against the green frame (frame.md, its frames.csv and course-list.csv rows), the 24 progression rows of grades 9 to 12 in data/progressions/library.csv (course-list rows `grade:9|10|11|12`), library-excluded.csv, AGENTS.md "What a read fails on" and "Layers align up", and the AASL codes named. Units, spans, kinds, checks, respond days, school days, owned codes, lateral minutes and safety controls all match the frame. The read found 2 FIRM, both stale day references after today's frame fix. Both are fixed in the scope's home, and the scope now agrees with the frame and the progression. Verdict: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:46, :65, :131, :367; days.csv days 9, 10, 12 | FIRM | scope vs frame | The frame (Readiness and retrieval bullet; unit 2 "Opening retrievals") now places g8-multiple-views-gather on day 12 and the unit 1 lateral routine on day 10. The scope (lines 46, 131, 367), day 9's note, day 10's note and retrieves, and day 12's retrieves still said day 10 for the grade 8 row, and day 12 retrieved g9-source-log, which the frame does not name. | Line 46: "Retrieval days 2 and 12 (day 12 for unit 2's use ...)". Line 131: "days 10 (the unit 1 lateral routine), 11 (g8-fair-use-basics), 12 (g8-multiple-views-gather) and 13 (g8-diverse-team)". Line 367: "(days 2, 3, 4, 11, 12, 13)". Line 65: the log retrieval days are now "21, 25 and 40". Day 9 note: "days 11, 12 and 13". Day 10: the g8 retrieval is removed from the note and retrieves (now `g9-lateral-method`). Day 12: the opening retrieval g8-multiple-views-gather is added with the reteach-for-all line, and retrieves is now `g8-multiple-views-gather`. |
| days.csv day 8 note | FIRM | days.csv vs scope/frame | The note said the grade 8 rows "were met by the readiness check". The scope and frame say there is no readiness check in grade 9, only retrievals. | Changed to "were met by the retrievals on days 2 to 4". |
| scope-and-sequence.md:52 | SOFT | format | One row of the indented readiness table started in column 0, so the table broke out of its list item. | Indented to match the other rows (a one-line change in the table being edited). |
| scope-and-sequence.md:54 | SOFT | precision | The grade 11 retrieval row lists days 55, 57, 63 and 66. Day 68 also retrieves g11-publish-for-audience, and the unit 8 bullet lists it. | Accepted (add 68 when the line is next edited). |
| days.csv day 27 note | SOFT | wording | It says g7-citation-style is "three grades back". The scope and frame say it was last used in grade 8, "two grades back". Both are true (the row's grade against its last use). | Accepted. |
| scope-and-sequence.md Shorter path item 2 | SOFT | format | The list item is indented four spaces ("    2."). | Accepted. |

Counts: 2 FIRM, 4 SOFT.

For the layer above: none
For the layers below: none. No unit plans exist yet (docs/courses/library-and-research-skills-grades-9-to-12/ holds only frame.md and scope-and-sequence.md).

Checked:
- Units: 8, two a year. Days per unit are 7, 7, 7, 7, 5, 9, 6, 8, so 14 unit days a year and 56 in all. Spans are 1-7, 10-16, 19-25, 28-34, 37-41, 44-52, 55-60 and 63-70. Checks fall on days 8/9, 17/18, 26/27, 35/36, 42/43, 53/54, 61/62 and 71/72, and day 70 is unit 8's own end. That makes 72 days. Each unit's day kinds run in the order the frame's Units table lists them.
- school_day: recomputed for all 72 rows with 160y + (9n; 9n-1; 160). No mismatches. Unit and check weeks match (for example unit 1 weeks 2 to 13, check 5 week 11 with respond week 13, check 7 week 13 with respond week 15). No check falls in a core check week the frame lists.
- Lateral minutes: 39+34+34+34+29 = 170 (unit 1). With 29+39+34+34 the total is 306. On the 40-minute path it is 9 x 34 = 306. The fold-in path is 4 x 45 = 180 minutes, leaving 68 of 72 days.
- All 24 owned progression rows are placed, taught before they are assessed, and assessed. Every `assumes` order holds. Every owned id sits on a course-level check of its year, except I.D.3 and II.D.3, which are checked on day 70 as the frame sets. Each `~` code is an id owned in an earlier grade or revisited, and none is counted as owned. All 29 AASL codes exist in data/standards/aasl-2018.txt. Nothing in library-excluded.csv is claimed.
- The skill card is withdrawn on days 5, 13, 23, 32, 40, 47, 58 and 64. Self-checks fall on days 7, 16, 25, 34, 41, 52, 60 and 69. Practice days are one per unit, and unit 4 has two.
- Safety: the stop rule is on every open-search day (5, 6, 13, 23, 32, 41, 64). The interview rules are on days 23, 45 and 47. Day 56 uses only the closed set. Privacy rules (initials or a class name, private notes) and the `rights` guidance (never legal advice) match the frame and the row notes. The field study figures (six 50-minute lessons, about 500 students) match the frame.
- sequence.py check: 0 failures. frame.py check: 0 failures for this course. Its notes: 8 units, 72 days, 1 Pending (lead, L149, the frame's own).

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. g8-multiple-views-gather moved from day 10 to day 12 to match the frame: scope lines 46, 65, 131 and 367, and days.csv days 9, 10 and 12 (note and retrieves). Day 12 now carries the opening retrieval and the reteach-for-all line.
2. days.csv day 8 note: "readiness check" changed to "the retrievals on days 2 to 4".
SOFT fixes applied: scope line 52 table row indented. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:library-and-research-skills-grades-9-to-12": {"docs/courses/library-and-research-skills-grades-9-to-12/scope-and-sequence.md": "ee52fb04ad778a8f", "data/plans/library-and-research-skills-grades-9-to-12/days.csv": "448eaedb60f40097"}} -->
