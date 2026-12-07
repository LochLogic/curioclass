STATUS: PASS
Line: unit social-studies-grade-5 06 (trusted final read)

Read cold: docs/courses/social-studies-grade-5/s06.md in full, against the frame's unit 6 row, seams (ss4-westward-growth, ss4-political-map, ss4-trade-north-america), the models carried, the scope's unit 6 section, days.csv days 80 to 96, the four progression rows (ss5-first-presidents, ss5-republic-growth, ss5-war-of-1812, ss5-new-england-industry) and their assumes, the lens, the standard and the C3 codes named. Sections, kinds, goals and retrieval days agree with the layers above. The facts check out: Adams's nomination of February 25, 1799; Lewis's journals of May 16 and August 8, 1805; the Fort Mandan and Fort Clatsop grid positions; the dates of the Treaty of Ghent and New Orleans; Factory Tracts No. 1 (1845). The Purchase is taught as France's claim, and the nations are named in the present tense. The read found two FIRM faults. First, Q8 scored D1.1.3-5 on day 95, which days.csv does not list. Second, the Day list row for day 85 was stale against days.csv. Both are fixed. Verdict as found: FAIL; after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:69 (before fix), with :86, :88, :101, :109, :192 | FIRM | contradicts layer above (assessed codes) | Q8 scores D1.1.3-5 on day 95. days.csv day 95 does not list D1.1, and its note says "every part of each listed code asked once". | Deleted the Q8 row, its record-sheet cell, look-for row and response row, and the "Feeds Q8" pointer on the day 80 exit. Timing now reads 39 of 40, with one minute to hand out the packet. D1.1 is still observed on the day 80 exit. |
| s06.md:246 (before fix) | FIRM | mechanical field wrong against data | The Day list note for day 85 omitted the days.csv retrieval task on ss4-political-map. | Regenerated the s06 Day list from days.csv using unit_skeleton.build and swap_day_list for s06 only. |
| s06.md:87 | SOFT | minutes | After the fix the Check day holds 39 minutes of items in a 40-minute day, with items read aloud inside their own minutes. That is tight for about 30 children. | Trial it. If it runs over, trim an instance in Q2 or Q4, never a code part. |
| s06.md:83 | SOFT | frame content | The frame and the row say Washington and Jefferson enslaved people "and Adams did not". The plan never states the Adams half. | Add "state plainly that Adams enslaved no one" to the 82 profile. |
| s06.md:147 | SOFT | wording | Error A says "On 82", but A is first used on the day 81 exit. | Change to "On 81". |
| s06.md:178 | SOFT | time estimate | Marking at three minutes per student is not costed for a class of about 30 (90 minutes). | State the total. |
| s06.md:224 | SOFT | check set | Tennessee is not compared. | Compare it when the PDF can be read. |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: u06-1.md and u06-5.md name item Q8. It was removed from s06, so those section plans should drop it (D1.1 stays as day 80 exit evidence). unitplan.py reports every u06 file PASS.

Checked:
- Header span, sections and kinds against days.csv; Day list compared by script and regenerated
- Retrieval tasks on days 80, 85 and 91 against days.csv notes and the rows' assumes
- Codes per teaching day and on day 95; every listed code has an item
- Compelling question with more than one defensible answer; supporting questions; Native nations' own pages
- Exits: new cases with their own numbers; Q5a and X90 arithmetic
- Facts, dates, quotations and sources as named above
- Minutes on days 95 and 96
- Sensitivity controls: France's claim only, the enslaving presidents, York, mill work, the two accounts of Sacagawea's origin
- unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s06.md field 5 and field 7: removed Q8 (D1.1 on day 95) and every reference to it; timing restated as 39 of 40.
2. s06.md Day list regenerated from days.csv (day 85 note).
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-grade-5:6": {"docs/courses/social-studies-grade-5/s06.md": "047eb68d46410b14"}} -->
