STATUS: PASS
Line: section math-kindergarten 8.1

I read the whole section plan docs/courses/math-kindergarten/u08-1.md and every piece in courses/math-kindergarten/u08-1/ that is not a day file: the opener, frames, feedback, family, game-cards, game-addition-cards, record, teacher-key, key-teacher (the private packet), retrieval-135, sort-label-135, practice-135 to 139, exit-135 to 139, one-less-138 and the nine transfer-136 masters. I judged them against s08.md, the days.csv rows for 135 to 139, the items, wrongs and errors rows they use, frame.md and DEFAULTS.md. Before fixes, the section had 8 FIRM faults:
- The plan's day 136 geometry routes, codes and language roster contradicted the printed transfer masters and the item data.
- The plan's observation roster order contradicted all five days and section 8.2.
- Two ordering exits had no start point or direction, which the plan requires.
- The sort-and-label sheet had two faults. Its mat label icons look exactly like the loose pictures, so a child who counts them writes a reasonable answer that the key marks wrong. It also needed about 180 small cut paper cards, against the course rule on pieces that can be swallowed.
- The private key's "Shown" samples for the five echo counts contradicted their own keys.

All 8 are now fixed in section files, and daycheck.py is clean.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-kindergarten/u08-1.md:40-70 | FIRM | content | The route table, header codes and Shape lines describe cases that are not the ones printed or in items.csv. B was a cube; it is printed and in data as a long box. C was "Name this shape" on a tilted square; it is "Join this turned shape to the same shape". D was an uncolored three-solid sort; it is a green ball, an orange sphere and a green cone. E was a cylinder behind a tray; it is a cube behind a container. F was a cone pointing down; it is a cone lying sideways. M was a ball beside a circle; it is a sphere beside a disk. N was 3 squares, 1 triangle and 4 = 3 + 1; it is 3 squares, 4 triangles and 7 = 3 + 4. O was "sort this tube"; it is "Mark the whole cylinder". The codes for B and C were also wrong (data: B K.G.A.3, C K.G.B.4). | Rewrote the header, the nine table rows and the Shape lines from items.csv and the masters. Codes are now A, B, M, O K.G.A.3; C, D K.G.B.4; F K.G.A.2; E K.G.A.1; N K.OA.A.1. |
| docs/courses/math-kindergarten/u08-1.md:72, 189, 204, 219 | FIRM | content | The language roster scheduled C and O spoken turns and an O private description ("What does a flat shape lack?"). No item or piece holds those, and the C route is a paper match. days.csv, the items' steps and record.md fund E/F names only. | The roster is now pending E and F names only; dropped the O description. Day lines 137 to 139 now read "(pending E/F names)". |
| docs/courses/math-kindergarten/u08-1.md:133 | FIRM | other | The plan observed groups 19-24, 25-30, 1-6, 7-12, 13-18 on days 135 to 139. The days use 1-6, 7-12, 13-18, 19-24, 25-30, and 8.2 continues that order (day 140: 1-6). | Changed the plan line to roster groups 1 to 6 through 25 to 30 on days 135 to 139. |
| courses/math-kindergarten/u08-1/exit-135.md:17 | FIRM | key | Plan section 3 says every ordering response shows an empty path with a starting dot. The three answer spaces had no start or direction, so a right-to-left order cannot be told from a reversal (P). | Added a start dot and two arrows to the answer path. The teacher note now says "starting at the dot and following the arrows". |
| courses/math-kindergarten/u08-1/exit-139.md:16 | FIRM | key | The same rule: the □ → □ → □ → □ path had no starting dot. | Added a start dot before the path. |
| courses/math-kindergarten/u08-1/sort-label-135.md:16 | FIRM | key | The ring mat prints a ring icon identical to the four loose rings, and the key mat prints a key. A child who counts what is on the mat writes 5 for rings, keyed A, or 1 for keys, keyed N. That marks a defensible reading wrong. | Added a label line across each mat; the icon sits above it and the sorted pictures go below it. The teacher note and day 135 tell the teacher to say aloud that the label picture is not counted. |
| courses/math-kindergarten/u08-1/sort-label-135.md:8 | FIRM | safety | The sheet needed six loose cards cut per child, about 0.3 to 0.5 in each (180 pieces). frame.md requires "large intact pieces that cannot be swallowed". | No cutting: children draw a line from each loose picture to its mat. |
| courses/math-kindergarten/u08-1/key-teacher.md:522, 532, 542, 552, 562 | FIRM | key | The "Shown" samples for s08-Q135 to Q139 named different stretches from their keys, for example "eighteen ... twenty-two" for a nine-to-thirteen echo. On days 135 to 137 that goes past twenty before the day 137 first teaching. | Set each Shown sample to its key's stretch. The data fix is below. |
| courses/math-kindergarten/u08-1/game-cards.md, game-addition-cards.md; d135/136/138/139 game paragraph | SOFT | timing | Five minutes = 3 rounds × 90 s + 30 s tidy = 300 s, leaving 0 s to read the cards at launch. The days list 10 cards against the plan's "three or four pictures per day". | Name 3 cards per day: 2 nonzero additions and 1 removal. Read them in the first 15 s and trim the tidy to 15 s. |
| d136, d138 "Pre-draw the named fresh records" | SOFT | one-adult | Day 136 alone needs four hand-drawn records per child or pair: an 18-dot array, a 15-dot circle, an 8-piece scatter and 6 to count out. That is 60 to 120 drawings before class. | Print these records as a practice sheet. |
| courses/math-kindergarten/u08-1/transfer-136-picture.md:16 | SOFT | key | The master prints a sphere, a disk and a second sphere with no divider, so either sphere is right and the reference picture is unclear. | Add a divider after the reference picture, or drop the second sphere. |
| u08-1.md:11 | SOFT | other | MP.1 is placed on day 137 and MP.8 on day 138; s08 puts MP.1 on days 144 and 145 and MP.8 on day 146. | State these as practice only, not the unit's MP evidence. |
| courses/math-kindergarten/u08-1/family.md | SOFT | content | The note does not carry the s08 field 9 asks: show a counted classroom picture and play a within-five game. It also sends no picture home. | Add one sentence for the within-five game. |
| u08-1.md:9 | SOFT | content | K.CC.B.5 was listed for days 136 and 139 only; days.csv also codes day 135. | Fixed: now days 135/136/139. |

Counts: 8 FIRM, 6 SOFT.
Items whose printed task or key changed: s08-X135 (start dot and arrows on the answer path), s08-X139 (start dot), s08-S135, s08-L135-1, s08-L135-2, s08-L135-3 (mat label line, no cutting). No key changed. key-teacher.md "Shown" sample lines for s08-Q135 to s08-Q139 were corrected; their keys are unchanged.
Data fixes for the lead:
1. items.csv samples, "Shown:" part only:
   - s08-Q135: "nine, ten, eleven, twelve, thirteen; ten, twenty, ..., one hundred."
   - s08-Q136: "seventeen, eighteen, nineteen, twenty; ten, ..."
   - s08-Q137: "sixteen, seventeen, eighteen, nineteen, twenty; ten, ..."
   - s08-Q138: "forty-nine, fifty, fifty-one, fifty-two, fifty-three; ten, ..."
   - s08-Q139: "fifty-nine, sixty, sixty-one, sixty-two, sixty-three; ten, ..."
2. errors.csv: add the row `8,P,Reverses the requested order,Direction of an ordered run is not held.,"Original anticipated error; section field 4, from memory; no prevalence claim.","8, 7, 6 for 6, 7, 8.",135,"Day 136 Response centers and day 140 Counting centers, five minutes each: start at the smaller end, correct the direction arrow, then a fresh partial run."`
3. wrongs.csv rows s08-X135 and s08-X139: error x → P. Section 8.1 and day 140 in 8.2 already use P.
4. items.csv s08-S135 steps: "Four loose ring cards and two loose tab cards" → "Four ring pictures and two tab pictures, each linked to its mat by a drawn line; nothing is cut; mat icons sit above a label line and are not counted".
5. items.csv s08-G137-1 to G137-6: their steps describe partner game feedback, but days.csv day 137 omits the game. Either drop the rows or rewrite the steps as a three-minute quiet correction.
For the layer above:
1. s08.md field 6 error register has no letter P, which 8.1 (E135, E139, days 136 and 139) and 8.2 (day 140) use. Add the row `| P | Reverses the requested direction of an ordered run. | Direction is not held. | From memory. |` and the wrong-beside-right line "P, days 135 and 139: 8, 7, 6 for 6, 7, 8; start at the smaller end and turn the direction arrow."
2. s08.md field 4 day 135 says "Mark this shape flat or solid."; item s08-Q135-flat prints "Mark the flat drawing." Make them one wording.
For the layers below:
- d135: the retrieval left out the cube-feature and arrow prompts, and the sort used cut cards. Both fixed.
- d136: the plan's P repair was missing. Fixed.
- d138: Return and repair split C and D in one five-minute slot, the Model had no C, and the exit text described two picture spaces. All fixed.
- d139: the centers text was garbled, the Model had no P contrast, and the next-day note said "error x". All fixed.
- Details are in days-8.1.md.
Checked / not checked:
- Checked: every number and picture on every piece. Exit-139 cards are 8+8=16, 8+5=13, 8+7=15, 8+6=14. Exit-138 has 11 + 1 counters; one-less-138 has 9 sails; exit-136 has 7 spaced stars and 9 compact circles. Game cards match their facts. Transfer-parts 7 = 3 + 4 is correct.
- Checked: the plan's exits against items and wrongs; codes and days.csv rows; the safety lines in frame.md.
- Not checked: whether each key solves cold; the blind key read does that.
- Not checked: other sections' pieces beyond the u07-4 references.
The read found 8 FIRM. Fixed and re-checked:
1. u08-1.md: rewrote the route table, codes and Shape lines to match data.
2. u08-1.md: the language roster and day lines 137 to 139 are now E/F only.
3. u08-1.md:133: corrected the roster order.
4. exit-135.md: added a start dot and arrows.
5. exit-139.md: added a start dot.
6. sort-label-135.md: added a label line to each mat.
7. sort-label-135.md: link lines replace cut cards.
8. key-teacher.md: corrected the Q135 to Q139 samples.
check_plans.py: ok.
daycheck.py after fixes: clean

## Lead data fixes (2026-12-13)

- items.csv s08-Q135 to s08-Q139: the "Shown:" sample now gives each day's own supplied stretch (nine to thirteen; seventeen to twenty; sixteen to twenty; forty-nine to fifty-three; fifty-nine to sixty-three), matching key-teacher.md, which already printed these.
- errors.csv: added register row 8,P (Reverses the requested order), day 135, as given in data fix 2.
- wrongs.csv s08-X135 and s08-X139: error x -> P. s08-X135's note now says P only when the whole run is reversed, otherwise describe the miss.
- items.csv s08-S135 steps: loose cards -> pictures linked to their mats by drawn lines, nothing cut, mat icons above a label line and not counted.
- items.csv s08-G137-1 to G137-6 steps: rewritten as the three-minute quiet correction day 137 runs (no maker/checker game; immediate checking against the supplied picture). Rows kept, since d137 cites them.
- key-teacher.md (u08-1) synced word for word for S135 and G137-1 to G137-6.
- Not applied: s08.md field 6 letter P and the field 4 day 135 wording (layer above). s08-G137-4 is 4 - 3 = 1, the same fact as the C151 choice that 8.3 set aside; it was not flagged by an 8.1 read, so it is left for the lead.

Checks after: plan.py tables (0 files changed; s08.md unchanged); plan.py check 12 FAIL, the same 12 known same-stem lines; daycheck.py 8.1, 8.2, 8.3 no FAIL lines.

<!-- read-hashes {"section:math-kindergarten:8.1": {"courses/math-kindergarten/u08-1/exit-135.md": "7c640f4eb4ccb528", "courses/math-kindergarten/u08-1/exit-136.md": "3ee9f80f52fb1e93", "courses/math-kindergarten/u08-1/exit-137.md": "db8ed17ea7a93b09", "courses/math-kindergarten/u08-1/exit-138.md": "7254a14f5aaeed26", "courses/math-kindergarten/u08-1/exit-139.md": "2799d00365a642e7", "courses/math-kindergarten/u08-1/family.md": "8219383824eddc08", "courses/math-kindergarten/u08-1/feedback.md": "d3680bdd12e8f164", "courses/math-kindergarten/u08-1/frames.md": "73b69722d023effe", "courses/math-kindergarten/u08-1/game-addition-cards.md": "7e7ee9a0ee3a6ef4", "courses/math-kindergarten/u08-1/game-cards.md": "80c7ab127a184637", "courses/math-kindergarten/u08-1/key-teacher.md": "bfe7d6800def7a89", "courses/math-kindergarten/u08-1/one-less-138.md": "ac626fbae4d58015", "courses/math-kindergarten/u08-1/opener.md": "44f30bfeedec79d8", "courses/math-kindergarten/u08-1/practice-135.md": "ba753c00f79d4620", "courses/math-kindergarten/u08-1/practice-136.md": "85dab110df534287", "courses/math-kindergarten/u08-1/practice-137.md": "d0ff387d7693ffbe", "courses/math-kindergarten/u08-1/practice-138.md": "420c0a326987a880", "courses/math-kindergarten/u08-1/practice-139.md": "92294b23849b5a30", "courses/math-kindergarten/u08-1/record.md": "d62025ee81cb7783", "courses/math-kindergarten/u08-1/retrieval-135.md": "9435946826cf8bb0", "courses/math-kindergarten/u08-1/sort-label-135.md": "ef93fa76f3522ab4", "courses/math-kindergarten/u08-1/teacher-key.md": "e9f345870fa33a13", "courses/math-kindergarten/u08-1/transfer-136-behind.md": "4cafd9bd92960db3", "courses/math-kindergarten/u08-1/transfer-136-body.md": "208f5a484876f203", "courses/math-kindergarten/u08-1/transfer-136-cone.md": "92d7b03504cfc619", "courses/math-kindergarten/u08-1/transfer-136-flat.md": "e5f8133dfc6e7c2d", "courses/math-kindergarten/u08-1/transfer-136-parts.md": "7a51570e80bd56ff", "courses/math-kindergarten/u08-1/transfer-136-picture.md": "a3cc379fa7f8b392", "courses/math-kindergarten/u08-1/transfer-136a.md": "2e65d6d18e2c0f44", "courses/math-kindergarten/u08-1/transfer-136b.md": "a9a8dfbff2e4a001", "courses/math-kindergarten/u08-1/transfer-136c.md": "b0cb4b0147806ce8", "docs/courses/math-kindergarten/u08-1.md": "45aceae0cdb13876"}} -->
