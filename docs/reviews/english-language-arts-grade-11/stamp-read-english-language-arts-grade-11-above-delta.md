STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: english-language-arts-grade-11 layer-above notes from the unit reads
## Changed
1. "The War Prayer" date (s09 note). Real fault: first printed 1923 (Europe and Elsewhere); ela-texts.csv already records it.
   - frame.md:10 "'The War Prayer', written 1905, first printed 1923;"
   - frame.md:130 (Units table, unit 9) "'The War Prayer' (written 1905, first printed 1923)". Still US public domain; the "as recent as the license allows" point holds.
2. Math lean day (s07, s08 notes). Real fault: frame put the table-reading prompt after the day 131 hook; scope and days.csv day 130 hold the five-minute retrieval. frame.md:167 now "on day 130, the unit 7 respond day, use five minutes of existing retrieval time for a brief, unmarked prompt on choosing the reference group in a practice frequency table. Reuse the response on day 133 ..."
3. days.csv day 131 note (s08 note). Real fault: said day 131 "starts chapter IV" while the same note makes IV's first 1,200 words home reading. Now "Day 131 reads chapter IX; the first 1,200 words of IV are home reading after day 131; finish chapter IV day 132." Copied into s08.md:148 (Day list).
4. Optional, days.csv day 14 check_min (s01 note). Real: 8 minutes for the 1,281-word Oval Portrait is about 160 words a minute against DEFAULTS' 120. Now "reading 10; A1 to A8 40". Copies in s01.md:65 "A1, 10 minutes after ten minutes reading the whole cold Poe story" and s01.md:93 "Day 14 totals 50 minutes: reading 10; A1 to A8, including the log attachment, 40." (A1 to A8 plus log now sum to 40.)
## Not changed
- s02 to s06: "For the layer above: none".
## For the owner
none
## For the layers below
- Section 1.3 and the day 14 plan: 10 reading minutes, A1 at 10 minutes.
- Unit 8 section plans: day 131 reads chapter IX only; IV's first 1,200 words are home reading.
- Unit 7/8 section plans: the table-reading prompt sits on day 130.
## Checks
- frame.py check: english-language-arts-grade-11 0 failures.
- sequence.py check english-language-arts-grade-11: 0 failures (one existing note, day 11).
- unitplan.py check english-language-arts-grade-11: s01 to s09 PASS.
- gate.py --course english-language-arts-grade-11: 0 failing findings, 0 new orphans, not blocking; 1 new note line ("unit 1: 8050 words of prose outside the generated tables", s01.md), present before these edits. No signed-off day covers days 14, 130 or 131 (only u01-1 exists), so no ripple.
## Files changed
docs/courses/english-language-arts-grade-11/frame.md
data/plans/english-language-arts-grade-11/days.csv
docs/courses/english-language-arts-grade-11/s01.md
docs/courses/english-language-arts-grade-11/s08.md

<!-- read-hashes {"frame:english-language-arts-grade-11": {"docs/courses/english-language-arts-grade-11/frame.md": "6b75f2e9eeeb1b6d"}, "ss:english-language-arts-grade-11": {"docs/courses/english-language-arts-grade-11/scope-and-sequence.md": "90c082518c4dc568", "data/plans/english-language-arts-grade-11/days.csv": "bae3a0200cd6788c"}, "unit:english-language-arts-grade-11:1": {"docs/courses/english-language-arts-grade-11/s01.md": "0710297bedaf7524"}, "unit:english-language-arts-grade-11:2": {"docs/courses/english-language-arts-grade-11/s02.md": "9cc34050d8f89333"}, "unit:english-language-arts-grade-11:3": {"docs/courses/english-language-arts-grade-11/s03.md": "71d10daceeae700f"}, "unit:english-language-arts-grade-11:4": {"docs/courses/english-language-arts-grade-11/s04.md": "e7386cb2b4a2380d"}, "unit:english-language-arts-grade-11:5": {"docs/courses/english-language-arts-grade-11/s05.md": "1bb221865204dfae"}, "unit:english-language-arts-grade-11:6": {"docs/courses/english-language-arts-grade-11/s06.md": "cda589e8b77a2110"}, "unit:english-language-arts-grade-11:7": {"docs/courses/english-language-arts-grade-11/s07.md": "4e990068d2293061"}, "unit:english-language-arts-grade-11:8": {"docs/courses/english-language-arts-grade-11/s08.md": "32c65ff42bb30ca6"}, "unit:english-language-arts-grade-11:9": {"docs/courses/english-language-arts-grade-11/s09.md": "a48388b1e5d202d0"}} -->
