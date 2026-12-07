STATUS: PASS
RIPPLE: yes
# Delta fix and read: social-studies-grade-3 layer-above notes from the unit reads
## Changed
1. Shorter path fold list (days 22, 46, 66, 134 fold days that hold scored work into full assessment days or a full day 65). Real fault: days.csv notes give 22 (revisions 15, scored), 46 (revisions 25, scored), 66 (the only scored savings and inquiry revisions) and 134 (revisions, scored), and the receiving days 23, 47, 135 carry full check_min. The suggested replacements check out: 10 (practice map, the scope's own fold rule already moves it into 9), 32 (local pages, no scored work), 97 (oldest colony, the scope's own fold rule already opens 98 with it). The fourth reader's suggestion repeated 97, so the tenth fold is 148 into 147: 148's timeline is practice (revised and scored only from day 158), 147 is in the same section, carries the same continuity-change model and is itself a compressible day, so it has the slack. No folded day holds scored work; receiving days 7, 9, 12, 31, 54, 73, 91, 98, 115, 147 are each used once and none is folded. docs/courses/social-studies-grade-3/scope-and-sequence.md:114, now: "Ten of the days marked "compressible (shorter block)" fold into a neighbor, the work moving with them (see the year at a glance): 8 (distances on the town map, into 7), 10 (the school-grounds map, into 9 as a short sketch), 13 (practicing the region's states, into 12), 32 (our own town's pages, into 31), 55 (the business survey, into 54), 74 (the primary or secondary sort, into 73), 92 (placing events, into 91's timeline), 97 (the oldest colony, into 98), 116 (the sea routes, into 115) and 148 (the class timeline of the community, into 147). No folded day holds scored work, and no day receives two. The other six compressible days (22, 46, 66, 87, 96 and 147) stay as days on this route. No readiness, assessment or respond day folds."
2. Days 104, 119, 134, 158 marked compressible though each carries scored revisions (158 also the observed civic retry day 159 scores). Real fault. Dropped "compressible (shorter block); " from their days.csv notes (data/plans/social-studies-grade-3/days.csv:105, 120, 135, 159; the rest of each note unchanged) and from the scope's list. docs/courses/social-studies-grade-3/scope-and-sequence.md:13, now: "- Compressible days: 16 days are marked "compressible (shorter block)" in the note column (days 8, 10, 13, 22, 32, 46, 55, 66, 74, 87, 92, 96, 97, 116, 147, 148), as the frame asks: ... A school on a shorter block folds ten of them into the day before or after it (see Shorter path), and the work moves with it, ..." (the old "folds each" also contradicted the Shorter path's "the other ten stay"). Unit plan copies updated word for word: s05.md:271 (day 104), s05.md:286 (day 119), s06.md:195 (day 134), s07.md:216 (day 158).
3. Day 33 traces only a town law; frame unit 2 and the ss3-rules-rights row require "one school rule and one town law". Real fault. data/plans/social-studies-grade-3/days.csv:34 goal now "Trace one school rule and one town law back to the problem each solves, and say what each protects"; its shows column follows the goal: "Trace one school rule = none; and one town law back to the problem each solves, and say what each protects = s02-E33 s02-E33b s02-Q4b s02-Q4c". It fits the minutes: section plan u02-3.md and d033.md already teach both in the day. s02.md:288 Day list copy updated.
## Not changed
- Days 22, 46, 66 and 87 still hold scored revisions and stay marked compressible, now named among the six that stay as days on the 150-day route. The brief named only 104, 119, 134 and 158 for dropping; removing these four too would leave 12 compressible days against the frame's "about 20". Their review or retrieval rounds can still shorten on the 30 to 35-minute route.
- frame.md:12 "about 20 days as compressible": 16 is left as "about 20"; the frame is not wrong enough to edit from below.
- s03.md:133 ("Day 55 is compressible ... Keep day 66's feedback and revision minutes") already agrees with the new list.
## For the owner
none
## For the layers below
- Day 33: the school rule half of the goal is shown by no item (plan gate note "the goal piece "Trace one school rule" is set-up, shown by no item"). items.csv or the exit cards may want a school rule item; u02-3.md and d033.md already teach it.
- Days 32 (into 31) and 148 (into 147) are new folds: section plans u02-2.md and u07-2.md and their day files may want an "if folded" line like the ones days 10 and 97 carry. Days 22, 46, 66 and 134 no longer fold: any "if folded" text below them (none found in the unit plans) should go.
## Checks
- python -X utf8 scripts/frame.py check: 0 failures for every frame.
- python -X utf8 scripts/sequence.py check social-studies-grade-3: 0 failure(s).
- python -X utf8 scripts/unitplan.py check social-studies-grade-3: PASS on every unit plan and section plan.
- python -X utf8 scripts/gate.py --course social-studies-grade-3: 0 new failing findings against the baseline, 5 new note lines (the day 33 note above, and word-count notes for s02, s05, s06, s07), not blocking.
## Files changed
/home/user/curioclass/docs/courses/social-studies-grade-3/scope-and-sequence.md
/home/user/curioclass/data/plans/social-studies-grade-3/days.csv
/home/user/curioclass/docs/courses/social-studies-grade-3/s02.md
/home/user/curioclass/docs/courses/social-studies-grade-3/s05.md
/home/user/curioclass/docs/courses/social-studies-grade-3/s06.md
/home/user/curioclass/docs/courses/social-studies-grade-3/s07.md

## Lead addendum
The frame line 12 said the scope "marks about 20 days as compressible"; after this fix the scope marks 16. Changed to "marks 16 days as compressible". frame.py check: 0 failures; gate: 0 new failing findings.

<!-- read-kind delta -->
<!-- read-hashes {"frame:social-studies-grade-3": {"docs/courses/social-studies-grade-3/frame.md": "b17f89decdbd8c5e"}, "ss:social-studies-grade-3": {"docs/courses/social-studies-grade-3/scope-and-sequence.md": "31d51e77d024c61a", "data/plans/social-studies-grade-3/days.csv": "ddf8d11876f1e20b"}, "unit:social-studies-grade-3:2": {"docs/courses/social-studies-grade-3/s02.md": "02b73809435449eb"}, "unit:social-studies-grade-3:5": {"docs/courses/social-studies-grade-3/s05.md": "61c962e883df6854"}, "unit:social-studies-grade-3:6": {"docs/courses/social-studies-grade-3/s06.md": "e8b01b1545465315"}, "unit:social-studies-grade-3:7": {"docs/courses/social-studies-grade-3/s07.md": "c0de4dcbf1387489"}} -->
