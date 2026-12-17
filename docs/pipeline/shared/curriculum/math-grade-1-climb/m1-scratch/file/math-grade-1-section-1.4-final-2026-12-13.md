STATUS: PASS
Line: section math-grade-1 1.4

Read cold: the section plan docs/courses/math-grade-1/u01-4.md in full and its ten pieces (opener, counting-check, exit-14, exit-15, exit-box-15, survey-slips, survey-record, cloud-check, key-exits, key-assessment), against the unit plan s01.md, the days.csv rows of days 14 to 16, and the items.csv, wrongs.csv, errors.csv, parts.csv, materials.csv and handbacks.csv rows the section uses, with DEFAULTS.md, UNIT-PLAN.md, LESSON-DAY.md and the math lens. Days, kinds, codes, owned items (C1, D1, D2, E14, E15), minutes, the revision schedule and the response centers agree with the unit plan and data. Every printed picture was counted: exit-14 shows flags 5, hooks 2, zigzags 1; exit-15 and exit-box-15 show winged 8, finned 3, spiky 1; cloud-check shows kites 6, puff 1, spirals 4; counting-check shows 11 circles, three step boxes and the 12 and 16 endpoint boxes. Both keys match items.csv and wrongs.csv word for word, and no child page prints a key. As found, the read failed on three FIRMs: two stale copies of data in the plan and one slip-making step that cannot be done in class. All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u01-4.md:83, 87 | FIRM | content | The section 4 error table's "first shown" examples for B (day 5, 6 - 2) and F (day 10, reds 8 and blues 5) contradict errors.csv and the s01 register: B is day 12, 18 - 13, wrong 18; F is day 13, rug 9 and beanbag 4, wrong 9. | Changed to "Day 12, 18 - 13 gives the endpoint 18 beside five steps." and "Day 13, rug 9 and beanbag 4, 9 more beside 5 more." (fixed) |
| docs/courses/math-grade-1/u01-4.md:175 | FIRM | content | Two rooms gives the D2 at home 20 minutes. items.csv s01-D2a says "The whole D2 product gets 25 minutes", and s01 field 5 does too. Revise 5 + D2 25 + check 5 = 35 also breaks the DEFAULTS cap of 30. | Now reads "Day 16 at home, work on D2 for twenty-five, then check and close in five; revisions are skipped at home." (fixed; d016's At home matches) |
| courses/math-grade-1/u01-4/survey-slips.md:7 | FIRM | one-adult | The note says the teacher copies the group's chosen pictures onto the slips. The trio is only chosen in Launch, so that copying has to happen inside Launch's last 2 to 3 minutes. That is 30+ slips x 3 drawings, while the teacher is also running the H repair group. It also contradicts plan section 11, "D1 slips with six animal pictures". | The note now says to print and cut this six-picture strip as the slips, one per child plus spares; each child circles one of the group's three chosen pictures. (fixed; d015 matches) |
| docs/courses/math-grade-1/u01-4.md:105 | SOFT | timing | C1 is 15 children x 60 s = 15 min exactly, with no time for changeover. The waiting seat makes it workable, but there is no slack. | None; it agrees with s01 and days.csv. |
| courses/math-grade-1/u01-4/survey-record.md:11 | SOFT | other | The child's sheet prints 15 raw-list boxes that no child fills; the teacher fills one kept copy after class. | Print the boxes only on the teacher's kept copy, or tell children to leave them blank. |

Counts: 3 FIRM, 2 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above:
- docs/courses/LESSON-DAY.md "The At home block" (30 to 40 minutes, 40 to 50 on an assessment day, and its script check) contradicts docs/courses/math-grade-1/DEFAULTS.md "At home. 15 to 30 minutes". These days now follow DEFAULTS, with 30 minutes each. Exact change: in LESSON-DAY Minutes, add "a course DEFAULTS.md At home line overrides these ranges", or make the check read DEFAULTS.
- s01 field 7 and the days.csv day 16 note allow 30 minutes after class to score 30 children x 15 components (C1a, C1b, D1, 13 D2 rows). That is about 4 seconds a component. Exact change: "about 60 to 90 minutes after class", or split scoring across days 16 and 17. This is outside class minutes, so it is not a FIRM here.
For the layers below: Day faults found and fixed in this read: d014 and d016 At home were over 30 minutes; d014 At home skipped the C1 that plan section 10 says to hear; in d015 the slips were blank but the child circles a picture, and one adult had 3 minutes to tape 30 slips. See days-1.4.md.
Checked / not checked:
- Checked: every field against s01 and the data; every item copy in both keys; every picture count; the arithmetic of every key and difference (including the count-back routes); rule 4 reserves (11 + 3, 16 - 12, 5/2/1, 8/3/1, 6/1/4 absent from practice); safety and no disclosure (imaginary choices, pretend slips, paper pieces larger than a small-parts tube).
- Not checked: a blind solve of every item (the key read does that); later units; day 17 and 18 pick-up (not written yet).
The read found 3 FIRM. Fixed and re-checked:
1. u01-4.md section 4 table, rows B and F: now agree with errors.csv.
2. u01-4.md section 10, Teaching one child: day 16 at home is D2 25 plus check and close 5.
3. survey-slips.md teacher_note: printed six-picture strips are the slips.
daycheck.py after fixes: clean

<!-- read-hashes {"section:math-grade-1:1.4": {"courses/math-grade-1/u01-4/cloud-check.md": "91c3c939eb068851", "courses/math-grade-1/u01-4/counting-check.md": "33583306fe2f0689", "courses/math-grade-1/u01-4/exit-14.md": "d7757981409907af", "courses/math-grade-1/u01-4/exit-15.md": "37df938f39c51a33", "courses/math-grade-1/u01-4/exit-box-15.md": "411f43f2dcf14f7e", "courses/math-grade-1/u01-4/key-assessment.md": "45b13fdd3be9456f", "courses/math-grade-1/u01-4/key-exits.md": "a9375f9d602463f9", "courses/math-grade-1/u01-4/opener.md": "3ef13b16a8dfc7c3", "courses/math-grade-1/u01-4/survey-record.md": "913a4a2cbc345978", "courses/math-grade-1/u01-4/survey-slips.md": "d4c21a9644217a49", "docs/courses/math-grade-1/u01-4.md": "b551d8f7a8d2371d"}} -->
