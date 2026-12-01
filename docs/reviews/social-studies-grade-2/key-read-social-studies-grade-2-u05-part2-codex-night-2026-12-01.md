STATUS: EXPOSED
Run: social-studies-grade-2-u05-20261201-2
Course: social-studies-grade-2  Unit: 5

## Opened before reveal

In order, starting with the requested pack command. Run files below are in `_scratch/keyread/social-studies-grade-2-u05-20261201-2/`. Course page filenames below are in `courses/social-studies-grade-2/u05-4/`.

1. Read `packet.md`. It showed the 17 stems, then `cards-exits-68-71.md`, then the student portion of `d070.md`.
2. Viewed `cards-exits-68-71.md` with `--for s05-X68,s05-X68b,s05-X68c,s05-X69,s05-X69b,s05-X71,s05-X71b`.
3. Viewed `cards-day-68.md` with `--for none` while looking for the missing assessment cards. It showed a worked Catherine example.
4. Viewed `cards-day-69.md` with `--for none` for the same reason. It showed the worked pier, boat and poster example.
5. Read `answers.csv`, reopened it to fill the existing rows, then read it back to verify all 17 answers and methods. Reveal locked those responses.

**Answers visible before reveal.** For s05-E2, `packet.md:68` calls the story “Forced Case” twice in the question asking whether the move was chosen or forced. The name appears again at `packet.md:82`. For s05-X71b, `packet.md:54` and `packet.md:160` say the fountain has no water. The latter is `cards-exits-68-71.md:36`. A child can repeat those words without seeing water or a picture.

**Other cues encountered.** For s05-X68c, the worked example at `cards-day-68.md:26` explicitly says “Left out is not lied” about a different Catherine retelling. For s05-X69 and s05-X71, `cards-day-69.md:18` works out the two-witness count for a similar event. For s05-E21 and s05-E22, the reference to agreement “about the meeting” at `packet.md:117` suggested a guess for the shared detail. Lines 89 and 96 reuse the same two choices, so solving E21 also settles E22 by elimination.

## Item results

“My answer” preserves the certainty of the locked response. Where the source cards were held back, the last column identifies what could be verified only after reveal.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s05-X68 | Ribbons in their hair. | Ribbons in their hair. | PASS | Both texts say Catherine pictured children with ribbons. |
| s05-X68b | They did not wear uniforms. | The children did not wear uniforms. | PASS | Only the memory includes this detail. |
| s05-X68c | No. | No. | PASS | The shorter card keeps what Catherine pictured and drops the uniform detail. Comparing the two exit texts supports the answer. |
| s05-X69 | Two if counting people who heard it themselves. Three writers tell it. | Two. | FAIL | “How many tellers?” permits counting the copier. The first two writers report the bell, but neither says they heard it. |
| s05-X69b | The bell rang. I could ask someone who heard it. | The bell rang. Ask someone who heard it. | FAIL | The stem asks only which claim can be checked. The scoring steps also require saying how, although the positive sample stops after identifying the claim. |
| s05-X71 | Two watchers, or three accounts if the poster counts. | Two. | FAIL | Two people saw the contest. All three accounts tell about it. The question leaves the child to choose what to count. |
| s05-X71b | There is no water in the fountain. | The fountain has no water. | FAIL | The stem supplies the observation, and the card contains a description in place of the picture. |
| s05-E1 | Probably chosen. I could not check Antin A. | Chosen. | PASS | After reveal, Antin A says Father wanted a better life and sent for his family. This supports the intended choice. |
| s05-E2 | Forced, from the title. | Forced. | FAIL | The title, spoken prompt and answer-strip label give the classification before the child hears any evidence. |
| s05-E3 | My guess was Father. I could not point to a line. | “After three years, he sent for us.” | PASS | After reveal, Antin A names Father and says he sent for the family. A child can point to that sentence. |
| s05-E4 | I could not say why without the story. | “The family is not allowed to stay.” | FAIL | The preceding sentence, “Officials order a family to leave its home,” also answers why. The key and scoring step specify only the last sentence. |
| s05-E21 | My guess was Father met them in Boston. | Father met them in Boston. | PASS | After reveal, Antin A and B each expressly place the meeting in Boston. |
| s05-E22 | My guess was Mary felt excited, by elimination. | Mary felt excited. | FAIL | Antin A says “wild with joy” and B omits the feeling. A child who has answered E21 can select the other choice without checking what A alone says. |
| s05-E23 | I could not tell without B. | No. B copied A. | PASS | After reveal, B credits A as its only source. The teller repeats Mary's account. |
| s05-E24 | I could not tell without D. | Yes. The dock worker saw it. | PASS | Within the expressly invented note, the narrator says “I was on the dock and I saw a man hug his family.” This supports yes about how that narrator knows of the hug. |
| s05-E25 | I could not choose a pair without A, B and D. | A with D. | FAIL | D is invented and describes an unnamed family. It cannot independently confirm Mary's historical meeting. A child who notices both facts has no defensible pair to circle for that purpose. |
| s05-E26 | I could not count without A, B and C. | One. | FAIL | One firsthand teller is right. The positive scoring sample says “One teller wrote all three.” Mary wrote A and C. Curio Class wrote B using A. |

## Blocking faults

Locations identify the field or the words to replace. `items.csv` below means `data/plans/social-studies-grade-2/items.csv`.

1. **s05-E25, invented evidence for a historical meeting.** Keep the comparison as a clearly imagined situation. At `items.csv:614` (stem) and `packet-assessment.md:63` (E25 prompt), use “Imagine the dock worker in Antin D was there and saw Mary meet her father. In that made-up story, which pair has two people who saw the meeting? Circle Antin A with Antin B, or Antin A with Antin D.” At `blank-answer-strip.md:23`, use `| Two people saw it in the made-up story | A with B   A with D |`. At `items.csv:614` (answer) and `key-assessment.md:14` (E25 entry), use “A with D in the made-up story.”
2. **s05-E2, the card name answers the question.** At `packet-assessment.md:36`, use `## Card 6: The Family Card`. At `blank-answer-strip.md:17`, use `| Family Card | chosen   forced |`. At `items.csv:591` and in E2 at `packet-assessment.md:57`, use “On the Family Card, was the move chosen or forced? Circle one.” At `items.csv:593` and in E4 on the same packet line, use “Say or point to a line from the Family Card that shows why the family left.” In `d070.md:6`, `d070.md:23`, `d070.md:82` and `opener.md:32`, replace the card name “Forced Case” with “Family Card” so the teacher introduces it by the same neutral name.
3. **s05-X71b, the description substitutes for seeing the picture.** At `items.csv:589` (stem), use “Invented for practice. Look at the Fountain Card. The caption says it is the prettiest fountain in town. What can you tell about the water just by looking?” At `cards-exits-68-71.md:36`, use this production direction and supply the specified drawing before administering the item: “Draw a fountain with a clearly empty bowl and no stream or spray. Print only the drawing and this caption on the child's card: ‘The prettiest fountain in town.’” At `cards-exits-68-71.md:37`, replace the spoken question with “What can you tell about the water just by looking?”
4. **s05-E4, two valid lines.** At `items.csv:593` (answer) and `key-assessment.md:14` (E4 entry), use “Accept either line: ‘Officials order a family to leave its home’ or ‘The family is not allowed to stay.’” At `items.csv:593` (steps), use “says or points to either the order to leave or the words about being unable to stay.” Both appear at `packet-assessment.md:39`.
5. **s05-X69 and s05-X71, an unspecified count.** At `items.csv:586` (stem), use “Invented for practice. A writer on the dock hears a bell ring and writes about it. A writer on the ship hears the same bell and writes about it. A third writer copies the dock writer. How many writers heard the bell for themselves? Circle one, two or three.” Use those first two writer sentences at `cards-exits-68-71.md:23` and `:24` respectively. At line 26 use “How many writers heard the bell for themselves? Circle one, two or three.” At `items.csv:588` and `cards-exits-68-71.md:35`, replace “How many tellers?” with “How many people saw the sandcastle contest for themselves?”
6. **s05-X69b, an unasked scoring requirement.** At `items.csv:587` (steps), use “says the bell rang.” At `items.csv:587` (answer) and `key-exits-68-71.md:14` (X69b entry), use “The bell rang. Naming that statement earns credit. A child may also explain how to check it.” The current positive sample already models a complete answer to the spoken prompt.
7. **s05-E26, the positive sample misidentifies the author.** At `items.csv:615` (samples), use “One. Mary tells what she saw in A and C. B retells her story. | Three. I counted each card once.” At the same line (steps), use “says or circles one.” The student page offers the three choices, and `d070.md:47` directs children to circle.
8. **s05-E22, E21 settles the second question.** Keep the keyed feeling and give E22 a different shared detail as its other choice. At `items.csv:611` and in E22 at `packet-assessment.md:63`, use “Which detail does only Antin A tell? Circle one: Mary felt excited, or the family sailed on a ship.” At `blank-answer-strip.md:20`, use `| Only Antin A says | Mary felt excited   The family sailed on a ship |`. At `items.csv:611` (samples), use “Mary felt excited is circled. | The family sailed on a ship is circled.” Both cards describe sailing, so the new choice can be checked against each text.

## Small faults

- At `blank-answer-strip.md:21` and `:22`, “herself” and “himself” assign genders the credits do not establish. Use “Did the teller of B see the meeting?” and “In the made-up note, did the dock worker see the hug?”
- For E1, E2 and E21 through E25, the scoring steps say “points to” while the strip says “Circle one.” Use “circles or points to” before the keyed choice in `items.csv:590`, `:591` and `:610` through `:614` to reflect both ways children can respond.

## Held back

`courses/social-studies-grade-2/u05-4/packet-assessment.md` was the only page on the reveal's held-back list. A student actually holds it. Line 10 directs one copy of each card per child, and `d070.md:7` lists it for printing. Its lines 16 to 39 contain Antin A through D and the family story needed by E1 through E4 and E21 through E26. The literal matches for E3 and E4 are evidence the child is asked to point to. The source text was available in the classroom directions and unavailable during the blind solve.

## Not checked

The ten assessment items that use those cards could not be verified against their sources before reveal. Their source and scoring comparisons above were made after answers locked. This read covered the 17 assigned items. It did not check other item keys, original historical publications, rendered pages, finished artwork or classroom administration.

## How the read was kept blind, and lead triage (Claude, 2026-12-01)

Codex night runner v2 (queue line 35; line 34, the rest of the unit, was a denied run and waits for its re-run) ran keyread.py pack, view and reveal on the owner's checkout; course pages were opened only through `keyread.py view`. Passes recorded with `keyread.py accept` (owner's rule, DESK-ANSWERS 2026-12-01).

Real and fixed (6): E2 (the card's title, "Forced Case", gave the answer; now "Family Card" everywhere), E4 (the key now also accepts "Officials order a family to leave"), E26 (its good sample said one teller wrote all three, which is wrong), X69 and X71 ("how many tellers" could count the copier; now "knew it for themselves", the unit's taught phrase), X69b (steps asked how to check, which the question does not).
Judgment calls, accepted as read: X71b (the stem describes the picture the child sees), E22 (choosing by elimination still needs A's "wild with joy"), E25 (Antin D is a marked practice source; the item teaches what a second, independent teller adds. Worth a look when the unit is next revised: an invented note confirming a real meeting is a weak model).
