STATUS: PASS
Line: delta frame:health-grades-3-to-5
RIPPLE: none

Two changes were read against the scope and sequence, s18.md, s02.md and days.csv. The new aside in "End-of-unit evidence" says unit 18 hears half the class on day 78 and half on day 79. That matches the frame's own unit 18 row, scope and sequence unit 18, s18.md and days.csv days 78 and 79. The unit 2 row now serves HECAT.PHW.HBO1, HBO5 and HBO6. HBO 5 in the 2021 module is preventing infectious diseases, which is what washing before lunch on day 5 does. The unit and days.csv already carry it, so nothing below needs a new look because of this change. The parent diff only removes a header line from the progression extract. The file on disk matches the packet.

| Where (file:line) | FIRM or SOFT | Finding | Exact fix |
|---|---|---|---|
| docs/courses/health-grades-3-to-5/frame.md:77 | SOFT | The aside makes one very long line in the middle of a sentence and is hard to follow. | End the sentence at "while others write." Then add "Unit 18 hears half on day 78 and half on day 79." |

Counts: FIRM 0, SOFT 1.

For the layer above: data/progressions/health.csv:61 (g3-phw-influences-on-health) lists HBO1 and HBO6 only. The frame's HBO5 adds to that list and does not contradict it. The owner may wish to add HBO5 to the note.

For the lower layers: u02-1.md:7 names only HBO1 for day 5 (SOFT, in the section report).

Checked: unit 18, 15 students on day 78 at one minute per pair (three stations of five pairs, 15 minutes) and 15 on day 79, total 30. Units 4, 10 and 12 keep a third then the rest (days 20 and 21, 42 and 43, 53 and 54 in days.csv). HECAT PHW page 1: HBO 1 hygiene, HBO 5 infectious diseases, HBO 6 chronic diseases.

<!-- read-kind delta -->
<!-- read-hashes {"frame:health-grades-3-to-5": {"docs/courses/health-grades-3-to-5/frame.md": "c0cf9f334d0d1104"}} -->
