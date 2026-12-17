STATUS: PASS
Line: delta unit:theater-grades-3-to-5:10
RIPPLE: none

The change rewrote the day 145 Mummenschanz date as "its founders met in Paris in 1970; based in Switzerland since 1972". The company's own history page says Bernie Schürch and Andres Bossard met in Paris in 1970. Floriana Frassetto, the third founder, first saw them in Rome in 1970 and then joined them in Paris. The company was founded in 1972. The day list line, days.csv and the frame row are now fixed. PASS after the fix.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s10.md:134 (day 145) | FIRM | "its founders met in Paris in 1970" is not true of all three founders | "founded in 1972 by two Swiss performers who met in Paris in 1970 and Floriana Frassetto, who joined them; based in Switzerland since 1972"; days.csv fixed under the ss node |

Counts: 1 FIRM, 0 SOFT.
For the layer above: none (frame and days.csv fixed under their own nodes)
For the lower layers: none
Checked:
- mummenschanz.com history: Schürch and Bossard met in 1970 at the Lecoq school in Paris; Frassetto saw them in Rome in 1970 and followed them to Paris; the company began in 1972 and settled in Switzerland.
- The 40-minute day arithmetic is untouched.
- The day list matches days.csv.
Fixed and re-checked:
1. s10.md:134, the day 145 Mummenschanz clause.
unitplan.py check: PASS.

<!-- read-hashes {"unit:theater-grades-3-to-5:10": {"docs/courses/theater-grades-3-to-5/s10.md": "3a0cec4367b5f355"}} -->
<!-- read-kind delta -->
