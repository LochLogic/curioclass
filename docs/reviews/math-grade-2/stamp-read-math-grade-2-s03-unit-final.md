STATUS: PASS
Line: unit math-grade-2 03 (trusted final read)

Read cold: docs/courses/math-grade-2/s03.md in full, against the frame (unit 3 row, models, cross-subject science, saree sensitivity), the scope and sequence (unit 3 section, focus paragraph for days 39, 40, 52 to 54), days.csv days 39 to 57 (and days 58, 66, 95, 150, 151 for returns), the progression rows m2-measure-with-tools, m2-unit-size, m2-length-difference, m2-length-problems and m2-line-plots. As found, the plan's mathematics and minutes are right (every key recomputed; 760 of 960 focus minutes matches days.csv) and its sequence, practices (MP.6 day 41, MP.5 day 43) and closing window match the layers above. Two FIRM faults were found: the Day list table's notes for days 39 to 57 were stale against days.csv (science plant school days "102 to 114" where days.csv and the frame say 80 to 93, and an older day 40 note), and day 57 scored S (2.OA.A.1) and F (2.NBT.B.5) as "fresh end-of-unit scores" on codes day 57 does not list, contradicting days.csv and the scope (one fresh performance plus one short addition item) and the plan's own field 5 opening line that maintained codes are not part of this unit's score. Both were fixed in s03.md. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-2/s03.md:212-230 (Day list, days 39 to 57) | FIRM | mechanical field vs data | Notes said science plant measurement on "school days 102 to 114"; days.csv says 80 to 93; day 40 note also differed | Day list rows refreshed from days.csv for this file only (unit_skeleton.swap_day_list/build, unit 3 only); 19 lines changed |
| docs/courses/math-grade-2/s03.md:106, 107, 127 | FIRM | contradicts days.csv/scope and itself | S (13 prompts, 2.OA.A.1) and F (2.NBT.B.5) were scored as end-of-unit scores, but day 57's codes are 2.MD only and line 66 says maintained codes are not part of this unit's score | F: "maintenance evidence only: separately record"; S: "Record each situation and unknown position separately as maintenance evidence; S is not part of this unit's score."; line 127: "S and F are fresh maintenance records for response groups and the handoff, not unit 3 scores and not rescored unit 2 products." |
| docs/courses/math-grade-2/s03.md:101 | SOFT | wording | "the fourteen-minute completion block" is not defined; day 57's timing gives E 8 estimate-recheck minutes | Say "the eight estimate-recheck minutes" |
| docs/courses/math-grade-2/s03.md:73 | SOFT | time/logistics | "Each child completes every station" with 30 children and 5-minute stations needs several copies of each route (about 8 children per station); copies are not counted | Name the number of route copies (at least two per station) |
| docs/courses/math-grade-2/s03.md:204 | SOFT | source | The weaving-center link (basskf.edu.in) failed to load; Kalakshetra's own site is kalakshetra.in. Treat as "source to check" | Replace with the Kalakshetra craft-centre page after checking it |
| docs/courses/math-grade-2/s03.md:204 | SOFT | source | "South Asian writers' language guidance" links to a 2011 SAJA job-board post holding India Currents' writers' guidelines with a terminology list. It supports the claim, but it is a weak stand-in for the journalists' style guide the frame names | Point to SAJA's current style guide if one exists |
| docs/courses/math-grade-2/s03.md:204 | SOFT | completeness vs frame | Frame lists India's national handloom and textile ministry pages and weavers' cooperative pages first; the plan names the district page, a craft centre and Craft Revival Trust | Add a ministry handloom page and a weavers' cooperative page to the list |
| docs/courses/math-grade-2/s03.md:25 | SOFT | wording | "F and S supply fresh calculation and general story evidence" could still read as scored | Add "as maintenance records" |

Counts: 2 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: none found against s03 (section plans not opened).

Checked:
- Day span 39 to 57, sections, kinds (10/2/4/3), goals, codes, observe days 55 and 56, end day 57, against days.csv and scope.
- Focus ledger: 45 + 45 + 11 x 55 + 25 + 25 + 15 = 760 of 960, 79.2 percent; response minutes on days 39 and 40 excluded.
- Every number: retrieval (34 - 21 = 13); T lengths and mark/zero errors; E samples; P (8, 11, 8, 10, 11 gives 2, 0, 1, 2 on 8 to 11); C (24 inches = 2 feet); yardstick (3 x 12 = 36); D (29 - 12 = 17; 30 and 13); L (37 + 26 = 63; 11; 53); S1 to S13.
- Minutes: day 39 (5+5+5+10+30+5), day 55 (5+5+40+10; stations 20+8+12; 15 x 2 = 30), day 56 (5+5+10+35+5; revisions 4+2+4), day 57 (5+3+5+29+8+5+5; fresh D 10 + L 5 + S 14).
- Limits: whole units, nearest-mark readings, whole-number plot scale, number line held to unit 4; all four tools and four units; 2.MD.A.2 two units.
- Safety (tabletop, clear walkways, adults cut, never measure bodies) and saree sensitivity line; Kanchipuram fact; one SAJA link fetched; one craft-centre link failed to load.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Day list rows for days 39 to 57 refreshed from days.csv.
2. Day 57 S and F rows and the S note relabeled as maintenance records, not unit 3 scores (lines 106, 107, 127).
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-2:3": {"docs/courses/math-grade-2/s03.md": "e04aca79db174ffd"}} -->
