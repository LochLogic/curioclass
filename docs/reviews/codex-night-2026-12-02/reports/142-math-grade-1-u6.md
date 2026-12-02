STATUS: DONE
Run: math-grade-1-u06-20261201-2
Course: math-grade-1  Unit: 6

## Opened before reveal

1. Ran the requested `keyread pack` command for all 34 IDs. It reported 30 pages shown and none held back.
2. Read `_scratch/keyread/math-grade-1-u06-20261201-2/packet.md`, then reread the middle portion of that same file to inspect the diagrams. Its embedded pages appeared in the following order, all under `courses/math-grade-1/`.

   | Folder | Embedded pages, in order |
   | --- | --- |
   | `u06-1/` | `exit-111.md`, `exit-112.md`, `exit-113.md`, `exit-114.md` |
   | `u06-2/` | `exit-115.md`, `exit-116.md`, `exit-117-1.md`, `exit-117-2.md` |
   | `u06-3/` | `exit-118.md`, `exit-119.md`, `exit-120.md` |
   | `u06-4/` | `exit-121.md`, `exit-122.md`, `exit-123-1.md`, `exit-123-2.md`, `exit-124-2.md`, `exit-124.md`, `exit-125.md`, `length-record-compare.md`, `length-record-order.md`, `story-record-1.md`, `story-record-2.md`, `story-record-3.md`, `story-record-4.md`, `story-record-5.md`, `story-record-6.md`, `story-record-7.md`, `story-record-8.md`, `story-record-9a.md`, `story-record-9b.md` |

3. Read the header and first three blank rows of `answers.csv` in the run folder.
4. Ran `python -X utf8 scripts/keyread.py view math-grade-1-u06-20261201-2 courses/math-grade-1/u06-2/length-units.md --for s06-X115`. This sheet showed single and double measuring pieces.
5. Opened the same `answers.csv`, filled all 34 answer and method pairs, and read them back before reveal.

## Item results

28 PASS and 6 FAIL. The blind answers agree with each keyed result under its intended reading.

| item | my answer | key | PASS or FAIL | why |
| --- | --- | --- | --- | --- |
| s06-X111 | R | R | PASS | When the starts line up, R extends past P. |
| s06-X112 | Q | Q | PASS | P stops short of the shared reference length. Q passes it. |
| s06-X113 | K, using a mark on the same tab | K, using an unchanged span | PASS | Carry J’s end mark to K with the starts aligned. K reaches past the mark. |
| s06-X114a | 53, shown as five tens and three ones | 53, four old tens, one new ten and three ones | PASS | The drawing groups ten of the thirteen ones and keeps the three left over. |
| s06-X114b | Yes, both sides equal 17 | Yes, both sides equal 17 | PASS | The left side gives 8 + 9. The right side gives 15 + 2. |
| s06-X115 | 6 small squares, or 3 repeats of the double piece if that is the unit | 6 units of the indicated size | PASS | The teacher points to one single square. Six of that size cover the rectangle exactly. My other count used a different unit. |
| s06-X116 | Close the top row’s gaps and add a fifth equal piece | 5 equal units touching across the strip | FAIL | The second row gives the answer away. A child can copy the complete five-piece repair onto the blank strip. |
| s06-X117a | 8 small pieces | 8 small units | PASS | Seven interior dividers make eight pieces. |
| s06-X117b | 4 large pieces cover the same length as 8 small pieces | 4 large units cover the span of 8 small units | PASS | Each large piece spans two small ones, and the ends line up. |
| s06-X118 | 109 units, counting the shared starred unit once | 109 units | FAIL | The two views contain 97 and 13 units. The picture description identifies a shared unit, but the printed page never tells the child what the matching stars mean. Two separately starred units would give 110. |
| s06-X119a | 116 units | 116 units | PASS | Eleven groups of ten and six singles give 116. |
| s06-X119b | 98, 99, 100, 101, 102, 103 | 98, 99, 100, 101, 102, 103 | PASS | Counting by ones from the given start fills all six boxes. |
| s06-X120a | 13 lengths of the pictured square | 13 equal units touching | PASS | Thirteen identical squares reach from one end of the strip to the other. |
| s06-X120b | 51, shown as five tens and one one | 51, with ten of the eleven ones exchanged for a ten | PASS | Three ones plus eight ones make eleven. The four original tens and the new ten give fifty, with one left over. |
| s06-X121a | 16 − 15 = 1 | 16 − 15 = 1 | PASS | Taking away the five groups of three leaves the single unit. |
| s06-X121b | 17 + 2 = 19 | 17 + 2 = 19 | PASS | The picture for this question starts with nine units joined to eight. |
| s06-X122 | Strip 14, lid 15, with both bars starting together | 15 units, from 14 + 1 | PASS | Two groups of seven give the strip length. The lid bar extends one unit farther. |
| s06-X123a | 17 − 5 = 12 | ? − 5 = 12 or 17 − 5 = 12 | PASS | Two and three tiles left. Three rows of four stayed. The key accepts the completed equation. |
| s06-X123b | 12 + 5 = 17 | 12 + 5 = 17 or 12 + 2 + 3 = 17 | PASS | Restoring the five tiles to the twelve on the tray finds the start. The key also accepts reversed addends. |
| s06-X124a | The change spot in 0 + □ = 11 | Mark Change in 0 + ? = 11 | FAIL | The equation is printed as one text string. Both its second and third blanks sit under Change. Following that label can place the mark in the result blank. |
| s06-X124b | The starred stamp. Its count is the missing part. | Printed-stamp part on the whole-and-parts mat. The ledger also accepts the icon. | FAIL | Circling the star answers the question as asked. The printed key directs the teacher to the mat, whose two lower boxes are unlabeled. |
| s06-X125 | Top has 5 more than bottom. Bottom has 5 fewer than top. | Long row has 5 more. Short row has 5 fewer. | PASS | The first ten match. The top row has one extra group of five. |
| s06-AL-order | Y, Z, X | Y, Z, X | PASS | Starting the three strips together puts their far ends in that order. |
| s06-AL-compare | V is longer than W | V passes the reference and W stops short | PASS | The same loose reference fits between the two lengths. |
| s06-AS1 | 16 lanterns, from 13 + 3 | 13 + 3 = 16 | PASS | Seven and six lanterns are hanging. Three arrive on the strip. |
| s06-AS2 | 13 umbrellas, from 5 + 13 = 18 | 5 + ? = 18, with 13 added | PASS | The five starting umbrellas and eighteen ending umbrellas differ by thirteen. |
| s06-AS3 | 15 leaves, from 15 + 2 = 17 | ? + 2 = 17, with 15 first | FAIL | The board shows 17 leaves but has no time label. A child who takes it as the starting board, as in AS1, can answer 17. The key assumes it shows the board after the leaves arrived. |
| s06-AS4 | 11 counters, from 18 − 7 | 18 − 7 = 11 | PASS | Taking seven from the eight in a group of ten and eight leaves ten and one. |
| s06-AS5 | 13 counters taken, from 15 − 13 = 2 | 15 − ? = 2, with 13 taken | PASS | The outside pockets each lose five. The middle pocket loses three. |
| s06-AS6 | 20 circles, from 20 − 3 = 17 | ? − 3 = 17, with 20 first | PASS | Nine and eight circles remain. Restoring the three removed circles makes twenty. |
| s06-AS7 | 17 cards, from 1 + 16 | 1 + 16 = 17 | PASS | Ten circle cards and six circle cards share the tray with one triangle card. |
| s06-AS8 | 10 triangle cards, from 2 + 10 = 12 | 2 + ? = 12, with 10 triangles | FAIL | The printed lower box can be read as a separate packet of two circles. That reading leaves all twelve cards above as triangles. Only the picture description says the two circles belong to the twelve. |
| s06-AS9a | Left 10, right 9 | Any ordered pair totaling 19 | PASS | Ten and nine use all nineteen cards once. |
| s06-AS9b | Left 8, right 11 | A different ordered pair totaling 19 | PASS | Moving two cards from left to right changes both counts and keeps the total at nineteen. |

## Blocking faults

File paths beginning with `u06-` are under `courses/math-grade-1/`.

1. **s06-X116, completed repair visible.** In `u06-2/exit-116.md`, line 13, the second row shows the exact drawing the child is asked to produce. Hide its middle square so the row has a gap the child can repair. Replace `<rect x="102" y="33" width="37" height="18" />` with `<rect x="102" y="33" width="37" height="18" visibility="hidden" />`. The four rows still span the same distance. Replace the question on line 11 with “Circle one row that needs fixing. Show how to fix it on the blank strip.”
2. **s06-AS8, two counts can fit the printed picture.** In `u06-4/story-record-8.md`, line 13, the circles have their own box. Nothing on the printed sheet connects that box to the cards above. The answer listed as wrong, twelve triangles plus two circles, follows from treating all four boxes as packets. Replace the stem on line 11 with “The top three packs hold all of Rin’s cards. The note below shows how many of those cards are circles. The rest are triangles. How many cards are triangles?”
3. **s06-X124b, the printed key can reject the correct icon.** The stem in `u06-4/exit-124-2.md`, line 11, asks which part of the picture shows what Rin needs to find. Line 13 gives a star icon and two interchangeable blank part boxes. The scoring directions in `data/plans/math-grade-1/items.csv`, line 424, accept the icon. Replace the answer on `u06-4/key-exits.md`, line 69, with “**Answer.** Rin needs to find how many stamps have stars. Accept a mark on the starred stamp or in either lower part box that the child identifies as the starred stamps. If a child marks an empty part box, ask, ‘Which stamps go here?’”
4. **s06-X124a, two equation blanks appear under one label.** In `u06-4/exit-124.md`, line 13, SVG collapses the spaces in the single equation string. The Change box spans x = 103 through 183. Both the second addend and result appear beneath it, leaving no blank beneath After. Replace the text element starting `<text x="65" y="71"` with this element, which centers each blank under its own label.

   ```svg
   <text y="71" font-size="22" stroke="none" fill="black" text-anchor="middle"><tspan x="50">□</tspan><tspan x="96">+</tspan><tspan x="143">□</tspan><tspan x="189">=</tspan><tspan x="236">□</tspan></text>
   ```

5. **s06-X118, the printed stars need a legend.** In `u06-3/exit-118.md`, line 13, the stars mark the last unit on Page A and the first on Page B. The accessible description explains that it is the same unit. The read-aloud stem omits that fact. Replace the stem on line 11 with “Both stars mark the same part of the runner. How many units long is the whole runner? Show how you counted.”
6. **s06-AS3, the time of the board picture is unclear.** In `u06-4/story-record-3.md`, line 13, the child sees a slip of two leaves and a board of seventeen. The picture needs to establish whether the two leaves have already been counted on the board. Replace the stem on line 11 with “The slip shows the leaves Rin added. The board shows how it looks now. How many leaves were on the board before Rin added the leaves?”

For the revised student stems above, use the same wording in the corresponding `stem` cells in `data/plans/math-grade-1/items.csv` on lines 410 (X116), 452 (AS8), 413 (X118), and 447 (AS3).

## Small faults

- **s06-X115.** In `u06-2/exit-115.md`, line 7, the teacher points to one single square. That gesture settles the unit choice in class. On line 11, “How many small squares long is this rectangle?” would also identify the unit on the paper.
- **s06-X121b.** In `u06-4/exit-121.md`, line 15, “more” follows a different path story about Rin. The new picture supplies the intended starting path. “Look at this new path. Rin adds two units to it. What equation tells its new length?” would make the change of scene explicit.

## Refused by keyread

None. The one requested view opened.

## Held back

None. The held-back list in `reveal.md` was empty.

## Not checked

Items outside the 34 requested IDs, other practice pages, built PDFs, and classroom delivery were outside this read. The print findings use the student-page text and diagrams together with the prescribed teacher directions checked after reveal.
