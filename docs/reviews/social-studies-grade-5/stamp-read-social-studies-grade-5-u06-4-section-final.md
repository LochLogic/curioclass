STATUS: PASS
Line: section social-studies-grade-5 6.4 (trusted final read)

Read docs/courses/social-studies-grade-5/u06-4.md in full (days 89 to 93) against s06.md, days.csv rows 89 to 93 and the course rules. No pieces exist. Arithmetic holds (E90: 3, 6, 9 baskets per worker-hour; teaching strips 4 to 7 and 10 to 14), the gin is dated 1793, retrievals sit on 89 and 91 as s06 and days.csv set, and each day sums to 40. As found it FAILED on one contradiction: E89 dropped s06's supplied five industry labels. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-4.md:24 | FIRM | contradicts layer above | X89 forbade the five industry labels s06 supplies | "The unit's five industry labels are supplied, as s06 sets" |
| u06-4.md:10 | SOFT | alignment wording | "Corrects the unit plan" by reviewing opportunity cost as a grade 4 term; s06 says teach it | Say "review, then teach on 90" |
| u06-4.md:50,159 | SOFT | sourcing | Whale depletion held back unless a source opens | Data opens the New Bedford history and keeps or cuts it |
| u06-4.md:49 | SOFT | item wording | Q4a word bank "industry only, reusable" refines s06 | Fold into s06 at its next read |

Counts: 1 FIRM, 3 SOFT.

Items whose printed task or key changed: none.
For the layer above: Owner column: Q4a to Q6 belong to 6.4.
For the layers below: verified historical maps, X89 to X93, chart notes, strips, keys.

Checked:
- Days, goals, codes; retrievals; E89 to E93 against s06; errors M, N, T, O, E, F, P, Q, G, R, S.
- Sensitivity: forced labor never a chosen cost; no machinery demonstration or household money questions.
- Minutes 40 per day.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. u06-4.md E89: industry labels supplied as s06 sets.
Checks: unitplan.py PASS for u06-4.md; plan.py no lines naming the file; gate.py 0 failing findings. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:6.4": {"docs/courses/social-studies-grade-5/u06-4.md": "c67384d6b7f77352"}} -->
