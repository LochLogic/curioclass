STATUS: PASS
Line: delta ss:science-grade-6

The science lane filled `retrieves` on unit 4 days 92, 94, 97, 98, 101, 105, 106, 109 and 113 and set `assess` to "observe" on days 112 to 114 in data/plans/science-grade-6/days.csv. I read every unit 4 row (goal, skills, codes, note, exit), the scope and sequence returning-skills ledger (lines 15 to 40) and the unit 4 section (lines 93 to 103), checked each id in data/progressions/science.csv, and ran `python -X utf8 scripts/unitplan.py check science-grade-6`. Every id exists. Each was taught before the day that retrieves it: s6-water-cycle-energy from day 52, s6-particle-temperature from day 18, s6-state-change from day 52. s4-rock-layers and s4-earth-feature-maps were readiness-checked on day 91 and retaught on day 93. s4-weathering-erosion, s5-sphere-interactions, s5-water-distribution and s5-particles are grade 4 and 5 rows that the ledger maintains in grade 5 or retrieves earlier this year. Most fit their days well: melting and crystallization go with s6-state-change on day 105, ocean-floor features with feature maps on day 106, fossils and layers on day 109, water and dissolution on day 113, and temperature with depth on day 97. The ledger says day 94 retrieves erosion and water-feature mapping, and it does. "observe" is a valid assess value (scripts/sequence.py ASSESS; 8 earlier rows use it). Days 112 and 113 collect the individual end-of-unit products that the scope and sequence names, and day 114 has exit-box products. The check printed PASS for all 40 files, including s04.md and u04-1 to u04-5, with no FAIL. Verdict: PASS, with two SOFT items.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/plans/science-grade-6/days.csv day 111 | SOFT | consistency | Scope and sequence line 99 names day 111's individual scaled timeline as end-of-unit evidence for MS-ESS1-4, and day 111's note says to keep it as such. Days 112 to 114 now carry "observe", but day 111's assess is still blank. This was blank before the change, which left it out. | Lead: consider assess "observe" on day 111 (it has code MS-ESS1-4; s04.md field 5 would then need an item row naming that code). |
| data/plans/science-grade-6/days.csv day 92 | SOFT | fit | Retrieving s6-water-cycle-energy and s6-particle-temperature on the Everest anchor day ties only loosely to the goal (mountain height and position, question board). Nothing in the goal or note uses water-cycle energy or particle temperature. | Lead: either keep it for the related-phenomena list or move these ids to a later day such as 97 or 113, which already carry them. |

Counts: 0 FIRM, 2 SOFT.
Data fixes for the lead: optional: days.csv day 111 assess "observe" (with a matching s04.md field 5 item); day 92 retrieves could be trimmed. Neither is required.
For the layers below: none
Fixed and re-checked: none

<!-- read-hashes {"ss:science-grade-6": {"data/plans/science-grade-6/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "fea7135411458449", "docs/courses/science-grade-6/scope-and-sequence.md": "796ff9a885e2f0d1"}} -->
