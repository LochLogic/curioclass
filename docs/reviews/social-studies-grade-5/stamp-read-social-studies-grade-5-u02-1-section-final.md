STATUS: PASS
Line: section social-studies-grade-5 2.1 (trusted final read)

Read the section plan docs/courses/social-studies-grade-5/u02-1.md in full and every piece in courses/social-studies-grade-5/u02-1/ apart from day files: opener, readiness, family, source-noticing-15, law-slips-16, route-harbor-16, network-17, exit-15, exit-16, exit-17 (with map-exit17.svg), fresh-checks, record, and the unit-wide built key-u2.md. I judged them against s02.md, the days.csv rows for days 14 to 17, and the s02 rows of items.csv. The history is accurate and sourced: the 1619 Virginia arrival, the 1662 maternal-status law, the 1667 baptism law and the Middle Passage. Sensitivity controls are in place: no reenactment, no images of bodies and no family disclosure. Every day fits its 40 minutes. As found, the read had three FIRM faults: two places where the plan and its pieces disagreed, and one record sheet with too few components. All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/u02-1.md:28 | FIRM | contradicts days.csv | The plan claims Q2 and Q9 only, but day 16 shows s02-Q1a | Now reads "Q1a (origins, shown on day 16), Q2 and Q9" (done) |
| docs/courses/social-studies-grade-5/u02-1.md:30-31 | FIRM | plan vs piece | The plan puts X15a and X16a on the half slip; exit-15 and exit-16 print them in the student-page Exit box | Both now read "(student-page Exit box)" (done) |
| courses/social-studies-grade-5/u02-1/record.md:42 | FIRM | record misses a scored step | The X23b row has 2 components; the item's key scores 3, and the "Pennsylvania family details unknown" step had nowhere to be recorded | Row now lists the item's three steps (done) |
| courses/social-studies-grade-5/u02-1/source-noticing-15.md | SOFT | practice not printed | P15-4 (unanswered issue) and K15-1 (choice and force) are named in the plan but printed on no sheet | Print both on source-noticing-15 |
| courses/social-studies-grade-5/u02-1/network-17.md | SOFT | missing piece | Day 17 uses "Smith's crossing line" and P17-3 (bar measure); neither is printed | Add the line and P17-3 |
| courses/social-studies-grade-5/u02-1/route-harbor-16.md:27 | SOFT | answer printed | "The dock lets repairers reach boats" prints P16-4's answer (a teaching model, practice only) | Drop the sentence or accept it as the model |
| courses/social-studies-grade-5/u02-1/readiness.md:33 | SOFT | drift from unit plan | The harbor has no fishing boats, but unit plan item 2 names fishing boats | None needed; the key matches the page |
| u02-1.md days 15 to 17 | SOFT | plan.py shape-note | 3 baseline "Shared shape" FAIL lines | Rename each day's Shape line as the checker expects |

Counts: 3 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: (1) s02.md field 5: the Owner column says "section 2.1" for every Q. It should be 2.1 for Q1a, Q2 and Q9; 2.2 for Q1b-d and Q4; 2.3 for Q3, Q5, Q6 and Q7; 2.4 for Q8. (2) The error register in s02.md field 6 has no letter S, but wrongs.csv uses S for Q1d. Add a row S, "No early leader enslaved anyone." (3) wrongs.csv gives X19b's wrong "She has an ordinary job she can leave" letter B. It should be G or E.
For the layers below: none

Checked:
- The plan against s02.md and the days.csv rows for days 14 to 17: goals, codes, exits and minutes.
- Exit and practice copies against items.csv, word for word.
- The facts in the 1619, 1662 and 1667 slips and the network.
- The key and record rows for the section's items.
- Safety and sensitivity.
- Minutes: 40 a day.
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked: 1. u02-1.md:28, owned items now include Q1a. 2. u02-1.md:30-31, X15a and X16a now placed in the Exit box. 3. record.md, X23b components now match the item's steps.
Checks: unitplan.py PASS for u02-1. plan.py shows only the 3 shape-note lines, which were already in the baseline. printday.py and keypages.py report no FAIL. gate.py reports 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:2.1": {"courses/social-studies-grade-5/u02-1/exit-15.md": "b7271d3a23dcbe29", "courses/social-studies-grade-5/u02-1/exit-16.md": "5c6475b8e3a508a2", "courses/social-studies-grade-5/u02-1/exit-17.md": "fa2cf04089b199ea", "courses/social-studies-grade-5/u02-1/family.md": "e1012ef6cf1ed450", "courses/social-studies-grade-5/u02-1/fresh-checks.md": "f1f6b8f25eae306b", "courses/social-studies-grade-5/u02-1/key-u2.md": "d18c2656329190e2", "courses/social-studies-grade-5/u02-1/law-slips-16.md": "b9062ce761e0d2bd", "courses/social-studies-grade-5/u02-1/network-17.md": "6d5a06dabfc83e8d", "courses/social-studies-grade-5/u02-1/opener.md": "d65a914b6e41ba2e", "courses/social-studies-grade-5/u02-1/readiness.md": "7ed62d72612d6dfd", "courses/social-studies-grade-5/u02-1/record.md": "76d0271722695db4", "courses/social-studies-grade-5/u02-1/route-harbor-16.md": "8e0cfb97229ee97d", "courses/social-studies-grade-5/u02-1/source-noticing-15.md": "fbd89b019bfa5198", "docs/courses/social-studies-grade-5/u02-1.md": "7c8839092b5089c7"}} -->
