<!-- Added 2026-12-01 by the lead. Codex overnight blind key read (keyread.py pack, view and reveal on the owner's PC; run science-grade-2-u05-20261201-1). The reader's report follows the lead's calls unchanged. -->

# Science grade 2, unit 5: Codex blind key read

Reader: Codex, new to this unit. It saw only the packet and `keyread view` output before reveal. Its "exposed" list is
cues on pages a child also sees, not teacher text; the day 55 Side 2 case is real (below).

## Lead calls

**To record with `keyread.py accept` (19):** X52a, X52b, X53a, X53b, X56a, X56b, E1 to E6, E9, E11 to E16. Each blind
answer agrees with the key as it now stands, and none of these items' tasks changed. Several had only their keys
changed to agree with the reader (keyread.py: "A key that changed to agree with the answer is fine").

**Real, fixed (key only):**

- **X51b, X52a, X52b, X53a, X53b, X56g, X56h:** the keys scored a reason the touch or yes/no card did not ask for. The
  choice now earns the card and the reason is listened for. X52a's wrong-answer row that rejected a bare "not yet" is
  gone.
- **X56b, E15, E16:** leaf color, a weak stem or wilting now count as evidence; height is no longer required.
- **E4:** each bar must now match its own day 52 height (the old steps passed three wrong bars), and symbols count.
- **E5:** the key no longer cites the healthy sunny plant, which the child has not seen at that point.
- **E8:** either design's two lines earn the step; the teacher asks which line tests which need.
- **E9:** the hidden minimum of four is now three.
- **E10:** the wrong-answer row "gives P more water than the added plant" marked every correct dark-dry plan wrong.
  It now names the real slip: a sunny watered plant given a different amount from P.
- **E13:** a child reading the measured photograph can earn the ruler step.

**Real, fixed (task changed), to re-read:**

- **X48b:** the card asked for black line art but the key needed pale against green. The picture direction now says
  how to show the patch on a black-and-white copy, and the key accepts lighter against darker.
- **X49a, X49b:** X49a's stem gave X49b's answer (two green upright leaves). It no longer does.
- **X50:** the stem read out the whole row, height included. The child now reads the photograph, which now carries
  the date label.
- **X56e:** the retry heading "taller is not healthier" sat above the choice. It now reads "two nasturtium plants".
- **E7, E8, E10:** day 55's student page Side 2 names the added plant and both pairs, and children had it while
  revising the plan. Day 55 now prints Side 2 separately and holds it until the plans are in.
- Unchanged items on the changed cards also go back: X48, X51a, X51b (day 48 to 51 cards) and X56c, X56d, X56f to
  X56h (day 56 retry cards).

**Not real:**

- **E2:** "a change under 1 centimeter reads same" can clash with whole-centimeter rounding only at the edge; the
  reader's answer matched the key.

Small faults are left for the next edit of those pages.

Re-read: X48, X48b, X49a, X49b, X50, X51a, X51b, X56c to X56h, E7, E8, E10 (`keyread.py pack science-grade-2 5 --ids ...`).

## Reader's report

STATUS: EXPOSED
Run: science-grade-2-u05-20261201-1
Course: science-grade-2  Unit: 5

## Opened before reveal

In order, the following were the inputs to the blind read. Each numbered view used `python -X utf8 scripts/keyread.py view science-grade-2-u05-20261201-1` and the listed `--for` argument. The pack and reveal commands ran the requested script. I did not open its source.

1. `_scratch/keyread/science-grade-2-u05-20261201-1/packet.md`, including the embedded student pages from `courses/science-grade-2/u05-2/d054.md` and then `d055.md`.
2. View `courses/science-grade-2/u05-1/cards-exits-48-51.md` `--for s05-X48,s05-X48b,s05-X49a,s05-X49b,s05-X50,s05-X51a,s05-X51b`.
3. View `courses/science-grade-2/u05-2/cards-exits-52-53-56.md` `--for s05-X52a,s05-X52b,s05-X53a,s05-X53b,s05-X56a,s05-X56b,s05-X56c,s05-X56d,s05-X56e,s05-X56f,s05-X56g,s05-X56h`.
4. View `courses/science-grade-2/u05-2/retry-cards-day56.md` `--for s05-X56c,s05-X56d,s05-X56e,s05-X56f,s05-X56g,s05-X56h`.
5. View `courses/science-grade-2/u05-2/plan-sheet-day54.md` `--for s05-E5,s05-E6,s05-E7,s05-E8,s05-E9,s05-E10,s05-E11,s05-E12`.
6. View `courses/science-grade-2/u05-2/puppet-record-day55.md` `--for s05-E15,s05-E16`.
7. View `courses/science-grade-2/u05-2/graph-sheet-day54.md` `--for s05-E4`.
8. View `courses/science-grade-2/u05-1/dated-table-days-50-55.md` `--for s05-E1,s05-E2,s05-E3,s05-E4,s05-E13,s05-E14`.
9. View `courses/science-grade-2/u05-2/d052.md` `--for s05-E4,s05-E14`, student portion only.
10. View `courses/science-grade-2/u05-1/cup-cards-days-49-50.md` `--for s05-E1,s05-E2,s05-E3,s05-E4,s05-E13,s05-E14`.
11. View `courses/science-grade-2/u05-1/starting-record-day49.md` `--for s05-E3,s05-E14`.
12. `_scratch/keyread/science-grade-2-u05-20261201-1/answers.csv`, read blank, filled, then read back to verify 35 distinct IDs with an answer and method on every row.

## Answers shown before reveal

Below, `5.1/` and `5.2/` stand for `courses/science-grade-2/u05-1/` and `courses/science-grade-2/u05-2/`. `packet.md` belongs to this run.

- **s05-X48b.** The text returned for the lawn picture explicitly described the round pale patch and surrounding green grass. I had the description as my observation source. A child with a prepared picture would have to observe the contrast. `5.1/cards-exits-48-51.md:20`.
- **s05-X49b and s05-X50.** The preceding bean question said all three seedlings had two green upright leaves, supplying the leaf-box answer for C. The tomato question itself stated all four entries in its answer. These are in the spoken stems. `packet.md:25`, `packet.md:39`, `5.1/cards-exits-48-51.md:26`, `5.1/cards-exits-48-51.md:34`.
- **s05-X56e and s05-X56f.** The retry heading says “taller is not healthier” directly above the two choices. That identifies the intended plant in X56e and eliminates height for X56f. This was visible to me on the shared card sheet. Whether a child sees the heading depends on how the cards are presented. `5.2/retry-cards-day56.md:18`.
- **s05-E7, s05-E8 and s05-E10.** The day 55 stems name the sunny watered third plant, its light comparison with P and its water comparison with Q. They also say its water matches P’s. The later card explicitly gives the addition two spoonfuls daily. The envelope instruction delays the cards, but the same pairings appear on Side 2 of the student page used during revisions. `packet.md:247`, `packet.md:255`, `5.2/d055.md:85`, `5.2/d055.md:89`, `5.2/puppet-record-day55.md:14`, `5.2/puppet-record-day55.md:17`.
- **s05-E15 and s05-E16.** Those same stems provide the matched pairs and the unchanged condition. Pair identification is itself a listed answer step. The child still has to interpret the evidence. `packet.md:247`, `packet.md:255`.
- **Other partial cues.** The day 52 student frame says “I cannot tell yet,” the choice needed for **s05-X52a and s05-X52b**, though it names neither exit case. The same page sets out the healthy-plant comparisons used again for **s05-E3**. The graph sheet supplies the baseline and scale for **s05-E4**. The stage script names P’s and Q’s conditions, quantities and matching features, used for **s05-E5, s05-E6, s05-E9 and s05-E10**. These were visible supports. The later plan still asks the child to apply the conditions to a third plant. `5.2/d052.md:93`, `5.2/d052.md:95`, `5.2/d052.md:96`, `5.2/d052.md:100`, `5.2/graph-sheet-day54.md:12`, `5.2/graph-sheet-day54.md:16`, `5.2/plan-sheet-day54.md:16`, `5.2/plan-sheet-day54.md:18`.

The earlier starting sheet also cues the soil as the reference point for **s05-E1 and s05-E13**. The dated-table headings and teacher note identify the requested fields for **s05-E2 and s05-E13**, and the earlier starting sheet calls for leaves and stem, possible observations for **s05-E12**. None provides a child’s actual measurement. `5.1/starting-record-day49.md:15`, `5.1/starting-record-day49.md:19`, `5.1/dated-table-days-50-55.md:13`.

## Item comparison

35 items checked. 13 PASS and 22 FAIL. A verdict covers the task and its scoring directions even when my answer matches the key.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s05-X48 | Light, P1 with P2. Water, P1 with P3. | Same pairs. | PASS | Each pair changes one thing. |
| s05-X48b | A round pale patch with green grass around it. | Pale or yellow under the bucket and green around it. | FAIL | The card calls for black lines with no shading. The key requires two colors. |
| s05-X49a | Give B the same two spoonfuls daily as A. | Give B the same water as A. | PASS | A and B then test light. A and C already test water. |
| s05-X49b | Two green leaves. Draw C’s stem as seen. Its angle is unspecified. | Two green leaves and an upright stem. | FAIL | The preceding question supplies the leaf answer. Upright describes the leaves in the picture brief, while the key requires an upright stem. |
| s05-X50 | March 3, sun with water, 8 cm, three green upright leaves. | The same four entries, with a drawing or label for the leaves. | FAIL | The spoken stem reads out the entire completed row, including the ruler reading. |
| s05-X51a | Pair M. | Pair M. | PASS | M holds cups, soil and water alike for the light comparison. |
| s05-X51b | The color and leaves card. Pale, thin leaves can show poor health. | Touch that card and say why. | FAIL | Touching the right card completes the printed ask. The steps also require speech. |
| s05-X52a | Not yet. The two plants still match after two days. | Not yet, compare both plants and keep recording. | FAIL | The stem requests a choice. The wrong-answer list explicitly rejects the correct choice by itself. |
| s05-X52b | Not yet. The chive still looks the same after two days. | Not yet, with a reason to keep watching. | FAIL | The answer steps require a reason after a two-choice prompt. |
| s05-X53a | The leaves and stem card. The taller plant is pale and leaning. | Touch that card and name a sign of poor health. | FAIL | The spoken task ends at the touch. The key also demands a spoken reason. |
| s05-X53b | Yes. Two pale leaves became four green ones and the stem grew firmer. | Yes, with greener leaves or a firmer stem as evidence. | FAIL | The stem asks for yes or no. Only the sampled children get the separate request for a reason. |
| s05-X56a | Compare sun with water to dark with water for light, and to sun without water for water. | Same two pairs. | PASS | The other condition stays the same in each pair. |
| s05-X56b | The watered plants had four green leaves in sun and two pale leaves in darkness. In sun, the watered plant grew and the dry one stayed small and wilted. | The dark plant is taller and pale. The dry plant wilts and shows no gain. | FAIL | Leaf observations in each matched pair answer the question. The steps require height evidence in both pairs. |
| s05-X56c | Light and water. | Light and water. | PASS | L has both. M has neither. |
| s05-X56d | The watered plant in the closet. | The watered plant in the closet. | PASS | It matches L’s watering and changes the light. |
| s05-X56e | The shorter plant on the right. | The shorter, green plant on the right. | FAIL | The shared retry sheet labels the taller-plant misconception immediately before the choice. |
| s05-X56f | Point to the leaves or stem on either plant to show the difference. | Leaf color, number of leaves or stem. | PASS | Any of those visible features supports the choice. The heading cues against height but leaves the child to identify evidence. |
| s05-X56g | Day 12. The plant got water and still became pale and limp. | Point to Day 12. | FAIL | The stated retry route permits yes/no. A child can also show the decline with both dates. |
| s05-X56h | The limp, unwatered pepper in the sunny window. | Point to the limp pepper. | FAIL | The stated retry route permits yes/no. Both matched plants together also show what happened. |
| s05-E1 | Put zero at the soil and read the nearest whole centimeter at the top. | Zero at soil, nearest whole centimeter, within 1 cm of the adult’s reading. | PASS | The value depends on the class plant. The adult has a usable comparison reading. |
| s05-E2 | Today’s date, the cup’s light and water, its whole-centimeter height, and the leaves and stem as observed. | The same four fields. | FAIL | The table’s instruction to write “same” for a change under 1 cm can conflict with entering today’s rounded height. |
| s05-E3 | Dark against sunny with equal water for light. Dry against watered in equal sun for water. Either works from the sunny watered cup. | The same comparisons, including both choices from the shared plant. | PASS | The key covers each possible assigned cup. |
| s05-E4 | Three labeled bars from zero, one square per centimeter, using the three actual day 52 heights. | Shared zero, one square per centimeter and three written condition labels. | FAIL | The steps omit matching each bar to its own measurement and omit the plan key’s symbol option. |
| s05-E5 | P could lack light. Q could lack water. | Same two possibilities. It also cites a healthy sunny plant given P’s water. | FAIL | That sunny watered plant is absent from the two-plant case the child has at this point. |
| s05-E6 | Light and water both change from P to Q, so the pair cannot separate their effects. | Both light and water change. | PASS | The warning follows from the two stage conditions. |
| s05-E7 | Add a matching pea plant in sun with two spoonfuls daily. A dark dry plant also makes two fair pairs. | Either of those matching plants. | FAIL | Both designs earn credit in the key. The day 55 student page supplies the sunny design during the scored revision. |
| s05-E8 | With sunny watered S, P/S tests light and Q/S tests water. With dark dry T, Q/T tests light and P/T tests water. | Both sets of comparisons in the same order for each design. | FAIL | Two plain lines look the same in both designs. The example omits the distinction the steps require. The later student page also supplies the sunny design’s pairings. |
| s05-E9 | Same kind, starting size, cups, soil and room temperature. | At least four of kind, starting size, cups, soil, temperature and observation days. | FAIL | The four-feature threshold is hidden from the child. |
| s05-E10 | P gets two spoonfuls daily, Q none. A sunny watered addition gets two daily. A dark dry addition gets none. | Both schedules accepted in the answer. The wrong-answer list rejects P getting more than the added plant. | FAIL | The rejection misclassifies every correct dark-dry plan. The prompt also omits the requested schedule. |
| s05-E11 | Measure all plants at the start and each day for two weeks, at the same time. | Measure on shared dates repeatedly for two weeks. | PASS | The daily schedule provides matched, repeated readings. |
| s05-E12 | Count the leaves, check their color and look at the stem. | Leaf or stem features such as color, count or firmness. | PASS | Each observation can show a change that height misses. |
| s05-E13 | Enter the new date, condition, whole-centimeter height and actual appearance. | Dated row with condition, whole centimeters within 1 cm of the adult, leaves and stem. Check placement of zero. | FAIL | Half the class uses a measured photo. A correctly read photo cannot demonstrate that the child positioned the physical ruler. |
| s05-E14 | Describe my own day 52 measurement and what I recorded, with my actual dated entry beneath the account. | Individual procedure plus identifiable dated height and appearance. | PASS | The teacher uses the existing record and the child’s account together. The example height is not a fixed answer. |
| s05-E15 | With equal water, S was green and firm with five leaves. Taller P was pale and weak with three. Light helped healthy growth. | Compare S and P. P is taller, pale and weak, so plants need light for healthy growth. | FAIL | The prompt supplies the pair counted in the steps. A sound comparison of leaf or stem health alone can also miss the height requirement. |
| s05-E16 | With equal sun, watered S grew to 10 cm with five green leaves. Dry Q stayed at 4 cm and wilted. Water helped healthy growth. | Compare S and Q. Q stayed small and wilted, so plants need water. | FAIL | The prompt supplies the pair counted in the steps. Comparing firm and wilted plants is valid evidence even without mentioning size. |

## Blocking faults

`items.csv` and `wrongs.csv` below are in `data/plans/science-grade-2/`. Replacement wording refers to the specified field, sentence or label. These are proposed edits.

1. **s05-E10, correct dark-dry plan marked wrong.** A child who gives P two spoonfuls and the dark dry addition zero satisfies the main key and triggers the wrong-answer rule. At `wrongs.csv:207`, replace the wrong answer with “Adds a sunny watered plant but gives it a different amount of water from P.” At `items.csv:172`, replace the stem with “Box 6. Show how much water each plant gets each day.” At `5.2/plan-sheet-day54.md:20`, replace the Box 6 label with “6 How much water each plant gets each day.”
2. **s05-E7, s05-E8 and s05-E10, solution available during revision.** The revised plan is marked after day 55. Pupils receive the student page per `5.2/d055.md:6`, and its reverse identifies the added condition and both pairs at lines 85 and 89. Sealing the separate record leaves this route open. At `5.2/d055.md:7`, replace “student page” in the per-child print list with “student page Side 1 and Side 2 on separate sheets. Keep Side 2 with the sealed puppet-stage record. Collect the revised plans before handing out Side 2.”
3. **s05-X50, ruler reading dictated.** The lesson reads the item aloud over the photograph at `5.1/d050.md:42`. A child can fill the whole row by listening. At `items.csv:148`, replace the stem with “Look at the dated tomato picture. Read the ruler. Fill in one row to show the date, the plant’s light and water, its height and how its leaves look.” At `5.1/cards-exits-48-51.md:34`, use this picture direction so the required facts are on the stimulus: “Show a tomato plant beside a centimeter ruler. Put zero at the soil and the plant tip at the 8 mark. Show three green upright leaves, a March 3 date label, sun and water symbols, and one empty table row. Use green ink for the leaves or a legend for a black-and-white copy.”
4. **s05-X49b, one drawing dictated, the other underspecified.** The lesson reads X49a immediately before X49b. At `items.csv:146`, replace “All three have the same soil and start at 5 centimeters with two green upright leaves.” with “All three have the same soil and look alike at the start.” The exact height, leaf count and color are unnecessary to X49a. At `5.1/cards-exits-48-51.md:26`, replace “each seedling 5 centimeters with two green upright leaves” with “each seedling 5 centimeters tall, with two green leaves pointing up on a straight, upright stem. Show the leaf color in green ink or with a color legend on black-and-white copies.” At `items.csv:147`, replace the stem with “Look at the picture of bean cup C and its record. Draw C’s leaves in the leaf box and C’s stem in the stem box.”
5. **s05-X48b, required colors unavailable under the drawing directions.** The picture brief specifies pale and green at `5.1/cards-exits-48-51.md:20`, while line 12 requires black line art with no shading. The open prompt also leaves the required two-part comparison unstated. At line 20, replace the picture direction with “Show a round patch of pale yellow grass where the bucket lay, with green grass around it. On a black-and-white copy, use light grass inside the patch and dark grass outside it.” At `items.csv:145` and `5.1/cards-exits-48-51.md:21`, replace the final ask with “How does the grass where the bucket lay look different from the grass around it?” At `items.csv:145`, replace the steps with “describes the lighter or paler patch where the bucket lay | describes the greener or darker grass around it.”
6. **s05-X51b, s05-X52a, s05-X52b, s05-X53a and s05-X53b, the response requested differs from the response judged.** The full lessons ask six children why on X51b, three for reasons after the two day 52 items, and six on X53b. On X53a even the sampled pupils are asked only to touch. A child who gets only the short prompt can complete it correctly and still miss a required scoring step. Preserve the touch and yes/no routes. Replace the `steps` fields as follows. `5.1/d051.md:47`, `5.2/d052.md:46`, `5.2/d053.md:49`.
   - `items.csv:150`, X51b: “Touches the color and leaves card. When asked why, points to or describes pale or thin leaves on the tall plant.”
   - `items.csv:151`, X52a: “Says or shows ‘not yet.’ When asked why, shows that both plants still look alike after two days and that more observations are needed.” At `wrongs.csv:334`, replace the wrong answer with “Says the dark plant has already changed compared with the sunny plant on May 18.” At `items.csv:151`, replace “two dates are too few” with “they have looked alike for only two days.” The elapsed time and observations matter more than the number of dates.
   - `items.csv:152`, X52b: “Says or shows ‘not yet.’ When asked why, says the plant still looks the same after two days or suggests watching longer.”
   - `items.csv:153`, X53a: “Touches the leaves and stem card.”
   - `items.csv:154`, X53b: “Says or shows ‘yes.’ When asked why, names or points to the new green leaves or firmer stem.”
7. **s05-E4, incorrect graphs can satisfy the steps.** A child could draw three 1 cm bars, use the required scale, write all three labels and satisfy every listed step even if the readings were 4, 6 and 8 cm. The teacher key also accepts condition symbols. At `items.csv:166`, replace the answer with “Three bars begin at zero. Each bar is as many squares tall as that plant’s recorded height in centimeters on day 52. Each bar has the matching condition name or symbol.” Replace the steps with “starts all three bars at zero | matches each bar to its own day 52 height using one square per centimeter | labels each bar with the matching condition name or symbol.” Replace the final clause of the stem with “and label each bar with the condition name or its picture symbol.” At `5.2/graph-sheet-day54.md:16`, replace “Write the condition under each bar.” with “Write the condition or draw its picture symbol under each bar.” The blind sheet described the grid without displaying usable squares. At `5.2/graph-sheet-day54.md:12`, add “Give each child the grid itself. If the grid is missing from the copy, attach squared paper and mark the shared zero line before handing it out. Extend the grid if a plant’s height needs more squares.” The symbols provision appears in `5.2/key-plan-sheet-day54.md:13`.
8. **s05-E5, evidence from the next day used to judge this day’s explanation.** At the time of Box 1, the sunny plant is Q. It received no water and wilted. The healthy sunny plant on P’s watering schedule appears in the later record. At `items.csv:167`, replace the answer with “P could be missing light. Q could be missing water. The two changes go together in this picture, so these are possible explanations. Give credit when the child identifies both missing needs, even if the child also suggests another possible cause.”
9. **s05-E8, unlabeled lines do not tell which test is which.** Both correct designs have the same two lines with the meanings reversed. The positive sample gives just those lines. At `items.csv:170`, replace the stem with “Box 4. Draw a line for each pair you will test. Put a sun on the line that tests light and a drop on the line that tests water. You may use the words light and water instead.” Replace the positive sample with “I added a sunny watered plant. I marked its line to P with a sun and its line to Q with a drop.” At `5.2/plan-sheet-day54.md:20`, replace the Box 4 label with “4 My two pairs. Mark the light test with a sun and the water test with a drop.”
10. **s05-E9, hidden minimum of four.** For example, “same cups, soil and kind of plant” gives three correct controls to the stated task. At `items.csv:171`, replace the stem with “Box 5. Draw or name four things you will keep the same for P, Q and the plant you add.” At `5.2/plan-sheet-day54.md:20`, use “5 Four things I keep the same for all three plants.” The existing picture strip can support recall while the child applies the choices to the new plant.
11. **s05-X56b, s05-E15 and s05-E16, valid evidence can miss a required detail.** The prompt asks what the comparisons show. A child can use both plants’ leaf counts, color or wilting as decisive evidence. At `items.csv:156`, replace the steps with “compares a visible health sign in the two watered spinach plants and links it to light | compares a visible health or growth sign in the two sunny spinach plants and links it to water.” At `items.csv:177`, replace the stem with “Look at the three later plant cards. Which two help you find out about light? Show what you see on those cards and what it tells you.” Replace the steps with “chooses S and P, which got the same water | uses a matching pair of observations, such as green and pale leaves or firm and weak stems, to explain how light helped the plant grow healthy.” At `items.csv:178`, replace the stem with “Which two later plant cards help you find out about water? Show what you see on those cards and what it tells you.” Replace the steps with “chooses S and Q, which got the same light | uses a matching pair of observations, such as growing and staying small or firm and wilted, to explain how water helped the plant grow healthy.”
12. **s05-E2 and s05-E13, “same” can contradict the measured height.** For example, a plant moving from 5.4 cm to 6.1 cm changed by less than 1 cm, yet its nearest whole-centimeter readings are 5 and 6. The current height field needs the number. At `5.1/dated-table-days-50-55.md:19`, replace “A change under 1 centimeter reads \"same\".” with “Write today’s height to the nearest whole centimeter in the height box. If the two recorded heights match, you may write ‘same height’ beside them.”
13. **s05-E13, measured-photo route cannot demonstrate ruler placement.** The first 15 pupils read their own plant from a measured photo. The other 15 handle the ruler. At `items.csv:175`, replace “Measure your class plant once more.” with “Measure your class plant, or read the ruler in today’s picture of your plant.” Replace the first step with “places zero at the soil on a live plant or points to zero at the soil on the measured picture, then reads the nearest whole centimeter.” In applying these two alternatives, use the one matching the child’s material. Keep the date, condition, height and appearance steps for both. `5.2/d055.md:31`.
14. **s05-X56e, answer-bearing heading.** At `5.2/retry-cards-day56.md:18`, replace “Retry B (taller is not healthier)” with “Retry B (two nasturtium plants).” The child can then choose from the two plants using their actual features.
15. **s05-X56g and s05-X56h, the allowed response forms disagree.** The day permits touch or yes/no, but these items request one picture and credit only a touch. A child can also correctly use both pictures as evidence. At `items.csv:161` and `5.2/retry-cards-day56.md:20`, replace the final ask with “Did water alone keep this plant healthy? Say yes or no, or point to the picture that helps you tell.” Use this step at `items.csv:161`: “says no, points to the pale Day 12 plant, or uses both dates to show the change.” At `items.csv:162` and `5.2/retry-cards-day56.md:22`, use “Did sun alone keep the dry pepper plant healthy? Say yes or no, or point to the picture that helps you tell.” Use this step at `items.csv:162`: “says no, points to the limp unwatered pepper, or compares it with the green watered pepper.” `5.2/d056.md:35`.

## Small faults

- At `5.2/cards-exits-52-53-56.md:14`, change “two chive cards” to “sage and chive cards.” At line 19 and in the stem at `items.csv:152`, change “a second chive plant” to “a chive plant.” The first pair is sage.
- At `items.csv:176`, change “Today it is 11 centimeters” in the example answer and positive sample to “On day 52 it was 11 centimeters.” The child refers back to the earlier observation.

## Held back

None. The reveal lists zero held-back pages. The day 55 envelope is a classroom timing instruction.

## Not checked

I did not observe a live plant, an adult’s comparison reading or a completed child’s day 52 record. The answers for those tasks describe how to judge the child’s own evidence. I checked the source descriptions of cards and sheets. I did not inspect rendered artwork, photocopies, classroom delivery, other item IDs or the rest of the course.
