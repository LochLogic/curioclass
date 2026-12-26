STATUS: PASS
Line: section science-grade-7 2.3

Read in full: docs/courses/science-grade-7/u02-3.md, all ten pieces in courses/science-grade-7/u02-3/, d034 to d038. Read against: DEFAULTS.md, s02.md, the unit 2 parts of frame.md and scope-and-sequence.md, u02-4.md with d039, the section 2.2 and 2.1 pieces these days reuse, and the section's rows in days, items, handbacks, materials, ledger, errors and wrongs.

Checked: goals, codes, kinds and exits for days 34 to 38 agree across plan, days.csv, items.csv and day files. E34 to E38 match s02-X34 to s02-X38 in numbers and keys; E38 matches s02 field 5. Every part list sums to 50. Repairs in field 4 land in the warm-ups named in handbacks.csv. Invented records agree (Bare 24.0, Loose 24.2, Snug 24.8, repeat 24.7 at minute 6), and the 1 g and 3 g model rows are the 2 g rises scaled by half and by one and a half. Lesson mapping (6 for days 34 and 35, 7 for day 36, 8 for days 37 and 38) was confirmed by opening the first page of each OpenSciEd Unit 7.2 teacher edition in the archive.

Verdict: teachable, consistent and safe as planned. No FIRM found.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| docs/courses/science-grade-7/u02-3.md:146 | SOFT | "Still to make" lists the participation sheet, two day 38 tables and exit drawings, which now exist. | none |
| docs/courses/science-grade-7/u02-3.md:20 | SOFT | E34 does not mention the survey sentence that the Lunch box card prints and days.csv names. The key is the same either way. | none |

RIPPLE: none

## For the lower layers
None.

## Fixed and re-checked
Nothing needed a fix. chk.py: 0 failures in all 15 files.

## For the lead
Question: does frame.md:148 conflict with s02.md:27? Not with that sentence. Frame line 27 says unit 2 starts MS-ETS1-3 and grade 8 completes it; s02.md:27 says "Grade 8 completes systematic comparison and combining features." Those agree.

There is a real mismatch elsewhere. Frame lines 27 and 148 also promise a task: students combine a useful feature from each of two tested designs in one device and test that device in the planned retest. No day does this. Days 36 to 40 name promising features, then change and retest one input at a time; days 39 and 40 in days.csv and u02-4.md say the same, and u02-4.md:114 leaves combined features to grade 8. Combining two features in that retest would also break the unit's one-change rule (error F).

It does not block this section: MS-ETS1-3 is not owned here, and s02, the scope and sequence and days.csv all support the section. Suggested fix is in the frame, not the days (your call, not applied):
- frame.md:148, old: "students compare two tested designs against the criteria, identify one useful feature from each, use trial evidence to justify combining the features in one device, and test that device against the amount, time and temperature criteria in the planned retest (builds MS-ETS1-2 and MS-ETS1-3, owned in grade 8)"
  new: "students compare tested designs against the criteria, identify promising features, change one feature at a time, and test the changed device against the amount, time and temperature criteria in the planned retest (builds MS-ETS1-2 and starts MS-ETS1-3, both owned in grade 8, where features are combined)"
- frame.md:27, old: "Unit 2 starts MS-ETS1-3 by combining tested design features."
  new: "Unit 2 starts MS-ETS1-3 by comparing tested designs and identifying promising features."
- frame.md:111, old: "Comparing designs, combining the best features"
  new: "Comparing designs, identifying promising features". The grade 8 frame repeats the old label at its line 76.

<!-- read-hashes {"section:science-grade-7:2.3": {"courses/science-grade-7/u02-3/baseline.md": "fc041966280458fb", "courses/science-grade-7/u02-3/devices.md": "24c4dd1a66736c56", "courses/science-grade-7/u02-3/gallery.md": "98182525a9a62c88", "courses/science-grade-7/u02-3/grid.md": "283d95461df84175", "courses/science-grade-7/u02-3/inner.md": "6e1ac7e1321bcd51", "courses/science-grade-7/u02-3/lunch.md": "707933af016ea090", "courses/science-grade-7/u02-3/opener.md": "d869eec60feaa922", "courses/science-grade-7/u02-3/participation.md": "6e4c4547f99893b0", "courses/science-grade-7/u02-3/predictions.md": "c3dc39f5a3f25fdb", "courses/science-grade-7/u02-3/trade.md": "7c880a4f42e4b78c", "docs/courses/science-grade-7/u02-3.md": "e0335d65bbf9378d"}} -->
