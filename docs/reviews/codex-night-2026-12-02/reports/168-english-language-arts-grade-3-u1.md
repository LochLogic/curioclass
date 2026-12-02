STATUS: EXPOSED
Run: english-language-arts-grade-3-u01-20261201-4
Course: english-language-arts-grade-3  Unit: 1

## Opened before reveal

The run folder was `_scratch/keyread/english-language-arts-grade-3-u01-20261201-4/`. Course paths below are relative to `courses/english-language-arts-grade-3/`.

1. Ran `python -X utf8 scripts/keyread.py pack english-language-arts-grade-3 1 --ids s01-A71,s01-X39b,s01-X39c,s01-A72`.
2. Opened `packet.md` in the run folder. Its embedded pages, in order, were `u01-8/cards-exits-35-39.md`, `u01-8/d036.md` and `u01-8/d038.md`.
3. Used `keyread view` on `u01-8/bookmark-strip-day-38.md` for s01-A71, s01-X39b and s01-A72.
4. Viewed `texts/g3-u1-05.md` for s01-X39c.
5. Viewed `u01-7/plan-frame-day-30.md` for s01-A71, s01-X39b and s01-A72.
6. Viewed `texts/g3-u1-mod2.md` for s01-A72.
7. Viewed `u01-8/d037.md` for s01-A71 and s01-X39b.
8. Opened `answers.csv` in the run folder, filled the four rows, and reread it to verify that every row had an answer and a method. Then ran reveal.

## Exposure before reveal

- **s01-X39b and s01-X39c.** In `packet.md` lines 51, 58 and 59, the exit-card page gave the teacher printing and timing directions, the location of the answers, “Hear six children” and “One child at a time, one minute each.” The source is `u01-8/cards-exits-35-39.md` lines 10, 17 and 18. The children hear the prompts. The directions about whom to hear and for how long belong to the adult.
- **s01-A71, s01-A72 and s01-X39b.** Two views used for these items included preparation directions. `u01-7/plan-frame-day-30.md` line 10 tells the adult how to distribute the sheets and present the model. `u01-8/bookmark-strip-day-38.md` line 10 specifies the paper dimensions for each child. The strip's top, middle and bottom labels are legitimate student directions and leave the wording of the bookmark to the child.
- **s01-X39c.** The article view also printed an art-production note at `texts/g3-u1-05.md` line 37, including “Map for this article (art to make)” and “Not part of the word count.” The blind responses were locked before any scoring key was opened.

## Item results

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s01-A71 | Get ready to read. Put your book in your backpack tonight so you can find it in the morning. Tomorrow you will be ready to read. | Up to 40 words from the revised contract, with a strategy, one step, its reason and a closing sentence a younger reader can follow. | PASS | The 26-word front has all four parts. The strip tells the writer where each part goes. The individual plan and contract determine which wording fits. |
| s01-X39b | At first I only wrote “get ready.” On my bookmark I said to put your book in your backpack tonight. | Name a real change in meaning and say what it did for the meaning. | FAIL | I named the exact change the partner was asked to hear. The scoring steps also require me to explain its effect. A child can answer the whole spoken question and still miss that step. |
| s01-X39c | In the Chalan Beel region of Bangladesh, few roads reach the villages. Boats are the best way to travel all year. A group called Shidhulai Swanirvar Sangstha began in 1998 and sends boats to villages. Some of its boats are library boats. | Read all 42 words independently and pause at the end marks. | FAIL | The endpoints and count are correct, with 1998 as one printed word. Requiring every word without help makes an English fluency judgment depend on the pronunciation of a three-word organization name. The exit-card master gives the endpoints but omits the passage the child needs to read. |
| s01-A72 | I changed “get ready” to “put your book in your backpack tonight” because my reader wrote, “What should I do to get ready?” | Revise the plan in response to an actual written note. The revision must change the meaning. | FAIL | My example meets the intended criterion. A child who fixes a misspelling in response to a written spelling note also follows the prompt, yet the scoring step requires a change in meaning. The preparation directions do not ensure each child gets a note about meaning. |

## Blocking faults

1. **s01-X39c, independent reading.** `texts/g3-u1-05.md` line 27 contains the name “Shidhulai Swanirvar Sangstha.” A child can read the surrounding sentences fluently and still need a pronunciation for the name. Keep the full article. In `u01-8/cards-exits-35-39.md` line 18, replace the whole entry with the following teacher direction and printable child card. The adapted passage has 42 words and four complete sentences.

   > **Day 39, spoken (s01-X39c).** Give the child the card below. Say, “Read these forty-two words aloud on your own. Pause at the end of each sentence.” Listen to one child at a time.
   >
   > A library boat brings books to a village. People can borrow books, read for pleasure and look up facts. The boat has a flat bottom so it can cross shallow rivers. Panels on its roof use sunlight to make electricity for lights.

   At `data/plans/english-language-arts-grade-3/items.csv` line 259, use the same spoken prompt for `stem` and replace `text_ref` with “the 42-word day 39 card adapted from the Bangladesh section of Books on the Move, read one on one”. In `u01-8/d039.md` line 55, replace “reads one page aloud” with “reads the forty-two-word library boat card aloud on their own” so the family uses the same passage.

2. **s01-X39b, explaining a revision.** At `data/plans/english-language-arts-grade-3/items.csv` line 258 and in the quotation at `u01-8/cards-exits-35-39.md` line 17, replace the prompt with “Tell your partner one thing you changed from your first plan to your bookmark. How did that change help your reader?” At `u01-8/d039.md` line 51, replace the sentence that asks what the unit taught the child with “Show your first plan and your bookmark. Tell someone one thing you changed and how it helped your reader, [[s01-X39b]].” At line 48, replace the swap with “If your bookmark is missing, use your first plan and a draft or copy of the bookmark. If you cannot compare the two, save this question until you have them.”

3. **s01-A72, acting on feedback.** At `data/plans/english-language-arts-grade-3/items.csv` line 268, replace the stem with “Choose one written note about your ideas. Change your bookmark plan so your reader can understand or use an idea more easily.” In `u01-8/d036.md` line 17, replace “Write your feedback on each contract before class.” with “Before class, give each child at least one written note about an idea a younger reader needs help understanding or using.”

## Small faults

- `u01-8/cards-exits-35-39.md` line 10 says to call every card “made up for practice.” That describes Eli's invented scene. The partner uses real drafts, and the boat passage comes from an informational article. Replace the first two sentences with “When you read an invented scene, say, ‘This scene is made up for practice.’ Print ‘invented for practice’ on Eli’s card.”
- `u01-8/d038.md` line 68 describes the home version of s01-A71 as telling what the bookmark says. To make the written product explicit there too, use “Have your child write the bookmark from their plan and revised contract, [[s01-A71]], then read it to you.”

## Refused by keyread

None. All five requested views opened.

## Held back

None. The reveal listed no held-back pages.

## Not checked

I used one worked example for the first plan, written feedback, revision and finished bookmark. I had no individual child's papers or recording to verify. For s01-X39c I checked the words, count and sentence boundaries. An actual reader's pronunciation, pauses, timing and independence require a live reading. Only the four assigned items were scored.
