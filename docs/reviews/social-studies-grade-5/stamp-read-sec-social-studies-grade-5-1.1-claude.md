STATUS: PASS
Line: section social-studies-grade-5 1.1

Read plan docs/courses/social-studies-grade-5/u01-1.md, d001-d003, pieces cold, without reviews, earlier reports or git. Content and keys agree with the unit plan and CSV items; no item printed stem, picture or key was changed. The FIRM faults were engine shape (Warm-up retrieval, Show line with teacher move, On your own floor, role-word part names) plus word-cap and ledger-review issues introduced and fixed while rewriting. The remaining check FAILs are data-layer only (listed below).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/u01-1.md:6 | FIRM | engine | Plan section 6 part lines described the off-engine shape. | Part lines and header sentence rewritten to match; unitplan PASS. |

Counts: 1 FIRM, 0 SOFT

Items whose printed task or key changed: none

Data fixes for the lead: days.csv opens_min/opens for days 1-3 now 18 (Teach 8 + Together 10), 11 (5+6), 12 (5+7) with opens naming the new parts. items.csv: s01-X3b (practice) should be check=exit for day 3; s01-X1b likewise (day 1 Exit box). Day 14 and materials.csv row 32 lines belong to 1.4.

For the layer above: ENGINES gives a Warm-up one repair of at most 5 minutes while handbacks.csv and the unit plan give each Return 10 minutes; resolved as Warm-up fresh retry (5) plus Teach priority explanation (5), retry first (reverse of the handbacks note). handbacks.csv where='Return' now matches the 5-minute Warm-up part first; split the row.

For the layers below: none beyond the day files.

Checked / not checked: daycheck, dayshape triage, unitplan check; one-adult arithmetic (30 children, 45 s turns, 30 s marking after class) shown on each day. Not checked: live source pages that returned 403.

The read found 1 FIRM. Fixed and re-checked: (4) docs/courses/social-studies-grade-5/u01-1.md:6

Checks after fixes: unitplan PASS for the section plan; daycheck leaves only CSV-owned FAIL lines (opens_min, items.csv exit types, day 14 rows, materials row 32).

Re-check after data pass (2026-12-20): The data pass changed days.csv days 1 to 3 (opens and opens_min) and handbacks rows 1 to 2 through 11 to 12 (split into a 5-minute Warm-up fresh retry and a 5-minute Teach explanation). I checked u01-1.md and the day pages: the part minutes and the order (retry first, then one-priority explanation) agree. No FIRM fault in the plan or pieces; no fix. s01.md still says 'five-minute explanation and five-minute fresh response' (layer above, held for the lead). daycheck u01-1: 2 FAIL lines (day 3 shows X3b; day 14 no exit, which belongs to unit 1.4).

<!-- read-hashes {"section:social-studies-grade-5:1.1": {"courses/social-studies-grade-5/u01-1/exits.md": "b9a2a98587ab2399", "courses/social-studies-grade-5/u01-1/family.md": "8d7f055696a0f370", "courses/social-studies-grade-5/u01-1/key-exits.md": "286af835732ec4e0", "courses/social-studies-grade-5/u01-1/opener.md": "811ac7c0fc5b5000", "courses/social-studies-grade-5/u01-1/record.md": "165c100030a73c74", "courses/social-studies-grade-5/u01-1/source-log.md": "36a2675deedb2f4b", "courses/social-studies-grade-5/u01-1/sources-1.md": "5f9302ac067ac17a", "courses/social-studies-grade-5/u01-1/sources-2.md": "96282d707768bd7f", "courses/social-studies-grade-5/u01-1/sources-3.md": "a2d992078b0becb8", "courses/social-studies-grade-5/u01-1/timeline.md": "4c7d573bc92ccc70", "courses/social-studies-grade-5/u01-1/topic-cards.md": "2235662c1ab83154", "docs/courses/social-studies-grade-5/u01-1.md": "0f3a7739ba5ebf83"}} -->
