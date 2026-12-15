STATUS: PASS
Line: section science-grade-2 1.2

I read section plan docs/courses/science-grade-2/u01-2.md in full and all 14 pieces of courses/science-grade-2/u01-2/: opener, place-cards-day5, chick-pictures-day6, river-story, water-places and its key, two-column-chart, frozen-water-places and its key, cards-exits-5-7 and its key, packet-day8 and its key, and chart-day8. I checked them against s01.md, the days.csv rows 5 to 8, the items s01-P5-1 to s01-E3, the engines and `dayshape.py shape`.
- Day 5 closes the run d001 to d005 (evaluate).
- Days 6 and 7 are a run, with day 7 the `explicit` explain day (reason given; Teach and Together 13 min, On your own 10 min, Partners 4 min, all in range).
- Day 8 is the check (5 + 25 + 5 min, as the unit plan says).
- `Show:` moves are real on days 5 to 7.
- On your own meets its floor: 12, 8 and 10 min; the run d006 to d007 has 18 of 78 min, 23%.
- Facts are right: ice, snow, frost, hail and glacier are solid water; not every river reaches the ocean; liquid-low and solid-high is kept to Pine Coast.
- The day 8 packet and key agree with the unit plan item, component for component.

I found no FIRM in these files. Two places where the files above disagree with each other are listed for the layer above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-2/u01-2.md:33 | SOFT | other | E7 (brook, waterfall, spring, swamp; frost, hail, glacier) follows items.csv s01-X7 but differs from the s01.md day 7 evidence prompt (ocean, river, lake, pond; ice, snow). | None here. The plan follows the data; see "For the layer above". |
| courses/science-grade-2/u01-2/chick-pictures-day6.md:9-15 | SOFT | content | The retrieval asks for a detail that "helps a young chick stay safe". "This chick hatched today" does not show that. The unit plan asks for a chick calling and an adult bringing food ("how young survive"). | See the data fix and "For the layer above". Redraw page 1 as a chick calling and page 2 as a hen bringing food once s01-P6-1 changes. |
| docs/courses/science-grade-2/u01-2.md:89 | SOFT | mechanical | lesson.py NOTE: the Day 6 block names 150 (printed words), which the day never uses. | Drop "Printed words stay under 150." from the Day 6 block; field 9 already says it. |
| courses/science-grade-2/u01-2/opener.md:21 | SOFT | content | "A dotted arrow means unobserved" appears in a section that draws no route arrows. Harmless. | None needed. |

Counts: 0 FIRM, 4 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: items.csv s01-P6-1. Change the stem to "Look at the two chick pages. Point to one thing on each page that helps explain how a young chick survives." Change the answer to "On the first page the chick calling, on the second the hen bringing it food, each with its caption." This matches s01.md field 4. Do it only if the unit plan stays as written.
For the layer above:
- (1) s01.md field 2, day 7 evidence-prompt row, against items.csv s01-X7. The plan says P is ocean, river, lake and pond, and Q is ice and snow. The item, the plan's E7 and the exit card use brook, waterfall, spring and swamp, then frost, hail and glacier. The data version avoids repeating the practice places, so I recommend changing the s01.md row to match the item.
- (2) s01.md field 4, day 6 retrieval, against items.csv s01-P6-1 and its picture piece: chick calling and adult feeding, against chick hatched and hen on eggs. Pick one. The unit plan version fits "how young survive".
For the layers below: no day FIRMs (see days-science-grade-2-01-2.md).
Checked / not checked:
- Checked: the plan in full, every piece, the exit cards and keys against items.csv, the day 8 packet, chart and key against the unit plan item and look-fors, safety (sealed cups, goggles, condensation), and that no student searches.
- Not checked: print layout of the charts.
The read found 0 FIRM. Fixed and re-checked: none.
Checks after fixes: clean. lesson.py gives NOTE lines only: d006 "150" and d008 "F has no respond group", which day 10 covers.

<!-- read-hashes {"section:science-grade-2:1.2": {"courses/science-grade-2/u01-2/cards-exits-5-7.md": "1701a9ba3d875e47", "courses/science-grade-2/u01-2/chart-day8.md": "aa8a785a1078cb9b", "courses/science-grade-2/u01-2/chick-pictures-day6.md": "53d53e3975eba3c2", "courses/science-grade-2/u01-2/frozen-water-places.md": "ae1cf54f4aeb3397", "courses/science-grade-2/u01-2/key-cards-exits-5-7.md": "dda9d6bbc0e5cca2", "courses/science-grade-2/u01-2/key-frozen-water-places.md": "aaa158ae764c72c9", "courses/science-grade-2/u01-2/key-packet-day8.md": "a0d9a8f37f537566", "courses/science-grade-2/u01-2/key-water-places.md": "f7105d5b0699b55e", "courses/science-grade-2/u01-2/opener.md": "e6a4ff698fffe8a4", "courses/science-grade-2/u01-2/packet-day8.md": "fadad1630e5da41f", "courses/science-grade-2/u01-2/place-cards-day5.md": "519413c2037ae6fc", "courses/science-grade-2/u01-2/river-story.md": "bca3ab3dcaf6294a", "courses/science-grade-2/u01-2/two-column-chart.md": "8aaef4fa78491510", "courses/science-grade-2/u01-2/water-places.md": "92555b983d6c5bd8", "docs/courses/science-grade-2/u01-2.md": "8c966cf4b234c7fa"}} -->
