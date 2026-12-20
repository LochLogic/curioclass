STATUS: PASS
Line: section social-studies-grade-5 1.4

Read plan u01-4.md, d010-d014, pieces, key-assessment, key-maps, key-retries cold, without reviews, earlier reports or git. Content and keys agree with the unit plan and CSV items; no item printed stem, picture or key was changed. The FIRM faults were engine shape (Warm-up retrieval, Show line with teacher move, On your own floor, role-word part names) plus word-cap and ledger-review issues introduced and fixed while rewriting. The remaining check FAILs are data-layer only (listed below).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/u01-4.md:6 | FIRM | engine | Day 10-12 plan lines off-engine. | Rewritten to match; unitplan PASS. |

Counts: 1 FIRM, 0 SOFT

Items whose printed task or key changed: none

Data fixes for the lead: days.csv opens_min days 10-12 now 11, 12, 10. Day 14: items.csv needs exit rows or shows names for s01-R14a-i, s02-R1a, s02-R1b, s02-R2 (15 FAIL lines are CSV only). materials.csv row 32 mentions day 14 but materials/print line/Before class do not name it.

For the layer above: ENGINES gives a Warm-up one repair of at most 5 minutes while handbacks.csv and the unit plan give each Return 10 minutes; resolved as Warm-up fresh retry (5) plus Teach priority explanation (5), retry first (reverse of the handbacks note). handbacks.csv where='Return' now matches the 5-minute Warm-up part first; split the row.

For the layers below: none beyond the day files.

Checked / not checked: daycheck, dayshape triage, unitplan check; one-adult arithmetic (30 children, 45 s turns, 30 s marking after class) shown on each day. Not checked: live source pages that returned 403.

The read found 1 FIRM. Fixed and re-checked: (5) docs/courses/social-studies-grade-5/u01-4.md:6

Checks after fixes: unitplan PASS for the section plan; daycheck leaves only CSV-owned FAIL lines (opens_min, items.csv exit types, day 14 rows, materials row 32).

Re-check after data pass (2026-12-20): The data pass changed days.csv days 10 to 12 (opens, opens_min), day 14 `shows` (now '= none' for the end assessment and the unit 2 readiness check, the form days 43 and 59 use), materials row 32, and one line of d014 ('Keep the unit 2 readiness master covered'). I checked the line against the plan and materials: they agree. No fault in the plan or pieces; no fix. daycheck u01-4: 1 FAIL line (day 14 no exit question), left for the lead as a script question.

<!-- read-hashes {"section:social-studies-grade-5:1.4": {"courses/social-studies-grade-5/u01-4/assessment-sources.md": "5ad7471640f7ebad", "courses/social-studies-grade-5/u01-4/assessment.md": "80de9465910df806", "courses/social-studies-grade-5/u01-4/claim-components.md": "319c58ec0f3fc144", "courses/social-studies-grade-5/u01-4/exit-box-10.md": "36f29c5e43128619", "courses/social-studies-grade-5/u01-4/exits.md": "bbe355fdda8f0e6f", "courses/social-studies-grade-5/u01-4/key-assessment.md": "15aa46a0e4b47442", "courses/social-studies-grade-5/u01-4/key-exits.md": "4e226f55a9e16ed2", "courses/social-studies-grade-5/u01-4/key-maps.md": "450be21770436ffa", "courses/social-studies-grade-5/u01-4/key-readiness-next.md": "c3018255d1a38a61", "courses/social-studies-grade-5/u01-4/key-retries.md": "6a1f5a8eab85e041", "courses/social-studies-grade-5/u01-4/map-display.md": "7c8e2a997ecab517", "courses/social-studies-grade-5/u01-4/opener.md": "94d91873e49275cb", "courses/social-studies-grade-5/u01-4/readiness-next.md": "0d75d40d048c782c", "courses/social-studies-grade-5/u01-4/retries.md": "bf53098b6644fa96", "courses/social-studies-grade-5/u01-4/sources-10.md": "c637d83c81fc6b86", "courses/social-studies-grade-5/u01-4/sources-11.md": "7b3c410af7fe7b5d", "courses/social-studies-grade-5/u01-4/sources-12.md": "9cd590ffd1c151a4", "docs/courses/social-studies-grade-5/u01-4.md": "3a4c9750145b6f4b"}} -->
