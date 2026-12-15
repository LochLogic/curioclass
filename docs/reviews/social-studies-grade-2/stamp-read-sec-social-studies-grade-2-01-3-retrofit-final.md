STATUS: PASS
Line: section social-studies-grade-2 1.3

Read cold: docs/courses/social-studies-grade-2/u01-3.md in full and all 9 pieces in courses/social-studies-grade-2/u01-3/ (opener, the paper shell, the claim frame, the North America sheet and cards, the Mercator card and cut-outs, the day 12 repair cards, the day 9 to 12 exit cards and their key). I also read the day 1 World Projection Cards, which these days use. I judged them against s01.md, the days.csv rows for days 9 to 12, and the items, wrongs and handbacks rows. The plan runs `sources` on all four days in role order, 35 minutes each, with `Show:` (fingers, then mark the page) and a move in every Together. On your own runs 12 to 14 minutes, with groups from the last exit (credit or caption, Q, shape and area, K). The plan agrees with the days. The projection content is right: Mercator keeps local shapes and holds a compass course as a straight line, but enlarges high latitudes (Greenland looks about as big as Africa). Gall-Peters keeps relative area and stretches shapes. A round skin cannot lie flat unstretched. The North America facts on the teacher page are right. No FIRM was found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-2/u01-3/cards-mercator-and-cutouts.md:14 (and d010.md:18 "Keep both teaching maps at the same print size") | SOFT | content | Cut-outs from a Gall-Peters card printed at the Mercator card's width are at twice the Mercator card's equator area scale (the Gall-Peters width is cos 45 deg, about 0.71, of a same-radius Mercator). So the Africa piece overlaps Mercator Africa instead of matching it, while Greenland still shows the big gap. The lesson still works, but "true size" is only true against the globe. | Add to the cut-outs: "Print the Peters card for the cut-outs at seven tenths of the Mercator card's width, so its sizes match the Mercator card at the equator", and drop "at the same print size" from d010's Before class. |
| courses/social-studies-grade-2/u01-3/key-exits-9-12.md:59 | SOFT | key | The X12 answer says "location is not taught". Day 12 does teach placing all eleven names with the reference; only the exit scores kind and not place. The key is right in what it accepts; the reason it gives is wrong. | Data fix to s01-X12's answer (below). |

Counts: 0 FIRM, 2 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: items.csv s01-X12, column answer: replace "Which ocean, river or range is not scored: location is not taught." with "Which ocean, river or range is not scored: the exit scores the kind of place; placing names was practiced with the reference, not recalled." Then rerun keypages.py.
For the layer above: none
For the layers below: none
Checked / not checked:
- Checked: the E9 to E12 exits against the unit's rows; errors G, K and Q and their repair days against handbacks.csv (9 to 10 Q, 10 to 12 G, 11 to 12 K, 12 to 13 H); every exit key; safety (the teacher alone tears the shell and handles any peel; children press paper cups); the line that Native nations live across North America.
- Not checked: Natural Earth terms and the federal projection page (not opened; the plan itself marks the projection facts "from memory; source to check").
The read found 0 FIRM. Fixed and re-checked: none
Checks after fixes: clean (`lesson.py check`: 0 failures on every u01-3 file; `dayshape.py` names no u01 day)

<!-- read-hashes {"section:social-studies-grade-2:1.3": {"courses/social-studies-grade-2/u01-3/blank-claim-frame.md": "c87c19a082ef9f1e", "courses/social-studies-grade-2/u01-3/blank-north-america-sheet.md": "6116d66d9efb0a35", "courses/social-studies-grade-2/u01-3/blank-paper-shell.md": "5b5619713e4429fa", "courses/social-studies-grade-2/u01-3/cards-exits-9-12.md": "eb691cc10c0d71ea", "courses/social-studies-grade-2/u01-3/cards-mercator-and-cutouts.md": "8737fab1fe46b180", "courses/social-studies-grade-2/u01-3/cards-north-america.md": "9ea9ce262254d233", "courses/social-studies-grade-2/u01-3/cards-repairs-day-12.md": "7dc0dac4a27f6755", "courses/social-studies-grade-2/u01-3/key-exits-9-12.md": "945cdcf79fd3f284", "courses/social-studies-grade-2/u01-3/opener.md": "7b9afbafd6784b40", "docs/courses/social-studies-grade-2/u01-3.md": "f29a63cc6c478576"}} -->
