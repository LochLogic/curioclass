STATUS: PASS
RIPPLE: yes
# Delta fix and read: world-history-i layer-above notes from the unit reads
## Changed
1. Note: day 136's goal and the scope's unit 9 say "day 135's report scored", but day 135's and day 136's notes say R135 is practice and a short report on an unseen account is scored on day 136. Verdict: real fault (goal and scope contradict the days.csv notes and docs/courses/UNIT-PLAN.md's rule that first-taught work is practice, never a scored part). The frame says nothing about day 135, so it stands.
   - data/plans/world-history-i/days.csv:137 (day 136 goal): "... (T5.4, D2.Geo.2), with a short report on an unseen first-hand account sourced and scored (day 135's report is practice)"
   - docs/courses/world-history-i/scope-and-sequence.md:127: "- End-of-unit assessment, day 136: Dutch trade and its support for art and science, the method, instruments, theory, two figures and the ships, and the 1600s empire map, with a short report on an unseen first-hand account sourced and scored (day 135's report is practice). Respond day 137."
   - docs/courses/world-history-i/s09.md:69 and :202: copies of the day 136 goal, updated word for word.
2. Note: day 87's and day 123's notes give the timeline update no minutes. Verdict: real fault (the minutes listed fill the day; s06.md and s08.md made the update a home task). Fix: the notes now say so, with no change to the minutes.
   - data/plans/world-history-i/days.csv:88 (day 87 note): "parallel timeline updated as a home task; source comparison ten, claim twenty, written feedback five, revision ten, fresh exit five; score only revised claim"
   - data/plans/world-history-i/days.csv:124 (day 123 note): "parallel timeline updated as a home task; read table feedback five, revise ten, claim thirty, fresh exit five"
   - docs/courses/world-history-i/s06.md:210 and docs/courses/world-history-i/s08.md:230: the Day list copies of those notes, updated word for word.
## Not changed
none
## For the owner
none
## For the layers below
- The section plans for 6.4 (day 87), 8.4 (day 123) and 9.3 (day 136) and those days, once written, follow the new text. No section plan or day file exists for them today (only u03-4.md), and the gate shows no new failing line.
## Checks
- `python -X utf8 scripts/frame.py check`: world-history-i 0 failure(s)
- `python -X utf8 scripts/sequence.py check world-history-i`: 0 failure(s)
- `python -X utf8 scripts/unitplan.py check world-history-i`: every unit plan PASS, 0 FAIL lines
- `python -X utf8 scripts/gate.py --course world-history-i`: 0 failing finding(s), 0 new note line(s), 0 new orphan(s) against the stored baseline, not blocking
## Files changed
data/plans/world-history-i/days.csv
docs/courses/world-history-i/scope-and-sequence.md
docs/courses/world-history-i/s06.md
docs/courses/world-history-i/s08.md
docs/courses/world-history-i/s09.md

<!-- read-kind delta -->
<!-- read-hashes {"ss:world-history-i": {"docs/courses/world-history-i/scope-and-sequence.md": "f26e2b5fd6cdb47f", "data/plans/world-history-i/days.csv": "005ad00b1574163d"}, "unit:world-history-i:6": {"docs/courses/world-history-i/s06.md": "95bda47f471ea33c"}, "unit:world-history-i:8": {"docs/courses/world-history-i/s08.md": "7f9e1ecee45decf2"}, "unit:world-history-i:9": {"docs/courses/world-history-i/s09.md": "1239a050c4840aa9"}} -->
