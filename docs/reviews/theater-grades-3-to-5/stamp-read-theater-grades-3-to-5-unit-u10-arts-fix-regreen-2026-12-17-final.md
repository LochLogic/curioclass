STATUS: PASS
Line: delta unit:theater-grades-3-to-5:10
RIPPLE: none

Day 145 (s10.md:134) now gives Mummenschanz as "founded in 1972 by two Swiss performers who met in Paris in 1970 and Floriana Frassetto, who joined them; based in Switzerland since 1972" (a fix-pass correction of the JSON's "Swiss and Italian founders"). This matches the company's history page, days.csv and frame row 10. Verdict: PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s10.md:134 | SOFT | "based in Switzerland since 1972": the history page says the three settled in Switzerland before the troupe was "born in 1972" but gives no year for the move. Close enough. | none |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- mummenschanz.com/en/history: Schurch and Bossard met at Lecoq's school in Paris in 1970; Frassetto joined them in Paris; they settled in Switzerland; "born in 1972".
- Day 145 equals days.csv; the Works entry (Adieu!, s10.md:17) is untouched.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:theater-grades-3-to-5:10": {"docs/courses/theater-grades-3-to-5/s10.md": "3a0cec4367b5f355"}} -->
<!-- read-kind delta -->
