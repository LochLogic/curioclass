STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: geometry layer-above notes from the unit reads
## Changed
1. s04: the days.csv day 69 goal spelled "memorising" (UK). Real fault against the US spelling rule. The reader filed it under layers below, but days.csv is this layer, and the only copy is the s04 Day list. data/plans/geometry/days.csv:70 now reads "Derive exact side ratios for a half-square triangle rather than memorizing a diagram." The copy at docs/courses/geometry/s04.md:145 was changed word for word.
## Not changed
- s06 optional (day 124 focus allocation "10 of 15, excluding 35"): days.csv day 124 is internally consistent ("30 minutes for the retained model, with 20 minutes for teaching and reflection"; 15 of 20, exclude 30). The 5 E6 revision minutes are a unit plan choice that s06 states openly, and the HS rubric sanctions it. Changing days.csv to match a lower layer is not clearly right, so it was left.
- s01 to s03, s05, s07 and s08 reports: "For the layer above: none." The s01 tooling remark (the unitplan.py docstring) is outside these files.
## For the owner
none
## For the layers below
none
## Checks
- python -X utf8 scripts/frame.py check: frame geometry 0 failure(s)
- python -X utf8 scripts/sequence.py check geometry: 0 failure(s)
- python -X utf8 scripts/unitplan.py check geometry: no FAIL lines
- python -X utf8 scripts/gate.py --course geometry: 0 failing finding(s), 0 new note line(s), 0 new orphan(s), not blocking (the 2 baseline "centre" lint lines in s01/s03 remain)
## Files changed
data/plans/geometry/days.csv
docs/courses/geometry/s04.md

<!-- read-hashes {"ss:geometry": {"docs/courses/geometry/scope-and-sequence.md": "60597da9a890ba26", "data/plans/geometry/days.csv": "57bc394f3d484faf"}, "unit:geometry:1": {"docs/courses/geometry/s01.md": "129156c5646f2d6c"}, "unit:geometry:2": {"docs/courses/geometry/s02.md": "e096a28159e85321"}, "unit:geometry:4": {"docs/courses/geometry/s04.md": "7cc63b59c602a5d4"}, "unit:geometry:6": {"docs/courses/geometry/s06.md": "57f628c7f17daa6a"}, "unit:geometry:7": {"docs/courses/geometry/s07.md": "8e44a679dff52e57"}} -->
