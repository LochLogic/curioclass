STATUS: EXPOSED
Run: social-studies-grade-1-u02-20261201-2
Course: social-studies-grade-1  Unit: 2

## Opened before reveal

1. `_scratch/keyread/social-studies-grade-1-u02-20261201-2/packet.md`
2. `python -X utf8 scripts/keyread.py view social-studies-grade-1-u02-20261201-2 courses/social-studies-grade-1/u02-1/cards-exits-11-13.md --for s02-X12b`
3. `python -X utf8 scripts/keyread.py view social-studies-grade-1-u02-20261201-2 courses/social-studies-grade-1/u02-2/cards-exits-14-19.md --for s02-X14,s02-X15,s02-X15b,s02-X16,s02-X17`
4. `python -X utf8 scripts/keyread.py view social-studies-grade-1-u02-20261201-2 courses/social-studies-grade-1/u02-2/cards-day18-packet.md --for s02-E2,s02-E3b,s02-E4`
5. `_scratch/keyread/social-studies-grade-1-u02-20261201-2/answers.csv` (read the template, reopened it to fill the nine rows, then read back all nine answers and methods before reveal).

All nine locked answers agree with the keyed content. Six items fail on what the child hears, what the card asks, or what the scoring steps require.

| item | my answer | key | PASS or FAIL | why |
| --- | --- | --- | --- | --- |
| s02-X12b | Yesterday our class sang. Today our class listens. Tomorrow our class will clap. | Sang, listens, will clap. | FAIL | The preceding paper task gives the answer away for the future sentence. The child has just heard “The class will clap.” |
| s02-X14 | Map on the left, story people tell on the right. No. The cards are made up and cannot establish that the real bridge existed. | Map, story people tell, and an explanation that invented cards cannot establish the real claim. | FAIL | “No” answers the whole spoken question as asked. The key also requires the child's reason. |
| s02-X15 | The old photographs of the schoolyard. | Old photographs of the yard. | PASS | They show the place whose changes the child is investigating. |
| s02-X15b | The old pictures could show whether the yard had a fence and where it stood. | What the photographs could show about the yard long ago. | FAIL | The prompt asks about whichever source the child chose. A child who circled the menu can correctly say it only shows today's food. The scoring steps require a reason about photographs. |
| s02-X16 | The teacher's table stayed. A flat ceiling light replaced the hanging lamp. | The table stayed and the lighting changed. | FAIL | The card says to circle one thing that stayed the same. The seats are in rows in both pictures, and the book stays on the table. The key only credits the table. |
| s02-X17 | Circle the gate picture. Listen to the former student's recording for what the children did in lessons. | Gate photograph, then the recording because the speaker attended Cedar. | PASS | The picture shows the gate directly. The speaker's experience gives a reason to listen for information about lessons. |
| s02-E2 | Yesterday they drew leaves. Today they put the pictures on the wall. Tomorrow they will add labels. For the real square, “Today we told a story with leaf pictures,” if it is missing. | Past drawing, present display, future labeling, and a real event drawn or dictated for today's square. | FAIL | The immediately preceding calendar item gives the answer away for the past verb. The teacher has already said “A class drew leaves” for October 20, the story's yesterday. |
| s02-E3b | The field trip came first because March comes before October in the same year. | Field trip first, with March shown or explained as earlier than October. | PASS | Month order decides the question. The prompt and key both accept a demonstration or an explanation. |
| s02-E4 | Camera for the photograph, envelope for Lee's letter. Desks are in rows. No. Lee's made-up letter cannot establish that this class used a bell. | Photograph, letter, one supported room detail, and an explanation that Lee's invention cannot establish the claim. | FAIL | The spoken caption gives away one accepted detail. Circling both kinds fulfills the task, but the scoring step says to name them. The bell prompt asks for a yes or no and the key requires a reason. |

## Blocking faults

File references below use `courses/social-studies-grade-1/` for the card paths and `data/plans/social-studies-grade-1/items.csv` for the item rows. The replacements are proposed wording.

1. **s02-X12b.** `u02-1/cards-exits-11-13.md` line 20 supplies “The class will clap” before the spoken task on line 22. Keep both tasks and give the spoken one first. Replace line 22 with: **Spoken (before showing the card or reading its sentence):** “Here are the clues: sing yesterday, listen today, clap tomorrow. Start with yesterday. Tell the class's story in three sentences, using yesterday, today and tomorrow.” **Mark (now show the card and read its sentence):** “Circle where the clapping picture goes, tomorrow's square or yesterday's square.”
2. **s02-X14.** `u02-2/cards-exits-14-19.md` line 16 and `items.csv` line 33. In both places replace “Can these cards tell us that for sure?” with “Can these cards tell us that for sure? How do you know?” Keep the statement that the cards are made up. The child needs that fact to judge the bridge claim.
3. **s02-X15b.** `items.csv` line 35 and `u02-2/cards-exits-14-19.md` line 22. Replace the spoken prompt in both places with: **After the child marks a choice, point to the old photographs and ask, “What could these pictures show us about our schoolyard long ago?”** This lets the teacher score the explanation independently of the child's first mark and keeps the choice in s02-X15 blind.
4. **s02-X16.** `u02-2/cards-exits-14-19.md` line 26 shows the unchanged seats and book. On line 28 replace “Circle one thing that stayed the same” with “Look at the two things with rings around them. Circle the one that stayed the same.” This matches the two choices in `items.csv` line 36.
5. **s02-E2.** `u02-2/cards-day18-packet.md` line 18 supplies “drew leaves” before the tense task on line 22. Insert this as the first sentence of the item 2 directions on line 22 and of the stem in `items.csv` line 41: “Give this story and its real-calendar part first, while the October month page is covered. Then give the October month-page task.” The action names remain available to every child, and each child supplies the past form independently.
6. **s02-E4.** `u02-2/cards-day18-packet.md` line 14 says aloud that the teacher stands in the back, a detail explicitly accepted in `items.csv` line 44. The heading on line 28 also names both sources. Replace that heading with “## Item 4: Two classroom sources”. On line 30 and in the stem on `items.csv` line 44, use this child-facing wording after the caption and letter have been read: “Circle the picture that tells what kind of source each one is. Point to or tell one thing about the room that the picture or its description adds to the caption. Lee says class began with a bell. Can Lee's card tell us for sure that this class used a bell? Why do you think so?” Keep the full accessible description on line 14. In the row's scoring steps replace “names photograph and letter” with “circles the camera for the photograph and the envelope for the letter, or names both kinds.” Replace the room-detail step with “points to or tells one room detail the picture or its description adds to the caption, such as desks in rows, a flag, maps on the board, or tall windows.” In the answer field use “One detail the picture or its description adds to the caption, such as desks in rows, a flag, maps on the board, or tall windows” in place of the current detail list.

## Small faults

- **s02-X17.** The spoken stem explains who the speaker is in familiar words. The card label on `u02-2/cards-exits-14-19.md` line 32 could do the same. Replace “a former Cedar pupil” with “I went to Cedar School long ago.”

## Exposure before reveal

These are the original file line numbers. The views omitted the files' front matter.

- **s02-X12b.** `courses/social-studies-grade-1/u02-1/cards-exits-11-13.md` line 10 showed teacher-only directions about the rotating six and when to open the cards. The sentence on line 20 is read to the child and is counted separately as an item fault.
- **s02-X14, s02-X15, s02-X15b, s02-X16, s02-X17.** `courses/social-studies-grade-1/u02-2/cards-exits-14-19.md` line 10 showed the teacher's rotation, production and withholding directions. The same view showed the card-maker's descriptions on lines 14, 20, 26 and 32. For example, line 14 identifies the left card as a drawn map.
- **s02-E2, s02-E3b, s02-E4.** `courses/social-studies-grade-1/u02-2/cards-day18-packet.md` line 10 showed the teacher's scoring categories and instructions to record the child's words or placements. For **s02-E4**, line 14 also instructed the teacher what to withhold, line 28 named both keyed source kinds, and line 30 instructed the teacher to record a reason. The read-aloud caption on line 14 is counted separately as an item fault.
- The run's `packet.md` also contained delivery directions mixed into stems, including the timing of **s02-X15b** on line 31, the teacher's instructions for **s02-E2** on line 52, and the instruction to use an unseen photograph for **s02-E4** on line 66.

## Refused by keyread

None. All three requested views were shown.

## Held back

None. The reveal listed no held-back pages.

## Not checked

I could not inspect the day's real class calendar to verify which entry was missing for s02-E2. For s02-E4 I used the supplied description. I did not inspect the original photographic print or a finished student handout. The six faults above concern these nine items only.
