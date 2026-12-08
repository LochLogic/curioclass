STATUS: PASS
Line: section social-studies-grade-4 1.4 (trusted final read)

Read cold: docs/courses/social-studies-grade-4/u01-4.md in full and its 29 pieces (opener, zero-line-reference, numbered-stars, routes-and-headings, claim-reference, evidence-critiques, exit-12 to exit-14, key-12 to key-16, assessment-c, assessment-d, assessment-measurement, assessment-grid, assessment-e-f-g, assessment-inset-card, assessment-location-index, response-comparisons, retry-1 to retry-7), against s01.md, days.csv days 12 to 16 and the s01 items.csv rows. The days, kinds, codes and minutes agree with days.csv: days 12 to 14 and 16 total 40, and day 15 is Q1 10, Q2 13, Q3 6, Q4 11. The exits (X12, X13, X13b, X14), the end-of-unit components A1a to A4c-interpretation and the day 16 retries P16-1 to P16-7 match the unit plan. All the rendered grids are correct: X at 40N 120W, Y at 20N 90W, Z at 60N 130W, K at 50N 100W, L at 30N 110W, and stars A, B and C. The rest also checks out:
- Map C's Mackenzie River, Great Slave Lake, Arctic Ocean, Appalachians and Chihuahuan Desert.
- Map D's Manitoba, Oaxaca, Jamaica and Kansas.
- The 2-centimeter bar and 3-centimeter segment: 1,200 kilometers, about 750 miles.
- North to the right, so P is west of Q.
- E's library northwest of the park beside Lake Monona, and Madison in southern Wisconsin.
- The Chickasaw Nation's elected officials and supreme court.

Verdict as found: one FIRM, six SOFT. The FIRM: the Madison inset printed the s01-A2b record answer word for word.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-4/u01-4/assessment-inset-card.md:12-15 | FIRM | gives answer away | The "Madison inset" was three sentences: "Madison city lies within Dane County. Dane County lies within Wisconsin state. Wisconsin lies within the United States, in North America." That is s01-A2b's full answer ("Madison city; Dane County; Wisconsin state; United States country; North America continent") word for word, so copying scores "shown". The taught exit X11 used a containment diagram instead. | Replace the sentences with a nested containment diagram (North America, United States, Wisconsin, Dane County, Madison dot), built like the day 11 Tucson inset, with the caption "Each outer box bounds its named place. This containment diagram shows relationships, not actual shapes or distances." Done. |
| courses/social-studies-grade-4/u01-4/retry-4.md:9 | SOFT | piece | The reference "Native nations retain self-government within the United States today" is a near-paraphrase of s01-P16-4's answer, so the retry mostly measures copying. This is the repair-record design the unit plan sets. | Consider a named-nation present-government card not used in teaching, so the child must infer "within the United States". |
| courses/social-studies-grade-4/u01-4/assessment-c.md (SVG) | SOFT | picture | Label 2 sits on land about a centimeter above the hatched Great Slave Lake rather than on or next to it. | Move "2" beside the hatched lake. |
| courses/social-studies-grade-4/u01-4/assessment-measurement.md (SVG) | SOFT | picture | The north arrow is a plain 2-centimeter line with no arrowhead, the same length as the scale bar, under "N →". It could be read as a second bar. | Shorten it and add an arrowhead pointing right. |
| courses/social-studies-grade-4/u01-4/assessment-d.md (SVG) | SOFT | picture | The "Canada" label overprints the Arctic islands and reads doubled. | Move the label into open land or water. |
| courses/social-studies-grade-4/u01-4/assessment-e-f-g.md (SVG) | SOFT | picture | The "Lake Monona" label sits far left of the lake ellipse, outside E's frame. | Place the label in or beside the ellipse. |
| docs/courses/social-studies-grade-4/u01-4.md:151 | SOFT | plan | assessment-location-index.md (unscored reference with e to g) is a piece of this section but is not named in day 15's piece list. | Add "assessment-location-index.md (unscored reference)" to the list. |

Counts: 1 FIRM, 6 SOFT.

Items whose printed task or key changed: s01-A2b, s01-A2b-county (their printed stimulus, the Madison inset; stems and keys unchanged)
For the layer above: (1) s01.md field 5, Q1 answer "river is solid, boundary dotted": change to "boundary dashed", to match items.csv s01-A1b and Map C's legend, where dots mean desert. (2) s01.md field 5, Q2 Meets sample "The Chickasaw Nation has elected officials and a supreme court today" is Card H's printed line, so A2d as written scores reading. Raise the look-for to need the inference that the nation has its own government. (3) wrongs.csv: the "x" catch-all rows in key-12 to key-16 (and P13-4 and P16-S, whose only wrong is x) need real letters or removal.
For the layers below: none

Checked:
- Plan fields against s01 fields 2 to 7 and the goal map rows for days 12 to 14. Assessment ownership: Q2 coordinates and Q4 here; Q1 and Q3 administered here.
- The response table: four groups, one withheld component per child.
- Minutes for all five days.
- Every exit, end and retry stem matches items.csv. Keys credit the alternatives the plan allows: west for the library, either Map D reason, the map letters not required.
- One judgment scored once each: A4a claim and A4b details. A4c-interpretation scores only the difference.
- Reserved cases are absent from teaching pieces.
- Sensitivity: present government, no disclosure.
- Pictures: all SVGs were rendered and inspected. Print lengths were read from the SVG units.

Not checked: day files (opened the d015 student page only, to confirm the A2b record form).

The read found 1 FIRM. Fixed and re-checked:
1. courses/social-studies-grade-4/u01-4/assessment-inset-card.md: the three containment sentences became a nested containment diagram with a neutral caption. I rendered it to confirm it is legible. The record line, Card H and its source are unchanged.

Checks: unitplan.py: PASS for s01.md and u01-4.md. plan.py: no failing line names this section. The day 16 goal note is answered by the retries. printday.py: every check item prints on a page of its own day. keypages.py: no FAIL. gate.py after the fix: 0 failing findings against the baseline, no "changed upstream" line, 0 new orphans. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:1.4": {"courses/social-studies-grade-4/u01-4/assessment-c.md": "ffa17b8fb590ecfc", "courses/social-studies-grade-4/u01-4/assessment-d.md": "07a945c11f08674f", "courses/social-studies-grade-4/u01-4/assessment-e-f-g.md": "6e66f90c07a34260", "courses/social-studies-grade-4/u01-4/assessment-grid.md": "03ebcaacb8fbc9a2", "courses/social-studies-grade-4/u01-4/assessment-inset-card.md": "fbb66402b8a8b605", "courses/social-studies-grade-4/u01-4/assessment-location-index.md": "d79448fd28186b09", "courses/social-studies-grade-4/u01-4/assessment-measurement.md": "fb5b1fcc9ef9f9c1", "courses/social-studies-grade-4/u01-4/claim-reference.md": "a84348933f1aea78", "courses/social-studies-grade-4/u01-4/evidence-critiques.md": "3176273e81af8f6e", "courses/social-studies-grade-4/u01-4/exit-12.md": "cdfa1bb1d5e5f8ec", "courses/social-studies-grade-4/u01-4/exit-13.md": "40554c76d8b468d8", "courses/social-studies-grade-4/u01-4/exit-14.md": "cc1463193f37c085", "courses/social-studies-grade-4/u01-4/key-12.md": "ea13a7d59443e832", "courses/social-studies-grade-4/u01-4/key-13.md": "4bf32cd562a8cd60", "courses/social-studies-grade-4/u01-4/key-14.md": "c11a11962a774034", "courses/social-studies-grade-4/u01-4/key-15.md": "6aca45ecaaed78d4", "courses/social-studies-grade-4/u01-4/key-16.md": "214f3185649594ee", "courses/social-studies-grade-4/u01-4/numbered-stars.md": "f6e7974f52fc5c3a", "courses/social-studies-grade-4/u01-4/opener.md": "8e9c9b1287ed0e2d", "courses/social-studies-grade-4/u01-4/response-comparisons.md": "33ceb4d24a57549b", "courses/social-studies-grade-4/u01-4/retry-1.md": "001e328cbc8679c1", "courses/social-studies-grade-4/u01-4/retry-2.md": "b1120736f653528e", "courses/social-studies-grade-4/u01-4/retry-3.md": "4f0d63ee5c2dc5a5", "courses/social-studies-grade-4/u01-4/retry-4.md": "7e4fd00a24b92504", "courses/social-studies-grade-4/u01-4/retry-5.md": "a09d5babc5ca9bf0", "courses/social-studies-grade-4/u01-4/retry-6.md": "b7e544d33d66ea1a", "courses/social-studies-grade-4/u01-4/retry-7.md": "13767761537ecb34", "courses/social-studies-grade-4/u01-4/routes-and-headings.md": "bcac19220eeed5b5", "courses/social-studies-grade-4/u01-4/zero-line-reference.md": "d42b589fb053316b", "docs/courses/social-studies-grade-4/u01-4.md": "470788482b878184"}} -->
