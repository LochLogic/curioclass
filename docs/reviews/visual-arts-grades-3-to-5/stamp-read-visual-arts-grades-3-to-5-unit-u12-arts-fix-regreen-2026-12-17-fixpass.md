STATUS: PASS
Line: delta unit:visual-arts-grades-3-to-5:12
RIPPLE: none

The day 182 row now copies the revised days.csv: Moran's pictures from the 1871 Yellowstone survey, which helped persuade Congress to make the park, and The Grand Canyon of the Yellowstone (1872). The unit body still had the old, wrong claim that Moran's paintings created the park. It also cited no source for the survey claim. Fixed in this pass, so PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s12.md:72 (goal map, day 182) | FIRM | Exit shape said "Moran's Yellowstone paintings helped create the first national park". The only painting named is from 1872, after the park was made on 1 March 1872. Wrong fact, and it contradicts the day 182 row. | changed to "Moran's 1871 survey pictures helped persuade Congress to make the first national park" |
| s12.md:16 (works) | FIRM | The day studies the survey pictures, but the works list named only the 1872 oil, and its source (the Interior page) does not support the Congress claim | added the survey sketches and watercolors, with NPS source nps.gov/articles/thomas-moran.htm |
| s12.md:12, 55 | FIRM (same fault) | "Moran's paintings shifted/changed" in Parts and the day 191 item | changed to "Moran's survey pictures" |
| s12.md:16 | SOFT | No single survey watercolor is named. The NPS article supports the claim in general, and the lead may pick one at the browser check. | none |

Counts: 3 FIRM (all fixed), 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- The NPS Moran article says his work came to Congress's attention and helped drive the decision to preserve Yellowstone.
- The park's act was signed 1 March 1872. The Grand Canyon of the Yellowstone is dated 1872, INTR 03001 (Interior Museum page), so it could not have made the park.
- The day 182 row matches days.csv. Unit length: 1600-word cap, recounted after the edit.
Fixed and re-checked:
1. s12.md:12 Parts: "Moran's paintings" became "Moran's survey pictures".
2. s12.md:16 Works: added "painted after the 1871 Yellowstone survey, whose sketches and watercolors helped persuade Congress to make the park (NPS URL)".
3. s12.md:55 day 191 item: "paintings" became "survey pictures".
4. s12.md:72 goal map day 182: the exit shape was reworded as above.
5. s12.md:110 Sources: added "the Park Service's Moran article".
unitplan.py check: PASS (s12.md). sequence.py and plan.py: 0 failures.

<!-- read-hashes {"unit:visual-arts-grades-3-to-5:12": {"docs/courses/visual-arts-grades-3-to-5/s12.md": "3aff92a08a4980e5"}} -->
<!-- read-kind delta -->
