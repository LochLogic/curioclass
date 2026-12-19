STATUS: PASS
Line: unit visual-arts-grades-k-to-2 03 (trusted final re-check of the fixed text)

The change (drift 0.007) touches only source lines: the Ringgold link moves from guggenheim.org/artwork/88.3620 to guggenheim.org/artwork/3719 (accession 88.3620 kept in text), the Wiltshire work is renamed from *New York City Panorama* to *New York Panorama* with a link to the artist's own page for the work (marked browser check), and the check dates move to December 17, 2026. The rename is carried consistently through works studied, the English and Spanish family notes, and Sources. The new Guggenheim URL resolves to *Woman on a Bridge #1 of 5: Tar Beach* by Faith Ringgold; the artist's site lists a page titled "New York Panorama" at the cited URL, and press coverage confirms the October 2009 New York panorama drawn from memory. Nothing else in the plan depends on the old title or link; frame and scope name the Wiltshire work only as "a city panorama", so no layer conflict. Verdict: PASS, no FIRM.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/visual-arts-grades-k-to-2/s03.md:18 | SOFT | The Wiltshire page is still marked "browser check" though the page title and URL are confirmed by search; the page body (medium, date wording) was not opened in a browser. | At grade close the lead opens the page in Chrome and drops "browser check" if the details match. |
| docs/courses/visual-arts-grades-k-to-2/s03.md:17 | SOFT | The Guggenheim page as fetched shows title and artist but not the accession number in the text returned, so "accession 88.3620" beside a /3719 URL may puzzle a reader. | Optional: "Guggenheim, accession 88.3620, page https://www.guggenheim.org/artwork/3719". |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the layers below: none
Checked:
- Full read of s03.md; frame.md unit 3 row and scope-and-sequence lines naming the unit; Day list matches days.csv (days 37 to 50); no layer names the Wiltshire title, so the rename breaks nothing above.
- Web: guggenheim.org/artwork/3719 is Ringgold's *Woman on a Bridge #1 of 5: Tar Beach*.
- Web: stephenwiltshire.co.uk/New_York_Panorama.asp exists, titled "New York Panorama"; October 2009 New York panorama from memory (Pratt Institute, CBS reveal October 30, 2009; Wikipedia, CBS, Reuters).
- Web: Wiltshire living and active; Milwaukee skyline drawing reported (TMJ4, NBC26, CBS58). Ringgold dates 1930 to 2024 unchanged.
- Rename consistent in English and Spanish family notes and Sources; no stray "New York City Panorama" left in the course folder.
Fixed and re-checked: none. unitplan.py check: 0 failures (PASS docs/courses/visual-arts-grades-k-to-2/s03.md).

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:3": {"docs/courses/visual-arts-grades-k-to-2/s03.md": "1be3d15ad26a89b6"}} -->
