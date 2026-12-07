STATUS: PASS
RIPPLE: yes
# Delta fix and read: science-grade-6 layer-above notes from the unit reads
## Changed
1. s01 note, day 14 supplies. Real fault: the frame (frame.md:144) and the s6-light-paths row need a flat air-water boundary, and a round cup is not flat. data/plans/science-grade-6/days.csv day 14 supplies now: "flat-sided clear plastic box (household stand-in); water; battery flashlight; white card". No unit plan copies this field.
2. s02 note, day 32 light source. Real fault: a battery lamp gives too little absorbed energy for a clear temperature difference in 100 milliliters within a class period. days.csv day 32 supplies now: "plastic cups (household stand-in); dark and reflective paper covers; battery lamp or a sunny window (never look at the sun); water; digital kitchen thermometers; timer". The safety cell said "battery lamp only", which would contradict the new option, so it now reads: "light: battery lamp or a sunny window only, never look at the sun, and lamp beam below eye level; water: spills wiped at once and kept away from lamp contacts; designs: no glass". No unit plan copies these fields. (Source to check, from the reader: the base lesson 8 light source.)
3. s01 note, source-map.csv OSE 6.1 L1 minutes. source-map.csv is part of the scope layer: PRODUCTION-PATH.md:160 says it comes with the scope and sequence, and scripts/sequence.py gates it. Real fault: L1 booked d2 25 and d3 50 source minutes, which leaves no room for the day 1 readiness or the day 3 repair. Unit 1 source minutes then summed to 760, against s01's 740. data/plans/science-grade-6/source-map.csv line 2 (OSE 6.1 L1) now: "d1: 25 minutes, d2: 15 minutes, d3: 40 minutes, d4: 50 minutes". Line 88 (ours, Safety and boundary bending) now adds: "10 minutes readiness on day 1, 10 minutes readiness repair on day 3." Unit 1 source minutes are now 740, which matches s01.md:135.
## Not changed
none.
## For the owner
none
## For the layers below
- If a day 32 page or section plan names only the battery lamp, it may add the sunny-window option and its never-look-at-the-sun control (optional; the gate does not require it).
## Checks
- python -X utf8 scripts/frame.py check: science-grade-6 0 failures (exit 0).
- python -X utf8 scripts/sequence.py check science-grade-6: 0 failures.
- python -X utf8 scripts/unitplan.py check science-grade-6: all PASS (exit 0).
- python -X utf8 scripts/gate.py --course science-grade-6: 0 failing findings, 0 new note lines, 0 new orphans, not blocking.
## Files changed
data/plans/science-grade-6/days.csv
data/plans/science-grade-6/source-map.csv

<!-- read-kind delta -->
<!-- read-hashes {"ss:science-grade-6": {"docs/courses/science-grade-6/scope-and-sequence.md": "7ce40853099d830a", "data/plans/science-grade-6/days.csv": "174b3df9f56ec8ff"}} -->
