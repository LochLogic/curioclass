STATUS: PASS
Line: unit english-language-arts-grade-3 03 (trusted final read)

Read s03.md in full (with its merged facts view) against the frame row and seams for unit 3, the scope and sequence unit 3 section, course-level checks and assessment-evidence table, days.csv days 81 to 119, the DEFAULTS file and the AGENTS.md read rules. The plan's arc (book 1 whole on 81 to 92, five book 2 chapters on 93 to 97, comparison, review, discussion, scene revision and report) matches the layers above, and the minutes for 85, 92, 99, 114, 117 to 119 add up. As found, the read failed on six FIRMs. The stored day list had drifted from days.csv. Three assessment days (99, 106, 114) scored codes that days.csv and the scope do not list for them, one FIRM per day. The check-day minutes for 106, 113 and 115 contradicted days.csv check_min. On day 86 an exit asked for parts-of-speech functions and agreement two days before the plan taught them. All six are fixed in s03.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:333,343,344,350 | FIRM | mechanical | Day list marked "from days.csv, do not edit" disagrees with days.csv: 96 goal, 106 codes (missing W.3.10; W.3.4), 107 goal and codes (extra SL.3.4; SL.3.6; L.3.3b), 113 codes (missing L.3.2c) | Rows rewritten from days.csv |
| s03.md:110 | FIRM | contradicts layer above | RL.3.2 scored on 99; days.csv 99 codes are RL.3.9; RL.3.1 and the scope samples RL.3.2 on 13, 38, 46, 76, 78, 157 only | Row marked not scored; the 97 recount stays as unscored practice |
| s03.md:128-130 | FIRM | contradicts layer above | RF.3.3d, L.3.2e, L.3.2f scored on 106; not listed codes for 106 (days.csv, scope) | Rows marked not scored; records reread unscored in silent verification |
| s03.md:156 | FIRM | contradicts layer above | RI.3.1 scored separately on 114; days.csv 114 codes are RL.3.5; RL.3.6; RI.3.6; RL.3.9 | Row marked not scored separately; the located phrase supports RI.3.6 |
| s03.md:80 | FIRM | timing vs days.csv | 106 (audit 21 + discussion 24 + word audit 6 + verification 4), 113 (source reading 10, prep 2) and 115 (audit 15, cards 32, transfer 5) contradict check_min (106: window 25, edit and publish 15, verification 10, collection 5, exit 5; 113: audit 40, prep 12, exit 8; 115: note 5, G112 audit 20, cards 27, exit 8) | Timing line rewritten to days.csv: on 106, the 24 discussion minutes and the 21 audit minutes run in the same 25-minute window (4 + 21 = 25 per child). Line 360 changed to say the 115 cards take twenty-seven minutes |
| s03.md:34, 433 | FIRM | ladder gap | L.3.1a/L.3.1f first appear in days.csv on 86, where E86 asks for functions and agreements, but field 2 put the teaching on 88 | Field 2 now teaches it on 86 and practices it on 88 and 112. The U6 day 86 row teaches functions and agreements in the writing ten |
| s03.md:154 | SOFT | missing panel | The P114t panel (Book A/B, Knots) is used by a scored item but not printed here; the plan points to U3 and field 10 | Print P114t in field 5 or confirm it in the section plan |
| s03.md:372,367 | SOFT | exit stimulus | E89 sits on chapter 5 (read on 85) and E84 on chapter 2 (read on 82), so neither passage is unworked | Choose unread passages |
| s03.md:122 | SOFT | time | 4 minutes per group of five gives under a minute per child for five SL codes | Lean on the 105 rehearsal record |
| s03.md:422 | SOFT | count | The question count still names the 106 word audit, which is now unscored | Recount when manuscripts exist |

Counts: 6 FIRM, 4 SOFT.

For the layer above: days.csv `shows` maps items for codes that the `codes` column and the scope do not list on those days: day 99 s03-A12 (RL.3.2), day 106 s03-A24 to A26 (RF.3.3d, L.3.2e, L.3.2f), day 114 s03-A40 (RI.3.1). Suggested: remove those ids from `shows` for 99, 106 and 114, or add the codes to those days' `codes` and to the scope sampled-day table. One owner call.
For the layers below: items.csv s03-A12, A24 to A26 and A40 score codes not listed for their days. s03-A35/A36 (113) use "proud painters", while the unit plan's G110 uses "careful readers". Section plans u03-1 and u03-2 should teach L.3.1a/f from day 86. The u03-7 timing for 106 should follow the 25-minute window.

Checked:
- Header, sections, kinds and the day list against days.csv; frame row 3, seams, optional classic (The Wonderful Wizard of Oz, 1900, L. Frank Baum, public domain), sensitivity
- Scope unit 3 section: assessment days, the 114 to 119 split, the 115 reuse of the 106 review, the 119 minutes (42 + 3 + 15 + 30)
- Field 5 items per listed code against the scope evidence table; minute sums on all check days
- Retrieval tasks against days.csv notes; field 3 handoffs against unit 4 days.csv
- Title capitals, agreement and function keys; F117/F118 keys; P85 to P99 panel keys against their stems
- Response and noncheck day minutes (90 and 60); question count arithmetic (343)

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:
1. Day list rows 96, 106, 107 and 113 regenerated from days.csv.
2. Field 5 rows 99 RL.3.2, 106 RF.3.3d/L.3.2e/L.3.2f and 114 RI.3.1 marked not scored, with the reason.
3. Field 5 timing line set to the days.csv check_min for 106, 113 and 115; U3 card minutes for 115 changed to twenty-seven.
4. Field 2 teaching day for L functions and agreements moved to 86; U6 day 86 row teaches them.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-3:3": {"docs/courses/english-language-arts-grade-3/s03.md": "94886403dce8d166"}} -->
