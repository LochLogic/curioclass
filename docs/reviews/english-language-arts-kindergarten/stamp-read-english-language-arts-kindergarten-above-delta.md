STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: english-language-arts-kindergarten layer-above notes from the unit reads
## Changed
1. s01 note: day 32 scores the C4 cycle-4 components L.K.1a, RF.K.3a and L.K.2c (s01.md C4 row), and its note keeps the cycle-4 check on day 32 and retains the days 28 to 31 m/r observations, but `codes` omitted them. Real fault (the note says the codes cell names observed or explicitly retained evidence; frame unit 1 owns all three). data/plans/english-language-arts-kindergarten/days.csv:33 `codes` now "L.K.5; L.K.5a; L.K.5b; L.K.5c; L.K.5d; L.K.6; RL.K.10; RI.K.10; RF.K.3c; RF.K.2c; RF.K.1d; L.K.1a; RF.K.3a; L.K.2c". Copied to the s01.md Day list row (docs/courses/english-language-arts-kindergarten/s01.md:350); that copy was also missing RF.K.2c and RF.K.1d, so the whole cell now matches the row.
2. s02 note: day 73 hears the second half's L.K.4a and RL.K.4 evidence (The Picnic Plan p. 3 "dropped"), which its note sends there, but `codes` omitted them. Real fault (frame unit 2 owns both). days.csv:74 `codes` now "RI.K.4; L.K.4b; L.K.4; W.K.5; RF.K.2d; RF.K.2e; L.K.1f; RL.K.4; L.K.4a". Copied to s02.md:409.
3. s04 note: day 143 scores T1 (RL.K.1, RI.K.1, SL.K.2, SL.K.3) inside D1; check_min already names "Observation windows D1 and T1 30" and the shows column names the T143 items. Real fault. days.csv:144 `codes` now "SL.K.1; SL.K.1a; SL.K.1b; RL.K.1; RI.K.1; SL.K.2; SL.K.3". Copied to s04.md:417.
4. s04 note: day 150 scores T2 (RL.K.3, RL.K.7, RL.K.10) inside C3. Real fault. days.csv:151 `codes` now "RL.K.9; RF.K.3b; RF.K.3c; RF.K.3d; RF.K.4; RL.K.3; RL.K.7; RL.K.10". Copied to s04.md:424.
5. s04 note: day 152 scores T3 (RI.K.2, RI.K.3, RI.K.7, RI.K.10) inside C5; check_min names "Observation windows C5 and T3 30". Real fault. days.csv:153 `codes` now "RI.K.8; RI.K.2; RI.K.3; RI.K.7; RI.K.10". Copied to s04.md:426.
The unit 4 codes in 3 to 5 are review of rows owned by units 1 and 2 on new texts, which frame.md line 11 allows ("after it, the skill comes back as review on new texts"); day 143 and 150 rows already carried such review codes. The scope names no codes per day for 32, 73, 143, 150 or 152 (its prose names the tasks, which still hold), so no scope line changed.
## Not changed
- s01 note: gk-u1-folio-a is 26 words, not 28. Neither frame, scope nor days.csv quotes its length; the fault is in ela-texts.csv and the manuscript (below).
- s03: no layer-above note.
## For the owner
none (the s04 reader's alternative, dropping T1 to T3 instead of sampling them, is open to the owner, but the codes now match what the plan scores).
## For the layers below
- data/plans/ela-texts.csv gk-u1-folio-a: `length` "28 words" to "26 words" and `measure` "28 words; ..." to "26 words; ..."; courses/english-language-arts-kindergarten/texts/gk-u1-folio-a.md "word count: 28" and "Measure: 28 words" to 26.
- Section plans and day files for days 32, 73, 143, 150 and 152: check that they name the added codes where they list codes (the gate shows no new failure). No day of this course has a signed-off mark (no day-marks.csv; versions read "draft 1"), so no ripple restamp was needed and no ripple log was written.
- Other "layers below" items in the unit reports (gk-u2-01 Rainbows color order, s03 items for days 112 to 114 and 118, s04 items F129/F150 windows) stand as the readers wrote them.
## Checks
- python -X utf8 scripts/frame.py check: english-language-arts-kindergarten 0 failure(s); exit 0.
- python -X utf8 scripts/sequence.py check english-language-arts-kindergarten: 0 failure(s).
- python -X utf8 scripts/unitplan.py check english-language-arts-kindergarten: all PASS, exit 0.
- python -X utf8 scripts/gate.py --course english-language-arts-kindergarten: 0 failing finding(s), 4 new note lines (prose word counts), 0 new orphans, not blocking.
## Files changed
data/plans/english-language-arts-kindergarten/days.csv
docs/courses/english-language-arts-kindergarten/s01.md
docs/courses/english-language-arts-kindergarten/s02.md
docs/courses/english-language-arts-kindergarten/s04.md

<!-- read-hashes {"ss:english-language-arts-kindergarten": {"docs/courses/english-language-arts-kindergarten/scope-and-sequence.md": "e30a3d9760580574", "data/plans/english-language-arts-kindergarten/days.csv": "1274a779c6aa9ec8"}, "unit:english-language-arts-kindergarten:1": {"docs/courses/english-language-arts-kindergarten/s01.md": "7b3f50b9b0fae88b"}, "unit:english-language-arts-kindergarten:2": {"docs/courses/english-language-arts-kindergarten/s02.md": "d6aca52db83ab917"}, "unit:english-language-arts-kindergarten:3": {"docs/courses/english-language-arts-kindergarten/s03.md": "d506f21d9a1faaca"}, "unit:english-language-arts-kindergarten:4": {"docs/courses/english-language-arts-kindergarten/s04.md": "5b839e61c293753f"}} -->
