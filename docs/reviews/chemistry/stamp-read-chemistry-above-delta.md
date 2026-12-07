STATUS: PASS
RIPPLE: yes
# Delta fix and read: chemistry layer-above notes from the unit reads
## Changed
1. s05 note: "crystallising" in days.csv day 62. Real fault (US spelling). data/plans/chemistry/days.csv:63 (day 62 notes) now "Attractions change in dissolving or crystallizing, distinct from reaction proficiency evidence; WHST.9-10.2." Copy updated: docs/courses/chemistry/s05.md:165.
2. s06 note: "fertiliser" in the frame and days.csv. Real fault (US spelling). docs/courses/chemistry/frame.md:121 (unit 6 row, three places) now "a factory making fertilizer from air", "against the fertilizer process data", "The fertilizer process is by provided data"; docs/courses/chemistry/scope-and-sequence.md:152 "Supplied fertilizer data support"; days.csv:83 (day 82) "Fertilizer by data and simulation only, ..."; days.csv:85 (day 84 goal) "Refine a fertilizer-system design with ranked yield, energy, cost and safety criteria."; days.csv:86 (day 85) "Consensus model answers fizzing and fertilizer questions, ...". Copies updated: s06.md:142, 144, 145.
3. Other UK spellings in the frame, scope and days.csv (brief: "any other"), spelling only:
   - "prioritised" to "prioritized": frame.md:33, 37.
   - "vapour" to "vapor": frame.md:117; scope-and-sequence.md:120; days.csv:21 (day 20) "not a vapor-pressure measurement"; days.csv:23 (day 22) "supplied boiling, melting and vapor-pressure evidence". Copies: s02.md:177, 179.
   - "stabilise or destabilise" to "stabilize or destabilize": frame.md:124 (the NGSS crosscutting element, which NGSS itself spells with z).
   - "stabilising"/"destabilising" to "stabilizing"/"destabilizing": scope-and-sequence.md:180; days.csv:124 (day 123), 130 (day 129), 157 (day 156, "stabilizing or amplifying feedback"). Copies: s09.md:178, 184.
   - "emphasised" to "emphasized": frame.md:126.
   - "memorised" to "memorized": days.csv:8 (day 7) "Mechanism in the model, not memorized labels." Copy: s01.md:141.
   - "cancelling" to "canceling": frame.md:151 "teaches unit canceling"; scope-and-sequence.md:66 "worked unit-canceling bridge"; days.csv:47 (day 46) "teach unit canceling in a worked conversion"; days.csv:92 (day 91) "Teach a unit-canceling worked example." Copies: s04.md:144, s07.md:140.
## Not changed
- "catalogue id" (frame.md:3): a fixed project term that frame.py and front_office_docs.py match; not prose.
- "tonne" and "gigatonnes" (frame.md:123, 153, 154; days.csv days 132, 149): the metric unit name, standard in US science writing; not a UK variant of a US word.
- Unit plan prose that is not a copy of a changed layer-above line keeps its UK words (brief: change copies only): s04.md:28, 50, 96 "cancelling"; s06.md:13 "fertiliser", s06.md:111 "vapour"; s08.md:48 and s09.md:38 "vapour"; s09.md:70 "cancelling". A later unit-plan touch should fix them (AGENTS.md US-spelling rule).
## For the owner
none
## For the layers below
none (no day file or section plan failed the gate). Section plans or day files that quote the changed days.csv text, if any exist, keep the old spelling until their next touch.
## Checks
- python -X utf8 scripts/frame.py check: chemistry 0 failures (all frames 0 failures).
- python -X utf8 scripts/sequence.py check chemistry: 0 failures (notes only, unchanged kind).
- python -X utf8 scripts/unitplan.py check chemistry: PASS for all 11 unit plans.
- python -X utf8 scripts/gate.py --course chemistry: 0 failing lines; against baseline 0 failing findings, 0 new note lines, 0 new orphans, not blocking (index-reports and plan-links exit non-zero as in the baseline).
## Files changed
docs/courses/chemistry/frame.md
docs/courses/chemistry/scope-and-sequence.md
data/plans/chemistry/days.csv
docs/courses/chemistry/s01.md
docs/courses/chemistry/s02.md
docs/courses/chemistry/s04.md
docs/courses/chemistry/s05.md
docs/courses/chemistry/s06.md
docs/courses/chemistry/s07.md
docs/courses/chemistry/s09.md

<!-- read-kind delta -->
<!-- read-hashes {"frame:chemistry": {"docs/courses/chemistry/frame.md": "fe21b3e40fcb7227"}, "ss:chemistry": {"docs/courses/chemistry/scope-and-sequence.md": "6825422e1344251b", "data/plans/chemistry/days.csv": "364a131e39266795"}, "unit:chemistry:1": {"docs/courses/chemistry/s01.md": "a913707f98382c16"}, "unit:chemistry:2": {"docs/courses/chemistry/s02.md": "261e3232bedd2817"}, "unit:chemistry:4": {"docs/courses/chemistry/s04.md": "560fa9d3bda33c9e"}, "unit:chemistry:5": {"docs/courses/chemistry/s05.md": "1097856ca2943309"}, "unit:chemistry:6": {"docs/courses/chemistry/s06.md": "1fa0050c707990ae"}, "unit:chemistry:7": {"docs/courses/chemistry/s07.md": "f0fd00c9d2d10873"}, "unit:chemistry:9": {"docs/courses/chemistry/s09.md": "ea4e4950778823be"}} -->
