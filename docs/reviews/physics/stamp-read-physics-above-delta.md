STATUS: PASS
RIPPLE: yes
# Delta fix and read: physics layer-above notes from the unit reads
## Changed
1. s07 note: "ionisation" in days.csv notes for days 99, 100, 102 and 105. Real fault (US spelling). data/plans/physics/days.csv:100, 101, 103, 106 now "...without claiming that all ultraviolet acts by ionization." (day 105 continues "HS-PS4-3: judge claims/..."). Not present in frame or scope. Copies updated: docs/courses/physics/s07.md:184, 185, 187, 190.
2. s02 note: progression row phys-collision-safety-design NOTES said s8-collision-forces gets a readiness check at first use; the frame (frame.md:44) says "checked earlier this year (unit 1): retrieval", which is true (frame.md:42: unit 1, phys-momentum-conservation, gives the readiness check). Real fault in the row's notes. data/progressions/science.csv:182, notes only: the sentence "Handoff kind: from s8-collision-forces (grade 8) returns idle two or more grades (last used in grade 8): the course's first unit that uses it opens with a readiness check, and students who miss it get a one-lesson reteach of s8-collision-forces." now reads "Handoff kind: from s8-collision-forces (grade 8), checked earlier this year in Physics unit 1: retrieval." What the row requires (standard, assumes, models, words, practices) is unchanged. Edited as a single in-place byte replacement inside row 182; every other byte of the file is unchanged.
3. Other UK spellings in the scope and days.csv, spelling only (AGENTS.md: fix other UK spellings when a page is next edited):
   - "prioritised" to "prioritized": scope-and-sequence.md:70; days.csv:26 (day 25 goal) "Judge the prototype against prioritized criteria and identify an unintended effect.". Copy: s02.md:193.
   - "prioritisation" to "prioritization": scope-and-sequence.md:158.
   - "fibre" to "fiber": scope-and-sequence.md:102 "fiber communication".
   - "ageing" to "aging": scope-and-sequence.md:118; days.csv:118 (day 117, two places) "ageing stars" to "aging stars". Copy: s08.md:196.
   - "synthesise" to "synthesize": scope-and-sequence.md:126.
   - "cancelling" to "canceling": days.csv:96 (day 95) "waves reinforcing or canceling and passing onward unchanged". Copy: s07.md:180.
## Not changed
- "catalogue id" (frame.md:3): fixed project term matched by scripts; not prose.
- "analogue" (scope-and-sequence.md:124, 126, 172; days.csv days 132, 133, 137, 143): an accepted US variant for the noun; changing it would ripple widely for no meaning change.
- "cancellation" (scope:167) and "analyses" (day 14 goal, plural noun) are US spellings.
- Unit plan prose that is not a copy of a changed layer-above line keeps its UK words (brief: copies only): s02.md:83, 131 "prioritised"; s05.md:55, 67 "synthesise"; s06.md:24, 172 "fibre"; s07.md:72, 107, 135, 136 "ionisation", s07.md:88, 114 "cancelling"; s08.md:86, 88, 90, 177 "ageing" (answer keys and prose, not Day list copies); s09.md:79 "stabilising". A later unit-plan touch should fix them.
## For the owner
none
## For the layers below
none (no day file or section plan failed the gate). From the s07 read, unchanged by this job: day 98's two-minute DNA prompt and day 104's minute split must be honored in the 7.2 and 7.3 section plans when written.
## Checks
- python -X utf8 scripts/frame.py check: physics 0 failures (all frames 0 failures).
- python -X utf8 scripts/sequence.py check physics: 0 failures.
- python -X utf8 scripts/unitplan.py check physics: PASS for all 10 unit plans.
- python -X utf8 scripts/gate.py --course physics: 0 failing lines; against baseline 0 failing findings, 0 new note lines, 0 new orphans, not blocking (index-reports and plan-links exit non-zero as in the baseline).
## Files changed
data/progressions/science.csv
docs/courses/physics/scope-and-sequence.md
data/plans/physics/days.csv
docs/courses/physics/s02.md
docs/courses/physics/s07.md
docs/courses/physics/s08.md

<!-- read-kind delta -->
<!-- read-hashes {"ss:physics": {"docs/courses/physics/scope-and-sequence.md": "2902205a7994e2e3", "data/plans/physics/days.csv": "7e1207b6ff84cc6c"}, "unit:physics:2": {"docs/courses/physics/s02.md": "cea4863a14b94d9d"}, "unit:physics:7": {"docs/courses/physics/s07.md": "4ab48e4e0d2a7ddc"}, "unit:physics:8": {"docs/courses/physics/s08.md": "a98e289acee75937"}, "prog:science:11": {"data/progressions/science.csv#11": "d3b17b76988e2265"}} -->
