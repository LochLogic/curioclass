STATUS: PASS
Line: section social-studies-grade-5 9.1 (trusted final read)

Read the section plan u09-1.md in full (days 127 to 130); stamp.py lists no pieces for the node. Judged against s09.md, days.csv rows 127 to 130, UNIT-PLAN.md and AGENTS.md. As found, the section had two FIRM faults: it claimed an assessment item Q7 that the unit plan does not hold (the unit plan says D1.1 has no day 141 item and is observed on 127), and E127 did not ask the unit plan's day 127 exit (why the compelling question matters to a person outside the class), asking instead for a supporting question. Both are fixed. The X128 change from Kentucky to Mississippi is justified in the plan by the opened source and goes to the layer above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u09-1.md:30 | FIRM | contradicts layer above | Owned "Q1 and Q7"; s09 field 5 has Q1 to Q6 and no D1.1 item on 141 | Owns Q1 only; line states D1.1 evidence is E127 (done) |
| u09-1.md:36 | FIRM | contradicts layer above; exit off goal | E127 asked for a supporting question, not the s09 day 127 exit on significance to others (D1.1) | E127 now asks why our question might matter to a display visitor; key and Meets rewritten to the s09 key (done) |
| u09-1.md:43 | SOFT | data drift | X128 uses Mississippi, s09 says Kentucky | For the layer above |
| u09-1.md:108 | SOFT | retrieval | s09's day 127 retrieval prompt (which amendment did what; did they guarantee access) is not asked before teaching; the clause labels come after 10 minutes of teaching | Ask the s09 prompt first and record it as before-teaching evidence |
| u09-1.md:118 | SOFT | source placement | Terrell's employment passage is taught on 128; s09 field 10 places it on 130 | Move to 130 or note the deviation |
| u09-1.md:107 | SOFT | hook | The hook uses an Alabama bus-station rule, not s09's "paraphrased school segregation law" (kept apart from X128 on purpose) | Note the deviation in field 2 |

Counts: 2 FIRM, 4 SOFT.

Items whose printed task or key changed: E127 (X127 exit, plan level; no items.csv row yet)
For the layer above: s09 field 5 Owner column names "section 9.1" for Q1 to Q6; change Q2 and Q3 to 9.2 (Q2 jointly with 9.4), Q4 to 9.4, Q5 and Q6 to 9.5. s09 X128: change "Kentucky required separate schools for white and Black children" to the Mississippi school law, which the listed NPS segregation-law page supports.
For the layers below: no day files, pieces, items or record sheets exist yet: masters for E127 to E130, broad migration map, law/experience chart, source records, items.csv and sources.csv rows.

Checked:
- Days, kinds, codes and goals against days.csv 127 to 130; minutes add to 40 each day.
- Exits E127 to E130 against s09 field 5 daily evidence and error letters.
- Repairs land on the days s09's register names (A on 129, L on 129, N on 128; B on 131 after E130).
- Sensitivity: violence named non-graphically, no slurs, no simulation, no disclosure.
- Time for 30 children in pair and hearing blocks.
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u09-1.md field 3: Q7 ownership removed; Q1 only.
2. u09-1.md E127: question, key and Meets now match s09's day 127 exit with a new case; field 11 plan point updated.
Checks: unitplan.py PASS for u09-1.md; plan.py no lines naming the section; gate.py 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:9.1": {"docs/courses/social-studies-grade-5/u09-1.md": "f5ad2a999529c876"}} -->
