STATUS: PASS
RIPPLE: yes
# Delta fix and read: social-studies-grade-2 layer-above notes from the unit reads
## Changed
1. Note: days.csv day 65 calls the Ellis Island memories "public-domain", which is unproven. Verdict: real fault. The frame (frame.md:34-38) asks for open and public-domain sources, each with its rights line; s05.md:163 already says hosting does not prove public domain and asks for interview permissions to be checked. The goal claimed a status that nobody has confirmed.
   - data/plans/social-studies-grade-2/days.csv:66 (day 65), goal: "Ellis Island: what newcomers long ago said about arriving, from recorded memories (rights confirmed before printing); dates of moves on a timeline"; shows: "from public-domain memories = s05-X65" became "from recorded memories = s05-X65".
   - docs/courses/social-studies-grade-2/s05.md:190 (Day list copy): same goal text, word for word.
2. Note: frame unit 7 and scope unit 7 say "at least two from each inhabited continent", but the continent of Australia holds one country. Verdict: real fault. The frame and scope both fixed; s07.md:140 and :149 already group Australia with the wider Oceania region.
   - docs/courses/social-studies-grade-2/frame.md:149 (unit 7 row): "(at least two from each inhabited continent, counting Australia with the wider Oceania region; Ghana, Canada and Mexico left off)"
   - docs/courses/social-studies-grade-2/scope-and-sequence.md:190-191 (unit 7, topics taught in full): "(at least two from each inhabited continent, counting Australia with the wider Oceania region; not Ghana, Canada or Mexico)"
## Not changed
- frame.md:36 still lists "Ellis Island and Angel Island records and memories in the public domain" as a kind of source. That is a rule for choosing sources, not a claim about any one source, so it stands.
- The progression row ss2-country-report puts no number on the menu, so it needs no change.
## For the owner
none
## For the layers below
- The section plan for 5.3 and the day 65 file should check that their goal and credit wording claims no more than "recorded memories, rights confirmed before printing" (the gate found no copy of the old phrase below the unit plans).
## Checks
- python -X utf8 scripts/frame.py check: 0 failures for every course.
- python -X utf8 scripts/sequence.py check social-studies-grade-2: 0 failure(s).
- python -X utf8 scripts/unitplan.py check social-studies-grade-2: all PASS.
- python -X utf8 scripts/gate.py --course social-studies-grade-2: 0 failing finding(s), 1 new note line (s05.md prose word count, a note), 0 new orphans, not blocking.
## Files changed
data/plans/social-studies-grade-2/days.csv
docs/courses/social-studies-grade-2/frame.md
docs/courses/social-studies-grade-2/scope-and-sequence.md
docs/courses/social-studies-grade-2/s05.md

<!-- read-kind delta -->
<!-- read-hashes {"frame:social-studies-grade-2": {"docs/courses/social-studies-grade-2/frame.md": "d8d71f93688ff399"}, "ss:social-studies-grade-2": {"docs/courses/social-studies-grade-2/scope-and-sequence.md": "cf2a4e9d7e6a388a", "data/plans/social-studies-grade-2/days.csv": "27836400d2de83ad"}, "unit:social-studies-grade-2:5": {"docs/courses/social-studies-grade-2/s05.md": "b44d696fb946f93e"}} -->
