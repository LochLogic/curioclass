STATUS: PASS
Line: delta frame:theater-grades-3-to-5
RIPPLE: yes (unit 7 day 103 and unit 10 day 145 text; both units fixed and checked in this pass)

The change adds Rhodopis of Egypt (Strabo, Geography Book 17) as the default third Cinderella telling in unit 12, with the Zuni Poor Turkey Girl only if Zuni sources open it. It names the content notes for units 3, 6 and 12 (and why unit 4 needs none), and tightens the works in units 1, 3, 4, 5, 6, 7, 10, 11 and 12. The rewrites hold up against the progression rows and DEFAULTS.md, with two exceptions, both now fixed. Unit 7 said the FastHorse Peter Pan tour "began in 2024", but it premiered at the Ordway, Saint Paul, on 5 December 2023. Unit 10 said all of Mummenschanz's founders "met in Paris in 1970", but Floriana Frassetto first saw the Swiss pair in Rome in 1970 and followed them to Paris. PASS after the fixes.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| frame.md:311 (row 7) | FIRM | "a touring production that began in 2024": the tour premiered 5 to 31 December 2023 at the Ordway, Saint Paul (official opening February 2024, Baltimore) | "began in 2023" |
| frame.md:314 (row 10) | FIRM | "its Swiss and Italian founders met in Paris in 1970": per the company's history page, Schürch and Bossard met in Paris in 1970, but Frassetto first saw them in Rome that year and then joined them | "founded in 1972 by two Swiss performers who met in Paris in 1970 and Floriana Frassetto, who joined them; based in Switzerland since 1972" |
| frame.md:201 | SOFT | The long added clause pushes the line well past the file's usual wrap width | none |

Counts: 2 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none. The same two facts were fixed in days.csv and in s07 and s10, which are all my nodes.
Checked:
- Strabo, Geography 17.1.33 tells Rhodopis: an eagle carries her sandal to the king at Memphis, who marries her. Strabo was a Greek geographer.
- Flaminio Scala, Il teatro delle favole rappresentative, Venice, 1611.
- Laedza Batanani, from 1974, is loosely "Community Awakening" (Kidd and Byram). P. G. Tshane's University of Minnesota dissertation is dated December 2013.
- The FastHorse quote matches her own words that each of Tiger Lily's people is "the last of an extinct culture".
- The tour premiered at the Ordway on 5 December 2023 (ordway.org press release).
- Mummenschanz was founded in 1972 and is based in Altstätten, Switzerland (mummenschanz.com history).
- The content notes for units 3, 6 and 12 fit the frame's content-note line. Unit 4's retelling leaves out the attack, and s04 says no note is needed.
Fixed and re-checked:
1. frame.md row 7: 2024 changed to 2023.
2. frame.md row 10: the Mummenschanz founding clause.
Both changed lines were re-read in place. unitplan.py check: PASS. sequence.py and plan.py checks also PASS.

<!-- read-hashes {"frame:theater-grades-3-to-5": {"docs/courses/theater-grades-3-to-5/frame.md": "263fe980e2abe1c1"}} -->
<!-- read-kind delta -->
