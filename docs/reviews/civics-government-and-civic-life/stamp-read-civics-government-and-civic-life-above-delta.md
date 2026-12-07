STATUS: PASS
RIPPLE: yes
# Delta fix and read: civics-government-and-civic-life layer-above notes from the unit reads
## Changed
1. Note: days.csv day 46 contradicts itself (goal counts day 35's and day 37's work; note says days 35, 37 and 41 are practice only; UNIT-PLAN.md never scores work from the day a topic is first taught). Verdict: real fault, confirmed in days.csv, the scope and s03.md.
   - data/plans/civics-government-and-civic-life/days.csv:47 (day 46, goal): "(day 35's work counts)" now reads "two governing documents compared on unseen cards"; "(day 37's trace counts)" now reads "a bill's path on an unseen case and the executive's build". The note column is unchanged.
   - docs/courses/civics-government-and-civic-life/scope-and-sequence.md:37 (unit 3 assessment bullet): same two replacements: "two governing documents compared on unseen cards", "a bill's path on an unseen case and the executive's build".
   - docs/courses/civics-government-and-civic-life/s03.md:46 (the quoted day 46 goal) and s03.md:174 (Day list row 46): the same words, copied from days.csv word for word. Nothing else in s03.md changed.
## Not changed
none
## For the owner
none
## For the layers below
- Day 46's day files and its section plan (unit 3), when written, must score the comparison and the bill's path from unseen cards and an unseen case, not from days 35 and 37. No file below the unit plans quotes the old words today (searched courses/civics-government-and-civic-life/).
## Checks
- python -X utf8 scripts/frame.py check: frame civics-government-and-civic-life: 0 failure(s)
- python -X utf8 scripts/sequence.py check civics-government-and-civic-life: 0 failure(s)
- python -X utf8 scripts/unitplan.py check civics-government-and-civic-life: PASS, s01.md to s10.md
- python -X utf8 scripts/gate.py --course civics-government-and-civic-life: 0 failing line(s); against its baseline 0 failing findings, 0 new note lines, 0 new orphans, not blocking
## Files changed
data/plans/civics-government-and-civic-life/days.csv
docs/courses/civics-government-and-civic-life/scope-and-sequence.md
docs/courses/civics-government-and-civic-life/s03.md

<!-- read-kind delta -->
<!-- read-hashes {"ss:civics-government-and-civic-life": {"docs/courses/civics-government-and-civic-life/scope-and-sequence.md": "ad084bfb731f459a", "data/plans/civics-government-and-civic-life/days.csv": "57a3f43ec87b8362"}, "unit:civics-government-and-civic-life:3": {"docs/courses/civics-government-and-civic-life/s03.md": "51e9704ccc753618"}} -->
