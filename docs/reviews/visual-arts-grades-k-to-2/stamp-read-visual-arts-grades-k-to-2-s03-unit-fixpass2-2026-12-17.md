STATUS: PASS
Line: unit visual-arts-grades-k-to-2 03 (trusted final re-check of the fixed text)

The first reader's fix (drift 0.005) makes three changes. It moves the Ringgold link to the live Guggenheim page (https://www.guggenheim.org/artwork/3719), keeping accession 88.3620. It changes the Wiltshire title from "New York City Panorama" to "New York Panorama", the title on the artist's own page. It points the Wiltshire link at that work's own page and marks it "browser check", in sections 2, 9 (English and Spanish) and 10. I verified all three on the web. The fix left one contradiction in section 10: the Sources line still said "all checked December 10, 2026", while section 2 now dates the Ringgold and Wiltshire checks December 17. I fixed that line in place. The unit now passes.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/visual-arts-grades-k-to-2/s03.md:119 | FIRM (fixed) | The plan contradicts itself. Section 10 says all three sources were "checked December 10, 2026", but section 2 lines 17 and 18 say Ringgold was checked and Wiltshire listed on December 17, 2026. | Replaced ", all checked December 10, 2026;" with ", checked December 10, 2026 (Ringgold and Wiltshire December 17, 2026);". |
| docs/courses/visual-arts-grades-k-to-2/s03.md:18 | SOFT | The artist's page timed out from here (connection timeout), so I confirmed the title, date and page only through search results that list that URL. The "browser check" mark stays correct. | The lead opens the page in Chrome at grade close (standing rule). |
| docs/courses/visual-arts-grades-k-to-2/s03.md:120 | SOFT | The sensitivity line still cites the Guggenheim by accession only, which is correct, not by the new URL. That is fine. | None needed. |

Counts: 1 FIRM (fixed), 2 SOFT.
For the layer above: none (the frame row gives accession 88.3620 and "a city panorama drawn from memory by Stephen Wiltshire ... linked to the artist's own page", and both match).
For the layers below: none. Any day file (days 39, 43) or card that uses the title "New York City Panorama" should be changed to "New York Panorama" at its own read.
Checked:
- guggenheim.org/artwork/3719 is Faith Ringgold, *Woman on a Bridge #1 of 5: Tar Beach* (fetched). Accession 88.3620 and the 1988 date are confirmed in search results (gift of Gus and Judith Leiber; acrylic, canvas, printed fabric and thread). Ringgold died in 2024.
- Wiltshire's work page stephenwiltshire.co.uk/New_York_Panorama.asp is titled "New York Panorama" (search). Drawn from memory in October 2009, at Pratt Institute, Brooklyn, after a helicopter flight (CBS, Daily Beast, Wikipedia).
- The Day list matches days.csv word for word (days 37 to 50). The frame and scope rows for unit 3 agree on works, ids, sensitivity and showing.
- The Spanish family note carries the same title change.
Fixed and re-checked: 1. s03.md:119, the source check dates made consistent with section 2. unitplan.py check: 0 failures (s03.md PASS).

Filed by the lead as the fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader; an independent cold final re-check follows.

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:3": {"docs/courses/visual-arts-grades-k-to-2/s03.md": "1be3d15ad26a89b6"}} -->
