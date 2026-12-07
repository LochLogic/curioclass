STATUS: PASS
Line: unit social-studies-grade-5 05 (trusted final read)

Read cold: docs/courses/social-studies-grade-5/s05.md in full, against the frame's unit 5 row, seams, models and check lines, the scope's unit 5 section and course-level check 1, days.csv days 59 to 80, the ss5-constitution progression row and its assumes, the lens, the standard, DEFAULTS.md and the C3 codes named. Day span, sections, kinds, goals, readiness (day 59) and retrieval (days 60, 61) agree with the layers above. The compelling question is open to more than one defensible answer. Convention passages, the Hall petition, Jefferson, Madison, Mason, Congress's 1789 resolution and the Banneker letter are attributed, dated and accurate. The read found two FIRM faults. First, the end-of-unit assessment scored two codes that days.csv does not list for its days: Q9 scored D1.1 on day 73 and Q8 scored D2.His.1 on day 74, while days.csv says "every part of each listed code". Second, the generated Day list rows for days 60 and 61 were stale against days.csv notes. Both are fixed in the unit plan. Verdict as found: FAIL; after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:73-74 (before fix), with :78, :80, :89, :93, :104-105, :193 | FIRM | contradicts layer above (assessed codes) | Q8 scores D2.His.1.3-5 on day 74 and Q9 scores D1.1.3-5 on day 73. days.csv lists neither code on either Check day, and its note says only listed codes are asked. | Deleted the Q8 and Q9 rows, the Q8 date-verification paragraph, their look-for rows, scoring clauses and the Q8.1-2; Q9.1 response row. Timing now reads 32 of 35 (day 73) and 31 of 35 (day 74), with the freed minutes used to recheck answers. D1.1 and D2.His.1 are still observed in the day 60 and day 72 exits. |
| s05.md:237-238 (before fix) | FIRM | mechanical field wrong against data | Day list notes for days 60 and 61 omitted days.csv text: the ss3-founding-ideas retrieval (day 60) and the ss4-states-and-statehood retrieval (day 61). | Regenerated the s05 Day list rows from days.csv using unit_skeleton.build and swap_day_list for s05 only. Also corrected the field 4 retrieval row for day 60 (a one-line change on the same data) to match the days.csv note. |
| s05.md:70, :76 | SOFT | assessment design | D2.Civ.3.3-5 is asked twice, in Q3c (day 73) and Q7 (day 74), although the note says each part is asked once across the two days. | Name Q7 as D2.Civ.3's item of record and treat Q3c as context. |
| s05.md:64-66 | SOFT | goal coverage | Day 73's goal asks "why one provision was written", but Q3c asks about a town rule and a state law. Only Q7 on day 74 treats a constitutional provision. | Point Q3c to one provision, or cite Q7 as the item for that clause. |
| s05.md:118 | SOFT | exit fit | The day 71 exit (X71) compares Jefferson and Madison on a bill of rights in general. The day 71 goal is about one amendment. | Ask what each source shows about the amendment the class is studying. |
| s05.md:162 | SOFT | wording | Error S says "On 61", but D1.1 is observed on day 60. | Change to "On 60". |
| s05.md:176 | SOFT | time estimate | Marking is costed for 25 students (200 minutes). A class of about 30 needs 240. | Restate the estimate for 30. |
| s05.md:218 | SOFT | check set | Tennessee is not compared. | Compare it when the PDF can be read. |
| s05.md:223 | SOFT | sensitivity prep | The hard-history framework is marked unread. | Read it before the sensitivity read. |

Counts: 2 FIRM, 7 SOFT.

For the layer above: none
For the layers below: u05-1.md and u05-4.md name assessment items Q8 or Q9. Those items were removed from s05, so the section plans should drop them (D1.1 and D2.His.1 stay as day 60 and day 72 exit evidence). unitplan.py reports every u05 file PASS.

Checked:
- Header span, sections, kinds and counts against days.csv; generated Day list regenerated and compared by script
- Readiness check (day 59, ss3-rules-rights) and retrieval tasks (days 60, 61) against days.csv and the row's assumes
- Codes per teaching day and per Check day; every listed code on days 73 and 74 has an item
- Compelling question, supporting questions, and multiple voices in the Convention debate
- Exits and assessment items: new cases, one ask each, matched to verbs, nothing assessed before it is taught
- Facts and quotations: Convention dates (June 11, June 16, July 11, July 12), Hall 1777, Jefferson's letter of December 20, 1787, Madison's speech of June 8, 1789, Mason's section 10, Congress's resolution of September 25, 1789, Banneker's letter of August 19, 1791, New Jersey voting to 1807, the Article V thresholds
- Minutes on days 73, 74 and 75
- Sensitivity controls: Three-Fifths stated plainly; women's exclusion; amendments taught as text and rulings
- unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s05.md field 5: removed Q8 (D2.His.1, day 74) and Q9 (D1.1, day 73) and every reference to them; timing restated as 32 of 35 and 31 of 35.
2. s05.md Day list rows 60 and 61 regenerated from days.csv; the field 4 day 60 retrieval row brought into line with the days.csv note.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-grade-5:5": {"docs/courses/social-studies-grade-5/s05.md": "efce7eb4a3ac98fc"}} -->
