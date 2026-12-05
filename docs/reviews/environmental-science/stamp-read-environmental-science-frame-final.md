STATUS: PASS
Line: frame environmental-science (trusted final read)

Read docs/courses/environmental-science/frame.md in full against its frames.csv and course-list.csv rows, the 20 env- rows of data/progressions/science.csv (the working-tree env-water-quality note included), the science lens and rubric, and AGENTS.md "Reads and stamps". No hard fault found: units, days, weeks, owned rows, outcomes, deepens codes and assumes all hold, and frame.md:121 and :137 already count each Adopt-A-Stream taxon once, as the corrected note does.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| frame.md:13 | SOFT | safety completeness (Codex call, upheld as SOFT) | The course rule says outdoor work stops at the first thunder but gives no rule for going back out; the National Weather Service guidance the frame cites (frame.md:22) waits 30 minutes after the last thunder. Units 3 and 8 imply the day switches to supplied readings; units 1, 2 and 9 say only "stops". Not FIRM: the stop rule is correct and conservative, and the course safety page (frame.md:242) is still owed. | Replace "outdoor work stops at the first thunder;" with "outdoor work stops at the first thunder or lightning and everyone goes indoors; it resumes only after 30 minutes with no thunder and an adult's check of the site, otherwise the day uses its supplied readings;" |
| frame.md:260 | SOFT | source map (Codex call, judged not needed) | Codex asked for a short background reading on how scientists classify organisms. No owned row or word list (env-field-sampling, env-water-quality) asks for classification; unit 1 keeps plant naming to the schoolyard's common species and unit 3 identifies listed taxa from a supplied sheet. Leaving 5.2 out does not break any outcome. Its stated reason names only evolution. | None required. Optional: change the note to "5.2 (the origin of biodiversity) left out: evolution is owned by Biology unit 7; the taxon names units 1 and 3 need come from their identification sheets." |
| frame.md:121 | SOFT | wording alignment | Aligned with the corrected env-water-quality note (each listed taxon present counted once, 3/2/1 weighting, the protocol's rating scale). It omits the note's "abundance recorded separately", which frame.md:137 carries. | After "apply the protocol's stream rating scale" add ", with abundance recorded separately". |
| frame.md:22 | SOFT | internal consistency | Lists unit 7 among "every unit with a hands-on or field day (1 to 5, 7, 8 and 9)", but frame.md:125 gives unit 7's safety as "none (published records and paper only)". Unit 7 getting a safety read is harmless; the description of it is wrong. | Change "(1 to 5, 7, 8 and 9)" to "(1 to 5, 8 and 9; unit 7, records only, also gets one because its cases concern live animals)". |
| frame.md:126 | SOFT | internal consistency | Unit 8's heat walk is field work, but its Safety cell gives "clean-up: 5 minutes", against frame.md:8's "about 10 for field or stream work". | Change "clean-up: 5 minutes." in unit 8's Safety cell to "clean-up: 5 minutes (a heat walk handles no soil, water or animals)." or to "clean-up: 10 minutes on the heat-walk day." |
| frame.md:142 | SOFT | internal consistency | Unit 8's "Curio Class writes" cell names Harris chapters 13 and 14 only, but the Source map (frame.md:265) puts 10.1 to 10.3 (air pollution, the core of CUR-ENV.16) in unit 8. | Change "Adapted readings from Harris chapters 13 and 14" to "Adapted readings from Harris chapters 10, 13 and 14". |
| frame.md:137 | SOFT | load | The single end-day sitting holds the Mississippi low-oxygen item, a full stream judgment with the index, and five short water-supply and treatment explanations from four supplied documents. That is heavy for 50 minutes, but it fits if the items are short. | The scope writer times the sitting; if it runs long, move the treatment-failure item to course-level check 2, which already samples CUR-ENV.7 (frame.md:154). |

Counts: 0 FIRM, 7 SOFT.

For the layer above: none.

Checked:
- frames.csv (9 units, 160 days, 50 minutes, 5 a week, 32 weeks) against frame.md:7, :8, :157: units 18+15+18+15+16+15+14+18+20 = 149; checks 3+3+5 = 11; total 160 = 32 x 5.
- Week placement by day count: unit 1 days 1 to 18 (weeks 1 to 4), unit 2 19 to 33 (4 to 7), unit 3 34 to 51 (7 to 11), check 1 52 to 54 (week 11), unit 4 55 to 69 (11 to 14), unit 5 70 to 85 (14 to 17), unit 6 86 to 100 (18 to 20), check 2 101 to 103 (week 21), unit 7 104 to 117 (21 to 24), unit 8 118 to 135 (24 to 27), unit 9 136 to 155 (28 to 31), check 3 156 to 160 (week 32). All match the frame. Row-note day references also match: day 36 (unit 3) and days 85 and 87 (unit 5's last day, then inside unit 6).
- course-list.csv: prefix env-, year term. All 20 env- rows are placed once (2 per unit in units 1 to 7, 3 in units 8 and 9). CUR-ENV.1 to 21 are owned in order and match data/standards/curio-science-electives.txt. No ess- row is claimed.
- Every row's `assumes` appears in the Seams table with its unit. No env- row assumes another env- row, so no order is forbidden.
- Each "Deepens" code matches the row's ~ codes, and each core owner (Biology grade 9 or Chemistry grade 10) matches the owning progression row.
- Models carried table against model_in/model_out of the rows. Every non-literacy cross_subject lean appears in Cross-subject, and the same-year week claims are consistent.
- Cost arithmetic: 195+50+200+160+25+10+5+125+65 = 835, and each unit's itemization sums.
- Anchor facts: Park Grass since 1856, Loess Plateau sediment down about nine tenths, Toledo August 2 to 4 2014 with about 400,000 people, UK coal about 40 per cent in 2012 and Ratcliffe closed 30 September 2024, Navajo Nation ban 2005, uranium limit 30 micrograms per liter, Dorcas 2012 99.3 and 98.9 percent, Richmond 2017 about 9 degrees Celsius, Philadelphia 2011. All match my knowledge.
- Georgia Adopt-A-Stream index wording at frame.md:121 and :137 against the uncommitted env-water-quality note: aligned, and neither counts individuals.
- `python -X utf8 scripts/frame.py check`: "frame environmental-science: 0 failure(s)"; note "9 units, 160 days (149 in units, 11 for checks and respond days)".

Not checked: scope and sequence, days.csv, unit plans, days. Also not checked: the other courses' frames (core unit numbers and last-use days in the Seams table), the Harris source copy (section contents of 5.2 and the rest), and the safety guide links.

After the read: the lightning SOFT applied at frame.md:13 (go indoors at the first thunder or lightning; resume only after 30 minutes with no thunder and an adult's site check, otherwise use supplied readings). Other SOFTs accepted. `frame.py check`: 0 failures.
<!-- read-hashes {"frame:environmental-science": {"docs/courses/environmental-science/frame.md": "d196a8c639d07bdd"}} -->
