STATUS: PASS
Line: section social-studies-grade-5 2.4

Read in full: docs/courses/social-studies-grade-5/u02-4.md, s02.md, days 24-26, the 2.4 pieces (claim-display-24, exit-24, assessment-sources-25, context-25, repair-cues-26, fresh-checks), days.csv, items, handbacks, ENGINES.md. Facts checked on the day 25 panels: Georgia ban 1735 to 1750 and 1751 permission, the 1703 New York household figure, the map arrows (Europe to Africa, Africa to Americas, Americas to Europe), 1662 and 1667 laws, the Felix petition of January 1773. All agree. The plan's day 24 and day 26 blocks lacked I1 to I3 and used pairs and public sharing; fixed. The section still FAILs daycheck on day 26 for data reasons that no file of this section can fix (below).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/u02-4.md field 6, day 24 | FIRM | engine | No Warm-up/Together/Show; pairs-style share part (not in the sources engine). | Rewrote: 10 Warm-up, 5 Together (Show: jot), 10 and 5 On your own, 10 Exit. Meets opens_min 15. |
| u02-4.md field 6, day 26 | FIRM | engine | Last part is Handoff, not the exit; written cues done in pairs. | Parts now Return and repair: Feedback 5, Groups: Repair 20, Exit ticket: Fresh retry 10, Clean-up: Handoff 5; others work alone. |
| data: items.csv s02-R26a to R26i, days.csv day 26, handbacks.csv | FIRM | data | Day 26 has no exit item (R26a-i are kind practice, days.csv exit blank); R26a-i are judged but day 27 never hands them back (9 FAIL lines). The plan hands them back the same day. | See Data fixes. |
| u02-4.md section 4 | SOFT | other | Day 26 "Data contract:" line is empty. | Add the nine R26 ids when the data is fixed. |

Counts: 3 FIRM (2 fixed, 1 data), 1 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: (1) items.csv: set check to exit for s02-R26a to s02-R26i and fill days.csv day 26 exit with those ids (check_min 10 already matches the Exit part). (2) handbacks.csv: add a row from day 26 for s02-R26a to s02-R26i that returns them the same day (to_day 26), or make them not judged; otherwise day 27 must name them, and it is a unit 3 day. Until then daycheck u02-4 shows 10 FAIL lines, all on d026.
For the layer above: s02.md section 3 "retrieve ss4-choice-and-force after the hook on 15" should read "in day 15's Warm-up, before the hook" (section 2.1 change).
For the layers below: d024 and d026 corrected (days report).
Checked / not checked:
- Checked: plan vs unit plan, days.csv, items, handbacks; day 25 panels and key content; unitplan cap (PASS).
- Not checked: every day 25 key line by line; sensitivity read.
The read found 3 FIRM. Fixed and re-checked: (1) day 24 block, (2) day 26 block. Data FIRM left for the lead.
Checks after fixes: unitplan.py PASS u02-4; dayshape clean; daycheck u02-4 10 FAIL lines, all data (above).

Re-check after data pass (2026-12-20): The data pass made s02-R26a to R26i exit rows, filled days.csv day 26 `shows`, and added the handbacks row 26 to 27. I read u02-4.md against these: the plan's day 26 retry bank and 'E24 returned on 26' agree with the data; the plan's empty 'Data contract:' line for day 26 is a SOFT gap that the plan owner may fill with the nine R26 ids. The earlier data FIRM is resolved, so no FIRM fault remains. daycheck u02-4: 0 FAIL; unitplan check grade 5: all PASS.


Gate fixes (2026-12-20): d024 trimmed to two sides; d026's retries R26b to R26i are check=end (R26a the only exit), with the u02-4.md day 26 Shared shape note added. daycheck 0 FAIL, print check, unitplan check clean.

<!-- read-hashes {"section:social-studies-grade-5:2.4": {"courses/social-studies-grade-5/u02-4/assessment-25.md": "51a466e816e54a0c", "courses/social-studies-grade-5/u02-4/assessment-sources-25.md": "e6d92a93049d30b7", "courses/social-studies-grade-5/u02-4/claim-display-24.md": "53c803bc82286ef0", "courses/social-studies-grade-5/u02-4/context-25.md": "ef3a08e9b96be73b", "courses/social-studies-grade-5/u02-4/exit-24.md": "28fee55833288473", "courses/social-studies-grade-5/u02-4/fresh-checks.md": "fedb0713001ea305", "courses/social-studies-grade-5/u02-4/opener.md": "aa75ff2d5160bd80", "courses/social-studies-grade-5/u02-4/repair-cues-26.md": "b933a35a865d1dff", "docs/courses/social-studies-grade-5/u02-4.md": "ad7487fd504f3500"}} -->
