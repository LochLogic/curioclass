<!-- Added 2026-12-01 by the lead. Codex overnight blind key read (keyread.py pack, view and reveal on the owner's PC; run science-grade-2-u04-20261201-1). The reader's report follows the lead's calls unchanged. -->

# Science grade 2, unit 4: Codex blind key read

Reader: Codex, new to this unit. It saw only the packet and `keyread view` output before reveal. Its "exposed" list is
cues on pages a child also sees (picture descriptions, stems, a heading), not teacher text.

## Lead calls

**To record with `keyread.py accept` (20):** X39, X40b, X41, X42, X43, X44, X47a to X47d, E1 to E10. Each blind
answer agrees with the key as it now stands, and none of these items' tasks changed. X42, X43 and E5 had only their
keys changed to agree with the reader (keyread.py: "A key that changed to agree with the answer is fine").

**Real, fixed:**

- **X40a:** the card said "touch the piece under the flap", but nothing is drawn under the flap. The child now
  touches it on the bridge card, or names it. Re-read.
- **X42, X43:** the keys scored a reason the card did not ask for (X42), or both foods when one answers "how do you
  know" (X43). The touch, or the butter's return, now earns the card. Day 43 now puts both series on the wall, not
  only the corn.
- **E5, E11:** the student heading gives the sentence the key scored. The five matching lines now earn the item.
- **E20:** "the cold froze the slice" was marked wrong. The key now credits freezing, then soft after thawing.
- **E21:** naming one record of each kind is no longer required; the stem asks only what heating and cooling cause.
- **E22:** the record card said "There is no picture of it cooled", the stem repeated it, and the response frame read
  "I need to see". All three now leave the gap for the child to notice.

**Not real:**

- **X39, X47a, X47b:** the "giveaway" is the picture description (same five cars, same five pieces, the turtle
  layout). The child sees those pictures and still has to match the pieces.
- **X41:** the card has no printed yes and no targets, but the class points or says; the key is right.
- **X44, X47c, E13:** the shape changed while the state came back. Telling state from outline is what the unit
  teaches, so the "ambiguity" is the skill being checked.
- **E14, E16, E18, E19:** the cause items restate what the record shows. Reading the record is the evidence step
  for grade 2. The reader's answers matched.

Small faults (X43 "series", "my different whole", "Returned/Remained" headings) are left for the next edit.

Re-read: X40a, and E11 to E22 because day 46's student page and record card changed (`keyread.py pack
science-grade-2 4 --changed`, plus `--ids` for any not listed).

## Reader's report

STATUS: EXPOSED
Run: science-grade-2-u04-20261201-1
Course: science-grade-2  Unit: 4

Opened before reveal, in order

1. Executed the requested `python -X utf8 scripts/keyread.py pack` command with the 33 listed IDs. The pack listed zero automatically shown pages. The script was executed, and its source was never opened.
2. Read `_scratch/keyread/science-grade-2-u04-20261201-1/packet.md`.
3. `view courses/science-grade-2/u04-1/cards-exits-39-42.md --for s04-X39,s04-X40a,s04-X40b,s04-X41,s04-X42`
4. `view courses/science-grade-2/u04-2/cards-exits-43-44.md --for s04-X43,s04-X44`
5. `view courses/science-grade-2/u04-2/retry-cards-day47.md --for s04-X47a,s04-X47b,s04-X47c,s04-X47d`
6. `view courses/science-grade-2/u04-2/rocket-set-and-record-day45.md --for s04-E1,s04-E2,s04-E3,s04-E4,s04-E5,s04-E6`
7. `view courses/science-grade-2/u04-2/bus-set-and-record-day46.md --for s04-E7,s04-E8,s04-E9,s04-E10,s04-E11,s04-E12`
8. `view courses/science-grade-2/u04-2/argument-records-day46.md --for s04-E13,s04-E14,s04-E15,s04-E16,s04-E17,s04-E18,s04-E19,s04-E20,s04-E21,s04-E22`
9. `view courses/science-grade-2/u04-2/d045.md --for s04-E1,s04-E2,s04-E3,s04-E4,s04-E5,s04-E6` (student portion).
10. `view courses/science-grade-2/u04-2/d046.md --for s04-E7,s04-E8,s04-E9,s04-E10,s04-E11,s04-E12` (student portion, including Side 2).
11. Read the blank `_scratch/keyread/science-grade-2-u04-20261201-1/answers.csv`.
12. `view courses/science-grade-2/u04-2/d047.md --for s04-X47b` (student portion).
13. Filled `_scratch/keyread/science-grade-2-u04-20261201-1/answers.csv` and read it back to verify 33 distinct IDs, each with an answer and a method. Then ran reveal.

All views above used `python -X utf8 scripts/keyread.py view science-grade-2-u04-20261201-1` with the indicated page and IDs. Page line references below use the original source numbering. `packet.md` means the packet in this run. Course page paths beginning with `u04-` are relative to `courses/science-grade-2/`. Ledger references are to `data/plans/science-grade-2/items.csv`.

**Answers or parts of answers visible before reveal**

| Item | File and line | What the blind reader could already see |
|---|---|---|
| s04-X39 | `packet.md:11`, `u04-1/cards-exits-39-42.md:15` | Both descriptions say they are the same five cars. The intended evidence is the one-to-one shape match. |
| s04-X41 | `packet.md:32`, `u04-1/cards-exits-39-42.md:31` | The stem names the standing and drooping strips, one accepted part of the reason. The books' positions supply independent evidence for the decision. |
| s04-X42 | `packet.md:39`, `u04-1/cards-exits-39-42.md:37` | The first card is called liquid and the last liquid again. This cues the two endpoint choices. |
| s04-X43 | `packet.md:46`, `u04-2/cards-exits-43-44.md:16` | The butter is described as hard at first and as having cooled hard again, supplying the keyed butter reason. |
| s04-X44 | `packet.md:53`, `u04-2/cards-exits-43-44.md:22` | The glue is explicitly said to have cooled hard before Pip's claim about hardness is judged. |
| s04-X47a | `u04-2/retry-cards-day47.md:16` | The windmill inventory is given, followed by the statement that the turtle uses the same five pieces. |
| s04-E5 | `u04-2/d045.md:78` | The student heading gives the verbal conclusion about making something new with the same pieces. The five line matches are still the child's work. |
| s04-E11 | `u04-2/d046.md:83` | The same conclusion appears above the bus drawing and written response. |
| s04-E13, s04-E14 | `packet.md:172`, `u04-2/argument-records-day46.md:15` | The butter is described as solid again, and the text explicitly says the solid butter melted after heating. The latter supplies E14's whole answer. |
| s04-E15, s04-E16 | `packet.md:186`, `u04-2/argument-records-day46.md:16` | The observations support E15's classification. The sentence about heating soft dough into a firm cookie also answers E16 directly. |
| s04-E17, s04-E18 | `packet.md:200`, `u04-2/argument-records-day46.md:17` | The return to flowing is given as an observation for E17. The same text states the freezing effect that E18 asks for. |
| s04-E19, s04-E20 | `packet.md:214`, `u04-2/argument-records-day46.md:18` | The thawed slice is called “still soft,” supplying the scored final property for both items and implying softness at an unstated earlier time. |
| s04-E22 | `packet.md:235`, `u04-2/argument-records-day46.md:19`, `u04-2/d046.md:112` | The stem and card name the missing cooled picture. The response frame presumes more evidence is needed. |

The visible observations legitimately support comparisons such as E15 and E17. A separate cause question has a problem when the previous stem has already stated its entire answer. The teacher-key lines embedded in the exit-card and retry-card source files were absent from the blind views. I first saw those lines after reveal.

**Item results**

33 checked. 14 PASS and 19 FAIL. A matching blind answer can still reveal a problem with the question, its materials or its scoring.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s04-X39 | Match each of the five cars by shape. Only the line changed. | Same five shapes in a new arrangement, with nothing added. | FAIL | Repeating the premise can satisfy both scoring steps without identifying a match. |
| s04-X40a | The half-round piece d on the bridge. The gate shows a, b and c. | Touch d and show it belongs to the original four. | FAIL | A child following the pointing instruction literally can only touch the flap. The space beneath it is blank. |
| s04-X40b | The wide, flat plank covers the opening. | Choose the plank and connect its width or flatness to coverage. | PASS | Both the choice and its reason follow from the two shapes. |
| s04-X41 | No. The floppy strip droops and its books lean. The stiff strip holds its books upright. | No, with picture evidence about the strips or the books. | FAIL | The science agrees. The class is directed to point to yes or no, but the card specifies only two book pictures and supplies neither response target. |
| s04-X42 | First and last. The water is liquid in both. | Touch first and last and say that warming made the water liquid again. | FAIL | The stem asks only for two touches. A correct silent response misses the required spoken step. The middle and last cards also show the ice changing back to water. |
| s04-X43 | B. The cooled butter got hard again. The cooled corn stayed popped. | Point to B and explain the final condition of both foods. | FAIL | The day directs the teacher to display only the three corn cards. The stem also allows an explanation about butter alone. |
| s04-X44 | Pip is wrong. The glue got hard again even though its shape changed. | No. Hardness returned while the outline changed. | FAIL | The spoken stem says the glue cooled hard immediately before asking whether it went back to hard. |
| s04-X47a | Touch the four triangles and the rectangle in each object. | Touch the rectangle and all four triangles in both. | FAIL | The supplied card description names the whole inventory and says the turtle uses the same five pieces. |
| s04-X47b | If the rectangle forms the turtle's back, its broad, flat shape lets it cover the back. | Name a piece and connect shape or stiffness to its job, such as a flat shell. | FAIL | The example fits the key, but the supplied drawing description omits the placement that would let a child see that job. |
| s04-X47c | Ice only. The toast stayed brown. The chocolate result is unknown. | Touch only the ice block. Its solid state returned. | FAIL | The ice regained its solid state and lost its star shape. The prompt leaves the property open, then rejects a response based on shape. |
| s04-X47d | No. Touch the toast, which stayed brown after cooling. | No. Touch the toast. | PASS | The toast is a pictured counterexample. The hidden chocolate result can stay unknown. |
| s04-E1 | Accept a drawing with both rectangles, both triangles and the square in their actual rocket positions. | Draw all five pieces as the teacher set them. | PASS | The desk model supplies the reference. The teacher is directed to set it out before drawing. |
| s04-E2 | Lay the two rectangles, two triangles and square apart. | Separate all five pieces. | PASS | The teacher can observe the action and count five separate pieces. |
| s04-E3 | Make a house with two rectangular walls, two triangular roof pieces and a square door. | Make a visibly different object with exactly the five rocket pieces. | PASS | The house uses all five and gives them a recognizable arrangement. |
| s04-E4 | Draw the two walls side by side, the roof above them and the door in a wall. | Draw the new whole and show what moved or changed position. | PASS | The two drawings let the teacher compare the pieces' positions. |
| s04-E5 | Five lines. Every rocket piece has a place in the house. | Match all five and explain that the new object uses the same pieces. Either pairing of like pieces is valid. | FAIL | The matching still requires work. The student heading supplies the scored explanation above the writing space. |
| s04-E6 | A triangle's slanted side makes the roof slope. | Name a piece and give a shape or stiffness reason for its job. | PASS | The slanted side explains how the roof gets its shape. |
| s04-E7 | Accept a drawing with both rectangles, both circles and the square in their actual bus positions. | Draw all five pieces as the teacher set them. | PASS | The teacher sets a bus on the desk. Several starting layouts can be valid. |
| s04-E8 | Lay the two rectangles, two circles and square apart. | Separate all five pieces. | PASS | The teacher can see and count the five loose parts. |
| s04-E9 | Make a robot with a square head, circle eyes, a rectangular body and a rectangular stand. | Make a visibly different object with exactly the five bus pieces. | PASS | All five appear in a new, named object. |
| s04-E10 | Draw the two eyes on the head, the upright body below and the stand across the bottom. | Draw the new whole and show what changed. | PASS | The robot drawing locates all five pieces for comparison with the bus. |
| s04-E11 | Five lines show where every bus piece went in the robot. | Match all five and explain their reuse. Either pairing of like pieces is valid. | FAIL | The student heading gives the explanation the child is asked to finish. |
| s04-E12 | The stand's long, flat side gives the robot a wide base. | Name a piece and explain how shape or stiffness suits its job. | PASS | The rectangle's edge serves an identifiable purpose. |
| s04-E13 | Returned. The butter was solid again after cooling, in a new shape. | Returned because it became solid again. | FAIL | The outline also changed and stayed changed. The question never specifies which change to judge, and the scoring rejects the shape-based reading. |
| s04-E14 | Heat melted the solid butter so it flowed. | Heating changed solid butter into liquid. | FAIL | The preceding item and the record state this cause and result before the child answers. |
| s04-E15 | Remained. After cooling it was still a firm cookie, unlike the soft dough. | Remained, using the cooled cookie as evidence. | PASS | The first and last observations support the classification. |
| s04-E16 | Heat baked the soft dough into a firm cookie. | Heating changed the dough from soft to firm. | FAIL | The preceding item supplies the cause and result in the words needed for this point. |
| s04-E17 | Returned. The juice flowed before freezing and after warming. | Returned, using the warmed, flowing juice as evidence. | PASS | The child can justify the decision by comparing the two liquid observations. |
| s04-E18 | The cold froze the liquid juice into a solid block. | Cooling changed liquid juice into a solid. | FAIL | The preceding stem says the juice was cooled until it froze. Repeating that sentence earns the point. |
| s04-E19 | Remained. The slice started firm and ended soft and droopy after thawing. | Remained because the slice was soft after thawing. | FAIL | The freezing reversed when the slice thawed, while its firmness did not return. The stem leaves both readings open and describes the thawed slice as still soft without an earlier soft observation. |
| s04-E20 | The cold froze the slice. After thawing it was softer than before. | Cold changed the firm slice to soft and it stayed soft after thawing. | FAIL | The frozen picture establishes freezing. The record first shows softness after thawing. A child who says the cold froze the slice has answered the question. |
| s04-E21 | Some changes go back, like butter and juice. Others stay, like cookie and cucumber. | State both outcomes and give one matching example of each. | FAIL | A child can correctly say that heat melts butter and cold freezes juice. The stem does not request the comparison or the two examples required for credit. |
| s04-E22 | No. I need to see whether this butter becomes solid after cooling. | No, there must be a cooled observation for this sample. | FAIL | The stem names exactly the missing observation. The worksheet also leads the yes or no choice by requiring every child to finish an I need to see sentence. |

**Blocking faults**

1. **s04-E19 and s04-E20, cucumber timing and scoring.** A child can correctly notice that the slice froze, that it thawed, and that its firmness changed. Only the last observation concerns the lasting change being assessed. At `u04-2/argument-records-day46.md:18`, replace the cucumber record with “Cucumber. At first the slice holds its shape when lifted. After time in the freezer it is frozen. After it thaws, the slice droops when lifted.” At `items.csv:140`, replace the E19 stem with “Look at the first and last cucumber pictures. After the slice thawed, did it get its firmness back or did it stay changed? What shows you?” At `items.csv:141`, replace the E20 stem with “What happened to the slice in the freezer? How did it feel after it thawed?” Use this answer and sample: “It froze. After it thawed it was softer than it was at first.” Use this scoring step: “Says the slice froze and describes it as soft, bendy or droopy after thawing.” At `u04-2/key-argument-records-day46.md:15`, replace the cucumber cause clause with “the cucumber froze, and after thawing the slice was softer than it had been at first.”
2. **s04-X40a, the requested touch is impossible on the gate.** At `items.csv:112` and `u04-1/cards-exits-39-42.md:22`, use the spoken stem “Look at the bridge and the gate. One piece on the gate is covered. On the bridge picture, touch the piece you think is under the flap on the gate.” At `items.csv:112`, replace the scoring steps with “Identifies d by pointing to it on the bridge or saying its letter or shape.” The visible a, b and c make the identification sufficient.
3. **s04-X43, only the corn row is displayed and the comparison is underspecified.** At `u04-2/d043.md:47`, replace “Put the three corn cards on the wall.” with “Put both rows on the wall, with the three corn cards in row A and the three butter cards in row B.” At `items.csv:116` and `u04-2/cards-exits-43-44.md:17`, use “Look at both rows. Which food became like it was at first after it cooled? Tell what you see at the start and end of each row.” At `u04-2/cards-exits-43-44.md:16`, replace “the melted butter cooled hard again in a dish” with “the cooled butter holding its shape in a tilted dish.” Keep the same visible property in the first butter picture. This lets the child supply the comparison.
4. **s04-X47a and s04-X47b, the card tells the inventory and omits the turtle layout.** At `u04-2/retry-cards-day47.md:16`, replace the description with “Teacher preparation. Draw a windmill with four separate triangle blades and one rectangle as its stand. Beside it draw a turtle with that rectangle across its back and one of the four triangles at each leg. Keep every piece outline visible. Show children the two drawings only. Ask: Touch the pieces you can find in both pictures. Then point to one turtle piece. How does its shape or the stiff card help it do its job?” Use “Look at the windmill and the turtle. Touch the pieces you can find in both pictures.” as the stem at `items.csv:118`. The rectangle's role is then visible without a child guessing from the key.
5. **s04-E22, the missing observation and the yes or no decision are given away.** At `items.csv:143`, use “Look at the two pictures of this butter. Do they show whether this butter went back to how it was at first? How do you know? If you need another picture, tell which one.” At `u04-2/argument-records-day46.md:19`, use “Second butter. First picture: a piece of butter on a plate. Second picture: the warmed butter runs when the plate tips.” End the card there. At `u04-2/argument-records-day46.md:13`, replace the second sentence with “Read the pictures on each card from left to right.” At `u04-2/d046.md:112`, use “Butter two: Do the pictures tell you enough? Circle yes or no. Tell why. ____________________”
6. **s04-E13 and s04-E14, specify the change and leave the cause for the child.** Butter can become solid again while keeping a different outline. At `items.csv:134`, use “Look at the butter pictures. After it cooled, did the butter go back to being solid or did it keep flowing? Mark your choice and tell what shows it.” Keep the returned and remained choices on the sheet. At `u04-2/argument-records-day46.md:15`, use “Butter. Before warming: a stick that keeps its shape on a tilted plate. After warming: butter runs when the dish tips. After cooling: a low lump that keeps its shape when the dish tips.” These observations support E14 at `items.csv:135` without stating its causal answer in the preceding item.
7. **s04-E16 and s04-E18, earlier stems answer the next scored question.** At `items.csv:136`, replace the E15 stem with “Look at the cookie pictures. After the cookie cooled, did it go back to being soft dough or did it stay changed? Mark your choice and tell what shows it.” At `u04-2/argument-records-day46.md:16`, use “Cookie. Before baking: a spoon leaves a deep dent in the dough. After baking: the spoon makes only a tiny dent. After cooling: the same gentle press still makes only a tiny dent.” At `items.csv:138`, replace the E17 stem with “Look at the juice pictures. After the juice warmed up, was it like it was at first or did it stay changed? Mark your choice and tell what shows it.” At `u04-2/argument-records-day46.md:17`, use “Juice. At first: juice pours from a cup. After time in the freezer: one block holds the shape of the cup. After warming: juice pours from the cup.” The cause questions at `items.csv:137` and `items.csv:139` can then be asked as written.
8. **s04-X42, two different pairs answer the original question.** First and last show a matching state. Middle and last show the actual change back. At `items.csv:115` and `u04-1/cards-exits-39-42.md:38`, use “Touch the picture from before the water froze. Now touch the later picture where the water looks like it did at first.” At `items.csv:115`, use the scoring step “Touches the first and last cards, in either order. If asked to explain, the child may say or show that the water flows in both.” At `u04-1/cards-exits-39-42.md:39`, use “Teacher key: first and last. Both touches earn credit. For the spoken follow-up, accept a comparison of the water in the two cards.” This fits the class procedure in which only six children give a spoken follow-up.
9. **s04-X44, the prompt settles Pip's claim.** At `items.csv:117` and `u04-2/cards-exits-43-44.md:23`, use “Pip says the glue cannot be hard again because its shape changed. Do you agree? Use the first and last pictures to tell why.” At `u04-2/cards-exits-43-44.md:22`, use “First: a stick of glue keeps its shape on a tilted tray. Then: warmed glue runs down the tilted tray. Last: after cooling, a flat lump stays in place and keeps its shape when the tray tips. In the first and last pictures a grown-up presses gently with a craft stick and the glue keeps its shape. Put yes and no choices beneath the pictures.” The pressure observation lets a child infer hardness even when the outline changes.
10. **s04-E5 and s04-E11, the student heading supplies the scored sentence.** At `u04-2/d045.md:78` and `u04-2/d046.md:83`, use “My two drawings.” At `u04-2/d045.md:64`, replace the spoken frame “My rocket became a ___. I used the same pieces.” with “My rocket became a ___. My lines show ___.” The teacher can then credit the child's five matches and explanation, including either pairing of identical shapes.
11. **s04-E21, the key demands evidence the stem never requests.** At `items.csv:142`, use “Think about what happened when each thing was warmed or cooled and then someone tried to change it back. What happened in the end? Give two examples with different endings. Tell what happened in each.” At `u04-2/d046.md:110`, use “What happened in the end? ____________________ One example: ____________________ An example with a different ending: ____________________”
12. **s04-X47c, name the property the child should track.** At `items.csv:120` and in the first heating-and-cooling ask at `u04-2/retry-cards-day47.md:17`, use “For ice and chocolate, look at whether they are solid or runny. For bread, look at its color. Touch each card that shows it went back to how it was at first.” This preserves the missing evidence on the chocolate card and allows the child to see that the ice lost its star shape.
13. **s04-X39, credit observable matching.** At `items.csv:111` and `u04-1/cards-exits-39-42.md:16`, use “Look at the straight train and the curved train. How can you tell whether every car is still there? Show me or tell me.” At `items.csv:111`, replace the scoring steps with “Matches each car in the straight train to a car of the same shape in the curved train, by pointing or explaining.” This accepts a complete nonverbal match and rules out simply repeating the stem.
14. **s04-X41, give the class the response targets the lesson calls for.** At `u04-1/cards-exits-39-42.md:31`, append “Below the two bookend pictures, put two large choices labeled yes and no.” At `items.csv:114`, use “Look at the bookends and the books. Pip says both bookends hold up the books just as well. Is Pip right? Use something you see in the pictures to tell why.” This matches the directions to point at `u04-1/d041.md:55` and leaves the observation to the child.

**Small faults**

- In s04-X43, “row” is easier to point out than “series.” In the drawing records for E4 and E10, “my new object” is plainer than “my different whole.”
- On the day 46 sheet, the headings “Went back” and “Stayed changed” would fit the spoken grade 2 language better than “Returned” and “Remained.”

**Held back**

None. The held-back section of `reveal.md` lists no pages.

**Not checked**

I did not handle the physical pieces, observe a child, or inspect a printed or rendered packet. I evaluated the hands-on items from the teacher's observable criteria. After reveal, `u04-2/d045.md:17` and `u04-2/d046.md:17` confirmed that the teacher sets out the starting models. The student views describe several illustrations in words. I could check the described evidence, but could not verify the finished art, flap placement, or whether the print layout hides embedded teacher-key lines at `u04-1/cards-exits-39-42.md:17,23,27,33,39`, `u04-2/cards-exits-43-44.md:18,24`, and `u04-2/retry-cards-day47.md:18`. Other units, items outside the 33 requested, and classroom outcomes were outside this read.
