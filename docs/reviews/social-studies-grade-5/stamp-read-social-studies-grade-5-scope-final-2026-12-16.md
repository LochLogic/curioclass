STATUS: PASS
Line: ss social-studies-grade-5 (trusted final read)

Read cold: docs/courses/social-studies-grade-5/scope-and-sequence.md in full and the scope columns of all 160 rows of data/plans/social-studies-grade-5/days.csv (day, stretch, unit, kind, goal, skills, codes, assess, school_day, note, retrieves), against frame.md, the course's frames.csv and course-list.csv rows, the 21 grade 5 rows of data/progressions/social-studies.csv (none excluded at grade 5), the lens, DEFAULTS.md, the AGENTS.md read rules, and the named codes in ma-hss-2018.txt and c3-indicators.txt. Units, spans, day counts, checks, readiness days, seams, candidates, values-rule days and informed-action limits all match the frame and the rows. Every owned code is taught before it is assessed, and no code is claimed that another grade owns. The facts and dates checked are right. The read found one FIRM: the scope says every assessment day with hard-history sources carries the "sensitivity read" note, but six such days and several frame-flagged teaching days did not. That is now fixed in days.csv and the scope page. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:12 vs days.csv days 13, 42, 58, 95, 125, 143 (and teaching days 37, 92, 104, 107, 108, 114 to 116) | FIRM | scope and days.csv contradict; sensitivity control | The scope says "each such day, and each assessment day with hard-history sources, says 'sensitivity read' in its note". End-of-unit assessments 13 (King Philip's or Pequot War, epidemic), 42, 58 (Native and African people in the war), 95, 125 (Civil War causes, slavery) and check day 143 (removal or slavery's spread) lacked it. So did frame-flagged teaching days: 37 (battle violence), 92 (mill work for young women and children), 104 (removal perspectives), 107 and 108 (abolition, Douglass's account), and 114 to 116 (slavery as cause, the seceding states' declarations). | Appended "sensitivity read (docs/pipeline/briefs/sensitivity-read.md) with the unit plan: ..." to each of those 14 notes. Added the days to the list in line 12. |
| days.csv day 74; scope-and-sequence.md:78 | SOFT | precision | Day 74 also assesses D2.His.1 (a practiced code, a timeline task) the day after day 72's ten-minute review, and course check 1 (day 77) asks a timeline again. Line 78's assessment list omits the timeline item. The item sets differ: day 74 is invented practice dates and day 77 is the founding years. | Accepted; the lower layers quote day 74. |
| days.csv day 82 | SOFT | precision | "Adams: the first political parties". The parties formed under Washington; Adams's term is where the party contest sharpened. | Accepted (optional wording: "the party contest under Adams"). |
| days.csv day 105; day 111 | SOFT | precision | MA.5.T5.1's "state by state" is implicit in the free and slave states map, not named in the goal. | Accepted. |
| scope-and-sequence.md:9; days 15, 44, 60, 147 | SOFT | wording | The line says every unit writes the supporting questions on its first day. These opening goals name only the compelling question. | Accepted. |
| days.csv retrieves column | SOFT | consistency | The column is filled only on days 60, 61, 64 and 66. Other retrieval tasks are named only in the note. | Accepted. |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none.
For the layers below:
- s05/u05-4 and day 74's shows: the day 74 timeline item (D2.His.1) sits beside course check 1's timeline on day 77. Confirm the two do not repeat.
- Unit plans for units 1, 3, 4, 6, 7 and 8: the newly flagged days (13, 37, 42, 58, 92, 95, 104, 107, 108, 114 to 116, 125, 143) should be in each unit's sensitivity read.

Checked:
- Unit spans 1-14, 15-26, 27-43, 44-59, 60-75, 80-96, 97-112, 113-126, 127-142 and 147-160 are 14, 12, 17, 16, 16, 17, 16, 14, 16 and 14 days. That is 152 in units, plus check days 76-79 and 143-146 (8), for 160 total. This matches frames.csv: 10 units, 160 days, 40 minutes, 5 a week, 32 weeks.
- Week claims at 5 days a week are right for every unit. Check 1 falls in week 16. Check 2 falls in week 29, with its last respond day (146) in week 30. CALENDAR.md core check weeks agree (math 11/22/31, science 10/21/30, ELA 17/32).
- Days run 1 to 160 with no gaps. Kinds are Understanding 96, Application 35, Check 15 and Respond 14. Assess values: 11 end, 4 course, 4 readiness (days 14, 43, 59, 146).
- All 84 owned codes (55 MA codes and parts, 29 C3 indicators) are taught on a day before their first assessed day. D2.His.1.3-5, owned by grades 3 and 4, is used only as practiced. Every code exists in ma-hss-2018.txt or c3-indicators.txt.
- Compressible days (3, 8, 18, 40, 53, 56, 70, 82, 152) match the notes, giving 151 days. The only owned code that lives only on a compressible day is D3.3 on day 152, as the scope says.
- Seam retrievals sit on days 1, 10, 15, 27, 44, 60, 61, 80, 85, 91, 97, 113, 150 and 155. Readiness reteaches fall before days 16, 54, 61 and 156. Every candidate placement matches the scope.
- Values rules: day 101 (Worcester, rule a), day 115 (the seceding declarations, rule b), day 139 (2015 ruling, rules a, c, d). The day 157 action limits match the frame and ss5-informed-action.
- Facts checked: 1619; the 1660s laws; Georgia from 1751; Massachusetts by 1783; Freeman and Walker suits; Proclamation of 1763; the Acts 1764 to 1774; British leaving Boston March 1776; Articles adopted by Congress 1777 and ratified 1781; Northwest Ordinance 1787; the Bill of Rights by two-thirds of each house and three-fourths of state legislatures, 1791; cotton gin 1793; handover 1801; Purchase 1803; Lewis and Clark 1803 to 1806; Tecumseh 1810; Removal Act 1830; Worcester 1832; Mashpee 1833; Trail of Tears 1838; the 1808 ban and about one million moved; Brown 1954; Montgomery 1955 to 1956; March 1963; Acts 1964 and 1965; Stonewall 1969; 504 sit-in 1977; ADA 1990; 2015 marriage ruling; 19th Amendment 1920.
- ELA lean spans (ELA unit 2 days 42 to 80, unit 3 days 84 to 123) match the ELA scope.
- sequence.py check: 0 failures. frame.py check: social-studies-grade-5 0 failures (10 units, 160 days, 152 in units, 8 for checks and respond days).

Not checked: unit plans, section plans, days, items.

The read found 1 FIRM. Fixed in the scope and re-checked:
1. data/plans/social-studies-grade-5/days.csv: the sensitivity-read note was appended to days 13, 37, 42, 58, 92, 95, 104, 107, 108, 114, 115, 116, 125 and 143. The edit used the csv module, touched only those 14 lines, and kept column order and quoting.
2. docs/courses/social-studies-grade-5/scope-and-sequence.md line 12: the list of flagged days now adds "and on days 13, 37, 42, 58, 92, 95, 104, 107, 108, 114 to 116, 125 and 143 at the final read".
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

Lead note (2026-12-16, before filing): the unit 5 re-read found day 73 (end-of-unit check, part 1, unseen sources on the Three-Fifths Compromise) without the "sensitivity read" note this scope requires of every assessment day with hard-history sources, the same fault as the FIRM above. Added to day 73's note in days.csv and to the list on scope-and-sequence.md line 12. sequence.py check: 0 failures.

<!-- read-hashes {"ss:social-studies-grade-5": {"data/plans/social-studies-grade-5/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "88cb0d51efe2f07d", "docs/courses/social-studies-grade-5/scope-and-sequence.md": "3c5dc2b140664b14"}} -->
