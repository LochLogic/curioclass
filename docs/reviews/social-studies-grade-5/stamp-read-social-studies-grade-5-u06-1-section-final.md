STATUS: PASS
Line: section social-studies-grade-5 6.1 (trusted final read)

Read docs/courses/social-studies-grade-5/u06-1.md in full (days 80 to 82) against s06.md, days.csv rows 80 to 82, frame.md, DEFAULTS.md, UNIT-PLAN.md and AGENTS.md. The node has no pieces. As found it FAILED on three contradictions of the layer above: it owned an assessment item Q8 that s06 lacks (days.csv day 95 codes exclude D1.1.3-5), replaced s06's 0 or 1 record cells with its own scale, and replaced s06's day 80 exit (Mandan farmer, river trader, mill worker) with an invented market case. All fixed. Facts (cabinet, 1800 tie resolved by the House, 1801 transfer, Washington as enslaver) hold; days sum to 40.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-1.md:22,41 | FIRM | contradicts layer above | Owns Q8, not in s06 field 5 | Q8 removed; owns none, teaches toward Q1 (owned by 6.2) |
| u06-1.md:24 | FIRM | contradicts layer above | "Replace s06's numerical cells" with a three-level scale | Scale for daily exits only; assessment keeps s06's 0 or 1 cells |
| u06-1.md:26-29 | FIRM | contradicts layer above | E80 replaced s06's exit with an invented trader/market case | E80 restored to s06's three-person stake question, key and H |
| u06-1.md:82 | SOFT | sensitivity | Ona Judge background named; source row still to make | Data adds the Mount Vernon row before day writing |
| u06-1.md:10,60 | SOFT | unverified | Grade 4 section references not opened | Confirm at day writing |

Counts: 3 FIRM, 2 SOFT.

Items whose printed task or key changed: none (no item rows yet).
For the layer above: s06 field 5 Owner column names "section 6.1" for every item; change to Q1 and Q2 section 6.2; Q3a to Q3c section 6.3; Q4a to Q6 section 6.4; Q7 section 6.5.
For the layers below: profiles, X81, X82 cards, claim map, question strips, component record.

Checked:
- Days, goals, codes, retrieval on 80 against days.csv and s06.
- E80 to E82 and errors H, A, V, X, I against s06.
- Sensitivity: enslavers named plainly, no reenactment or disclosure.
- Minutes per day; 6 x 45 s hearing fits 5 minutes.
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. u06-1.md field 3: Q8 removed.
2. u06-1.md field 3: scoring aligned to s06.
3. u06-1.md E80 restored to s06's exit.
Checks: unitplan.py PASS for u06-1.md; plan.py no lines naming the file; gate.py 0 failing findings. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:6.1": {"docs/courses/social-studies-grade-5/u06-1.md": "887aa861544e1d55"}} -->
