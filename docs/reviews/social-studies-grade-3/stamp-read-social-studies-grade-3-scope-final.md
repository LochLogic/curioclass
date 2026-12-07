STATUS: PASS
Line: ss social-studies-grade-3 (trusted final read)

I read the whole of docs/courses/social-studies-grade-3/scope-and-sequence.md and every row of data/plans/social-studies-grade-3/days.csv, limited to the scope columns (day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves). I judged them against the frame, the course's rows in frames.csv and course-list.csv, the 27 grade 3 progression rows plus the exclusion of MA.3.T6.2, the social studies lens, DEFAULTS.md and the AGENTS.md read rules. The two files agree with the frame on the units, their names, spans and day counts, the course-level checks, the weeks and the total. Every owned row is taught before it is assessed, and every standard code exists. The facts I checked hold. The read found three FIRM faults. Two were disagreements between the scope and days.csv (compressible days, the sensitivity-read tagging). The third was a retrieval that the progression row orders before day 56 and that days.csv did not place. All three are fixed in the scope's home. sequence.py check and the gate are clean afterward.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:13 and :114; days.csv days 22, 46, 66, 87, 104, 119, 134, 158 | FIRM | scope and days.csv contradict | The scope lists 20 compressible days and its shorter path folds 22, 46, 66 and 134. days.csv marks only 12 days (8, 10, 13, 32, 55, 74, 92, 96, 97, 116, 147, 148), so 8 listed days carry no marker. That leaves about 12 marked days against the frame's "about 20". | Put "compressible (shorter block); " at the start of the note on days 22, 46, 66, 87, 104, 119, 134 and 158 (csv module, no other change) |
| scope-and-sequence.md:14 | FIRM | scope claim not supported by days.csv (safety control) | The scope says "every day with Native, hard-history, immigration or 'who was left out' content says 'sensitivity read' in its note". Many such days carry no such note (for example 76, 82, 93, 107, 116, 122 to 123). | Restate the line to match the frame's control: the sensitivity agent reads every unit with the unit plan and again at the days, covering every such day, and the note marks the main such days, not every one |
| days.csv day 56 | FIRM | progression order not held | The ss3-scarcity-choice note says to retrieve grade 2's next-best-alternative model (ss2-trade-world) before comparing costs and benefits. days.csv has no such retrieval before day 56; ss2-trade-world is first retrieved on day 61. | Day 56 note (was empty): "retrieval task on grade 2 ss2-trade-world's next-best alternative (the opportunity-cost model) before comparing costs and benefits" |
| days.csv day 98 | SOFT | name spelling | "Wahunsonacock" here, but "Wahunsenaca" in the scope, frame and progression. They are variants of the same name. | Use one spelling at the next edit |
| days.csv day 29 | SOFT | wording | The goal "Compare how city and town governments differ in form: town manager" reads as cut off | Reword at the next edit |
| days.csv days 27, 34 | SOFT | carry | The scope and frame route day 26 misses to days 27 and 34. days.csv notes are silent, but the routing is held in handbacks.csv (26 to 27, 26 to 34). | Optional note |
| days.csv days 127, 130 to 132 | SOFT | goal precision | Day 135 asks for a civic virtue and a democratic principle of "the petitioners". D2.Civ.8 is on the taught days, but no goal names the freedom petition (s06.md places it in section 6.3). | Name it in day 130's goal at the next edit |

Counts: 3 FIRM, 4 SOFT.

For the layer above: none.
For the layers below:
- Unit plans s01 to s07: their generated days tables (plan.py tables) now differ from days.csv on days 22, 46, 56, 66, 87, 104, 119, 134 and 158. They need regenerating.
- Days 22, 46, 66 and 134 now hold scored revisions (15 to 25 minutes). Folding them into the assessment day's opening on the shorter path likely does not fit the minutes. The same goes for 104, 119 and 158 if they fold. The scope already says neither route is yet shown to fit, so the unit plans should test this.
- s03: the ss2-trade-world next-best retrieval needs a slot on day 56. Today the plan ties it to day 57 and retrieves ss2-trade-world on day 61.

Checked:
- 160 rows numbered 1 to 160 with no gaps.
- Spans and counts match the frame: unit 1 is days 1 to 24 (24), unit 2 is 25 to 48 (24), unit 3 is 49 to 68 (20), check 1 is 69 to 71, unit 4 is 72 to 89 (18), unit 5 is 90 to 121 (32), check 2 is 122 to 124, unit 6 is 125 to 136 (12), check 3 is 137 to 140, unit 7 is 141 to 160 (20). That is 150 + 10 = 160.
- frames.csv: 7 units, 160 days, 40 minutes, 5 a week, 32 weeks.
- Weeks at 5 days a week: day 24 is in week 5, 48 in 10, 68 to 70 in 14, 71 in 15, 89 in 18, 121 to 124 in 25, 136 to 140 in 28, and 160 in 32. All match. CALENDAR.md row 3 matches: ELA 16 and 32, math 12, 23 and 31, science 9, 20 and 30, social studies 14, 25 and 28.
- Readiness days 1, 24, 48 and 124 and reteach days 2, 26, 50 and 126 are as the frame places them.
- Biography reads fall on days 1, 35, 54, 83, 107 and 130, and the written biography on 149 to 151. Informed action is on 153 to 157. The mid-unit assessment is on 105 with its response on 106.
- Candidates sit on days 4, 28, 52 and 145, 84, 94, 132 and 145.
- All 27 owned rows are taught before their end or mid assessment, and every code of each row appears on an end or mid assessment day. Every code exists in ma-hss-2018.txt or c3-indicators.txt. There is no ~ partial code. MA.3.T6.2 is not claimed.
- Cross-subject spans: ELA unit 1 is days 1 to 39 and unit 3 is 81 to 119, and ELA units 1 and 2 are 1 to 77. Math unit 3 is 39 to 59. Science unit 6 is course days 98 to 117, which are school days 123 to 147.
- Facts: St. Augustine 1565, Jamestown 1607, Plymouth 1620, the 1622 Powhatan war, the 1621 harvest. All thirteen mainland colonies permitted slavery by the 1750s (Georgia from 1751). New Jersey voting until 1807. Elizabeth Freeman in 1781. Barnette in 1943. Massachusetts 1780. The Eastern Band in North Carolina. The five worked nations and their regions. Samoset as Abenaki.
- Safety controls match the frame and the rows: no reenactment or role play, family status never asked, made-up money amounts only, the class chooses the action, no compelled patriotic act, sacred knowledge not taught.
- `sequence.py check`: 0 failures, before and after the fixes. `frame.py check`: social-studies-grade-3 has 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 3 FIRM. Fixed in the scope and re-checked:
1. days.csv: "compressible (shorter block); " added at the start of the note on days 22, 46, 66, 87, 104, 119, 134 and 158. days.csv now marks the scope's 20 days.
2. scope-and-sequence.md line 14: the sensitivity line restated so it matches days.csv and the frame's unit-level read at the plan and at the days.
3. days.csv day 56: a note added with the ss2-trade-world next-best-alternative retrieval before costs and benefits are compared.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:social-studies-grade-3": {"docs/courses/social-studies-grade-3/scope-and-sequence.md": "d8f9b156d4979f52", "data/plans/social-studies-grade-3/days.csv": "9f6efeffc70d6667"}} -->
