STATUS: PASS
Line: prog computer-science 9,10,11,12
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/computer-science.csv, the grade 9 to 12 rows, with the grade 6 to 8 rows they build on; the Foundational and selected Specialty I standards each row owns; data/progressions/computer-science-edges.md; `progression.py check computer-science` (0 failures); the latest Codex read v80 and the fixes merged since (PR 419).

Verdict: All 56 high school rows have one placement and every Foundational and selected Specialty I standard has one owner. PR 419 fixed the row faults v80 found: a student who did not help build a model is recorded part met for S1-AIN-HR-09; the deterministic row now defines it by same input and starting state, not same output; grade 11 seals final cases apart from the comparison cases used to choose changes; the device-limits row keeps the board a teacher demonstration with its power limits; the generated-code and AI-output rows let a student report that a sound sample passed; the algorithm-impacts row compares both kinds of algorithm; the packet-strip handoff skips grade 9 in the rows and says so; returned values are placed in grade 10 and the grade 6 row says so; the physical security measure is a locked room; the diverse-teams row asks what idea the team expressed through a tool; and the human-versus-AI debate is about consciousness. No row states something false or unsafe. Seven SOFT items remain.

Earlier findings: v80 listed 15 FIRM and 5 SOFT. Eleven FIRM were fixed by PR 419 in the rows; three cited course pages and are listed for the lower layers. Two v80 FIRMs are SOFT under this rubric: the group error comparison (the row states nothing false; it leaves out the rate) and the partial HS-SOC-HU-43 claim (a named part missing from a partial standard). All five v80 SOFT still apply.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/computer-science.csv:193 | g12-evaluate-ai-output | SOFT | content | "count errors by group ... and compare the gaps" does not say to compare rates; with unequal groups, raw counts can reverse which group the model fails more often | "count errors by group, divide by the cases in that group, and compare the rates" | grade 12 AI-output day |
| data/progressions/computer-science.csv:159 | g9-emerging-differences | SOFT | standards | the row claims part of HS-SOC-HU-43 but its task is only technical differences; no human choice or consequence is asked | add "and one choice people will face if it replaces the old technology, with its consequence" | grade 9 emerging-tech day |
| data/progressions/computer-science.csv:165 | g10-evaluate-algorithms | SOFT | boundary | "one that halves the list" omits that the list must be sorted | "one that halves a sorted list" | grade 10 algorithms day |
| data/progressions/computer-science.csv:183 | g11-multivariate-viz | SOFT | boundary | "a cut axis" is called a broken convention without the chart type; it misleads on a bar chart, not always on a labeled line or scatter chart | "a bar chart whose axis does not start at zero" | grade 11 visualization day |
| data/progressions/computer-science.csv:156 | g9-data-and-people | SOFT | handoff | the only handoff in grades 9 to 12 that skips the next grade (to g11-data-scale-ethics) and the row does not say so | add "Grade 10 skips it; grade 11 retrieves the case cards." | grade 11 readiness |
| data/progressions/computer-science.csv:197 | g12-refine-with-users | SOFT | sensitive ground | two users outside the team are tested with no row word on voluntary participation and privacy | add "Users take part by choice; record no names or personal details." | grade 12 user-testing days |
| data/progressions/computer-science.csv:203 | g12-capstone-build | SOFT | prerequisite | g11-multivariate-viz is assumed, but a chart is optional in several capstone projects | keep the assume and add "when the project presents data" | none |

For the lower layers:
- Grade 11 scope:96: the four-day short route cuts day 43, the only day students choose their modeling task; the ten-day cut inherits it.
- Grade 9 frame:257 and day 50: still class a screen lock as a physical measure; the row now names a locked room.
- Grade 10 frame:243: the worked example offers "the hospital" as an industry and a pre-existing rule as an impact on government.
- Grade 10 scope:27-29 and days.csv:21, 25: treat the packet-strip as retrieved in grade 9; the row says grade 9 skips it.
- Grade 9 day 13: labels a procedure with a parameter as g8-text-project.
- Grade 10 frame:181: the algorithm-impacts handoff describes only the rule-based case.
- Grade 12 frame:154-158 and 340-342: check the part-met wording matches the row.

Counts: FIRM 0. SOFT 7. Lower-layer items 7.

<!-- read-hashes {"prog:computer-science:10": {"data/progressions/computer-science.csv#10": "854cae41d79d3780"}, "prog:computer-science:11": {"data/progressions/computer-science.csv#11": "41230d838b586f27"}, "prog:computer-science:12": {"data/progressions/computer-science.csv#12": "931f7751ddea4200"}, "prog:computer-science:9": {"data/progressions/computer-science.csv#9": "404776abde570edb"}} -->
