STATUS: PASS
Line: frame social-studies-grade-1 (trusted final read)

Read docs/courses/social-studies-grade-1/frame.md in full against its frames.csv and course-list.csv rows (rows `grade:1`), all 21 grade 1 rows of data/progressions/social-studies.csv, the grade 1 lines of social-studies-excluded.csv, the kindergarten rows that hand on to grade 1 and the grade 2 and 3 rows that assume grade 1 rows (one hop), the social studies lens, DEFAULTS.md, the AGENTS.md rules named, and the MA 2018 and C3 codes the frame names. As found the frame was sound in its arithmetic, row placement, seams, models, standards and the large majority of its facts and controls, but carried three FIRM faults: an overstated fact about Native nations that the row states as "many", a false description of grade 2's economics, and unit 5's Native content (Native towns and trails) missing from the sensitivity study list and flag that every other unit with Native content carries. Verdict as found: FAIL; all three fixed in frame.md, now PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/frame.md:138 | FIRM | fact / row mismatch | Unit 4 "What students learn" says "Native nations elect their own leaders today", implying all do; ss1-elected-leaders says "many elect their own leaders today" (some nations choose leaders in other ways) | "many Native nations elect their own leaders today" (done) |
| docs/courses/social-studies-grade-1/frame.md:114-115 | FIRM | claim the source does not support | "grade 2 is a world geography year with only its own resources part of economics", but grade 2 also owns ss2-trade-world (D2.Eco.14, D2.Eco.15), which the next sentence itself names | "grade 2 is a world geography year whose economics is resources and trade" (done) |
| docs/courses/social-studies-grade-1/frame.md:52, 139 | FIRM | sensitivity control | Unit 5 teaches the Native towns and trails that were often there first, but the sensitivity agent's study list gives Native nations' own pages only for units 4 and 6, and unit 5's note says "No sensitive topic beyond that note" instead of flagging Native content as units 3, 4 and 6 do (lens: Native content needs the sensitivity read) | line 52 "units 4, 5 and 6, the governments' own pages"; line 139 "named, not left out. Native content: flagged for the sensitivity read" (done) |
| frame.md:141 | SOFT | safety detail | Unit 7 note says the problem and the way to help are "the class's own choice"; ss1-community-problems adds controls the frame does not echo: the teacher screens options before the ballot, the action stays at school with an adult, children stop and tell an adult about traffic, water, sharp objects or unknown litter, a seated role is offered | add "from options the teacher screens; children report hazards to an adult and never handle them; a seated role is offered" |
| frame.md:141 | SOFT | precision | "Who is a citizen (born here, became one later)" drops the row's third case, born abroad to a citizen parent | "(born here, born abroad to a citizen parent, became one later)" |
| frame.md:3 | SOFT | dating | "Draft frame, 2026-11-13" while lines 49 and 137 cite decisions of 2026-11-14 | update the date or say "revised 2026-11-14" |
| frame.md:167 | SOFT | week reference | ss1-saving "About week 28": saving is unit 8's last row (days about 89 to 93, weeks 29 to 31); week 28 is inside unit 8 but early | "About week 30" |
| frame.md:149 | SOFT | load | Check 2 day one asks a grade 1 child, in 30 minutes, to read a new map, use key and directions, find a capital and a city with a reason, and find five feature kinds; likely tight with observation of each child | let the scope and sequence split it into fewer finds or a shared map |
| frame.md:140 | SOFT | load | Unit 6 (13 days) carries three rows, the symbols row alone needing four symbols, a motto, the Pledge and two songs each explained with evidence; runs only if the scope and sequence budgets about five days for symbols | note the expected day split in the unit plan |

Counts: 3 FIRM, 6 SOFT.

For the layer above: none.
For the layers below:
- Unit 7 plan and days must carry ss1-community-problems' safety controls in full (teacher screening, adult with the action, hazard reporting, seated role, home option), since the frame states them only as "safe for six-year-olds".
- Unit 5 plan must name the Native nations whose towns and trails it shows and send unit 5 to the sensitivity read with their own pages.

Checked:
- frames.csv: 8 units, 96 days, 30 minutes, 3 per week, 31 weeks, year; course-list rows `grade:1`. Unit days 10+9+12+10+12+13+12+13 = 91; plus 3 check days and 2 respond days = 96. 31 x 3 = 93, plus a fourth lesson in weeks 11, 21 and 31 = 96. frame.py note agrees (91 in units, 5 for checks and respond).
- Day and week map (weeks 1-10 days 1-30, week 11 days 31-34, weeks 12-20 days 35-61, week 21 days 62-65, weeks 22-30 days 66-92, week 31 days 93-96): unit 2 from day 11 (week 4), unit 3 from day 20 (week 7), unit 4 from day 32 (week 11), check 1 day 42, unit 8 days 81-93 (weeks 27-31), check 2 days 94-95, respond 96. Every cross-subject week reference falls in its unit.
- All 21 grade 1 rows placed exactly once (3, 2, 2, 2, 3, 3, 2, 4); each unit's owned standards equal the union of its rows' standards; no other grade's row claimed.
- MA.1.T1.1-T1.10, T2.1-T2.5, T3.1-T3.3 (with 3.2a-c), T4.4-T4.9 all placed; T4.1-T4.3 excluded with the shared-topic reason, matching social-studies-excluded.csv and grade 2's T5.1-T5.3. Every C3 code named exists in c3-indicators.txt and fits.
- Seams: all 19 kindergarten hands_on into grade 1 match the "Picked up" table; ss1-elected-leaders, ss1-citizens, ss1-saving have empty assumes as stated; every grade 2 and 3 row that assumes a ss1 row matches the "Handed on" table; six rows go straight to grade 3 as stated; ss2-trade-world carries opportunity-cost as model_in (choices kept as review).
- Intra-grade order: ss1-community-problems' secret ballot (ss1-voting, unit 4) comes before unit 7; ss1-saving's opportunity-cost model_in follows ss1-choices in unit 8; claim-evidence-reasoning in writing (unit 3) before unit 6's claim with evidence. Models table matches model_in/model_out.
- Facts: Wilma Mankiller first woman Principal Chief of the Cherokee Nation; West Virginia State Board of Education v. Barnette, 1943; Plyler v. Doe, 1982; grade 3's unit 3 Ghana comparison (ss3-world-trade); California K.1.2, 1.2, 1.4, 1.5, 1.6 and New York grade 1 family / grade 2 community focus as described; 2.MD.C.8 for money, 1.MD.C.4, 1.NBT.B.3, 1.OA.A.1, RI.1.3, RI.1.6, W.1.1, 1-ESS1-2, K-ESS3-1 as described. Sibling course titles match frames.csv.
- Sensitivity controls in units 1, 2, 3, 4, 6, 7, 8 match their rows (family structures, optional birthdays, slavery named plainly, Pledge and singing a choice, no status questions, money without shaming). No em dashes, US spelling, "Curio Class" in full, no product names.
- `python -X utf8 scripts/frame.py check`: frame social-studies-grade-1: 0 failure(s), before and after the fixes.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. Native nations' elections (line 138, unit 4 "What students learn"): now "terms, and judging whether to re-elect; many Native nations elect their own leaders today".
2. Grade 2's economics (lines 114-115): now "because grade 2 is a world geography year whose economics is resources and trade: group roles, leaders, voting, national symbols, choices and saving."
3. Unit 5 Native content and the sensitivity read: line 52 now "units 4, 5 and 6, the governments' own pages of the Native nations named"; line 139 now "Why cities grew where they did includes the Native towns and trails that were often there first; named, not left out. Native content: flagged for the sensitivity read".
`frame.py check`: 0 failures. Status flipped to PASS.
<!-- read-hashes {"frame:social-studies-grade-1": {"docs/courses/social-studies-grade-1/frame.md": "8e8524ec9084f14f"}} -->
