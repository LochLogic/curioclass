STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: math-grade-2 layer-above notes from the unit reads
## Changed
1. s01, s02, s05 notes (days 20, 21, 74, 75 hold ten preceding-unit response minutes, per the scope, yet read "Focus allocation: 55 of 60" and never mention the response; days 39, 40, 58, 59 in the same position read 45 of 60 and exclude response). Verdict: real fault. The scope places response on days 20 and 21 ("Response occupies ten minutes on each of days 20 and 21") and on 74 and 75 ("Response is ten minutes on days 74 and 75, counted once"); day 20's response also includes graph repair (supporting), so 55 overstated it. Chose the conservative 39/40 convention the scope already states.
   - data/plans/math-grade-2/days.csv days 20, 21, 74, 75 (lines 21, 22, 75, 76): the old focus sentence is replaced by "Response: 10 minutes for unit 1 [unit 4 on days 74 and 75], inside independent practice, counted once; this replaces repeated practice, not new teaching. Focus allocation: 45 of 60 instructional minutes directly on major-cluster work; reserve 10 minutes for the preceding unit response and 5 for setup. Response minutes are excluded from the major-work numerator, not added to the day."
   - docs/courses/math-grade-2/scope-and-sequence.md:51: "the `Focus allocation` entries total 5,975 major-cluster minutes, or 80.3 percent, above the K to 2 line of 75 percent" and "Days 20, 21, 39, 40, 58, 59, 74 and 75 each reserve ten response minutes within the existing 60, leaving 45 major-work minutes and five setup minutes; response is excluded from the numerator." Verified by summing days.csv: 6,015 before (the stated figure was right), 5,975 after, of 7,440 = 80.31 percent. The readers' 5,995 counted only one pair of days.
   - Copies: docs/courses/math-grade-2/s02.md:196-197 (Day list rows 20, 21) and s05.md:175-176 (rows 74, 75) now match the days.csv notes word for word. s02.md:33 "Major work receives 860 of 960 instructional minutes, 89.6 percent;". s05.md:33 "Days 74 to 85 allocate 640 of 720 minutes to major work, 88.9 percent, as days.csv states (45 on each of days 74 and 75, 55 on the other days); days 86 to 89 are excluded. The ten unit 4 response minutes on each of days 74 and 75 are reserved outside the major-work numerator, with five setup minutes."
## Not changed
- Days 111 and 112 (checked, as asked): left at 55 of 60. Their notes itemize the response and count only its major half (day 111: five skip-counting minutes counted, five clock minutes not; day 112: five coin-value minutes counted, five notation minutes not), the same rule the scope applies on days 132 and 133. Internally consistent; s07.md's 990 of 1080 stays true.
- s01.md:177 ("their focus allocations stay as days.csv sets them") points to days.csv rather than quoting a figure; still true, so left.
- s03, s04, s06, s07, s08, s09 reports: "For the layer above: none".
## For the owner
none
## For the layers below
- Day pages and section plans for days 20, 21 (u02-1) and 74, 75 (u05-1) should show the ten response minutes as excluded from major work (45 of 60). The gate found no failure from this.
- From unit reads, not layer above: section 5.3 masters (O values out of order); 6.4 R10 split and unlabeled coin masters; 6.5 span route; u07 minutes for days 111, 112 and 129; u08-2 arrays at most 5 by 5; u09-2/u09-3 "taken away" wording, Q10 split; day 69 floor path safety wording in 4.3.
## Checks
- python -X utf8 scripts/frame.py check: math-grade-2 0 failure(s); no frame failures anywhere.
- python -X utf8 scripts/sequence.py check math-grade-2: 0 failure(s).
- python -X utf8 scripts/unitplan.py check math-grade-2: all PASS.
- python -X utf8 scripts/gate.py --course math-grade-2: 0 failing finding(s), 9 new note line(s) (prose word counts and a PASS note), 0 new orphans, exit 0.
## Files changed
/home/user/curioclass/data/plans/math-grade-2/days.csv
/home/user/curioclass/docs/courses/math-grade-2/scope-and-sequence.md
/home/user/curioclass/docs/courses/math-grade-2/s02.md
/home/user/curioclass/docs/courses/math-grade-2/s05.md

<!-- read-hashes {"ss:math-grade-2": {"docs/courses/math-grade-2/scope-and-sequence.md": "e182f72d7eef4047", "data/plans/math-grade-2/days.csv": "b5a80f2d6dc1dcd7"}, "unit:math-grade-2:1": {"docs/courses/math-grade-2/s01.md": "490917914a6fd0cd"}, "unit:math-grade-2:2": {"docs/courses/math-grade-2/s02.md": "62587323a9cb7d8f"}, "unit:math-grade-2:3": {"docs/courses/math-grade-2/s03.md": "e04aca79db174ffd"}, "unit:math-grade-2:4": {"docs/courses/math-grade-2/s04.md": "ca9f39e4f48c69ce"}, "unit:math-grade-2:5": {"docs/courses/math-grade-2/s05.md": "9925c3d74aa6c078"}, "unit:math-grade-2:7": {"docs/courses/math-grade-2/s07.md": "1d7a9b0d89568ade"}, "unit:math-grade-2:8": {"docs/courses/math-grade-2/s08.md": "cc24a4efa46d667f"}, "unit:math-grade-2:9": {"docs/courses/math-grade-2/s09.md": "fd4a0acacb957dd0"}} -->
