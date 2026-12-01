STATUS: EXPOSED
Run: social-studies-grade-2-u04-20261201-1
Course: social-studies-grade-2  Unit: 4

Opened before reveal, in order:

1. Ran the requested pack command for the 12 listed items.
2. Read `_scratch/keyread/social-studies-grade-2-u04-20261201-1/packet.md`.
3. Viewed `courses/social-studies-grade-2/u04-1/cards-exits-48-51.md` using `view` with `--for s04-X48,s04-X48b,s04-X48d,s04-X49,s04-X49b,s04-X50,s04-X50b,s04-X50c,s04-X51,s04-X51b,s04-X51c`. The Europe question was self-contained.
4. Read `_scratch/keyread/social-studies-grade-2-u04-20261201-1/answers.csv` to inspect its columns, then reopened it to fill all 12 answers and methods. Revealed after the last row was filled.

Exposure before reveal:

- **s04-X48b and s04-X48d.** In `courses/social-studies-grade-2/u04-1/cards-exits-48-51.md`, line 16 names the countries and borders and says twice that a dashed line is a border. This is the drawing description. A child should be able to get those answers by looking at the map and reading its legend.
- **s04-X51.** In the same file, line 33 describes the planned picture with the words ?a person twisting rope,? which also appear in the sentence to circle. Lines 33 and 34 explicitly name both crafts in the captions, as the comparison requires. The packet also names the rope and broom in the item stems on lines 74 and 81.
- **s04-X51b.** `_scratch/keyread/social-studies-grade-2-u04-20261201-1/packet.md`, line 81, says ?no date is printed.? The exit sheet gives the same answer outside the caption on line 34 and in the spoken question on line 36.
- **s04-X51c, partial.** The exit sheet, line 33, supplies the one-person observation required by the scoring steps. The reader still has to decide whether one person supports a claim about everyone.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s04-X48 | I would box Nigeria, but there is no map here to mark. | Box the area marked Nigeria. | FAIL | The map is explicitly undrawn. There is no labeled area to box. |
| s04-X48b | The countries and the borders between them. | The borders or countries, including Nigeria and its neighbors. | FAIL | My answer fits the key. The drawing notes supply it, and the two maps the child is told to compare are missing. |
| s04-X48c | A continent. | A continent. | PASS | Europe is a continent. The spoken question stands on its own. |
| s04-X48d | The dashed line. There is no drawn line here to point to. | Point to the dashed line in the key. | FAIL | I could name the symbol from the prose. The scored action requires a printed legend. |
| s04-X49 | Vandor. | Vandor. | PASS | The printed name can be circled. Its description gives land inside a border, a leader and laws. |
| s04-X49b | A government that makes laws for the people who live there. | Land with borders, or a government with laws for everyone. | PASS | The key accepts the distinction between a country's laws and a club's rules for its members. |
| s04-X50 | Country Sael. | Country Sael. | FAIL | Sael is the intended choice by elimination. A younger sister taking office tells us who succeeded the leader. She could also have won a vote. |
| s04-X50b | The prime minister. | The prime minister. | PASS | The road-planning clue identifies who does the governing in this example. |
| s04-X50c | People can see where they are walking at night. | People can see and stay safe at night. | PASS | Seeing where to walk is a concrete benefit and matches the accepted sample. |
| s04-X51 | Circle ?The picture shows a person twisting rope.? Tarn: rope-making. Kelda: broom-making. | The person-twisting-rope sentence. Tarn: rope-making. Kelda: broom-making. | FAIL | The captions support the craft answers. The reader has only a description against which to check the sentence. |
| s04-X51b | No date given. | The card does not say. | FAIL | My answer means the same thing as the key. The spoken prompt supplies it before the child checks the caption. |
| s04-X51c | No. It shows one person making rope. | No, it shows one person. | FAIL | ?No? fully answers ?say whether.? The scoring steps also require an observation, and the picture is missing. |

Blocking faults:

In the fixes below, **exit sheet** means `courses/social-studies-grade-2/u04-1/cards-exits-48-51.md`. **Item rows** means `data/plans/social-studies-grade-2/items.csv`. Image references are proposed replacements and require the actual printable artwork.

1. **s04-X48, s04-X48b, s04-X48d.** Exit sheet, lines 14 to 16. Supply the two maps at the same extent. Label Nigeria inside its boundary on the political map, distinguish the neighboring countries in grayscale, and draw a dashed sample labeled ?border? in its legend. Label the Niger River on the physical map. Preserve the source credit and the treatment of disputed edges specified on line 14. Replace the three lines of production prose on the student sheet with these exact lines:

   ```markdown
   Maps by Curio Class, 2026. Map data from Natural Earth, public domain.
   ![Part of West Africa, land and water](nigeria-crop-physical.svg)
   ![Part of West Africa, countries](nigeria-crop-political.svg)
   ```

2. **s04-X50.** Exit sheet, line 27. Give the rule that picks Sael's leader. Replace the picture-description paragraph with these three choices, each on its own line so the child can circle a name:

   ```text
   Country Brae: People mark a paper to pick a leader. The person with the most marks gets the job.
   Country Sael: A family rule says the leader's younger sister gets the job next.
   Country Tor: People put slips with names into a box. The person whose name is on the most slips gets the job.
   ```

3. **s04-X51 and s04-X51c.** Exit sheet, lines 33 and 34. Supply the two drawings. The Tarn drawing should show one person twisting strands into rope. The Kelda drawing should show a person holding a broom beside a doorway. Replace the drawing directions and trailing date hint with these exact picture and caption lines:

   ```markdown
   ![One person twists strands together in a workshop.](tarn-rope.svg)
   Tarn rope-making. The picture shows a person twisting rope. Rope-making is the finest craft. Made by Curio Class, 2026, invented for practice.

   ![A person holds a broom beside a doorway.](kelda-broom.svg)
   Kelda broom-making. Made by Curio Class, invented for practice.
   ```

4. **s04-X51b.** Item rows, line 436. Replace the stem with ?Heard from the day 51 six, one at a time. Look at the Kelda caption. What should we write in the date box?? On exit sheet line 36, replace the first quoted question with ?Look at the Kelda caption. What should we write in the date box?? Use the Kelda caption from fix 3 so the child can inspect it independently.

5. **s04-X51c.** Item rows, line 437. Replace the stem with ?Heard from three of the day 51 six. Does the picture show that everyone in Tarn makes rope? Tell what you see that helped you decide.? On exit sheet line 36, replace the second quoted question with ?Does the picture show that everyone in Tarn makes rope? Tell what you see that helped you decide.? With the picture from fix 3, both scored parts are now requested and observable.

Small faults: For s04-X48b, the wrong-answer example in the reveal describes circling a dashed line. This item asks for a sentence ending. Use ?the river? as the wrong completion. For s04-X49, exit sheet line 22 runs all three choices together. Put each named choice on its own line to give the child room to circle it.

Held back: None. The reveal lists no held-back pages.

Not checked: Other items, lessons, printed or built pages, and classroom delivery. Picture and map findings describe what the blind exit-sheet view supplied.

## How the read was kept blind, and lead triage (Claude, 2026-12-01)

Codex night runner v2 (queue line 32; line 33, the rest of the unit, was a denied run and waits for its re-run) ran keyread.py pack, view and reveal on the owner's checkout; course pages were opened only through `keyread.py view`. Passes recorded with `keyread.py accept` (owner's rule, DESK-ANSWERS 2026-12-01).

Real and fixed (3): X50 (Sael's sister could have won a vote; the card now says the job passed to her with no vote), X51b (the spoken ask said "no date is printed", the whole answer), X51c (steps asked for more than "say whether").
Judgment calls, accepted as read: X48, X48b, X48d, X51 (the map and pictures are drawing specs a text reader cannot see; the printed card has them).
