STATUS: DONE
Run: math-kindergarten-u07-20261201-2
Course: math-kindergarten  Unit: 7

All 17 blind answers matched a keyed result. Eight items pass. Nine fail because the directions leave a scoring requirement unstated, exclude a valid response, or send the reader to the wrong page.

## Opened before reveal

1. Ran the requested pack command, then opened `_scratch/keyread/math-kindergarten-u07-20261201-2/packet.md`. Its 14 embedded student pages appeared in the following order. All course paths in this report are relative to `courses/math-kindergarten/`.
   1. `u07-1/exit-120.md`
   2. `u07-1/exit-121.md`
   3. `u07-1/exit-122.md`
   4. `u07-2/d124.md`
   5. `u07-2/d125.md`
   6. `u07-2/exit-123.md`
   7. `u07-2/exit-124.md`
   8. `u07-2/exit-125.md`
   9. `u07-2/exit-box-124.md`
   10. `u07-2/exit-box-125.md`
   11. `u07-3/exit-126.md`
   12. `u07-3/exit-127.md`
   13. `u07-3/exit-128.md`
   14. `u07-3/exit-129.md`
2. Viewed `u07-1/teaching-pieces.md` for `s07-X120a,s07-X120b`.
3. Viewed `u07-3/exit-127.md` for `s07-X127a,s07-X127b`.
4. Viewed `u07-3/naming-cards-127.md` for `s07-X127a,s07-X127b`.
5. Viewed `u07-3/cylinder-components.md` for `s07-X129`.
6. Viewed `u07-1/d120.md` for `s07-X120a,s07-X120b`.
7. Viewed `u07-3/d127.md` for `s07-X127a,s07-X127b`.
8. Viewed `u07-3/d129.md` for `s07-X129`.
9. Opened the run's `answers.csv` to read its template, reopened it to preserve the row order, wrote all 17 answers and methods, and reread it to verify every row. Then ran reveal.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s07-X120a | Square on the left. Join the two triangles along their long sides to fill the right. | One square and two triangles cover the rectangle. Look for traced joins. | FAIL | My build covers the target. The child is asked to fill it, but the key also looks for a tracing. |
| s07-X120b | 3 | Write the number actually used. A full build uses 3. | PASS | One square and two triangles make three pieces. The key also credits an accurate count of an incomplete build. |
| s07-X121 | Right-hand L | The six-square L | PASS | I counted six squares on the right and three rectangles on the left. |
| s07-X122a | My sign had two squares. I added five triangles. How many pieces does it have now? | A joining question using both groups, one actor and an unknown whole | FAIL | My story fits. A story in which two children add the pieces shows the same joining, and the stem also allows a question about a missing part. |
| s07-X122b | 7 pieces | 7 for the child's whole-unknown story | FAIL | Seven answers my question. Five answers an equally valid question about how many triangles were added. The child's first prompt leaves that choice open. |
| s07-X123 | In 7 = 3 + 4, link the squares to 3 and the triangles to 4. | Three squares to 3 and four triangles to 4 | FAIL | Grouping by shape gives the key. Grouping the two bottom pieces together and the five above them together also fits the printed request. |
| s07-X124 | 7 pieces | 7 | PASS | Drawing five dots and adding two gives seven. |
| s07-X125a | Draw one line after the fourth piece. The groups have 4 and 6. | Any two parts totaling 10. The scoring steps specify two enclosures. | FAIL | The divider assigns every piece once and shows both counts. It makes no enclosures. |
| s07-X125b | 5 and 5 after 4 and 6 | A new pair totaling 10, disregarding order | FAIL | My pair qualifies. Moving the divider from after the fourth piece to after the sixth makes a visibly different split that the key rejects. |
| s07-P125-exitbox | Add 3 dots, in boxes 3, 6 and 8 from the left. | 3 new marks | PASS | The ten boxes have seven dots. I filled the three empty boxes on both versions of the page. |
| s07-P124-exitbox-removal | 5 pieces remain. | 5 | PASS | Crossing out three of eight leaves five. |
| s07-X126 | Mark the circle at the far left. | Circle | PASS | The other pictures represent a sphere, a cube and a cone. |
| s07-X127a | Cone | Cone | PASS | The tilted solid has a round base and comes to a point. |
| s07-X127b | Circle the tip. | Mark the tip or the circular flat base. | FAIL | My mark qualifies. A child can also identify the curved side and show how it narrows. The key omits that feature. |
| s07-X128a | Different | Different | PASS | The left picture represents a solid cylinder. The small circle on the right is flat. |
| s07-X128b | Point out the cylinder's two round ends and curved side. Trace the flat circle. | Mark depth beyond the cylinder's circular end. | FAIL | My comparison shows depth. The prompt leaves the paper mark unstated, and the directions refer to a separate Side 2 that the day page does not contain. |
| s07-X129 | Roll the rectangle and fasten a circle at each end to build a cylinder. | Cylinder-like body with two round ends and a sketch or trace of the build | FAIL | My model has the required shape. The ticket asks only for the model, although the key and lesson also expect a paper record. |

## Blocking faults

The ledger references below identify physical lines in `data/plans/math-kindergarten/items.csv`. Quoted replacements for stems are the words to print and read aloud.

1. **s07-X122a and s07-X122b.** A child can ask, ?My sign had two squares. I added some triangles. Now it has seven pieces. How many triangles did I add?? This uses the whole sign and describes a joining action. The correct answer is five. The key accepts only a question whose answer is seven. Even with seven as the answer, ?I put down the squares and my friend added the triangles? violates the one-actor scoring rule. In `u07-1/exit-122.md:17` and the stem at ledger line 1292, replace the first prompt with ?Make up a joining story using all the squares and triangles on this sign. Ask how many pieces there are at the end.? This also fixes what the second prompt at `u07-1/exit-122.md:19` refers to. In `u07-1/teacher-key.md:239` and the steps at ledger line 1292, replace ?Require one actor and an unknown whole, without supplying a story or question for the child to repeat.? with ?Accept one or more people in the story. The child asks for the total after both groups join.? In `u07-1/d122.md:46`, replace ?both groups, one actor and an unknown whole? with ?both groups and an unknown whole?.
2. **s07-X123.** The picture at `u07-2/exit-123.md:17` has exactly two squares on its bottom row and five pieces above them. A child can link those groups to the printed 7 = 2 + 5. The key at `u07-2/teacher-key.md:47` accepts only the groups formed by shape. Replace the stem at `u07-2/exit-123.md:15` and ledger line 1294 with ?Count the squares as one group and the triangles as another. Draw a line from each group to its number in the matching equation.?
3. **s07-X125a.** The steps at `u07-2/teacher-key.md:159` and ledger line 1296 specify two enclosures. The prompt permits a single pencil line between pieces four and five, which shows the full partition. Replace ?Each pentagonal tab assigned once to one of two enclosures.? with ?Accept any clear way of showing the two groups, including a dividing line or two loops. Each piece must belong to exactly one group.?
4. **s07-X125b.** The child sees two rows of ten pieces. A divider after piece six in the second row is in a different place from a divider after piece four in the first row, but the group sizes are the same pair. The key at `u07-2/teacher-key.md:167` rejects that swap. Replace the second stem at `u07-2/exit-125.md:17` and ledger line 1297 with ?Split the second row into two groups. Use different group sizes this time.?
5. **s07-X128b.** The second prompt and the only comparison picture are on `u07-3/exit-128.md:17` and line 19. The day page has only Side 1. The home directions at `u07-3/d128.md:69` send the family to Side 2, and the key at `u07-3/teacher-key.md:449` calls the second item a student-page Exit box. The scoring directions also require a feature mark that the child never hears requested. Replace the stem at `u07-3/exit-128.md:17` and ledger line 1303 with ?Mark the picture to show what helped you decide.? In the key at line 449 and the same ledger row, replace the sentence beginning ?Student-page Exit box? with ?After recording the first choice, uncover the second prompt on exit-128. The child may mark the same picture or direct an adult to mark it.? At `u07-3/d128.md:18`, replace the sentence beginning ?Print two-sided? with ?Print the student page and the exit-128 ticket. Keep the ticket covered until the exit.? Replace line 48 with ?Show the first prompt and the picture. Keep the second prompt covered until the child has made a choice.? At line 50, replace the sentence beginning ?Children separate? with ?Children mark the feature on the same ticket picture.? At line 69, replace ?Reveal exit-128, then Side 2's Exit box.? with ?Show the picture on exit-128. Uncover the second prompt after your child marks the first choice.?
6. **s07-X120a.** A child can fit all three pieces correctly and lift them away when asked to write the count. The key at `u07-1/teacher-key.md:129` also asks the teacher to look for traced joins. Replace the first stem at `u07-1/exit-120.md:15` and ledger line 1289 with ?Fill the long rectangle at the top with these pieces. Draw lines to show where the pieces meet.?
7. **s07-X129.** The child can complete the build and stop. The sketch or trace in the key at `u07-3/teacher-key.md:557` has its own time in `u07-3/d129.md:50`, but the child hears only the build instruction. Replace the stem at `u07-3/exit-129.md:15` and ledger line 1304 with ?Build a solid like this one. Then draw or trace your solid in the box.?
8. **s07-X127b.** A child who marks the side and says ?It gets skinnier all the way to the point? has identified a real feature of the cone. The answer at `u07-3/teacher-key.md:317` lists only the base or tip. Replace the answer there and at ledger line 1301 with ?Accept the round flat base, the pointed tip, or a mark showing how the curved side narrows toward the tip.?

## Small faults

For s07-P125-exitbox, ?the empty part? sounds like one space. The picture shows three separate empty boxes. At `u07-2/exit-box-125.md:14` and ledger line 1298, use ?Fill the empty boxes to make ten.?

## Refused by keyread

None. All seven requested views were shown.

## Held back

None. The reveal listed no held-back pages.

## Not checked

The review covered the 17 requested items. Physical cutouts, real classroom models, printed page scale and live administration were not tested.
