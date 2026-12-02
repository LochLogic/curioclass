STATUS: EXPOSED
Run: social-studies-grade-2-u06-20261201-1
Course: social-studies-grade-2  Unit: 6

19 items checked. 12 PASS, 7 FAIL. The day 76 student card printed the witness answer immediately after the question.

## Opened before reveal

In order, after packing the 19 specified IDs. `run/` means `_scratch/keyread/social-studies-grade-2-u06-20261201-1/`. Course-page paths below are relative to `courses/social-studies-grade-2/`. The day 75 views were requested for s06-X75, s06-X75b and s06-X75c.

1. `run/packet.md`, including the embedded `u06-2/cards-exits-76-78.md`.
2. `view u06-1/cards-fact-day-75.md`, day 75 items.
3. `view u06-1/blank-four-box-card.md`, day 75 items.
4. `view u06-1/blank-interview-sheet.md`, day 75 items.
5. `view u06-1/d075.md`, day 75 items. The view showed the student page with two item placeholders.
6. `view u06-2/cards-exits-76-78.md`, for s06-X76, s06-X76b, s06-X76c, s06-X76d, s06-X77, s06-X77b, s06-X77c, s06-X78, s06-X78b and s06-X78c.
7. `view u06-1/cards-tellers-73-74.md`, day 75 items. I used the model train reply as a conditional example.
8. `run/answers.csv`, read and then filled for all 19 items. Reveal locked all 19 answers and methods.

**Exposure.** For s06-X76d, `run/packet.md:155` printed “Key: one, Lio.” The same text appeared in the view of `u06-2/cards-exits-76-78.md:17`. For s06-X78, the unique card label gave away the token location in `run/packet.md:123` and `u06-2/cards-exits-76-78.md:29,31`.

**Interview examples visible before reveal.** `u06-1/blank-interview-sheet.md:16` supplies a usable “where” frame for s06-X73b. Lines 16 to 19 supply frames for all four s06-X75 topics. `u06-1/cards-tellers-73-74.md:27` models “Could you explain that part?”, which the keys accept for s06-X74b and s06-X75b. These are reusable questions. For s06-X75c, line 17 supplied the train reply I used in my example. The child's actual note depends on the live teller.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s06-X72 | The song. | The song. | PASS | A child can hold the stew or tile. The song is something the child hears. |
| s06-X72b | One family could sing. The other could cook a special meal. | Any difference in how they keep the holiday. | PASS | Both families can keep the same holiday in the ways described. |
| s06-X73 | “What year did you come to this town?” | The question about the year. | PASS | Only this choice asks when. |
| s06-X73b | “Ms. Dale, what town did you live in before you moved here?” | A question about where she lived before. | PASS | This asks for her earlier home. |
| s06-X74 | He came by bus for a job. | The first note, bus and job. | PASS | The other notes add a factory or change the bus to a train. |
| s06-X74b | “What job did you come here to do?” | A follow-up about the job. | PASS | The job is a detail Mr. Quill actually mentioned. |
| s06-X75 | For “how,” I would ask, “How did you travel to this town?” | Ask about the assigned topic. The scoring steps also require the group to cover all four. | FAIL | A child can ask the assigned question correctly even when a partner repeats or skips a topic. |
| s06-X75b | If the teller said “I came by train,” I would ask, “What do you remember about the train ride?” | Ask about something the teller just said. “Thank you” alone is scored wrong. | FAIL | The train question qualifies. If the teller passes, thanking them and moving on is also appropriate. |
| s06-X75c | For that reply, “by train.” If the teller passes, “passed.” If how is never mentioned, “unknown.” | Record what was said, or mark passed or unknown as appropriate. | PASS | Each entry preserves what the listener actually knows. |
| s06-X76 | Put the skate park in “I do not know when.” | The unknown box. | PASS | Neither year dates the skate park. |
| s06-X76b | The clock card first. | The clock first. | PASS | 2017 comes before 2021. |
| s06-X76c | It cannot tell me who won the first pie contest. | Anything the memory does not say. The wrong-answer list rejects a question as a way of naming a limit. | FAIL | “Who won the pie contest?” identifies exactly the same missing fact. |
| s06-X76d | We know Lio saw it. We cannot tell whether anyone else did. | One, Lio. | FAIL | The card prints the answer. The account names one witness and leaves the total number of witnesses open. |
| s06-X77 | The folktale she told aloud. | The folktale. | PASS | The other three choices are all in the bag. |
| s06-X77b | The cook remembered the story, brought it with her and told her new neighbors. | The story moved with the cook, who remembered and told it. | FAIL | “With the cook on the bus” also answers how it got to town. The scoring step requires telling, which happened after arrival. |
| s06-X77c | People can teach each other both. The cook told the story, and the neighbor showed the cook what to do. | Both can be shared or passed on. | PASS | Both examples show one person sharing something with another. |
| s06-X78 | Card 3. People can take Seneca language classes. | Put the token on Card 3. | FAIL | Only Card 3 names the Seneca Nation. Matching its name earns full credit without identifying anything the Nation does today. |
| s06-X78b | The families keep the old orchard open so everyone can go there. | They keep the old orchard open to all. | FAIL | “What ... added” suggests the families introduced something. The card establishes that they keep an existing place open. |
| s06-X78c | People can now go to a night market for food. | Eddyford got a night market. | PASS | Card 1 says the family started it. |

## Blocking faults

CSV references below are in `data/plans/social-studies-grade-2/`. Each replacement identifies the phrase or field to change.

1. **s06-X76d, the answer prints on the child card and the question asks for an unknowable total.** At `u06-2/cards-exits-76-78.md:17`, replace the entire text after `**Ask:**` with “How many people does the story say saw the banner fall?” Use that same final question in `items.csv:722`. Replace the answer field with “One. The story says Lio saw it.” Replace the steps with “Says one. Naming Lio is optional.” In `u06-2/key-exits-76-78.md:14`, insert after the three day 76 answers, “For the banner, one person is named as seeing it: Lio.” This puts the answer on the teacher sheet.

2. **s06-X75, one child's score depends on other children.** In `items.csv:716`, replace the steps with “Asks the teller about the child's assigned topic of the move.” Replace the samples with “Assigned how: How did you get here? | Assigned when: How did you get here?” In `wrongs.csv:624`, replace the wrong answer with “My topic is when. Where did you live before?” and the explanation with “Asks where instead of the assigned when question.” At `wrongs.csv:625`, use “My topic is how. Why did you come here?” and “Asks why instead of the assigned how question.” A child assigned “where” can earn credit by asking just that question.

3. **s06-X75b, a teller can pass.** The interview sheet offers a pass at `u06-1/blank-interview-sheet.md:12`. In `u06-1/cards-exits-72-75.md:35` and `items.csv:717`, replace the follow-up prompt with “If the teller shares a detail, ask one more question about it. If the teller passes, thank them and move on.” In the answer and steps at `items.csv:717` and the day 75 follow-up entry at `u06-1/key-exits-72-75.md:14`, use “After a detail, accept a question about it. After a pass, wait for another turn to hear the child's follow-up.” At `wrongs.csv:627`, replace the wrong answer with “The teller said, ‘I came by train.’ The child said only, ‘Thank you.’” The teacher can then distinguish a missed opportunity from a turn with no detail to ask about.

4. **s06-X78, the unique label solves the item.** At `u06-2/cards-exits-76-78.md:31` and in the last sentence of `items.csv:726`, replace the direction with “On Card 3, put your token on the words that tell what the Seneca Nation helps people do now.” At `u06-2/cards-exits-76-78.md:29` and in the Card 3 passage at `items.csv:726`, use two short sentences for the history and a separate line for the current work: “The Seneca Nation has its own government. Its constitution, the written rules for its government, dates to 1848.” Then: “People can take classes to learn the Seneca language.” Keep the credit with the card. In the answer and steps at `items.csv:726` and the day 78 paper entry in `u06-2/key-exits-76-78.md:14`, use “Token on the words about taking classes to learn the Seneca language.” Replace the samples with “Token on the sentence about classes. | Token on the sentence about 1848.” A mark only on the card number would no longer earn credit.

5. **s06-X76c, the wrong-answer list rejects a valid way to speak.** At `wrongs.csv:633`, replace “What is your favorite color?” with “It cannot tell us what year the pie contest began.” Replace the explanation with “The memory gives that year, 2023.” At `items.csv:721`, replace the steps with “Names something this memory leaves out. Accept a statement or an unanswered question.” A child who asks about the teller's favorite color or the contest winner has identified information the memory leaves out.

6. **s06-X77b, traveling and sharing happen at different times.** At `u06-2/cards-exits-76-78.md:22` and in the stem at `items.csv:724`, replace the full spoken prompt with “Look at the cook’s card. At the library, how did the new neighbors learn the folktale?” In the answer and steps at `items.csv:724` and the day 77 spoken answer at `u06-2/key-exits-76-78.md:14`, use “They heard the cook tell it. Accept any wording that says she shared the story by telling it.” The question now asks about the event used for scoring.

7. **s06-X78b, the question asks about an addition that the card never reports.** At `u06-2/cards-exits-76-78.md:32` and in the stem at `items.csv:727`, use “Look at Card 2. How do these families help people in Eddyford?” Replace the steps at `items.csv:727` with “Says the families keep the orchard open for everyone.” This accepts the contribution shown without implying that these families started the orchard.

## Small faults

- At `u06-1/cards-exits-72-75.md:17` and `items.csv:711`, “celebrate the same holiday” and “celebrate it differently” are more familiar spoken phrases than “keep the same holiday” and “keep it differently.”
- At `u06-2/cards-exits-76-78.md:27` and in Card 1 at `items.csv:726`, change “started a night market for foods” to “started a night market where people can buy food.”

## Held back

`u06-1/cards-exits-72-75.md` is a student-facing set of exit cards. Children circle one of the three questions at lines 22 to 23 (s06-X73) and one of the three notes at lines 29 to 30 (s06-X74). Each correct choice appears alongside its distractors with no mark identifying it. The file was held back in full. It also contains the day 72 token task and the day 75 note-box directions.

## Not checked

The live interview, any child's actual words or work, finished illustrations, and the layout of printed cards. The two exit-card files describe the art as planned. The real-world source attribution on Card 3 and items outside the 19 requested IDs were outside this read.
