STATUS: PASS
<!-- read-kind delta -->
RIPPLE: none
# Delta fix and read: english-language-arts-grade-5 layer-above notes from the unit reads
## Changed
none
## Not changed
- Optional: W.5.6 on day 28 (s01 report). Not a fault: the frame (line 172) says W.5.6 "begins" in unit 1 with the typed revision and continues in unit 2, where days 73, 75 and 78 to 80 code it; sequence.py passes. Day 28 is a `mid` assessment day, and adding W.5.6 was tried: unitplan.py then fails (s01.md:184, "assessment day 28: no item for W.5.6"), so it would need a new unit plan item, not a copy. Reverted.
- s02, s03, s04 reports: "For the layer above: none".
## For the owner
- none
## For the layers below
- If W.5.6 should be scored in unit 1, s01.md needs a day 28 W.5.6 item before days.csv day 28 can carry the code.
## Checks
- frame.py check: english-language-arts-grade-5 0 failures.
- sequence.py check english-language-arts-grade-5: 0 failures.
- unitplan.py check english-language-arts-grade-5: all PASS.
- gate.py --course english-language-arts-grade-5: 0 failing findings, 4 new note lines (unit prose word counts, present before this job), 0 new orphans.
## Files changed
none

<!-- read-hashes {"unit:english-language-arts-grade-5:1": {"docs/courses/english-language-arts-grade-5/s01.md": "4e453ece55ef4dc5"}, "unit:english-language-arts-grade-5:2": {"docs/courses/english-language-arts-grade-5/s02.md": "48f93e03f5400b7f"}, "unit:english-language-arts-grade-5:3": {"docs/courses/english-language-arts-grade-5/s03.md": "396678192d78082c"}, "unit:english-language-arts-grade-5:4": {"docs/courses/english-language-arts-grade-5/s04.md": "6fdd795836497167"}} -->
