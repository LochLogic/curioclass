STATUS: PASS
Line: delta unit:english-language-arts-grade-3:4
RIPPLE: none

Checked docs/courses/english-language-arts-grade-3/s04.md lines 99, 107, 412 and 414 (data-fix items 22 and 25) against texts/g3-u4-c137.md, items.csv s04-X120 and s04-X122v2, their wrongs.csv rows, errors.csv stretch 4 and texts/g3-u4-03.md. Line 99 quotes the c137 story strip word for word ("I will skip watering the beans today," said Lena. / A dry bean plant needs water every day.) and keeps "Narration:" before the narrator's line; the strip matches d138 line 127; the card counts 47 + 17 = 64 words, matching the front matter and ela-texts.csv. No "Mara" or "fair plan" remains anywhere in the course, docs or data. Line 107 (day 154 RL.3.6) agrees with s04-A53 (narrator's view: a bean plant needs water every day, then the child's own) and s04-P138-9; its Does not sample (narrator wants to skip, AM) is a real misattribution. Line 412 (exit 120) lists AL, M, L, A, O, matching wrongs.csv s04-X120 rows 1106 to 1110; A (adds an unstated fact as evidence) fits "visitors like boats and the beach" better than N (connector). Line 414 (exit 122) answer equals the s04-X122v2 key; g3-u4-03 line 32 has "4 Filtration -> Final germ treatment -> Pipe to homes" and line 28 is the Sedimentation line; wrongs E (Flocculation) and AN match. u04-1.md line 33 and u04-1/cards-exits-120-125.md line 16 carry the same stem. This closes the SOFT data fix the PR #1779 read listed for exit 122.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/english-language-arts-grade-3/s04.md:107 | SOFT | The Meets sample's own view agrees with the narrator; a view that differs in some part (or a reason of the child's own) would show "distinguish" more plainly. Still a correct RL.3.6 response. | Optional; not edited. |
| courses/english-language-arts-grade-3/texts/g3-u4-c137.md:30 | SOFT | The name Lena also appears in the day 158 oral check passage (g3-c2-o158, Lena's Bookmark) and in unit 3. Different texts, no clash in any key. | none |

Fixed and re-checked: none (unitplan.py check english-language-arts-grade-3: all PASS).

Data fixes for the lead: none.

<!-- read-kind delta -->
<!-- read-hashes {"unit:english-language-arts-grade-3:4": {"docs/courses/english-language-arts-grade-3/s04.md": "f3e75036412e3740"}} -->
