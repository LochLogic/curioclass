STATUS: PASS
Line: unit visual-arts-grades-3-to-5 12 (trusted final re-check of the fixed text)

The first reader's fixes named one Hine photograph: *Addie Card, 12 years. Spinner in North Pownal Cotton Mill*, Vermont, 1910, with title and date taken from the Met's record 301919; the Library of Congress page is left to a browser check. They named Moran's *The Grand Canyon of the Yellowstone* (1872, Interior Museum INTR 03001, after the 1871 survey) and Te Papa's *Te Taiao Nature* (opened 11 May 2019). They also shortened the closing claim, sensitive ground and supplies, and corrected the last-used days to 128. All the changed facts check out. The days match days.csv (rows 127 and 128). The closing claim still matches days 190 and 191 and the frame's ids. Verdict: PASS, no edits.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/visual-arts-grades-3-to-5/s12.md:15 | SOFT | The rights line "no known restrictions" rests on a Library of Congress page not yet seen. The print was published in 1910, so it is public domain either way. | At the browser check, name the Library of Congress item URL. |
| s12.md:8 | SOFT | The hook says "photographs" (plural), but field 2 names one. | Optional: "Hine's photograph of Addie Card and others like it". |
| s12.md:65, 74, 104, 106, 111 | SOFT | Several lines still write "*Te Taiao \| Nature*", while field 2 now uses Te Papa's "Te Taiao Nature". | Optional: one form throughout. |
| s12.md:104 | SOFT (unchanged text) | The family note keeps "(students 18 or older decide themselves)" in grade 5. | Optional: drop it. |

Counts: 0 FIRM, 4 SOFT.
For the layer above: none
For the layers below: none
Checked:
- Met 301919: Hine, Addie Card, 12, spinner, North Pownal Cotton Mill, Vermont, 1910, gelatin silver print. The National Gallery of Art record dates it August 1910 (web search).
- DOI Interior Museum page: *The Grand Canyon of the Yellowstone*, 1872, oil on canvas, INTR 03001, Moran 1837 to 1926, on Hayden's 1871 survey (opened).
- Te Papa 2019 release: *Te Taiao Nature* opens 11 May 2019 (opened).
- days.csv rows 127 and 128 for the last-used days.
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:visual-arts-grades-3-to-5:12": {"docs/courses/visual-arts-grades-3-to-5/s12.md": "70f19aceb1258440"}} -->
