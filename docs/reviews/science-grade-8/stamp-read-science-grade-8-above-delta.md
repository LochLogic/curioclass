STATUS: PASS
RIPPLE: yes
# Delta fix and read: science-grade-8 layer-above notes from the unit reads
## Changed
1. The scope calls day 121's last ten minutes "response" (scope-and-sequence.md:63, "40 assessment minutes and ten response minutes"), but the days.csv note says "collection 10 min". Verdict: real fault. The frame (frame.md:11) books these consolidations as "assessment/response", and every other mid-unit day in days.csv (17, 66, 97, 143) says "response 10 min". data/plans/science-grade-8/days.csv:122 (note), now: "Mid-unit assessment 40 min and response 10 min at the base lesson 10 transfer point." Copy updated word for word in docs/courses/science-grade-8/s05.md:218 (Day list).
## Not changed
none
## For the owner
none
## For the layers below
none. No u05 section plans or day pages exist.
## Checks
- frame.py check: science-grade-8 0 failures.
- sequence.py check science-grade-8: 0 failures.
- unitplan.py check science-grade-8: all PASS.
- gate.py --course science-grade-8: 0 failing findings, 0 new note lines, 0 new orphans against baseline, not blocking. The 2 existing lint "UK spelling" lines were already in the baseline.
## Files changed
data/plans/science-grade-8/days.csv
docs/courses/science-grade-8/s05.md

<!-- read-kind delta -->
<!-- read-hashes {"ss:science-grade-8": {"docs/courses/science-grade-8/scope-and-sequence.md": "1e5c35cb43075399", "data/plans/science-grade-8/days.csv": "b39b52e110e67e9a"}, "unit:science-grade-8:5": {"docs/courses/science-grade-8/s05.md": "2b1c76137e98ef0b"}} -->
