STATUS: EXPOSED

Run: social-studies-grade-2-u06-20261201-3
Course: social-studies-grade-2  Unit: 6

All 12 blind answers were locked before reveal. The packet and several views included directions intended for the teacher. The table judges the items separately from that exposure.

## Opened before reveal

The run folder was `_scratch/keyread/social-studies-grade-2-u06-20261201-3/`. Course paths below are relative to `courses/social-studies-grade-2/`. The following is the order of access.

1. Ran `python -X utf8 scripts/keyread.py pack social-studies-grade-2 6 --ids s06-X75,s06-X77b,s06-X78b,s06-X78c,s06-X79,s06-E1,s06-E2,s06-E3,s06-E4,s06-E6,s06-E7,s06-E20`.
2. Read the run's `packet.md`. Its embedded pages were `u06-2/cards-exits-76-78.md`, then the student excerpt of `u06-3/d080.md`.
3. Viewed `u06-2/cards-exits-76-78.md --for s06-X77b,s06-X78b,s06-X78c`.
4. Viewed `u06-1/blank-interview-sheet.md --for s06-X75,s06-E1,s06-E2,s06-E3,s06-E4,s06-E6`.
5. Viewed `u06-2/blank-dated-strip.md --for s06-E7`.
6. Viewed `u06-3/packet-assessment.md --for s06-E1,s06-E2,s06-E3,s06-E4,s06-E6,s06-E7,s06-E20`.
7. Viewed `u06-3/cards-exits-79-81.md --for s06-X79`.
8. Viewed `u06-1/d075.md --for s06-X75`.
9. Viewed `u06-1/blank-four-box-card.md --for s06-X75,s06-E1,s06-E2,s06-E3,s06-E4`.
10. Viewed `u06-1/cards-fact-day-75.md --for s06-X75,s06-E1,s06-E2,s06-E3,s06-E4,s06-E6`.
11. Viewed `u06-2/cards-strip-events-day-76.md --for s06-E7`.
12. Viewed `u06-3/d079.md --for s06-E7`.
13. Viewed `u06-1/cards-tellers-73-74.md --for s06-E1,s06-E2,s06-E3,s06-E4,s06-E6,s06-E7`.
14. Read the run's `answers.csv`, filled it, then read it back to verify all 12 answers and methods. Next command was reveal.

## Item comparison

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s06-X75 | I ask the one question for my topic, for example, “Where did you live before you came here?” | One question about the teller's move that matches the assigned topic. | FAIL | The wrong-answer list can reject a valid where question or charge one child for a partner's choice. |
| s06-X77b | The cook remembered the story and told her new neighbors. | The story traveled with the cook, who remembered or told it. | FAIL | The stem gives the answer away by saying she told it. The paper card also says she moved by bus, so “on the bus with the cook” answers the literal travel question. |
| s06-X78b | The families keep the old orchard open for everyone. | They keep the old orchard open to all. | FAIL | The spoken card asks what the families “added.” It establishes that they keep an existing orchard open. A child can reasonably say they did not add an orchard. |
| s06-X78c | Now people can go to a night market for food. | Eddyford got a night market. | FAIL | The spoken question repeats “the family that came this year.” The rest of the matching sentence gives the whole answer away, even to a child who cannot explain what is different for anyone in town. |
| s06-X79 | The neighbors changed because the Orsas taught them a new song. | The family, the street, or both, with a matching detail. | PASS | The claim identifies who changed and what they learned. The scoring steps accept the neighbors alone. |
| s06-E1 | Point to my teller's starting-place entry or the mark for passed or unknown. | A line in the teller's words about where, or passed or unknown. | FAIL | A faithful drawing of the place meets the interview directions. The key requires a line in words. |
| s06-E2 | Point to my teller's travel entry or the mark for passed or unknown. | A line in the teller's words about how, or passed or unknown. | FAIL | A drawing of the bus the teller described would record the answer faithfully. |
| s06-E3 | Point to my teller's reason or the mark for passed or unknown. | A line in the teller's words about why, or passed or unknown. | FAIL | A drawing or a faithful short note such as “near sister” can show the reason. The teacher models that short note. |
| s06-E4 | Point to my teller's arrival-time entry or the mark for passed or unknown. | A line in the teller's words about when, or passed or unknown. | FAIL | A recorded year, drawing, or accepted pass mark can be sufficient. The stem directs the child to a line or a written word. |
| s06-E6 | Point to the question I recorded after hearing the teller's answer. | A question about something the teller said. | FAIL | The stem requires the child's own writing. The round also collects oral evidence, and the wrong-answer list treats missing writing as proof the child never asked. |
| s06-E7 | Point to both events, then the earlier one. With the 2012 tree and 2014 crosswalk, I point to the tree. | Point to the earlier date, with the child's event placed by date. | FAIL | The table has five dated event cards. A child's own event is optional. “Your event” and “the other event” need not identify a pair on the assigned strip. |
| s06-E20 | The place changed Mary's family more. M says her mother learned English while helping customers. | Either direction or “cannot measure which,” with a detail from M or P. | FAIL | My M answer meets the key. The prompt offers only two choices, although the key accepts a third. A child choosing P gets a caption and a production note where the photograph should be. |

## Blocking faults

The two ledger paths below are `data/plans/social-studies-grade-2/items.csv` and `data/plans/social-studies-grade-2/wrongs.csv`. Quoted replacements apply to the named field or passage.

1. **s06-E1, s06-E2, s06-E3, s06-E4.** The day 75 note box explicitly allows writing or drawing (`u06-1/cards-exits-72-75.md:36`). The class also uses P for a pass and a dash for no answer (`u06-1/d074.md:32`). At `items.csv:733`, `:734`, `:735`, and `:736`, respectively, replace the stem and answer with the following wording. For all four, replace the steps with “Identifies the entry for this topic. The child's words, drawing, number, or marked choice accurately records what the teller said, passed on, or left unknown.” Credit the child's marked choice. The words printed on every blank sheet do not establish what this teller said.

   | line | replacement stem | replacement answer |
   |---|---|---|
   | 733 | Show where you recorded the place your teller moved from. If the teller passed or you do not know, show the mark you made for that. | A faithful note or drawing of the starting place, or the child's mark for passed or unknown. |
   | 734 | Show where you recorded how your teller got here. If the teller passed or you do not know, show the mark you made for that. | A faithful note or drawing of how the teller traveled, or the child's mark for passed or unknown. |
   | 735 | Show where you recorded why your teller moved. If the teller passed or you do not know, show the mark you made for that. | A faithful note or drawing of the reason the teller gave, or the child's mark for passed or unknown. |
   | 736 | Show where you recorded when your teller came. If the teller passed or you do not know, show the mark you made for that. | A faithful note, number, or drawing of the time the teller gave, or the child's mark for passed or unknown. |

   At `wrongs.csv:656`, `:658`, `:660`, and `:662`, replace each “No line ... and nothing written” example with “The answer box is empty, with no note, drawing, number, or choice marked.”

2. **s06-X75.** Each speaker is assigned one topic (`u06-1/d075.md:27`). For a child assigned where, “Where are you from?” can be on topic. At `items.csv:716`, replace the incorrect sample with “I was asked to find out when. I asked, ‘How did you get here?’” At `wrongs.csv:624`, use shown “Assigned when, the child asks how the teller traveled” and note “The question asks about a different topic.” At `wrongs.csv:625`, use shown “Assigned why, the child repeats a partner's question about when” and note “The child's question misses the assigned topic.” The interview frames at `u06-1/blank-interview-sheet.md:16-19` also supply complete accepted questions. To check independent asking while preserving the frames for practice, insert before the questioning directions at `u06-1/d075.md:27`: “For this turn, show only each child's topic. Keep the question frames covered until the child has asked.”

3. **s06-X77b.** `u06-2/cards-exits-76-78.md:21-23` gives away “she told it” and also supplies the bus answer. Use a fresh oral case for this item. At line 22 and in the stem at `items.csv:724`, use “Invented for practice. A potter moves to a new town. His storybook stays behind. At his new home, how could he share a story he knew in his old town?” Replace the ledger answer and the corresponding day 77 spoken key at `u06-2/key-exits-76-78.md:14` with “He could tell a story he remembers. Accept another way to share it from memory, such as acting it out.” For the ledger steps use “Shows how a person can carry and share a story from memory.” For the samples use “He remembers the story and tells it to a friend. | He must go back for the book.” At `wrongs.csv:638-639`, use “He must go back for the book” and “Everyone in his new town already knows his story” as the respective wrong examples.

4. **s06-X78b and s06-X78c.** The repeated family labels and complete conclusions are on `u06-2/cards-exits-76-78.md:27-28`. The spoken prompts are at lines 32-33. Keep the same two contributions and give children something to infer. Replace card 1 at line 27 with “The family that moved here this spring set up food stands in the square. Now neighbors can buy supper there after dark.” Replace card 2 at line 28 with “The families who grew up here still look after the old fruit trees. They open the orchard gate each morning so anyone can come in.” Replace spoken 1 at line 32 and the stem at `items.csv:727` with “What do the families who grew up in Eddyford help everyone keep using?” Replace spoken 2 at line 33 and the stem at `items.csv:728` with “Think about the town square before and after the family moved. What changed for the neighbors?” At `items.csv:728` and in the day 78 spoken key at `u06-2/key-exits-76-78.md:14`, use “People can buy food in the square after dark. Accept that the town has a night market.” At `items.csv:727` and in the same teacher key, use “Everyone can still use the old orchard.”

5. **s06-E6.** `u06-1/d075.md:27` assigns four children topic questions and two children follow-ups. Teacher observations and the revised record both count (`u06-1/record.md:13`). Replace the stem at `items.csv:738` with “Show or say your follow-up question. What did the teller say that made you ask it?” Use the answer “A spoken, written, or dictated question about something the teller said.” Replace the second wrong example and its note at `wrongs.csv:665` with “The teller says she moved to be near her sister. The child asks, ‘What is your favorite ice cream?’” and “The new question does not ask about a detail in the answer.” At `u06-3/d079.md:36`, after the interview-record revision instruction, add “For each child, use the follow-up you heard or the one on the revised record. If neither is available, let the child hear a teller's answer and ask a follow-up before you score it.”

6. **s06-E7.** `u06-2/d076.md:36` assigns five dated cards. `u06-2/cards-strip-events-day-76.md:10` makes adding a teller's arrival year optional. At `items.csv:739`, replace the stem with “Choose two cards on your strip that show different years. Point to both. Which event happened first?” Replace the answer with “The child identifies the two chosen events and points to the one with the earlier year.” At `u06-3/d079.md:36`, add “During strip revision, have each child mark the two cards they chose and circle the one that happened first.” That leaves individual evidence for the teacher who scores the revised work.

7. **s06-E20.** `items.csv:752` allows “cannot measure which” only in the key. `u06-3/packet-assessment.md:20-21` gives the caption but leaves the picture and its description pending. At line 21 replace the production placeholder with “Insert the school photograph here. If the picture is unavailable, print its caption as Source P: ‘Public school children in Chelsea, Massachusetts.’ Read the caption aloud and accept an answer about what it leaves unknown.” Replace the item stem with “Think about Mary's family and their new town. Did the family change more, did the town change more, or is it hard to tell? Tell what you think. Name M or P and give one detail that helped you decide.” Replace the scoring step “gives a line it shows” with “gives a word or detail from M, from P's caption, or from the photograph when shown.” A child using the caption can identify the school setting and explain why that alone does not show who changed more.

## Small faults

At `u06-2/cards-exits-76-78.md:27`, “a night market for foods” is awkward aloud. “A night market where people buy food” also works if editing just that phrase.

## Exposure before reveal

- **s06-X77b, s06-X78b, s06-X78c.** The first exposure was `packet.md:99`, reproduced from `u06-2/cards-exits-76-78.md:10`. It specifies which responses are judged, the rotation, and the teacher's timing. The same directions appeared in view 3.
- **s06-X75, s06-E1, s06-E2, s06-E3, s06-E4, s06-E6.** `u06-1/blank-interview-sheet.md:12,25,27` included printing, read-aloud, layout, and lesson-use directions. `u06-1/blank-four-box-card.md:18` gave the teacher's model and display schedule. `u06-1/cards-fact-day-75.md:12-19` displayed the “Answers” column for the waiting group's separate matching exercise. `u06-1/cards-tellers-73-74.md:10,20,29` included staging and teacher error labels. The actual interview responses still depended on the teller.
- **s06-E7.** `u06-2/blank-dated-strip.md:10,20` included print and use instructions. `u06-2/cards-strip-events-day-76.md:10,17` included the teacher's model-only gate card and its placement. The rule at `u06-2/blank-dated-strip.md:18` is explicitly printed for children. It gives a comparison method and leaves the child to select the earlier of two actual dates.
- **s06-X79.** `u06-3/cards-exits-79-81.md:10` exposed the teacher's judging and rotation directions.
- **s06-E1, s06-E2, s06-E3, s06-E4, s06-E6, s06-E7, s06-E20.** The assessment-packet view showed the administration and production note at `u06-3/packet-assessment.md:10`. For E20 specifically, lines 20-21 also showed the teacher's limits on interpreting P and the pending image-description instruction. The detached scoring block first appeared after reveal.

## Refused by keyread

None. Every requested view returned a page.

## Held back

`u06-1/cards-exits-72-75.md` was the sole held-back page. Yes, children receive the day-specific pieces. Lines 21-24 contain the day 73 question choices and lines 28-31 the day 74 teller and note choices. For day 75, the child hears the topic question at line 35 and holds the note box at line 36. The combined four-day master and its administration directions stay with the teacher.

## Not checked

No completed child's interview, actual oral exchange, or revised individual strip was available. The pointing answers therefore describe what would count, and the E7 pair is an example. I checked the supplied text and caption for E20. The actual photograph, final printed layout, classroom delivery, and items outside the 12 assigned were not assessed.
