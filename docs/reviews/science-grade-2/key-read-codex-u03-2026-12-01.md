<!-- Added 2026-12-01 by the lead. Codex overnight blind key read (keyread.py pack, view and reveal on the owner's PC; run science-grade-2-u03-20261201-1). The reader's report follows the lead's calls unchanged. -->

# Science grade 2, unit 3: Codex blind key read

Reader: Codex, new to this unit. It saw only the packet and `keyread view` output before reveal. It marked E7 and E8
exposed: the day 37 packet gave their answers in a table laid out like the response grid. That is a fault a child
sees too, not a leak of teacher text.

## Lead calls

**To record with `keyread.py accept` (25):** X27, X28, X28b, X29, X30, X31a, X31b, X32, X33, X34, X34b, X38a to
X38h, E1 to E6. Each blind answer agrees with the key as it now stands, and none of these items' tasks changed. Where
only the key changed to agree with the reader, the read still counts (keyread.py: "A key that changed to agree with
the answer is fine").

**Real, fixed (key only):**

- **X27, X28, X28b, X29, X30, X35, X38a to X38h: the key scored a reason the card never asked for.** The touch or
  point now earns the card, and the reason is listened for, not scored. (Adding "tell why" to the stem breaks
  plan.py's one-ask rule.) X30 now scores the reading, 6 centimeters on strip L.
- **X31b:** the step "does not say the bars are the same" is gone; noting the equal climb and choosing by the dry tab
  is right.
- **X32:** the positive sample now names both the mat and the hat.
- **E4:** naming the property is no longer scored; the teacher asks if the rule is not plain.
- **E10:** "X cracked" alone no longer earns the evidence step for choosing Y or Z.

**Real, fixed (task changed), to re-read:**

- **X35:** the picture put the dry box above circle A while the words say the box was wet under A. Card A is now the
  wet one.
- **E7, E8:** the day 37 packet's table matched the response grid cell for cell, and E7's stem read the numbers out.
  The packet now gives three observation cards in mixed order, and the stems no longer list the results.
- **E15:** a dent test does not show that a rail resists bending. The key, packet key and answer chart now credit a
  bend test of the pole or a pole-shaped rail, or the link from a straight pole to a straight rail.
- **E9 to E14:** unchanged, but they print on the day 37 packet, which changed.

**Not real:**

- **X33:** "a shelf that stays level" with drops of 3 and 8 asks for the more level one; R is clear for grade 2.
- **X34, X34b:** "given what the press (slope) test showed" asks for the basis, so scoring the test result is fair.

Small faults (E5 "bath water", day 38 heading "color tells the bend", "matched water-entry tests", day 37 "read the
key") are left for the next edit of those pages.

Re-read: X35, E7 to E15 (`keyread.py pack science-grade-2 3 --changed`, plus `--ids` for E9 to E14).

## Reader's report

STATUS: EXPOSED  
Run: science-grade-2-u03-20261201-1  
Course: science-grade-2  Unit: 3

Opened before reveal, in order

1. Ran the requested `scripts/keyread.py pack` command with all 35 IDs.
2. Read `_scratch/keyread/science-grade-2-u03-20261201-1/packet.md`, including its embedded student page from `courses/science-grade-2/u03-2/d036.md`.
3. Viewed `u03-1/cards-exits-27-31.md` for s03-X27, X28, X28b, X29, X30, X31a and X31b.
4. Viewed `u03-2/cards-exits-32-35.md` for s03-X32, X33, X34, X34b and X35.
5. Viewed `u03-2/record-day36.md` for s03-E1 through E6.
6. Viewed `u03-2/picture-sort-day36.md` for s03-E1 through E6. It describes the unscored waiting-group cards.
7. Viewed `u03-3/packet-day37.md` for s03-E7 through E15.
8. Viewed `u03-3/framed-record-day37.md` for s03-E7 through E15. The view returned blank.
9. Viewed `u03-3/retry-cards-day38.md` for s03-X38a through X38h.
10. Viewed `u03-3/d037.md` for s03-E7 through E15.
11. Viewed `u03-2/d036.md` for s03-E1 through E6.
12. Read the blank `answers.csv` in the run folder. The fill command reread the template, wrote all 35 answers and methods, and reread the saved rows to verify them before reveal.

Each view used `scripts/keyread.py view` with the run name and the listed IDs. Course-page paths in this report are relative to `courses/science-grade-2/`. All abbreviated item IDs have the prefix `s03-`.

**Answers visible before reveal.** In the student handout `u03-3/packet-day37.md`, lines 19 and 20 showed the completed s03-E7 rows. Lines 21 through 24 showed the completed s03-E8 rows. The material headings are on line 17. After reveal, I confirmed that the blank response grid uses the same rows and columns in the same order. For E9 through E14, children still have to use those observations to choose a material or explain a choice.

| item | my answer | key | PASS or FAIL | why |
| --- | --- | --- | --- | --- |
| s03-X27 | Press both gently to see which gives more. | Press, with a reason. | FAIL | Pointing answers the prompt. The card key also requires words about color. |
| s03-X28 | Plan 1. Only the sheet changes. | Plan 1, with the light fixed. | FAIL | A child who touches Plan 1 has done everything asked. The key also looks for the control. |
| s03-X28b | Wax paper and tissue paper. Both let some light through. | Wax paper and tissue paper, with a reason from the test. | FAIL | The prompt ends after the two touches. The key also asks for evidence. |
| s03-X29 | No. Ice is frozen water. | No. Ice is solid water, or the same water flows at noon. | FAIL | A correct yes-or-no response can miss a separate, unasked explanation. |
| s03-X30 | 6 cm on L, measured from zero at the cup line. | L, water went into it, 6 cm. | FAIL | The question asks for a distance. The steps also require identifying the strip and describing water entering it. |
| s03-X31a | Two bars from zero, M and N, each four squares tall. | M and N both start at zero and reach 4. | PASS | The scale, labels and shared starting line determine both bars. |
| s03-X31b | M kept the tab dry. Equal climb in the strips cannot decide between the hats. | M kept the doll dry. A scoring step says the child must not say the bars are the same. | FAIL | The key can penalize a correct explanation of why the hat test decides. |
| s03-X32 | T for the mat because it took in water. V for the hat because the tab stayed dry. | T for the mat and V for the hat, with each job linked to its test. | FAIL | The key gives the correct pair, but its positive sample answers only the mat half. |
| s03-X33 | R bent less. Neither shelf stayed level. | R because its middle dropped less. | FAIL | Both middles dropped. A child who says neither meets the stated need is right. |
| s03-X34 | Tile. It had no dent after the press. | Tile, with press evidence. | FAIL | The card asks which cover. The classroom directions ask for evidence, but the standalone question does not. |
| s03-X34b | M. The block stayed put on M and slid on N. | M, with slope evidence. | FAIL | The card asks which lining. The extra evidence expected for credit is implicit in that wording. |
| s03-X35 | Switch to B, the sheet that kept the box dry. | B kept the box dry. A let it get wet. | FAIL | The spoken result and key agree, but the first picture is dry above the first choice, A. |
| s03-X38a | The right square. It did not dent. | The sample with no dent, with a reason. | FAIL | The requested touch can be correct without producing the extra explanation in the steps. |
| s03-X38b | No. The brown strips bend differently. | No, with the difference in bending. | FAIL | A child can correctly answer no and stop where the prompt stops. |
| s03-X38c | Yes. The same water froze. | Yes. The water changed from flowing to holding its shape. | FAIL | The yes-or-no question never asks for the change the child must describe. |
| s03-X38d | The first plan. The lamp stays put. | The fixed-lamp plan, with only the sample changing. | FAIL | Touching the plan answers the card. The steps also require a reason. |
| s03-X38e | P. The picture shows it curving while Q stays straight. | P, with the pictured bend as evidence. | FAIL | The picture resolves the choice. The prompt never asks the child to show which feature decided it. |
| s03-X38f | P. The doll stayed dry under P and got wet under Q. | P, supported by the hat test. | FAIL | A touch is all the card requests. The key also asks for hat-test evidence. |
| s03-X38g | The strip with the 4 cm wet mark. | The 4 cm strip, with water climbing into it. | FAIL | The child can touch the correct strip without giving the additional evidence required. |
| s03-X38h | The ledge that dropped 2 cm. It bent less. | The 2 cm strip, with the smaller drop as evidence. | FAIL | The touch identifies the stiffer ledge. The steps also require the comparison. |
| s03-E1 | Press each sample with the same blunt stick and the same gentle push. | One feasible test and one condition kept the same. | PASS | The plan names both the test and a control. |
| s03-E2 | Gently press each sample on the table with the same stick, as planned. | The teacher sees the planned test done gently and safely. | PASS | The teacher can observe the action directly. The blind response describes what to watch. |
| s03-E3 | Record the actual press result for the named sample. Leave untested boxes blank. | Record the inspected sample’s tested properties. Leave untested boxes blank. | PASS | Both the result and the blank boxes can be judged against what the child actually tested. |
| s03-E4 | Group all three by one observed property, for example dent or no dent. | Use one property for all three. A scoring step also asks the child to name it. | FAIL | A child can sort all three correctly without naming the rule. The stem asks only for the sort. |
| s03-E5 | Ice is solid because the cubes keep their shape. Bath water is liquid because it flows. | Solid ice keeps its shape. Liquid bath water flows to fit the tub. | PASS | The record gives evidence for both classifications. |
| s03-E6 | For example, point to two smooth samples and say both feel smooth. | Any property true of two identified samples. | PASS | The teacher can verify the pair. The answer chart also allows the inspected samples to vary. |
| s03-E7 | Water climb in cm, X 3, Y 0, Z 6. Middle drop in cm, X 1, Y 5, Z 3. | Water 3, 0, 6. Drop 1, 5, 3, in X, Y, Z order. | FAIL | The student source already places all six answers in the same row and column positions as the response grid. |
| s03-E8 | In press, feel, slope, curve order, X has no dent, rough, held, cracked. Y has dent, smooth, slipped, wrapped. Z has dent, rough, held, wrapped. | X has no dent, rough, held, cracked. Y has dent, smooth, slipped, wrapped. Z has dent, rough, held, wrapped. | FAIL | The student source gives all twelve cells in the same positions as the response grid. |
| s03-E9 | X. Its middle dropped only 1 cm. | X had the least drop, 1 cm. | PASS | One centimeter is less than both 3 and 5 under the same load. |
| s03-E10 | Y or Z. Both wrapped without cracking. | Y or Z. The steps also accept the observation that X cracked. | FAIL | X cracking rules out X. By itself it gives no evidence that the child’s chosen sheet or cloth wrapped. |
| s03-E11 | X. It did not dent. | X had no dent under the gentle press. | PASS | X alone met the job requirement. |
| s03-E12 | X or Z. Both held the block on the slope. | X or Z with evidence from the slope test. | PASS | Both choices work, and the key accepts either. |
| s03-E13 | Z. Water climbed 6 cm, the farthest. | Z, with 6 cm of climb. | PASS | The three climbs are 3, 0 and 6 cm. |
| s03-E14 | A ledge needs stiffness, so use X. A wrapper needs to bend around a curve, so use Y or Z. | X dropped least but cracked on the curve. Y or Z wrapped. | PASS | The choice changes with the property each job needs. |
| s03-E15 | Try the bamboo pole’s round tube shape in a model rail and see how much the model bends. | Test bamboo for bend or dent, or link its straight shape to the job. The clipboard chart only says to test bamboo. | FAIL | A dent test cannot establish how far a rail bends. The short teacher key can also exclude a sound shape-based design. |

## Blocking faults

1. **s03-E7 and s03-E8. The student gets a completed copy of the response grid.** On `u03-3/packet-day37.md:19-20`, E7 can be done by copying across twice. On lines 21 through 24, E8 can be done by copying across four more times. No one has to distinguish water climb from drop or touch from dent. The matching blank grid is on `u03-3/framed-record-day37.md:12`. Keep all the data for the later job choices. Replace the source table at `u03-3/packet-day37.md:17-24` with these three observation cards. Each card can be read aloud.

   - **Card X.** “The middle dropped 1 cm. The block stayed put on the slope. The card felt rough. Water climbed 3 cm. The card cracked when we wrapped it. The stick left no dent.”
   - **Sheet Y.** “Water climbed 0 cm. The sheet wrapped around the curve. The stick left a dent. The middle dropped 5 cm. The sheet felt smooth. The block slipped on the slope.”
   - **Cloth Z.** “The stick left a dent. The cloth felt rough. The middle dropped 3 cm. The cloth wrapped around the curve. The block stayed put on the slope. Water climbed 6 cm.”

   At `data/plans/science-grade-2/items.csv:102` (E7) and `u03-3/packet-day37.md:28`, use “Look at the three cards. For X, Y and Z, put how far the water climbed and how far the middle dropped in the matching boxes.” At `items.csv:103` (E8) and `u03-3/packet-day37.md:29`, use “For each material, find what happened in the press, touch, slope and wrap tests. Put each result in its box.” In `u03-3/answer-chart-day37.md:15`, replace the first records entry with “Water climb in cm, X 3, Y 0, Z 6. Middle drop in cm, X 1, Y 5, Z 3.” Replace “the numbers in the packet table” with “the water and drop observations on the three cards.”

2. **s03-X31b. A scoring step contradicts the keyed answer.** “The bars are the same, so I used the hat test. M stayed dry” gives the right choice and explains why that test decides. At `data/plans/science-grade-2/items.csv:82`, replace the step “does not say the bars are the same” with “Credits a child who mentions the equal bars and uses the dry tab under M to choose the hat. Equal bars alone do not decide which hat works.”

3. **s03-X35. A child following the picture can point to the opposite sheet.** At `u03-2/cards-exits-32-35.md:39`, replace the picture description with “Draw two labeled cards. On the left, sheet A covers a wet book box. Mark A as Pip’s first choice. On the right, sheet B covers a dry book box. Put circle A under card A and circle B under card B.” Both the item and the card also ask only what to change, although the scoring steps require a result. Replace the final question at `data/plans/science-grade-2/items.csv:87` and `u03-2/cards-exits-32-35.md:40` with “Which sheet should Pip use now? Tell or show what happened under it.”

4. **s03-E15. Dent resistance does not show that a rail resists bending.** The item key accepts a dent test, and the clipboard chart omits the valid answer about using the pole’s shape. A child who tests a model shaped like the pole has answered the design question, too. At `data/plans/science-grade-2/items.csv:110`, use this answer and the same criterion in the scoring steps. “People can put a load on a bamboo pole and see how much it bends. They can also use the pole’s shape in a model rail and test how much the model bends. Credit either idea, or a link between a pole that stays straight under a load and a rail that needs to stay straight.” Use the same text for Task 9 at `u03-3/key-packet-day37.md:13`. Replace the bamboo row at `u03-3/answer-chart-day37.md:23` with “Bamboo | Test how much the pole or a rail shaped like it bends, or link the straight pole to the job | The rail needs to stay straight under a load.”

5. **s03-X33. Neither strip stays level.** A 3 cm drop is smaller than an 8 cm drop, but both middles move down. At `data/plans/science-grade-2/items.csv:84` and `u03-2/cards-exits-32-35.md:22`, replace the last two sentences with “Pip wants the shelf that bends less under the block. Touch the strip to use. Show or tell how you know.” Replace the positive sample in that CSV row with “R. It dropped 3 centimeters, less than S.” At `u03-2/cards-exits-32-35.md:19`, use the heading “Day 33 exit card: a shelf that bends less.”

6. **s03-X27, X28, X28b, X29 and X30. The spoken question ends before the scored evidence is requested.** A child can answer exactly as directed and miss a scoring step. At the following lines, replace the final direction or question in both the CSV stem and the card with the quoted wording. Treat pointing to the relevant feature or demonstrating the same comparison as evidence.

   | item | data/plans/science-grade-2/items.csv line | u03-1/cards-exits-27-31.md line | replacement wording |
   | --- | --- | --- | --- |
   | s03-X27 | 76 | 16 | “Point to a test. Show or tell how it helps you find the softer one.” |
   | s03-X28 | 77 | 22 | “Touch the fair plan. Show or tell what stays the same and what changes.” |
   | s03-X28b | 78 | 27 | “Touch the two samples that go together. Show or tell what the light test showed.” |
   | s03-X29 | 79 | 34 | “Is Pip right? Say or point to yes or no. Tell or show what happened to the water.” |
   | s03-X30 | 80 | 40 | “Point to the strip that took in water. Show where the water stopped. How many centimeters did it climb from the cup line?” |

   Three short card keys also narrow what counts as a valid explanation. At `u03-1/cards-exits-27-31.md:17`, replace “Press, with the words that color tells only the color” with “Press. Credit showing how the softer sample gives more, or explaining why color cannot tell softness.” At line 29, replace “with the words that both let some light through” with “with a comparison showing that they let some light through or that foil blocked it.” At line 35, replace the first sentence with “No. Credit showing or saying that ice is solid water or that the same water flows at noon.”

7. **s03-X34 and X34b. The standalone cards ask for a choice, while the teacher checks the choice and its evidence.** The classroom directions supply a partner explanation. A reader using the card alone has no such instruction. At `data/plans/science-grade-2/items.csv:85` and `u03-2/cards-exits-32-35.md:28`, use “Which cover would you use? Point to or tell what the stick did to it.” At `items.csv:86` and `u03-2/cards-exits-32-35.md:34`, use “Which lining would you use? Point to or tell what the block did on it.”

8. **s03-X38a through X38h. Each retry asks for a choice, but its scoring steps also require a reason.** Day 38 permits marking or speaking and explicitly accepts pointing or drawing (`u03-3/d038.md:35,62`). A child can meet the printed request and still miss the recorded step. In each row below, keep the original choice question and append the quoted sentence to both the stem and the card’s spoken direction. In the corresponding scoring step, read “says” as “shows or tells.”

   | item | data/plans/science-grade-2/items.csv line | u03-3/retry-cards-day38.md line | exact sentence to add |
   | --- | --- | --- | --- |
   | s03-X38a | 88 | 16 | “Show or tell what the stick did that helped you choose.” |
   | s03-X38b | 89 | 22 | “Show or tell what each brown strip did.” |
   | s03-X38c | 90 | 28 | “Show or tell what changed as the water cooled.” |
   | s03-X38d | 91 | 34 | “Show or tell what changes and what stays the same.” |
   | s03-X38e | 92 | 40 | “Show or tell what you saw that helped you choose.” |
   | s03-X38f | 93 | 46 | “Show or tell what happened under the hat you chose.” |
   | s03-X38g | 94 | 52 | “Show or tell where the water went.” |
   | s03-X38h | 95 | 58 | “Show or tell how the two drops helped you choose.” |

9. **s03-X32. The positive sample stops after the mat choice.** The stem and scoring steps require the hat choice as well. At `data/plans/science-grade-2/items.csv:83`, replace the first sample with “T for the mat because water climbed 8 centimeters in it. V for the hat because it kept the tab dry. The mat needs to take water in. The hat needs to keep water off.”

10. **s03-E4. Naming the sorting rule is scored but never requested.** At `data/plans/science-grade-2/items.csv:99`, replace the stem with “Sort your three samples into two groups by one property. Tell or show which property you used.” Replace “names one property that can be seen, felt or tested” with “shows or tells which property was used to make the two groups.”

11. **s03-E10. The evidence must apply to the chosen wrapper.** “I picked Y because X cracked” tells us only about X. At `data/plans/science-grade-2/items.csv:105`, replace the second scoring step with “Points to, draws or says that the chosen material wrapped around the curve without cracking. The child may also point out that X cracked.”

## Small faults

- In `u03-2/record-day36.md`, the picture and response line say “bath water.” Use “ice cubes and bath water” in the s03-E5 stem at `data/plans/science-grade-2/items.csv:100` to make the spoken question equally clear.
- The heading “color tells the bend” at `u03-3/retry-cards-day38.md:19` reads like a claim. “Two brown strips” names what is pictured.
- “Matched water-entry tests” in `data/plans/science-grade-2/items.csv:93` can be read aloud as “We tested both strips the same way.” The hat-test sentence and the decision stay clear.
- `u03-3/packet-day37.md:11` tells children to read “the key.” The handout has no student legend, and the teacher has a separate packet key. Use “Read the directions aloud. Children use the labels, numbers and test results on the cards.”

Held back: None. The held-back list in `reveal.md` is empty. The day 37 framed answer sheet returned a blank view before reveal, although its source has a blank student response grid and the print list assigns one to each child.

Not checked: Other units, items outside the 35 requested, finished drawings or printed page layout, classroom delivery, and the properties of an actual day 36 tray. The day 36 performance answers describe what a teacher could observe. No child’s performance was scored.
