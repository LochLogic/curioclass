STATUS: PASS
Line: section social-studies-grade-5 5.1 (trusted final read)

Read docs/courses/social-studies-grade-5/u05-1.md in full (days 60 to 62) against s05.md, days.csv rows 60 to 62, frame.md, DEFAULTS.md, UNIT-PLAN.md and AGENTS.md. The node has no pieces (stamp.py lists the plan only). As found the section FAILED on three contradictions of the layer above: it claimed an assessment item Q9 that s05 does not have, replaced s05's 0 or 1 assessment scoring with its own scale, and dropped days.csv's day 61 retrieval task on ss4-states-and-statehood. All three are fixed in the plan. Minutes add to 40 on every day; content facts (Convention dates and speakers, Banneker's 1791 letter) are right.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u05-1.md:20,22,40 | FIRM | contradicts layer above | Owns "Q4 and Q9 on 73"; s05 field 5 has no Q9, and days.csv day 73 codes do not include D1.1.3-5 | Owns Q4 only; Q9 shape line and "Cold Q9" sentence removed |
| u05-1.md:24 | FIRM | contradicts layer above | "This replaces s05's 0/1 scoring" overrides s05 fields 5 and 7 | Three-level scale kept for daily exits only; "The end-of-unit assessment keeps s05's 0 or 1 per component" |
| u05-1.md:78 (day 61) | FIRM | contradicts days.csv | Day 61's retrieval task on grade 4 ss4-states-and-statehood, before the state-size debate, is missing | Added "2 min. Retrieval" with s05's prompt, key and miss path; Teaching first 12 to 10 minutes (still 40) |
| u05-1.md:69 (day 60) | SOFT | retrieval | "Review ... through plain labels" shows the levels and branches rather than asking s05's retrieval prompt first | Ask s05's prompt before showing labels |
| u05-1.md:8,59,102 | SOFT | unverified | Earlier-grade section references (grade 3 u07-5, grade 4 u05-3, u06-6, u07-4) not opened | Confirm at day writing |

Counts: 3 FIRM, 2 SOFT.

Items whose printed task or key changed: none (no items.csv rows exist for this unit).
For the layer above: s05 field 5 Owner column names "section 5.1" for every item; change to Q4 section 5.1; Q1, Q2, Q3a, Q3b section 5.2; Q3c, Q5, Q7 origins section 5.3; Q6 and Q7 comparison/argument section 5.4.
For the layers below: no pieces or day files yet: hook renderings, X61, X62, reserved seats/electors diagram, repair slips, record sheet, E60 to E62 masters.

Checked:
- Days, kinds, goals and codes against days.csv 60 to 62; readiness reteach on 61 and recheck routed to 63.
- E60 to E62 against s05's during-unit evidence; error letters S, V, U, D, R, M against the register.
- Sensitivity: Three-Fifths stated plainly, no reenactment or worth debate.
- Minutes per day (40) and 30-child sharing arithmetic (6 x 45 s = 4.5 min).
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. u05-1.md field 3: Q9 removed (owned items line, shape line, cold key sentence).
2. u05-1.md field 3: scoring sentence aligned to s05's 0 or 1 for the assessment.
3. u05-1.md day 61: statehood retrieval added (2 min), teaching 10 min.
Checks: unitplan.py PASS for u05-1.md; plan.py no lines naming the file; gate.py 0 failing findings, no new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:5.1": {"docs/courses/social-studies-grade-5/u05-1.md": "3daea065b7dcd55a"}} -->
