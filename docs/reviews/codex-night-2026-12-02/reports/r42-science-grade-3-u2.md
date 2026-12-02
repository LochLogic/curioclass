STATUS: DONE
Run: science-grade-3-u02-20261201-3
Course: science-grade-3  Unit: 2

## Opened before reveal

1. Ran `python -X utf8 scripts/keyread.py pack science-grade-3 2 --ids s02-X17b,s02-X18,s02-X28b,s02-X29,s02-X30,s02-X33,s02-E4,s02-E5,s02-E6`.
2. Read `_scratch/keyread/science-grade-3-u02-20261201-3/packet.md`, including the student portion of `courses/science-grade-3/u02-3/d032.md` embedded in it.
3. Viewed `courses/science-grade-3/u02-1/cards-exits-17-22.md` for `s02-X17b,s02-X18`.
4. Viewed `courses/science-grade-3/u02-2/cards-exits-23-28.md` for `s02-X28b`.
5. Viewed `courses/science-grade-3/u02-3/cards-exits-29-33.md` for `s02-X29,s02-X30,s02-X33`.
6. Viewed `courses/science-grade-3/u02-3/cards-car-case.md` for `s02-E4,s02-E5,s02-E6`.
7. Viewed `courses/science-grade-3/u02-3/car-statement-sheet.md` for `s02-E4,s02-E5,s02-E6`.
8. Viewed `courses/science-grade-3/u02-1/d017.md` for `s02-X17b`.
9. Viewed `courses/science-grade-3/u02-1/d018.md` for `s02-X18`.
10. Viewed `courses/science-grade-3/u02-2/d028.md` for `s02-X28b`.
11. Viewed `courses/science-grade-3/u02-3/d029.md` for `s02-X29`.
12. Viewed `courses/science-grade-3/u02-3/d030.md` for `s02-X30`.
13. Viewed `courses/science-grade-3/u02-3/d033.md` for `s02-X33`.
14. Read `_scratch/keyread/science-grade-3-u02-20261201-3/answers.csv`, filled it, and read it back to verify all nine answer and method pairs before reveal.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s02-X17b | The bolt slid toward the magnet while a space remained. The magnet can pull it without touching. | Infer a pull across a gap and support it with the bolt's motion toward the magnet. | PASS | The picture supplies an observation. The child explains what it shows about the pull. |
| s02-X18 | Swap equal-length strings. Keep the nut, magnet, facing end and starting gap fixed. Compare how far the nut leans on the ruler. | Change string kind, keep the nut, magnet and gap the same, and watch the lean. | PASS | Moving the magnet as well would change two things. Holding its position fixed makes the comparison fair. |
| s02-X28b | Six minutes exceeds five. Cost fits because 1 + 1 + 3 = 5 tokens. | Time is over by one minute. Either a correct supply check or a correct cost check earns the other part. | PASS | The card prices each supply at one token and gives a five-token budget. |
| s02-X29 | Both first moved across a 1 cm gap. The rubbed pen lifted salt. The magnet lifted a steel pin. | Both pull without touching. Accept what moved, the kind of pull, or rubbing as the difference. | FAIL | The stem gives “from 1 cm” twice and asks what was alike about the space. “Both were 1 cm” fully answers that question by matching numbers. See `items.csv:120` and `cards-exits-29-33.md:15`. |
| s02-X30 | Count the magnets and look for tape. Load six brushes and watch whether all six stay upright until the morning ends. | Check for two magnets and tape. Check that six brushes stay upright all morning. | FAIL | The stem supplies the entire performance check. Children also hear Card 2 call the condition a “materials limit only.” See `items.csv:122`, `cards-exits-29-33.md:19` and the read-aloud direction in `d030.md:56`. |
| s02-X33 | The child needs the tram to stop at the line. Watch whether it reaches the line and stays there without hitting the block. Lee's supplies fit, 4 minutes fits within 5, and 3 tokens fits the budget. Pat spends 4, one too many. | Two observable checks on the stop. Lee meets all three limits. Pat exceeds the budget despite a successful stop. | FAIL | Part (c) gives “The tram stops at the line,” one of the two trial checks scored in part (a) of the same ticket. Both cost decisions are sound. See `items.csv:125`. |
| s02-E4 | Red facing red pushes the cars apart across a gap. Each car's arrow points away from the other. From 4 cm the cars moved farther apart in one second than from 8 cm. With steel they rolled together. With foil they stayed still. | One point for the magnets, washer trial and two outward arrows. One for like ends, a push across the gap and a weaker push farther apart. | PASS | The equal-time trials support the gap comparison, and the washer trial supports the change in direction. |
| s02-E5 | The player needs the cars to stop before they bump. Check that they stop on their own and measure whether at least 4 cm remains. For the next turn, watch whether the free hand can put both cars back at their starting places. | One point for the need, one for two observable criteria and one for checking that the player can get the cars apart one-handed. | FAIL | The sheet asks about getting the cars ready. A child could check whether the free hand can line both cars up in the guide. The scoring step requires getting them apart specifically. See `car-statement-sheet.md:30` and `items.csv:130`. |
| s02-E6 | The supplies are allowed, including 3 magnets out of 4. Nine minutes fits within ten. The parts cost 3 + 2 + 2 = 7 tokens, one over six. | One point each for checking supplies, time and cost. | PASS | The card and statement sheet give all three comparisons. The six-token budget rules out Lee's plan. |

## Blocking faults

1. **s02-X29.** In `data/plans/science-grade-3/items.csv:120`, replace the stem with “This picture is invented for practice. Use Card 1. What do the two trials show about when a pull can start? Use one detail from each trial to explain. Give one difference between the trials.” In `courses/science-grade-3/u02-3/cards-exits-29-33.md:15`, replace the Card 1 sentence with “Card 1: A rubbed pen lifts salt grains from 1 cm away. A magnet lifts a steel pin from 2 cm away.” With different gaps, matching a repeated number cannot answer the question. Both observations still support the key.
2. **s02-X30.** In `data/plans/science-grade-3/items.csv:122`, replace the stem with “This picture is invented for practice. Use the art room card. What could you check by looking at the empty rack? Describe a test you would run with brushes. Tell what you would do and what you would count as a success.” This asks the child to use the stated need to plan a test. In `courses/science-grade-3/u02-3/cards-exits-29-33.md:19`, replace “Card 2: a statement with a materials limit only.” with “Card 2: ‘You may use up to two magnets and one strip of tape.’” The teacher can now read all three cards aloud as directed without naming the category for the child.
3. **s02-X33.** In `data/plans/science-grade-3/items.csv:125`, replace part (c) of the stem with “(c) Pat uses two magnets, the card and the tape. Pat's tram passes both of your trial checks. Does Pat's plan meet the whole problem? Say why.” This supplies the outcome needed to judge Pat's plan while leaving the child to devise both checks.
4. **s02-E5.** The statement sheet in `courses/science-grade-3/u02-3/car-statement-sheet.md:30` asks how the player gets the cars ready. In `data/plans/science-grade-3/items.csv:130`, replace the third scoring step with “(1 point) gives an observable check that the player can get both cars ready for the next turn with one hand while the other hand holds the track steady”. In the answer field, replace the sentence beginning “One check is changed” with “One check shows how to tell whether the player can get the cars ready using the free hand, for example by moving both cars back to their starting places or lining them up in the guide.”

## Small faults

In `data/plans/science-grade-3/items.csv:129`, “steel alone is only pulled” is broader than the recorded observation. Use “In the washer trial, the magnet pulled the steel washer toward it.” The scoring steps already ask for the washer trial.

## Refused by keyread

None.

## Held back

None. The reveal listed no held-back pages.

## Not checked

Items outside the nine requested, finished print layouts, and actual classroom responses. Sibling item placeholders on the lesson pages were not expanded during the blind read.
