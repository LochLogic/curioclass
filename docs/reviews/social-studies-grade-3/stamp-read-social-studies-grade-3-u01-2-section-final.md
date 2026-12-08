STATUS: PASS
Line: section social-studies-grade-3 1.2 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u01-2.md in full and its 11 pieces (blank-outline-and-word-bank, blank-where-we-are-card, blank-world-outline-card, cards-class-grid, cards-exits-3-6, cards-globe-and-flat, cards-location-chart, cards-park-sunlight, cards-world-grid, key-exits-3-6, opener), against s01.md, days.csv rows 3 to 6, items.csv s01-E3 to E6b and Q3 to Q3f, and sources.csv 1A, 1B, 2A, 4A to 4H, 6A to 6F, 23A. City continents and hemispheres, the world grid cells (Lima B2, Oslo D3, Maputo D2) and the park facts check out against the sources. As found, the section had 1 FIRM: the day 3 retrieval asks children to find the Pacific Ocean on the Globe View Card, but the card showed and labeled no Pacific. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u01-2/cards-globe-and-flat.md:12 | FIRM | part cannot run | The view from above the Atlantic labeled no Pacific Ocean, yet pairs must circle the Pacific on both cards (plan day 3; the unit plan's retrieval row); Greenland was also not on the globe view | The view now shows the Pacific at its western edge beside South America and labels Greenland and Pacific Ocean |
| courses/social-studies-grade-3/u01-2/opener.md:8 | SOFT | title | "Section 2 opener" | "Section 1.2 opener" |
| courses/social-studies-grade-3/u01-2/cards-world-grid.md:12 | SOFT | piece short of plan | Plan day 5 has pairs find four places; the card names two (Lima, Oslo) | Add two more places with their cells in the key |
| docs/courses/social-studies-grade-3/u01-2.md:58 | SOFT | minutes vs unit plan | The retrieval repair is 6 minutes; s01 field 4 says ten | Accept as a fit or say why it is shorter |
| courses/social-studies-grade-3/u01-2/blank-outline-and-word-bank.md:10 | SOFT | spelling | "unlabelled" | "unlabeled" |

Counts: 1 FIRM, 4 SOFT.

Items whose printed task or key changed: none
For the layer above: s01.md field 5's exit table keys E5 as D2 and describes E6 as "two lowlands get the same rain"; items.csv has E5 C3 and E6 with different rain. Align the unit plan's exit table to items.csv.
For the layers below: none
Checked:
- days, kinds, goals, codes, exits E3 to E6b, Q3 ownership, withheld case (Maputo, W, C) never taught
- facts: hemispheres of the seven chart cities, grid cells, Death Valley and Great Smoky rain, five oceans
- minutes: 40 on each of days 3 to 6
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. cards-globe-and-flat.md: the globe view now shows and labels the Pacific Ocean and Greenland.
Checks: unitplan.py PASS for u01-2; plan.py prints no line naming u01-2; printday.py and keypages.py clean; gate.py 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:1.2": {"courses/social-studies-grade-3/u01-2/blank-outline-and-word-bank.md": "0d174e26a939acc7", "courses/social-studies-grade-3/u01-2/blank-where-we-are-card.md": "fbe667aa4b9cb7d7", "courses/social-studies-grade-3/u01-2/blank-world-outline-card.md": "10b873178df85089", "courses/social-studies-grade-3/u01-2/cards-class-grid.md": "840a3d4bfdcd70d7", "courses/social-studies-grade-3/u01-2/cards-exits-3-6.md": "ce0bf139648dd351", "courses/social-studies-grade-3/u01-2/cards-globe-and-flat.md": "bc1311b616071a9a", "courses/social-studies-grade-3/u01-2/cards-location-chart.md": "5bcb88db579f8420", "courses/social-studies-grade-3/u01-2/cards-park-sunlight.md": "60fb2dc9dc045850", "courses/social-studies-grade-3/u01-2/cards-world-grid.md": "fcd9a0917e867313", "courses/social-studies-grade-3/u01-2/key-exits-3-6.md": "c2784d814767c2ab", "courses/social-studies-grade-3/u01-2/opener.md": "e6244c91be2a6e55", "docs/courses/social-studies-grade-3/u01-2.md": "73e4afa7b91da6a0"}} -->
