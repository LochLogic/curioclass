STATUS: PASS
Line: frame social-studies-grade-2 (trusted final read)

Read docs/courses/social-studies-grade-2/frame.md in full against its frames.csv and course-list.csv rows, all 18 grade 2 rows of data/progressions/social-studies.csv, the excluded list, the grade 1 and grade 3 rows its seams name (one hop), the social studies lens, DEFAULTS.md, AGENTS.md's read rules, the MA 2018 and C3 standard texts, and docs/courses/CALENDAR.md for the week claims. As found, the frame held one FIRM: its stagger-rule line put grade 2 science's mid-year check in week 17, but CALENDAR.md, the science frame and science's pin (course day 58 at school day 98) all put it in week 20. Everything else matched: counts and arithmetic, placement of every owned row, seams in both directions, models, standards and the sensitivity controls. The verdict as found was FAIL on that one fact. It is now fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-2/frame.md:20 | FIRM | wrong fact (layer above / calendar) | "science's week 17": grade 2 science's mid-year check is week 20 (CALENDAR.md; science-grade-2 frame line 21; course-list pin 58:98, school day 98 = week 20) | "science's week 20" (done) |
| frame.md:155 | SOFT | redundancy, load | Check 1 asks "find two continents and two oceans" and then again "place the continents and oceans from a word bank with two features and why oceans matter". That is many asks for one 30 to 40 minute grade 2 day | Merge the two continent/ocean asks into one item |
| frame.md:149 | SOFT | wording vs paper path | Unit 7 says the report is "presented in print, aloud and in a digital version ... on the class's one shared device", while the paper path (line 50) says no day needs a device. The parenthesis saves it, but the digital version reads as required (D4.3.K-2 says "print, speech or digital") | "and, where the class has a shared device, in a digital version made with an adult" |
| frame.md:145 | SOFT | C3 column precision | "D4.6 to D4.8 (the action cycle ...)" reads like ownership. D4.6 and D4.7 K-2 are owned by ss1-community-problems and D4.8 K-2 by ssk-class-decision. The column only practices them | Add "(practiced; owned in kindergarten and grade 1)" |
| frame.md:143 | SOFT | C3 column precision | "D3.2 (who made it, fact and opinion)": "who made it" is D2.His.11; D3.2 is fact and opinion only | "D2.His.11 (who made it), D3.2 (fact and opinion)" |
| frame.md:148 | SOFT | C3 column precision | "D1.5 (questions for an interview, review)": D1.5 K-2 is choosing kinds of sources; writing questions about a source is D2.His.12, which the unit owns | "D1.5 (an interview as a kind of source, review)" |
| frame.md:148 | SOFT | check-set citation | A family history time line is closer to California 2.1.3 (events on a time line); 2.1.1 is tracing a family's history from sources | Cite "California 2.1.1 and 2.1.3" (unit plan to confirm) |
| frame.md:3 | SOFT | date | Frame dated "Draft frame, 2026-11-13" but cites decisions of 2026-11-14 (line 53, CALENDAR) | Update the draft date to the last edit |
| frame.md:19 | SOFT | internal reference | "(frame-write lesson 16)" is a process reference with no path a reader can follow | Name the doc path, or drop it |

Counts: 1 FIRM, 8 SOFT.

For the layer above: none

For the layers below:
- Cross-subject "Needed by" weeks for ss2-source-maker (about week 3) and ss2-two-accounts (about week 19) come earlier than the weeks those rows likely fall in (unit 1 runs about weeks 1 to 5; unit 5 about weeks 18 to 23). That is harmless, but the scope and sequence should state the real week.
- DEFAULTS.md says "no student reports on home, family". Unit 6's interviews (MA.2.T3.3) depend on the frame's "any trusted adult, including school staff" control, so the section plans should keep that line.

Checked:
- frames.csv: 7 units, 96 days, 30 to 40 minutes, 3 a week, 31 weeks, year. All match. Unit days 16+13+16+10+14+10+12 = 91. Checks 1+2 = 3 and respond days 1+1 = 2, so 96 in all. frame.py's note agrees (91 + 5).
- Pin 46:68: units 1 to 3 = 45 days, so the check is course day 46. School day 68 is in week 14 (days 66 to 70). That leaves 50 course days for about 17.4 weeks, about 2.9 a week, as stated. Day references (unit 6 days 77, 78) fall in unit 6's range (72 to 81).
- Stagger: ELA weeks 15 to 16 and math 18 to 19 are right. Science was wrong (17) and is now 20. Health (11) and SEL (10) do not collide with week 14.
- All 18 grade 2 rows are placed once. Owned-standards cells match the rows' standard columns in every unit. Grade 2 owns no other course's or grade's code. MA.2.T5.4 to T5.9 are excluded in social-studies-excluded.csv with the stated reason. D2.Geo.1 and D4.1 are double-owned, with kindergarten rows (ssk-local-maps, ssk-i-think-because), and the frame says so with depth lines. Grade 1 has 21 rows to grade 2's 18, as stated.
- There are no intra-grade assumes. Every grade 1 assumes is in the Picked-up table. Every hands_on matches grade 3's assumes. The grade 3 unit numbers in the handed-on table match the grade 3 frame's Units table.
- Models: every model_in and model_out in the Models table matches the rows. map-key comes from ssk-local-maps, compass-directions from ss1-directions-capitals, opportunity-cost from ss1-choices and ss1-saving, timeline from ss1-calendar-time. Every model is introduced before it is used.
- All MA.2 and C3 codes named exist, and their text fits the content.
- Facts: Africa has more than 50 countries (54). Mercator and Peters are described correctly. Cherokee removal by the US government in the 1830s, with the Cherokee Nation, the United Keetoowah Band (Oklahoma) and the Eastern Band (North Carolina) today. Angel Island detentions lasted weeks to up to two years, under Chinese exclusion. California 2.2.2, 2.3.2 and 2.4.1 and New York 2.1 fit what the frame says of them. The ELA, math and science codes fit their glosses.
- Sensitivity controls match the row notes: no role play of capture, removal or flight; no child asked to tell a family story; no question on immigration status; disasters told calmly, with no child telling their own story; readiness advice checked against published guidance.
- `frame.py check`: social-studies-grade-2, 0 failures (before and after the edit).

Not checked: scope and sequence, days.csv, unit plans, days. Not checked: Tennessee 2.10, 2.04, 2.07 to 2.08, 2.11, 2.01 and 2.02 (candidates confirmed in the unit plans).

## Fixed and re-checked
1. frame.md line 20, the stagger-rule sentence now reads: "ELA's check holds weeks 15 and 16, science's week 20, math's weeks 18 and 19".

`frame.py check`: 0 failures. Status flipped to PASS.
<!-- read-hashes {"frame:social-studies-grade-2": {"docs/courses/social-studies-grade-2/frame.md": "841707acf6948c13"}} -->
