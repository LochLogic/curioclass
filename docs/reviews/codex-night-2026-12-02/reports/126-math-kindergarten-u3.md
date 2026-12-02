STATUS: EXPOSED
Run: math-kindergarten-u03-20261201-2
Course: math-kindergarten  Unit: 3

37 items checked. 15 PASS. 22 FAIL. The blind solutions agree with the intended mathematics in all 37 rows. The failures concern what the child is asked to do, which correct responses receive credit, or a word supplied on the child’s own page.

**Exposure before reveal.** `s03-X52` was the affected item. The permitted view of `courses/math-kindergarten/u03-2/paper-joins.md`, line 13 (view line 5), showed “Adult prepares wide soft joins” and directions about folding and fastening. The view of `courses/math-kindergarten/u03-2/packet-52.md`, line 11 (view line 3), showed the adult directions “Do not prebuild or provide triangle outline.” The child receives the cut strips and joins. Day 52 confirms adult cutting on line 7 and the child’s build on line 58. The build verdict below uses the pictured pieces. The packet also showed the five unlabelled pair panels together under the master heading at `courses/math-kindergarten/u03-2/assessment-pairs.md`, line 10. In class, a child sees each assigned panel separately.

## Opened before reveal

The run folder was `_scratch/keyread/math-kindergarten-u03-20261201-2/`. The pack command created it. In the list below, F1 means all 18 requested position IDs, and F2 means all 15 requested pair IDs. Each view used `python -X utf8 scripts/keyread.py view math-kindergarten-u03-20261201-2 <page> --for <IDs>`. The page paths below are relative to `courses/math-kindergarten/`.

1. `packet.md` in the run folder. Its six embedded pages appeared in this order: `u03-2/assessment-pairs.md`, `u03-2/check-50.md`, `u03-2/d050.md` (student section), `u03-2/exit-50.md`, `u03-2/exit-51.md`, `u03-2/exit-52.md`.
2. View `u03-1/assessment-display.md` for F1.
3. View `u03-2/assessment-pairs.md` for F2.
4. View `u03-2/d052.md` for `s03-X52`.
5. View `u03-2/paper-joins.md` for `s03-X52`.
6. View `u03-2/packet-52.md` for `s03-X52`.
7. View `u03-4/assessment-display.md` for F1.
8. View `u03-1/position-scenes.md` for F1.
9. `answers.csv` in the run folder, read the blank answer form.
10. View `u03-2/exit-50.md` for `s03-X50`.
11. View `u03-2/exit-51.md` for `s03-X51`.
12. View `u03-2/exit-52.md` for `s03-X52`.
13. View `u03-2/check-50.md` for `s03-C50`.
14. View `u03-2/d050.md` for `s03-C50`.
15. `answers.csv` in the run folder, filled all 37 rows.
16. `answers.csv` in the run folder, reread to verify 37 unique IDs with nonempty answers and methods. Then ran reveal.

## Item results

For each F1 row, my locked answer was conditional on the adult indicating the pictured objects named here. The revealed directions identify those same objects on all three days. “Strip” described the unlabelled rectangular tray, and “big rectangle” described the box.

| item | my answer | key | PASS or FAIL | why |
| --- | --- | --- | --- | --- |
| s03-X50 | Triangle | Triangle | PASS | Three joined straight sides make a closed figure even at this tilt. The heard name earns credit. |
| s03-X51 | Rectangle | Rectangle with unequal adjacent sides and four square corners | PASS | The turn preserves the four square corners. The teacher asks for the name. |
| s03-X52 | A closed triangle made from the short strip and both long strips | Three connected straight strips forming a closed triangle | PASS | Each long strip joins one end of the short strip. Their free ends meet at the third corner. |
| s03-F2-talk-58 | Both are circles. | Circle | FAIL | Both are round. The prompt omits the required marks. |
| s03-F2-talk-59 | Both are triangles. | Triangle | FAIL | Each outline has three sides. The prompt omits the required marks. |
| s03-F2-talk-60 | Both are squares. They are rectangles too. | Square | FAIL | Both names are correct. Only square is keyed, and the prompt omits the required marks. |
| s03-F2-talk-61 | Both are rectangles. | Rectangle | FAIL | Each has four square corners. The prompt omits the required marks. |
| s03-F2-talk-62 | Both are hexagons. | Hexagon | FAIL | Each outline has six sides. The prompt omits the required marks. |
| s03-C50 | A circle, round all the way around, with no corners. | Closed curved boundary, no straight sides and no corners | FAIL | The other side gives the answer “circle” away. The shown sample accepts that word plus a mark, even without a description. |
| s03-F1-50-1 | Clock above the long strip. | Above the rectangular tray. | PASS | The clock is directly above the indicated tray. |
| s03-F1-50-2 | Small square below the long strip. | Below the rectangular tray. | PASS | The indicated tile is directly underneath the tray. |
| s03-F1-50-3 | First triangle beside the six-sided shape. | Beside the hexagonal card. | FAIL | “Next to” describes this placement equally well. The two scoring cells leave cross-credit unclear. |
| s03-F1-50-4 | Other triangle next to the circle. | Next to the circular card. | FAIL | “Beside” describes this placement equally well. The two scoring cells leave cross-credit unclear. |
| s03-F1-50-5 | Lower-left square in front of the big rectangle. | In front of the box. | PASS | The square hides the part of the box edge behind it. |
| s03-F1-50-6 | Lower circle behind the big rectangle. | Behind the box. | PASS | The box hides part of the circle’s edge. |
| s03-F1-51-1 | Clock above the long strip. | Above the rectangular tray. | PASS | The clock is directly above the indicated tray. |
| s03-F1-51-2 | Small square below the long strip. | Below the rectangular tray. | PASS | The indicated tile is directly underneath the tray. |
| s03-F1-51-3 | First triangle beside the six-sided shape. | Beside the hexagonal card. | FAIL | “Next to” describes this placement equally well. The two scoring cells leave cross-credit unclear. |
| s03-F1-51-4 | Other triangle next to the circle. | Next to the circular card. | FAIL | “Beside” describes this placement equally well. The two scoring cells leave cross-credit unclear. |
| s03-F1-51-5 | Lower-left square in front of the big rectangle. | In front of the box. | PASS | The square hides the part of the box edge behind it. |
| s03-F1-51-6 | Lower circle behind the big rectangle. | Behind the box. | PASS | The box hides part of the circle’s edge. |
| s03-F1-52-1 | Clock above the long strip. | Above the rectangular tray. | PASS | The clock is directly above the indicated tray. |
| s03-F1-52-2 | Small square below the long strip. | Below the rectangular tray. | PASS | The indicated tile is directly underneath the tray. |
| s03-F1-52-3 | First triangle beside the six-sided shape. | Beside the hexagonal card. | FAIL | “Next to” describes this placement equally well. The two scoring cells leave cross-credit unclear. |
| s03-F1-52-4 | Other triangle next to the circle. | Next to the circular card. | FAIL | “Beside” describes this placement equally well. The two scoring cells leave cross-credit unclear. |
| s03-F1-52-5 | Lower-left square in front of the big rectangle. | In front of the box. | PASS | The square hides the part of the box edge behind it. |
| s03-F1-52-6 | Lower circle behind the big rectangle. | Behind the box. | PASS | The box hides part of the circle’s edge. |
| s03-F2-51-1 | Both are circles. | Circle | FAIL | Both are round. The prompt omits the required marks. |
| s03-F2-51-2 | Both are triangles. | Triangle | FAIL | Each outline has three sides. The prompt omits the required marks. |
| s03-F2-51-3 | Both are squares. They are rectangles too. | Square | FAIL | Both names are correct. Only square is keyed, and the prompt omits the required marks. |
| s03-F2-51-4 | Both are rectangles. | Rectangle | FAIL | Each has four square corners. The prompt omits the required marks. |
| s03-F2-51-5 | Both are hexagons. | Hexagon | FAIL | Each outline has six sides. The prompt omits the required marks. |
| s03-F2-52-1 | Both are circles. | Circle | FAIL | Both are round. The prompt omits the required marks. |
| s03-F2-52-2 | Both are triangles. | Triangle | FAIL | Each outline has three sides. The prompt omits the required marks. |
| s03-F2-52-3 | Both are squares. They are rectangles too. | Square | FAIL | Both names are correct. Only square is keyed, and the prompt omits the required marks. |
| s03-F2-52-4 | Both are rectangles. | Rectangle | FAIL | Each has four square corners. The prompt omits the required marks. |
| s03-F2-52-5 | Both are hexagons. | Hexagon | FAIL | Each outline has six sides. The prompt omits the required marks. |

## Blocking faults

1. **The pair panels ask for a name but score a second action.** This affects all 15 F2 items. The adult must read the exact prompt, “What kind of shape is this pair?” A child can answer it fully without putting pencil to paper. Every “shown” sample also requires marks on both outlines. A blank dashed box does not tell a child what to mark. Apply the replacement stems below in `data/plans/math-kindergarten/items.csv` and on `courses/math-kindergarten/u03-2/assessment-pairs.md`. The CSV lines appear in day 50, 51, 52 order.

   | Panel | Item IDs | CSV lines | Panel file line | Exact replacement stem |
   | --- | --- | --- | --- | --- |
   | 1 | `s03-F2-talk-58`, `s03-F2-51-1`, `s03-F2-52-1` | 464, 1857, 1862 | 14 | Trace around both shapes. What shape name fits them both? |
   | 2 | `s03-F2-talk-59`, `s03-F2-51-2`, `s03-F2-52-2` | 469, 1858, 1863 | 20 | Trace around both shapes. What shape name fits them both? |
   | 3 | `s03-F2-talk-60`, `s03-F2-51-3`, `s03-F2-52-3` | 474, 1859, 1864 | 26 | Trace around both shapes. What name tells the most about these shapes? |
   | 4 | `s03-F2-talk-61`, `s03-F2-51-4`, `s03-F2-52-4` | 479, 1860, 1865 | 32 | Trace around both shapes. What shape name fits them both? |
   | 5 | `s03-F2-talk-62`, `s03-F2-51-5`, `s03-F2-52-5` | 484, 1861, 1866 | 38 | Trace around both shapes. What shape name fits them both? |

2. **The square panel also admits “rectangles.”** This affects `s03-F2-talk-60`, `s03-F2-51-3` and `s03-F2-52-3`. Both figures have four square corners, so a child who answers “rectangles” has correctly classified them. The original question gives no reason to choose the more specific name, and the key lists only “Square.” Use the panel 3 stem above. In `data/plans/math-kindergarten/items.csv`, lines 474, 1859 and 1864, replace the answer field with “Both are squares. Both are also rectangles.” Replace the samples field with “Shown for square naming: says or signs ‘square’ and traces both shapes. If the child says ‘rectangle,’ record a correct shape family and leave the more specific square name unobserved. Record B only if the child rejects a square because it is turned.”

3. **The two side-by-side positions have interchangeable answers.** The scoring sheet at `courses/math-kindergarten/u03-1/record.md`, lines 61 and 62, separates “beside” and “next to.” The same spoken question is used for both scenes. Either expression describes either scene, including for a child who uses the same expression both times. In `data/plans/math-kindergarten/items.csv`, use these exact answer fields and matching shown samples. Keep a separate observation for each object pair.

   | Items | CSV lines | Exact replacement answer | Exact replacement shown sample |
   | --- | --- | --- | --- |
   | `s03-F1-50-3`, `s03-F1-51-3`, `s03-F1-52-3` | 1817, 1823, 1829 | The triangle is beside or next to the hexagonal card. | Shown: locates the triangle and describes it as beside or next to the hexagonal card. Accept either expression. |
   | `s03-F1-50-4`, `s03-F1-51-4`, `s03-F1-52-4` | 1818, 1824, 1830 | The triangle is next to or beside the circular card. | Shown: locates the triangle and describes it as beside or next to the circular card. Accept either expression. |

4. **The child’s own page supplies the name accepted for the circle description.** For `s03-C50`, `courses/math-kindergarten/u03-2/d050.md`, line 112, prints “circle” beneath a true circle and an oval. The adult reads and models those labels on line 32. The other side, lines 122 and 124, points to the true circle. The child can reuse the supplied word and trace its edge, which satisfies the shown sample without saying anything about the edge. Preserve the label-correction practice. Replace the stem in `data/plans/math-kindergarten/items.csv`, line 1791, and `courses/math-kindergarten/u03-2/check-50.md`, line 14, with “Trace around the shape the arrow points to. Tell me one thing about its edge or its corners.” Replace the shown sample on CSV line 1791 with “Shown: traces the indicated shape and says or shows one feature, such as ‘round all the way around’ or ‘no corners.’” The earlier label alone then cannot supply the requested feature.

## Small faults

The day 50 and 51 exit slips ask for a spoken name. The daily directions also call for paper marks. The heard name is scored separately, so the naming items pass. For the paper routine, “Trace around the shape” on the day 50 slip and “Mark a long side and a short side” on the day 51 slip would tell children what to put on paper. The day 52 build slip could likewise add “Trace around the shape you built.”

## Refused by keyread

None. Every requested view was shown.

## Held back

None. The reveal lists no held-back pages.

## Not checked

The other unit items, physical print size, cutting and fastening the actual strips, and live administration or scoring with children were outside this read.
