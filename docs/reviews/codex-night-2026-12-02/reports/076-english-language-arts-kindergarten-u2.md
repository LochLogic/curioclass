STATUS: EXPOSED
Run: english-language-arts-kindergarten-u02-20261201-1
Course: english-language-arts-kindergarten  Unit: 2

All 10 answers and methods were locked before reveal. Three items pass and seven fail. The day 57 source reference listed the four events in order, and the teacher's card directions identified the extra picture.

## Opened before reveal

1. Ran `python -X utf8 scripts/keyread.py pack english-language-arts-kindergarten 2 --ids s02-X54v2,s02-X55a,s02-X55b,s02-X56a,s02-X56b,s02-X56c,s02-X56d,s02-X57v2,s02-X58a,s02-X58b`. The pack showed zero pages automatically.
2. Read `_scratch/keyread/english-language-arts-kindergarten-u02-20261201-1/packet.md`.
3. Ran `python -X utf8 scripts/keyread.py view english-language-arts-kindergarten-u02-20261201-1 courses/english-language-arts-kindergarten/texts/gk-u2-02.md --for s02-X54v2,s02-X57v2`.
4. Ran `python -X utf8 scripts/keyread.py view english-language-arts-kindergarten-u02-20261201-1 courses/english-language-arts-kindergarten/u02-6/cards-exits-54-58.md --for s02-X54v2,s02-X55a,s02-X55b,s02-X56a,s02-X56b,s02-X56c,s02-X56d,s02-X57v2,s02-X58a,s02-X58b`.
5. Read the blank `answers.csv` in the run folder, filled it, then reopened it to verify all ten IDs and both fields on every row.

## Exposure before reveal

| Items | File and line | What the reader saw |
|---|---|---|
| s02-X54v2 | Run folder, `packet.md:14` | The source reference singles out the blanket and toy duck before the reader chooses the cards. The child hears the story and sees its picture. |
| s02-X57v2 | Run folder, `packet.md:65` | The source reference lists the cloud, drop, hurry home and Tomas wet and sad in the keyed order. |
| s02-X57v2 | `courses/english-language-arts-kindergarten/u02-6/cards-exits-54-58.md:19` | The teacher's picture list labels the indoor picnic “the extra.” The child receives mixed pictures and hears only the ask. |
| s02-X54v2, s02-X55a, s02-X55b, s02-X56a, s02-X56b, s02-X56c, s02-X56d, s02-X57v2, s02-X58a, s02-X58b | `courses/english-language-arts-kindergarten/u02-6/cards-exits-54-58.md:3` | The view included the teacher's preparation and administration notes about making pictures, printing footers, and when to show the cards. The individual delivery directions appear on lines 7, 11, 15, 19 and 23 for days 54 through 58 respectively. |

## Item results

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s02-X54v2 | Tomas and Grandma Rosa go in “who,” the living room blanket in “where,” and Tomas setting down the duck in “what happens.” Three cards remain. | Those same three placements. | FAIL | “Put each card in its box” tells the child to place all six. Following that instruction puts three cards where the key rejects them. |
| s02-X55a | The calm lake. | The calm lake. | FAIL | A child who says “the calm lake” or points to it has answered the spoken question. The scoring steps require a mark. |
| s02-X55b | Nell drew the waves after the wind blew across the lake. | A complete sentence with a detail, such as “Wind makes little waves on the lake.” | FAIL | My sentence qualifies. “Nell drew” also answers the spoken prompt in a full sentence. The scoring steps call for asking for more detail, but the script ends before that prompt. |
| s02-X56a | I circle “The puddle is big.” It starts with a capital T. | “The strip with the capital P: The puddle is big.” | FAIL | The example selects the correct strip, but neither strip has a capital P. |
| s02-X56b | I circle “Soon I run.” | The strip with the capital I. | PASS | The strips differ at the pronoun, and the second one prints it correctly. |
| s02-X56c | I circle ?. I say “period, question mark, exclamation mark.” | Circle ? and name all three marks. | FAIL | “Circle the question mark” gives away one name immediately before the six children must name the marks. The scoring steps also omit naming the question mark. |
| s02-X56d | A seal naps on a rock. | A seal naps on the rock. | PASS | “On a rock” supplies the pictured place and preserves the whole sentence. The scoring steps allow that wording. |
| s02-X57v2 | A gray cloud covered the sun. A drop hit Tomas's nose. They hurried home with the wagon. Tomas was wet and sad. I leave out the indoor picnic. | The same four events in order, with the picnic left out and the words “first,” “then” and “last.” | FAIL | My retelling gives every event in order. The prompt never asks for those three words or tells the child how to select four of the five pictures. |
| s02-X58a | Hail is ice that falls from clouds. My drawing shows pieces of ice falling from a cloud. | Name hail, tell one fact, show it in the drawing, and speak loudly enough for the partner. | FAIL | The fact and drawing agree. The child is asked to tell one fact and show the drawing. “It falls when it gets too heavy” does both with the matching picture, yet can lose the topic point. The prompt also omits the partner whose ability to hear is scored separately. |
| s02-X58b | I mark the two-panel picture of Pia hanging the fallen coat back up. | The coat hung on the peg a second time. | PASS | Only that picture shows the action happening again. |

## Blocking faults

The item row locations below refer to `data/plans/english-language-arts-kindergarten/items.csv`. The card locations refer to `courses/english-language-arts-kindergarten/u02-6/cards-exits-54-58.md`.

1. **s02-X56a, items.csv line 161, answer field.** Replace the answer with “The strip that starts with a capital T is ‘The puddle is big.’”
2. **s02-X54v2, items.csv line 158 and cards-exits-54-58.md line 7.** Replace the child's direction in both places with “Look at the page we just read. Pick one card that shows who was at the picnic, one that shows where they ate, and one that shows what Tomas did. Put one card in each box. Leave the other three beside your map.” In the item stem, add the follow-up already used on the card sheet, “Ask the day's six children, ‘Which words told you?’”
3. **s02-X57v2, items.csv line 165 and cards-exits-54-58.md line 19.** Replace the child's direction in both places with “Choose the four pictures that go with the pages we just read. Leave the other picture to the side. Put your four pictures in order. Tell what happened using the words first, then, and last.”
4. **s02-X56c, items.csv line 163 and cards-exits-54-58.md line 15.** Replace the directions for item c in both places with “Show the three mark cards. Before anyone circles a mark, ask each of the day's six children privately, ‘What is this mark called?’ Point to each mark in turn. Then ask every child, ‘Circle the question mark.’” At items.csv line 163, replace the scoring steps with “Circles the question mark. For the day's six, record the name given for each mark: period, question mark, exclamation mark. Record the support used (shown, shown with help, not yet seen).”
5. **s02-X55b, items.csv line 160 and cards-exits-54-58.md line 11.** Replace the direction for item b in both places with “Ask each of the day's six children, ‘Tell me what happened in a sentence.’ If the sentence has no detail yet, ask, ‘Can you say your sentence again and tell me a little more about what happened?’” This gives a child who starts with “Nell drew” the opportunity specified in the scoring steps.
6. **s02-X55a, items.csv line 159, scoring steps.** Replace the two steps about marking pictures with “Identifies the calm lake by saying which picture it is, pointing to it, or marking it.” Keep the existing step for recording support.
7. **s02-X58a, items.csv line 166 and cards-exits-54-58.md line 23.** Replace the child's direction in both places with “Show your drawing to your partner. Tell your partner the name of the thing you drew and one fact about it from the card. Use a voice your partner can hear.”

## Small faults

None beyond the wording covered in the blocking faults.

## Refused by keyread

None. Both requested views opened.

## Held back

None. The reveal listed no held-back pages.

## Not checked

I checked the printed directions for the pictures and strips. I did not inspect physical classroom copies, observe a child's drawing, or hear a child speak to a partner. The review covers only the ten listed items.
