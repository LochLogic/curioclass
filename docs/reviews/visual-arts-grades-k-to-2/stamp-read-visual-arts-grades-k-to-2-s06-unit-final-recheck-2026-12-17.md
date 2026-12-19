STATUS: PASS
Line: unit visual-arts-grades-k-to-2 06 (trusted final re-check of the fixed text)

The first reader's fix replaced two links, each in Works studied (lines 17 and 18) and in Sources. For Dürer, *Young Hare*, the new link is https://sammlungenonline.albertina.at/objects/39222. That page is the Albertina's record for *Feldhase*: 1502, watercolor and bodycolor heightened with white, inventory 3073, which matches the plan. For Goldsworthy, *Roof*, the new link is https://www.nga.gov/artworks/133724-roof, the National Gallery of Art's page for *Roof*: 2004 to 2005, stacked slate domes, accession 2005.86.1. Both still agree with the frame row for unit 6 and the day 83 note in days.csv ("the Albertina, Vienna; public domain image from the museum page"). Nothing else in the plan depends on the links. Verdict: PASS, no FIRM.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/visual-arts-grades-k-to-2/s06.md:17, 18, sources line | SOFT | Both new links still say "checked December 10, 2026", the date the old links were checked. | Optional: give the date the new links were checked. |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the layers below: none
Checked:
- Read the full unit plan, the frame line for unit 6, the Unit 6 part of scope-and-sequence.md, and days.csv days 83 to 98.
- On the web: the Albertina page objects/39222 is Dürer's *Feldhase*, 1502, inventory 3073.
- On the web: the NGA page artworks/133724-roof is Goldsworthy's *Roof*, 2004 to 2005, slate domes. WebFetch got a 403 from the page, so I confirmed it through the search index; the accession 2005.86.1 comes from NGA's exhibition record.
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:6": {"docs/courses/visual-arts-grades-k-to-2/s06.md": "75dcdbfac5184999"}} -->
