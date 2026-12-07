STATUS: PASS
Line: frame social-studies-grade-5 (trusted final read)

Read docs/courses/social-studies-grade-5/frame.md in full against its frames.csv and course-list.csv rows, the 21 grade 5 rows of data/progressions/social-studies.csv (none excluded at grade 5), one hop to the rows named in seams and handoffs, the social studies lens, DEFAULTS.md and the named MA 2018 codes. The frame matches frames.csv (10 units, 160 days, 40 minutes, 5 per week, 32 weeks, year), places every owned row once in time order, and its arithmetic holds. As found, it failed on five FIRMs: a handoff missing against the progression (the frame.py note on wh2-social-movements is a real fault), a sensitivity sentence that contradicts itself, two content claims stronger than or different from the progression rows (unit 2 schooling and pay, unit 7's "sold about a million"), and the informed action's safety limits from the row left out. All five are fixed in frame.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:96 | FIRM | handoff vs layer above | ss5-civil-rights-movements hands on to ss8-civil-rights-laws and wh2-social-movements (which assumes it); the frame names only ss8 | Add "; wh2-social-movements (World History II)" (done) |
| frame.md:40-43 | FIRM | internal contradiction | "Units 1, 2, 3, 4, 6, 7, 8 and 9 carry Native or hard-history content" leaves out unit 5, while the same sentence and unit 5's row flag the Three-Fifths Compromise | "Units 1 to 9 carry ... (..., unit 5 the Three-Fifths Compromise), and unit 10 through the research topics and printed source sets students use." (done) |
| frame.md:127 | FIRM | fact beyond the row | Unit 2 says enslaved people were "denied schooling, punished for reading", and that owners kept artisans' pay. The row says barriers to education varied by place and time and owners controlled hiring-out pay, sometimes letting the worker keep part. Unit 3's Phillis Wheatley is a counterexample | "kept from schooling in ways that varied by place and time, punished for escape ... owners controlling the pay, some letting the worker keep part (7b)" (done) |
| frame.md:132 | FIRM | wrong fact vs row | "the trade inside the country that sold about a million people". The row says about a million were forcibly moved from the Upper to the Lower South, some sold and others moved by enslavers | Rewritten as the row has it (done) |
| frame.md:135 | FIRM | safety control missing | The ss5-informed-action row bounds the action: within the classroom adult's authority, at no cost, with no outside contact or public identification. The frame said only "safe for the age" | Limits added to unit 10's teacher note (done) |
| frame.md:129 | SOFT | day reference | "readiness check on grade 3's money (day 43)": day 43 is unit 3's respond day, outside unit 4's days 44 to 59. It agrees with "before it opens", but a reader may stumble | "(the last ten minutes of day 43, unit 3's respond day)" |
| frame.md:68-76 | SOFT | seams incomplete | Some later pickups of grade 4 rows go unnamed: ss4-map-scale in ss5-republic-growth, ss4-regions-resources in ss5-new-england-industry, and ss4-choice-and-force in ss5-slavery-expansion and ss5-civil-war. Each source row is named in seams, and its first use is in an earlier unit | Add those units to the seam rows |
| frame.md:73 / 130 | SOFT | precision | Unit 5 "needs ... grade 4's branches by name". Grade 4 (ss4-national-capital) names the branches' buildings, and grade 3 names the branches, as line 73 itself says | "grade 3's branches by name and grade 4's buildings" |
| frame.md:69, 73 | SOFT | precision | The seams do not say that ss3-rules-rights gets a readiness check before unit 5 (the row says it does). Line 14 already covers unit 5 | Add "with a readiness check" to the ss3-rules-rights entry |
| frame.md:128 | SOFT | precision | The French and Indian War Native list (Delaware, Shawnee, Seneca, Oneida, Odawa) leaves out the Mohawk, Britain's main Haudenosaunee ally | Consider adding the Mohawk |
| frame.md:35-38, 135 | SOFT | row detail | The row's supplied local, regional and global cases (one person against an organized group) and D1.4's "someone beyond the class" step go unmentioned | Leave to the unit plan, or name them in a phrase |

Counts: 5 FIRM, 6 SOFT.

For the layer above: none

For the layers below:
- Unit 2's days and unit plan should follow the corrected wording on schooling and on hired-out pay (the row's own wording).
- Unit 7's days should not say that a million people were "sold". Use the row's "forcibly moved, some through sale".
- Unit 10's informed action days should carry the row's limits (adult's authority, no cost, no outside contact, no public identification).

Checked:
- Units 14+12+17+16+16+17+16+14+16+14 = 152, plus 2 checks x (2 check + 2 respond) = 8, for 160 days = 32 weeks x 5, matching frames.csv. Cumulative ranges: U1 1-14, U2 15-26, U3 27-43, U4 44-59, U5 60-75, check 1 76-79, U6 80-96, U7 97-112, U8 113-126, U9 127-142, check 2 143-146, U10 147-160. These match every range in the cross-subject table, and "assessed two days before" holds for both checks.
- 21 rows, each placed once; 55 distinct MA codes and parts and 29 distinct C3 indicators, as stated. Unit 10's 13 codes counted. MA.5.T5.6 is in unit 8, and 6a and 6b are in unit 9 with ss5-womens-suffrage, as stated. No grade 5 row is excluded.
- Every cross-grade `assumes` is named in seams, and the seven no-assumes rows are listed correctly. There is no intra-grade `assumes`. Every `hands_on` is matched (after the line 96 fix). Model sources were spot-checked (ss3-state-constitution and ss4-national-capital give branches-of-government; ss4-exploration and ss4-states-and-statehood give timeline).
- The readiness checks for units 2, 4, 5 and 10 match the rows' handoff kinds (ss3-sea-trade, ss3-money-saving, ss3-rules-rights, ss3-deliberation). Founding ideas open as a retrieval task.
- Dates: 1619; Georgia 1751; Massachusetts 1783; 1770 King Street; British leave Boston March 1776; Trenton, Saratoga, Valley Forge, Yorktown; Articles 1781 (MA.5.T2.8 wording); 1791 Bill of Rights; 1801 handover; 1803 purchase; Tecumseh 1810; 1830 Act; Worcester 1832; Mashpee 1833; Trail of Tears 1838; 1808 ban; 19th Amendment 1920; Brown 1954; Montgomery 1955-56; March 1963; 1964 and 1965 Acts; Stonewall 1969; 504 sit-in 1977; ADA 1990; 2015 ruling. Leaders listed against MA.5.T2.7.
- Values rules a to d and rule 6 cited consistently with the lens. There is no counterclaim at grade 5 anywhere. US spelling, no em dashes, no product names.
- `python -X utf8 scripts/frame.py check`: 0 failures for this course. The wh2-social-movements note is gone after the fix.

Not checked: scope and sequence, days.csv, unit plans, days. The scope and sequence was opened only to confirm where day 43 falls.

## Fixed and re-checked
1. frame.md:96, handoff: now "| ss5-civil-rights-movements | 9 | ss8-civil-rights-laws (grade 8); wh2-social-movements (World History II) |".
2. frame.md:40-43, sensitivity reads: now "Units 1 to 9 carry Native or hard-history content (unit 3 the French and Indian War's Native alliances and the King Street shooting, unit 5 the Three-Fifths Compromise), and unit 10 through the research topics and printed source sets students use."
3. frame.md:127, unit 2: now "kept from schooling in ways that varied by place and time, punished for escape, and the revolts these led to (5.T1.7a); skilled artisans hired out with owners controlling the pay, some letting the worker keep part (7b)".
4. frame.md:132, unit 7: now "the 1808 ban; the trade inside the country and the forced move of about a million enslaved people from the Upper to the Lower South after 1808, some sold and others taken by enslavers who moved;".
5. frame.md:135, unit 10 teacher note: now "The action is the students' choice, never a cause the course picks, and safe for the age: carried out within the classroom adult's authority, at no cost, without outside contact or public identification."
`frame.py check`: 0 failures. Status flipped to PASS.

Final message to the lead: STATUS: PASS. 5 FIRM found, 5 fixed in frame.md: the missing wh2-social-movements handoff (the frame.py note was a real fault), the unit 5 omission in the sensitivity-read list, the unit 2 schooling and hired-out pay claims brought to the row, unit 7's "sold about a million" corrected to "forcibly moved", and the informed action's safety limits from the row added to unit 10. 6 SOFT. For the layer above: none.
<!-- read-hashes {"frame:social-studies-grade-5": {"docs/courses/social-studies-grade-5/frame.md": "7ba9617b04c20462"}} -->
