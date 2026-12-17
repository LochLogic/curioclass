STATUS: EXPOSED
Run: social-studies-grade-2-u03-20261201-3
Course: social-studies-grade-2  Unit: 3

## Opened before reveal

1. Ran `python -X utf8 scripts/keyread.py pack social-studies-grade-2 3 --ids s03-E27,s03-E28,s03-E29,s03-E30,s03-E31`.
2. Read `_scratch/keyread/social-studies-grade-2-u03-20261201-3/packet.md`, including its embedded student page from `courses/social-studies-grade-2/u03-4/d044.md`.
3. Ran `python -X utf8 scripts/keyread.py view social-studies-grade-2-u03-20261201-3 courses/social-studies-grade-2/u03-4/packet-assessment.md --for s03-E27,s03-E28,s03-E29,s03-E30,s03-E31`. This was the only additional page viewed.
4. Read `_scratch/keyread/social-studies-grade-2-u03-20261201-3/answers.csv`, filled its five rows, then reread the same file to verify every answer and method before reveal.

## Findings

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s03-E27 | The potter made a stand with a wheel to turn the clay. | A wheel stand. | FAIL | E28 tells the child “wheel stand,” the entire answer to E27. E27 also allows a drawing, but its scoring step requires naming the stand. |
| s03-E28 | Round bowls. | Round bowls, more of them. | FAIL | The answer matches the accepted sample. A child who draws bowls has also answered the question, but the scoring step only says “names bowls.” |
| s03-E29 | Adapt. | Any one of the three choices. | PASS | Adapting is one of the choices. The child gives the reason in E30. |
| s03-E30 | The Inlet Map shows the water goes up and down. Boats can come in when the water is high. | Name a packet card, say what it shows, and use that detail to support the choice. | PASS | The high and low marks on the named map explain why people might change when their boats land. |
| s03-E31 | Curio Class made the Inlet Map. | Curio Class. | PASS | The child can find the maker in the credit on the chosen card. |

## Answers visible before reveal

- **s03-E27.** In the run's `packet.md`, line 11 asks what the potter invented. Line 18 gives the answer in the next spoken prompt, “what the wheel stand helped the potter make.” The source of that prompt is `data/plans/social-studies-grade-2/items.csv`, line 269.
- **s03-E27 and s03-E28.** The text view of `courses/social-studies-grade-2/u03-4/packet-assessment.md`, source line 34, explicitly describes a “wheel stand” and a “shelf full of bowls.” The pictures are the evidence children need. The printed caption on line 35 says only “first, next, now.” Line 10 instructs the teacher to read the whole packet aloud, which could include the picture description.
- **s03-E31.** The same view, source line 10, states that every card prints “Made by Curio Class.” This is the source credit the child is asked to find.

## Blocking faults

1. **s03-E27, answer given in E28.** In `data/plans/social-studies-grade-2/items.csv`, line 269, replace the E28 stem with “On Learning B, write or draw what the potter made by using the new tool.” This preserves the question about the product and lets the child identify the invention independently.
2. **s03-E27 and s03-E28, read-aloud direction.** In `courses/social-studies-grade-2/u03-4/packet-assessment.md`, line 10, replace “Read the whole packet aloud once, neutrally, and no more.” with “Show the pictures. Read the card titles, printed labels and captions aloud once in a neutral voice. Leave the paragraphs marked ‘Picture’ for the children to explore through the pictures themselves.” This keeps the description on line 34 from supplying both answers aloud.
3. **s03-E27 and s03-E28, scoring drawings.** In `data/plans/social-studies-grade-2/items.csv`, line 268, replace “names the wheel stand” with “names or draws the wheel stand.” On line 269, replace “names bowls” with “names or draws bowls.” A recognizable sketch then earns credit without a written label.

## Small faults

In `data/plans/social-studies-grade-2/items.csv`, line 269, replace the answer “Round bowls, more of them.” with “Bowls.” The item asks what the potter made. Neither the scoring step nor the accepted sample requires a comparison of how many bowls the potter made.

## Held back

None. The reveal lists no held-back pages.

## Not checked

Other items, other days, rendered cards and classroom delivery. The picture descriptions were visible in the text view. Whether a teacher reads those descriptions aloud was not observed.
