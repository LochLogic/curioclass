STATUS: PASS
Line: ss social-studies-grade-5 (trusted final read)

Read cold: docs/courses/social-studies-grade-5/scope-and-sequence.md in full and every row of data/plans/social-studies-grade-5/days.csv (scope columns only), against the frame, the course's frames.csv and course-list.csv rows, the 21 grade 5 progression rows (rows = grade:5; nothing at grade 5 in social-studies-excluded.csv), the social studies lens, DEFAULTS.md and the AGENTS.md read rules. The structure is sound: 160 days, 10 units with the frame's names, order and day counts, both course-level checks and their respond days where the frame puts them, every one of the 84 owned codes taught before it is assessed, values-rule days placed, and dates and facts correct almost everywhere. The read found 5 FIRM. Four are fixed in the scope's home. The fifth (day 19's goal states a blanket "denied schooling, punished for reading" that contradicts the frame and progression) could not be fixed without tripping the gate on the day layer's `shows` field, so the read stays FAIL.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 19 (goal); day 25 (goal) | FIRM | wrong content; contradicts frame and progression | "denied schooling, punished for reading or escape" (day 19) and "denied schooling" (day 25) are stated as true for every colony. The frame and ss5-slavery-colonies say that barriers to schooling "varied by place and time", and only escape is named as punished. Phillis Wheatley (unit 3) was taught to read in Boston. | Day 25: "denied schooling" changed to "kept from schooling in ways that varied by place and time" (applied). Day 19: same change to "kept from schooling in ways that varied by place and time, punished for escape". It tripped the gate (`shows` quotes the old goal), so it was reverted. NOT FIXED. |
| days.csv day 157 (note); scope-and-sequence.md "Informed action" bullet | FIRM | safety control not carried | The frame (unit 10) and ss5-informed-action limit the action to the classroom adult's authority, at no cost, with no outside contact or public identification. Neither file carried those limits: day 157 said only "safe for the age". | Day 157 note now reads "safe for the age: within the classroom adult's authority, at no cost, without outside contact or public identification". The scope bullet adds the same limits and "students choose, the course never picks a cause". |
| days.csv day 60 (note); scope-and-sequence.md unit 5 readiness bullet | FIRM | frame/progression retrieval not placed | The frame's Seams table, the frame's unit 5 row and ss5-constitution's handoff say that unit 5 opens with a retrieval task on ss3-founding-ideas. Day 60 retrieved only levels of government and the branches. | Day 60 note now reads "retrieval task on grade 3 ss3-founding-ideas (kept in use in grade 4) and ss3-levels-of-government, and grade 4 ss4-national-capital ...". The scope bullet now names grade 3's founding ideas. |
| days.csv days 1, 10, 85, 150 (notes) | FIRM | frame retrieval not placed | The frame says "a grade 4 row ... opens as a retrieval task", and the scope claims the same. Four grade 4 rows that the Seams table hands to grade 5 had no retrieval task: ss4-first-peoples-evidence (unit 1), ss4-state-maps (unit 1), ss4-political-map (unit 6) and ss4-canada-mexico-research (unit 10). | Day 1: added ss4-first-peoples-evidence to the retrieval task. Day 10: added ss4-state-maps. Day 85: "retrieval task on grade 4 ss4-political-map (latitude and longitude in degrees)". Day 150: "retrieval task on grade 4 ss4-canada-mexico-research (sources chosen for a given topic)". |
| scope-and-sequence.md, year at a glance, "Shorter path" bullet | FIRM | scope contradicts days.csv | The bullet says "no owned code lives only on a compressible day", but D3.3.3-5 is taught only on day 152, which is compressible. | Now reads "... except D3.3 on day 152, which moves with its work into day 153", which matches the scope's own fold rule for gathering days. |
| scope-and-sequence.md unit 9 paragraph | SOFT | precision | "Time order through its core (128 to 135)": day 130 (the Great Migration, into the 1970s) comes before day 131 (1866 to 1870 suffrage work). | Accepted. |
| days.csv day 82 | SOFT | precision | "Adams: the first political parties". The parties formed under Washington; they were first contested in Adams's term. | Accepted (the progression row frames it the same way). |
| days.csv days 5, 37, 130 | SOFT | consistency | Some hard-history days lack the "sensitivity read" or "no reenactment" tag that their neighbors carry. The frame still covers each through its unit-wide flag. | Accepted. |

Counts: 5 FIRM, 3 SOFT.

For the layer above: none.
For the layers below:
- Day 19's `shows` field and s02.md (lines 42 and 214) quote the old day 19 and day 25 goals. To clear the remaining FIRM, the day writer should change day 19's goal to "Enslaved and free people compared: held as property, sold away from families, kept from schooling in ways that varied by place and time, punished for escape" and change `shows` to match.
- s02.md line 42 still quotes day 25's old wording "denied schooling".
- s05.md, s01.md, s06.md and s10.md may need the added retrieval tasks (days 1, 10, 60, 85, 150) and day 157's action limits carried into their day plans.

Checked:
- 160 days numbered 1 to 160 with no gaps. Units 14+12+17+16+16+17+16+14+16+14 = 152, plus 2 checks of 2 days and 2 respond days each = 8. Total 160 at 40 minutes, 5 a week, 32 weeks, matching frames.csv.
- Unit spans, week claims (e.g. day 96 falls in week 20 and day 146 in week 30), check weeks 16 and 29 (CALENDAR.md grade 5 row: ELA 17 and 32, math 11, 22 and 31, science 10, 21 and 30), and checks two days after the assessments on days 74 and 141.
- Readiness on days 14, 43, 59 and 146 for ss3-sea-trade, ss3-money-saving, ss3-rules-rights and ss3-deliberation.
- Every one of the 84 owned codes in the 21 rows is taught before its first Check day. Every stretch and unit value matches. D2.His.1.3-5 (owned by grade 3 and grade 4) is used only as practice.
- The 9 compressible days match the notes.
- Values-rule days: 101, 139 and 115.
- Dates: 1619 and the 1660s laws; Georgia 1751; Massachusetts 1783; Acts 1764 to 1774; Stamp Act Congress 1765; Suffolk Resolves and First Continental Congress 1774; British leave Boston March 1776; Articles adopted 1777 and ratified 1781; Northwest Ordinance 1787; Article V two-thirds and three-fourths; Bill of Rights 1791; handover 1801; Louisiana Purchase 1803; Lewis and Clark 1803 to 1806; cotton gin 1793; 1808 ban; Tecumseh 1810; Removal Act 1830; Worcester 1832; Mashpee 1833; Trail of Tears 1838; 1877; 19th Amendment 1920; Brown 1954; Montgomery 1955 to 1956; 1963, 1964, 1965; Stonewall 1969; 504 sit-in 1977; ADA 1990; 2015 ruling.
- Gate ran on the edited files: sequence.py check 0 failures; frame.py check social-studies-grade-5 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 5 FIRM. Fixed in the scope and re-checked:
1. days.csv day 157 note and the scope's Informed action bullet: informed-action limits added.
2. days.csv day 60 note and the scope's unit 5 readiness bullet: ss3-founding-ideas retrieval added.
3. days.csv days 1, 10, 85 and 150 notes: retrieval tasks added for ss4-first-peoples-evidence, ss4-state-maps, ss4-political-map and ss4-canada-mexico-research.
4. Scope's Shorter path bullet: the D3.3 exception on day 152 is now named.
5. days.csv day 25 goal: schooling now "kept from schooling in ways that varied by place and time". The reader reverted its matching day 19 edit because it tripped the gate (`shows`); the lead then made it, item 6.
6. (by the lead) days.csv day 19: goal and its `shows` field now read "... kept from schooling and reading in ways that varied by place and time, punished for escape"; s02.md's day table line (a quote of the goal) changed to match, the smallest unit-plan edit that keeps the plan check green (the unit plan is below and not yet read).
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS FAIL, 5 FIRM (4 fixed, 1 open), 3 SOFT. Changed data/plans/social-studies-grade-5/days.csv (days 1, 10, 25, 60, 85, 150, 157) and docs/courses/social-studies-grade-5/scope-and-sequence.md (3 lines). Open: day 19's goal says enslaved people were "denied schooling, punished for reading" as if true for every colony, against the frame and the progression. The fix trips the gate because `shows` quotes the goal, so the goal and `shows` have to change together at the day layer. sequence.py check: 0 failures; gate: 0 new failing lines.

<!-- read-hashes {"ss:social-studies-grade-5": {"docs/courses/social-studies-grade-5/scope-and-sequence.md": "c19d2017e56553e2", "data/plans/social-studies-grade-5/days.csv": "e411a019f94e14f3"}} -->
