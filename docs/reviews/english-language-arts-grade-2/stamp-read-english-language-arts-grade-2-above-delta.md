STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: english-language-arts-grade-2 layer-above notes from the unit reads
## Changed
1. s01 note: the frame's unit 1 row lists RI.2.10, but no unit 1 day carried it. Real fault (frame against days.csv). The frame's unit 1 texts include child-read informational articles on schools, and day 22 is the child reread of those articles, so the code goes on day 22; the frame stays. data/plans/english-language-arts-grade-2/days.csv:23 (day 22 codes) now begins "RI.2.10; RI.2.1; RI.2.7; L.2.2d; ...". Copied into docs/courses/english-language-arts-grade-2/s01.md:342 (Day list row 22).
2. s03 note: days 113 and 115 score RL.2.10 (C2) and day 117 scores W.2.3 (C3), L.2.5a, L.2.5b and L.2.6 (P3 to P5), and their `shows` and items carry them, but the codes column left them out. Real fault (days.csv codes against its own shows). days.csv:114 (day 113 codes) "W.2.7; W.2.8; SL.2.6; RL.2.10; L.2.5; L.2.5a; L.2.5b; L.2.6; RF.2.3c"; days.csv:116 (day 115 codes) "W.2.7; W.2.8; SL.2.6; RI.2.3; RL.2.10; L.2.5; L.2.5a; L.2.5b; L.2.6; RF.2.3c"; days.csv:118 (day 117 codes) "SL.2.4; SL.2.5; SL.2.6; W.2.6; W.2.3; L.2.5a; L.2.5b; L.2.6; RF.2.3c". Copied into s03.md:479, 481, 483 (Day list rows).
3. s03 note: the day 117 and 118 notes and the scope said day 118 records the remaining ten stories, while day 117's check_min already holds "Final ten revise and rerecord 25" in foundations and the plan scores those. Real fault (scope and notes against check_min). Scope docs/courses/english-language-arts-grade-2/scope-and-sequence.md:121 now reads "Day 117 records 20 two-minute stories with ten minutes for changeovers, and the last ten scored stories in its 25-minute foundations window. Day 118 records the last ten children's two-minute publication copies and five minutes of changeovers by topic minute 25, ...". days.csv:118 and :119 (days 117 and 118 notes), the shared sentence now reads "Recording window for 30 children: day 117 records 20 at two minutes each plus ten minutes for changeovers, 50 topic minutes, and the last ten scored recordings in its 25-minute foundations window; day 118 records the last ten children's publication copies at two minutes each plus five minutes for changeovers, all done by topic minute 25." Day 118's opening sentence now reads "The last ten children's two-minute publication recordings and five minutes of changeovers end by topic minute 25; day 117 records the first 20 in its topic block and the last ten scored recordings in its foundations window." Copied into s03.md:483 and 484.
4. s04 note: the day 130 goal named the Ant and Grasshopper versions, but the cold check (DEFAULTS) reads a new fable pair (V1 and V2), as the plan, items s04-A6 to A8 and d130 do. Real fault (goal against the check rule and shows items). days.csv:131 goal and shows phrase: "Compare two versions of a new fable using text details." Scope (days 129 and 130 "two fable versions") already agrees. Copied into s04.md:67 (day heading) and s04.md:362 (Day list row).
5. s04 note: the frame and scope called the hummingbird tale "told in Quechua tradition", which no checked source confirms. Real fault (claim the source does not support). frame.md:129 (unit 4 row) now reads "a story of a hummingbird that carries water to a forest fire, a traditional tale told in many places, its origin given variously in print (no single origin confirmed, so it is credited with care)". scope-and-sequence.md:28 (text record g2-u4-03) now reads "A traditional tale told in many places, its origin given variously in print (no single origin confirmed); retelling to write; ...". No unit plan copied the old wording.
## Not changed
- frame.md:18 (sensitivity agent studies Quechua sources) and scope-and-sequence.md:137 ("Study Quechua and other sources without claiming a single origin"): these are study instructions, not origin claims, and stay true.
- frame.md:129 sensitivity cell "Tales from living cultures are named by people and place": left; the tale is now credited as told in many places with its origin unconfirmed, which the unit plan's careful-attribution day 123 carries.
- s01 optional note, day 11 check_min labels against the plan's split: totals already agree; a label-only taste change, not a fault.
- Scope "Shorter path" (day 117 records 15, day 118 the remaining 15): a separate 100-minute route with its own split, not the note's subject and not contradicted.
## For the owner
none
## For the layers below
- s01.md:236 (unit plan) says RI.2.10 is "absent from this unit's day codes"; day 22 now carries it. The sentence needs a word change at the unit plan's next edit (left, since the brief allows only copies).
- Section 1.5 and d022: day 22 now lists RI.2.10; the child reread of the school articles should keep its independent and supported reading record (no new piece).
- Section 3.12, d117 and d118: the last ten scored recordings are made in day 117's 25-minute foundations window; day 118's ten recordings are publication copies, unscored that day.
- Unit reports' other "layers below" items (items.csv, ela-texts.csv, text g2-u3-03, section 3.3, g2-u4-04) stand as the unit readers listed them.
## Checks
- python -X utf8 scripts/frame.py check: english-language-arts-grade-2 0 failure(s).
- python -X utf8 scripts/sequence.py check english-language-arts-grade-2: 0 failure(s).
- python -X utf8 scripts/unitplan.py check english-language-arts-grade-2: all files PASS; one note (not a failure) at s01.md:250 about "(A, C)", present with or without this job's edit (tested by undoing the day 22 row).
- python -X utf8 scripts/gate.py --course english-language-arts-grade-2: 0 failing finding(s), 5 new note lines (word counts, the note above), 0 new orphans, not blocking.
- Ripple: the course has no day marks (no data/plans/english-language-arts-grade-2/day-marks.csv, no signed-off days), so no day was restamped and no ripple log is needed.
## Files changed
docs/courses/english-language-arts-grade-2/frame.md
docs/courses/english-language-arts-grade-2/scope-and-sequence.md
data/plans/english-language-arts-grade-2/days.csv
docs/courses/english-language-arts-grade-2/s01.md
docs/courses/english-language-arts-grade-2/s03.md
docs/courses/english-language-arts-grade-2/s04.md

<!-- read-hashes {"frame:english-language-arts-grade-2": {"docs/courses/english-language-arts-grade-2/frame.md": "88e9dfd943459f6c"}, "ss:english-language-arts-grade-2": {"docs/courses/english-language-arts-grade-2/scope-and-sequence.md": "6e4a7408cfa246f4", "data/plans/english-language-arts-grade-2/days.csv": "8463499e12c8a84c"}, "unit:english-language-arts-grade-2:1": {"docs/courses/english-language-arts-grade-2/s01.md": "d417aefa9c58ffde"}, "unit:english-language-arts-grade-2:2": {"docs/courses/english-language-arts-grade-2/s02.md": "86d9a94fff6642c1"}, "unit:english-language-arts-grade-2:3": {"docs/courses/english-language-arts-grade-2/s03.md": "4056c5bad8faffa9"}, "unit:english-language-arts-grade-2:4": {"docs/courses/english-language-arts-grade-2/s04.md": "2623943c785ce6c1"}} -->
