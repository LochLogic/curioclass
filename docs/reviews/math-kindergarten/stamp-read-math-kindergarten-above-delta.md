STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: math-kindergarten layer-above notes from the unit reads
## Changed
1. s02 note (shorter path names day 27, a Fluency day, as the first structured 5-frame; days.csv gives day 26 no frame note). Verdict: real fault. The unit plan (s02.md:22) and frame (unit 2: 5-frame, then two 5-frames) teach the structure on day 26, with day 27 as rehearsal.
   - docs/courses/math-kindergarten/scope-and-sequence.md:135: "Day 26's first structured 5-frame and day 27's frame rehearsal stay; day 56's moved capacity lesson stays."
   - data/plans/math-kindergarten/days.csv day 26 (line 27), note now begins: "Base K.2.8. Teach the 5-frame structure and join two 5-frames as five and some more. Picture data ..."
   - Copy: docs/courses/math-kindergarten/s02.md:171 (Day list row 26), same note text.
2. s06 note (day 107 codes omit K.CC.B.4b, which its goal and exit s06-X107 assess). Verdict: real fault. K.CC.B.4b (count unchanged by arrangement) is the day's goal; it sits in mk-how-many (unit 2), so day 107 extends it to 20 without changing any progression row.
   - data/plans/math-kindergarten/days.csv day 107 (line 108), codes: "K.CC.A.3; K.CC.B.5; K.CC.B.4b"
   - Copy: docs/courses/math-kindergarten/s06.md:134 (Day list row 107), codes cell "K.CC.A.3; K.CC.B.5; K.CC.B.4b".
3. s08 note (unit 8 ledger omits the 4 x 5 counting-center minutes on days 137 to 140 that hear pending unit 7 E/F names). Verdict: real fault. days.csv funds those turns; they are geometry response, which the scope's own rule ("In units 4 and 8, keep geometry or measurement response outside major work") excludes. Chose the ledger fix over moving the turns (the turns serve unit 7 response; moving them is a larger change).
   - scope-and-sequence.md:30: "| Unit 8 (exclude day 151, then 3 × 30 counting minutes and 2 × 35 fluency-station minutes. Retain 62 nonmajor minutes) | 800 | 738 |"
   - scope-and-sequence.md:32: "| Total | 7174.25 | 6003.75 to 6155.75 |"
   - scope-and-sequence.md:34: "The reservation gives **6003.75 to 6155.75 major minutes out of 7174.25**, or **83.7 to 85.8 percent** rounded." (6003.75/7174.25 = 83.68; 6155.75/7174.25 = 85.80)
   - Copies of these figures: docs/courses/math-kindergarten/s08.md:29 Focus now "Reserve 62 nonmajor minutes: ten geometry-response minutes on each of days 135 and 136, two shape-retrieval minutes on day 135, twenty geometry minutes on day 142, and the five counting-center minutes on each of days 137 to 140 that hear pending unit 7 names. Major work receives 738 minutes, 92.3 percent." (replaces the 758 / 94.8 figure and the "scope's count does not deduct" sentence, which became untrue). docs/courses/math-kindergarten/s07.md:28: "(scope and sequence, 83.7 to 85.8 percent)".
## Not changed
- s01, s03, s04, s05, s07 reports: "For the layer above: none".
- Day 27's note still says "Join two 5-frames for counts 6 to 10; show five and some more." Left: read as rehearsal on a Fluency day; the reader asked only for the day 26 addition.
## For the owner
none
## For the layers below
- items.csv s06-X107 stays coded K.CC.B.4b (now matches day 107's codes; no change needed).
- Section/day pages for day 26 (u02-3) should state the 5-frame teaching (reader says u02-3 already does).
- From unit reads, not layer above: sources.csv s01-counting-progression page numbers; u01-1 day 1 hook cube count; u04-2 / s04-X68 "beans" wording; day 64 numeral cards; u05-3 day 100 die; u06-4 F4 case; u07-3 line 31 clay offer.
## Checks
- python -X utf8 scripts/frame.py check: math-kindergarten 0 failure(s); no frame failures anywhere.
- python -X utf8 scripts/sequence.py check math-kindergarten: 0 failure(s) (notes only, days 106 and 147, pre-existing).
- python -X utf8 scripts/unitplan.py check math-kindergarten: all PASS.
- python -X utf8 scripts/gate.py --course math-kindergarten: 0 failing finding(s), 8 new note line(s) (prose word counts, same as before edits), 0 new orphans, exit 0.
## Files changed
/home/user/curioclass/docs/courses/math-kindergarten/scope-and-sequence.md
/home/user/curioclass/data/plans/math-kindergarten/days.csv
/home/user/curioclass/docs/courses/math-kindergarten/s02.md
/home/user/curioclass/docs/courses/math-kindergarten/s06.md
/home/user/curioclass/docs/courses/math-kindergarten/s07.md
/home/user/curioclass/docs/courses/math-kindergarten/s08.md

<!-- read-hashes {"ss:math-kindergarten": {"docs/courses/math-kindergarten/scope-and-sequence.md": "8632cd55859f11a7", "data/plans/math-kindergarten/days.csv": "8247ee85081aab4b"}, "unit:math-kindergarten:1": {"docs/courses/math-kindergarten/s01.md": "552830edbf6bc1b3"}, "unit:math-kindergarten:2": {"docs/courses/math-kindergarten/s02.md": "afb842e31babe05a"}, "unit:math-kindergarten:3": {"docs/courses/math-kindergarten/s03.md": "cdff5c5fb5c16d85"}, "unit:math-kindergarten:4": {"docs/courses/math-kindergarten/s04.md": "c3770e7281fc3bc4"}, "unit:math-kindergarten:5": {"docs/courses/math-kindergarten/s05.md": "f0e3dadb6f007744"}, "unit:math-kindergarten:6": {"docs/courses/math-kindergarten/s06.md": "240f87bb5d926329"}, "unit:math-kindergarten:7": {"docs/courses/math-kindergarten/s07.md": "e713104a125b425a"}, "unit:math-kindergarten:8": {"docs/courses/math-kindergarten/s08.md": "df6ed63d877fbf4f"}} -->
