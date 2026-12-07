STATUS: PASS
RIPPLE: yes
# Delta fix and read: social-studies-grade-5 layer-above notes from the unit reads
## Changed
1. Note: days 13, 25, 42 and 58 list no D1 code, but each end-of-unit assessment tests D1.1 (day 42 also D1.2). Verdict: real fault. The frame (frame.md:126-129) marks D1 "Practiced" in units 1 to 4, the same status as D3.4 and D4.1, which these days already list. Neither the frame nor the scope says D1 is judged only on opening days. The scope rule (scope-and-sequence.md:15) says an assessment day lists every code it assesses and its goal asks about each part. The unit plans test the codes: s01.md:57 (Q7, D1.1), s02.md:56 (Q9, D1.1), s03.md:60-61 (Q9a D1.1, Q9b D1.2), s04.md:73 (Q7, D1.1). So I added the codes, a goal part for each, and the scope's matching lines.
   - data/plans/social-studies-grade-5/days.csv:14 (day 13), :26 (day 25), :59 (day 58): codes gain "D1.1.3-5" before "D3.4.3-5"; each goal ends "; why the unit question matters to others".
   - data/plans/social-studies-grade-5/days.csv:43 (day 42): codes gain "D1.1.3-5; D1.2.3-5" before "D3.4.3-5". The goal ends "; why the unit question matters to others and an idea in it read two ways". In shows, s03-Q9a and s03-Q9b moved off the sourcing phrase onto "why the unit question matters to others = s03-Q9a; an idea in it read two ways = s03-Q9b".
   - docs/courses/social-studies-grade-5/scope-and-sequence.md:38 "... the colonies, crops and labor from an unseen map, a claim, and why the unit question matters to others (D1.1). Respond: day 14."; :48 "...; a claim; and why the unit question matters to others (D1.1). Respond: day 26."; :57 "... women's roles, the Boston map and its people, and why the unit question matters to others and an idea in it read two ways (D1.1, D1.2). Respond: day 43."; :68 "... Shays' Rebellion, a claim, and why the unit question matters to others (D1.1). Respond: day 59."
   - Unit plan copies, word for word (the Day N goal line and the Day list row's goal and codes): s01.md:46 and :229, s02.md:42 and :220, s03.md:43 and :259, s04.md:58 and :247.
2. Note: day 43's note says "saving was practiced in grade 4". Verdict: real fault. The ss5-independence-war row says ss3-money-saving skips grade 4 "because grade 4 carries no money content", and the frame seam (frame.md:72) says the row is revisited across grade 4.
   - data/plans/social-studies-grade-5/days.csv:44 (day 43) note: "...unit 4's readiness check on grade 3 ss3-money-saving, money, prices and loans; grade 4 carries no money content, so money, prices, loans and interest are all diagnostic"
   - docs/courses/social-studies-grade-5/s03.md:260 (Day list row) and s04.md:41 (quoted note): same text, word for word.
## Not changed
none
## For the owner
none
## For the layers below
- docs/courses/social-studies-grade-5/u03-5.md:239 says "Saving was practiced in grade 4; do not claim it was dormant." This contradicts the progression row and the corrected day 43 note. It must be reversed: the whole row was dormant across grade 4.
- Section plans and day files for days 13, 25, 42 and 58 should name D1.1 (and D1.2 on day 42) as assessed codes on their importance items (s01 Q7, s02 Q9, s03 Q9a and Q9b, s04 Q7). The gate shows no new failure from the change.
## Checks
- python -X utf8 scripts/frame.py check: 0 failures for every course.
- python -X utf8 scripts/sequence.py check social-studies-grade-5: 0 failure(s).
- python -X utf8 scripts/unitplan.py check social-studies-grade-5: all PASS.
- python -X utf8 scripts/gate.py --course social-studies-grade-5: 0 failing finding(s), 4 new note lines (s01 to s04 prose word counts, notes), 0 new orphans, not blocking.
## Files changed
data/plans/social-studies-grade-5/days.csv
docs/courses/social-studies-grade-5/scope-and-sequence.md
docs/courses/social-studies-grade-5/s01.md
docs/courses/social-studies-grade-5/s02.md
docs/courses/social-studies-grade-5/s03.md
docs/courses/social-studies-grade-5/s04.md

<!-- read-kind delta -->
<!-- read-hashes {"ss:social-studies-grade-5": {"docs/courses/social-studies-grade-5/scope-and-sequence.md": "0f8391d7e0133b05", "data/plans/social-studies-grade-5/days.csv": "416e5e64a73b776b"}, "unit:social-studies-grade-5:1": {"docs/courses/social-studies-grade-5/s01.md": "fbd30f0d98fc503f"}, "unit:social-studies-grade-5:2": {"docs/courses/social-studies-grade-5/s02.md": "a5ce8b061aa95d19"}, "unit:social-studies-grade-5:3": {"docs/courses/social-studies-grade-5/s03.md": "ae9df4ddc2cfe628"}, "unit:social-studies-grade-5:4": {"docs/courses/social-studies-grade-5/s04.md": "eb3025c29a17a749"}} -->
