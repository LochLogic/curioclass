STATUS: PASS
RIPPLE: yes
# Delta fix and read: social-studies-grade-4 layer-above notes from the unit reads
## Changed
1. Note (second part): day 131's "one short prompt each" does not fit MA.4.T4a.3, which has three parts. Verdict: real fault. The scope's own rule (scope-and-sequence.md:16) says an assessment goal asks "a short prompt per part" of each code. The day 131 note says "every part of each listed code asked once", but then says the first-half codes come back "as one short prompt each". s06.md:83 already asks three prompts for MA.4.T4a.3 (F2, F2c, F2d). The scope line and the days.csv goal and note now follow the scope's rule.
   - docs/courses/social-studies-grade-4/scope-and-sequence.md:88: "the first-half codes as a short prompt per part,"
   - data/plans/social-studies-grade-4/days.csv:132 (day 131), goal: "End-of-unit assessment, from an unseen state map and sources: a short prompt per part on states and capitals, a span between labeled statehood events, statehood and a small drawn map; ..." (rest unchanged); note: "the first-half codes, assessed in depth on day 120, return as a short prompt per part;"; shows: "sources: a short prompt per part on states = s06-F1a ... s06-F1e".
   - docs/courses/social-studies-grade-4/s06.md:76, :77 and :313 (the Day 131 goal, its "Note (days.csv)" line and the Day list row): the same text, word for word.
## Not changed
- Note (first part): day 131 check_min should read "Locate and date 7" and "Collect and reflect 3", as s06.md was said to time them now. Verdict: not a fault in days.csv. I checked s06.md:244. It says "Days 120 and 131 each reserve 35 assessment minutes and 5 minutes to collect (days.csv)" and, on 131, "locate, date and statehood 5". That matches days.csv check_min (Orient 2; Locate and date 5; Map evidence 13; Inquiry and claim 9; Economics 3; Capital 3; Collect and reflect 5 = 40). The unit plan does not time these parts at 7 and 3. The only page that differs is the section plan u06-7.md (9 and 1, below).
## For the owner
none
## For the layers below
- docs/courses/social-studies-grade-4/u06-7.md:147 and :152 time day 131 at "9 min. Locate and date" and "1 min. Collect and reflect". days.csv and s06.md:244 give 5 and 5. The section plan should follow them, or its read should report the timing upward with evidence if 5 minutes cannot hold F1 and F2.
- The section plan and day 131 should ask F1 and F2 as one short prompt per part of each first-half code (MA.4.T4a.3: F2, F2c, F2d), as s06.md already sets out.
- data/plans/social-studies-grade-4/source-map.csv:29 holds an older copy of the day 131 goal ("one short prompt each ... an admission span"), already out of step before this fix. Its owner should refresh it.
## Checks
- python -X utf8 scripts/frame.py check: 0 failures for every course.
- python -X utf8 scripts/sequence.py check social-studies-grade-4: 0 failure(s).
- python -X utf8 scripts/unitplan.py check social-studies-grade-4: all PASS.
- python -X utf8 scripts/gate.py --course social-studies-grade-4: 0 failing finding(s), 1 new note line (s06.md prose word count, a note), 0 new orphans, not blocking.
## Files changed
data/plans/social-studies-grade-4/days.csv
docs/courses/social-studies-grade-4/scope-and-sequence.md
docs/courses/social-studies-grade-4/s06.md

<!-- read-kind delta -->
<!-- read-hashes {"ss:social-studies-grade-4": {"docs/courses/social-studies-grade-4/scope-and-sequence.md": "8131bc8b65296b6f", "data/plans/social-studies-grade-4/days.csv": "5849e55a03fefe56"}, "unit:social-studies-grade-4:6": {"docs/courses/social-studies-grade-4/s06.md": "50bc207faf749fa2"}} -->
