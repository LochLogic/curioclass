STATUS: EXPOSED
Run: social-studies-grade-3-u06-20261201-2
Course: social-studies-grade-3  Unit: 6

## Opened before reveal

1. Ran `python -X utf8 scripts/keyread.py pack social-studies-grade-3 6 --ids s06-E133,s06-E133b,s06-E134,s06-E136,s06-E136b,s06-Q5,s06-Q5b,s06-Q5c,s06-Q5d,s06-Q5e,s06-R4,s06-R4b`.
2. Opened `_scratch/keyread/social-studies-grade-3-u06-20261201-2/packet.md`. After the stems, it showed excerpts from `cards-exits-133-136.md`, the student page of `d135.md`, then `packet-day135.md`.
3. Viewed `cards-exits-133-136.md` for s06-E133, s06-E133b, s06-E134, s06-E136 and s06-E136b.
4. Viewed `packet-day135.md` for s06-Q5, s06-Q5b, s06-Q5c, s06-Q5d and s06-Q5e.
5. Viewed `cards-day134.md` for s06-R4 and s06-R4b.
6. Viewed the student page of `d134.md` for s06-R4 and s06-R4b.
7. Opened the run's `answers.csv`. Read its blank rows, filled them, then read them back to verify all 12 answers and methods before reveal.

Each view used `python -X utf8 scripts/keyread.py view social-studies-grade-3-u06-20261201-2 courses/social-studies-grade-3/u06-4/<filename> --for <item ids>`. Course filenames below are relative to `courses/social-studies-grade-3/u06-4/`. Ledger lines refer to `data/plans/social-studies-grade-3/items.csv`.

## Exposure before reveal

- **s06-E133, s06-E133b, s06-E134, s06-E136, s06-E136b.** `packet.md:97` reproduced `cards-exits-133-136.md:10`, the teacher's instructions for printing half slips, reading the stems and locating the key. The card view repeated the line.
- **s06-Q5, s06-Q5b, s06-Q5c, s06-Q5d, s06-Q5e, s06-R4, s06-R4b.** `packet.md:193` reproduced `packet-day135.md:10`, including the teacher's directions for administering the packets and scoring the saved records. The packet view repeated the line. For **s06-R4 and s06-R4b**, the `cards-day134.md` view also showed the print and read-aloud directions at line 10.

The exposed text was administrative. The first answer key I saw was the reveal. “Scored from your folder. Write nothing.” appears on the child's own sheet at `d135.md:107`.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s06-E133 | Y. | Y. | PASS | The vote shows who helps decide. The sign only shows where rules are posted. |
| s06-E133b | Yes. Neighbors vote on new park rules every year. | The people have a say because they vote on the rules. | PASS | The claim answers the park question and uses the relevant detail. |
| s06-E134 | From 1810 through 1835. | 1810 to 1835. | FAIL | The calculation works, but the spoken model gives the exact answer interval at `cards-day134.md:14` and `d134.md:22`. |
| s06-E136 | No. | No, power comes from the people and voting had limits. | FAIL | “No” answers the whole first prompt. Its scoring steps also require the explanation requested in E136b. |
| s06-E136b | The people hold power and officials answer to them. Only people who meet the voting rules have the right to elect officials. | Use both glosses and identify the voting limit. | FAIL | The reasoning matches. The decisive phrase on the grade 3 card, “meet the qualifications the plan sets,” has no plain-language explanation. |
| s06-Q5 | The people give the government its power and can choose to change it if it takes away their rights. | People have a say in how they are governed. | FAIL | The teacher key accepts “a say.” The ledger lists agreement and a voice as separate look-fors for full credit. |
| s06-Q5b | Packet A says people can change a government that harms their rights and set up a new one. | A detail from A, such as the king ending the representative Houses. | PASS | Piece 2 provides another relevant detail. The teacher key gives the Houses as an example. |
| s06-Q5c | If people can replace the government, it needs their agreement to keep its power. | Link the chosen detail to consent. | PASS | This connects Piece 2 to the claim about who grants power. |
| s06-Q5d | The petitioners told lawmakers that America's reasons for resisting Britain also supported their own claim to freedom. | A detail from D, such as asking lawmakers to protect their freedom. | PASS | Their argument to the lawmakers is evidence that they spoke up about how they were governed. |
| s06-Q5e | Black men used the country's freedom argument to ask lawmakers for their own freedom. A gives the colonists' case against the king. | D adds the voices of people left out of the promise. Name both packets. | FAIL | My comparison meets the key. “Black men asked lawmakers for that same freedom” also answers the question, but the key requires naming both packets. |
| s06-R4 | On a revised strip, equal year spans should take equal space. The four years from 1787 to 1791 take four-tenths of a ten-year span. | 1787 and 1791 are close. The distance to 1807 is much greater. | PASS | The scale gives the teacher an observable test. An individual mark requires the child's strip. |
| s06-R4b | The 1776 to 1807 New Jersey band should cover both 1787 and 1791 on the child's strip. | The plan and the rights list fall within the wider-voting period. The overlap is “named.” | FAIL | The prompt asks what the strip shows, but a correct drawing can lose credit for omitting words. The card also specifies the placement at `cards-day134.md:20`. |

## Blocking faults

1. **s06-R4b, credit for a correct drawing.** The child draws a timeline on day 134. On day 135, `d135.md:107` tells the child to write nothing. At ledger line 950 replace `steps` with “the New Jersey voting band covers both the 1787 and 1791 marks”. Replace `key-day135.md:35` with “- R4b (day 134 revised strip): Give full credit when the New Jersey voting band covers both 1787 and 1791. The drawing alone can show this.” The day 134 card also tells the child to draw the band “under them,” the placement being scored. Replace `cards-day134.md:20` with “Draw a timeline with ten-year marks. Show the national plan (1787), the Bill of Rights (1791), and New Jersey's wider voting rules (1776 to 1807). Item: [[s06-P134a]]” Replace `d134.md:31` with “Give each child a ruler. Have each child draw the timeline described on the strip card, [[s06-P134a]].”
2. **s06-E134, the worked example gives away both endpoints.** A child can repeat the bridge-and-flood interval verbatim for the mill and canal. Replace `cards-day134.md:14` with “A bridge stood from 1780 to 1800. A flood came in 1830. Draw the bridge band and the flood on a line with ten-year marks. Show the gap from 1800 to 1830.” In `d134.md:22`, replace the two sentences beginning “Draw the fresh line” and “The gap” with “Draw the fresh line. A bridge stood from 1780 to 1800. A flood came in 1830. The 30-year gap takes more space than the 20-year bridge band.”
3. **s06-E136, the first prompt scores the second answer too.** At ledger line 925 replace `answer` with “No.”, `steps` with “no”, and `samples` with “No. | Yes.” Replace `key-exits-133-136.md:15` with “- E136: No. Give credit for the choice here. Score the explanation in E136b.”
4. **s06-E136 and s06-E136b, the gloss depends on the word “qualifications.”** The exit is read aloud. The child still needs to understand that this word means the rules someone must meet to vote. Replace `cards-exits-133-136.md:34` with “Gloss 2 (Declaration of Rights, Article IX): People who meet the state's rules for voting have an equal right to choose their leaders.”
5. **s06-Q5, two grading rules for one definition.** Ledger line 940 lists agreement and voice separately. Under the full-credit rule in `key-day135.md:10`, a grader can award partial credit to the key's own example. Replace the ledger `answer` with “The government gets its power because the people agree to be governed.” Replace `steps` with “expresses the people's choice in who has power, in the child's own words”. Replace `key-day135.md:25` with “- Q5: Give full credit for one clear statement of the people's choice, such as ‘The people give leaders the power to govern’ or ‘The people have a say in who governs them.’ A kind leader (Q) or liking every law (I) does not show that choice.”
6. **s06-Q5e, the prompt leaves the comparison requirement unstated.** At ledger line 944 replace `stem` with “Think about your claim. What does Packet A show? What new idea does Packet D add?” Replace `steps` with “gives an idea from A | tells what D adds about the claim”. Replace `key-day135.md:30` with “- Q5e: Give full credit when the child compares an idea from A with what D adds. For example, the colonists claimed the right to change their government, and Black petitioners asked lawmakers to apply that freedom to them too. Accept a clear comparison in the child's own words.”

## Small faults

- `cards-exits-133-136.md:30` calls the glosses “original wording,” which makes them sound like quotations. Replace the heading with “## Day 136: Two ideas from the Massachusetts Constitution, in everyday words”. At `d136.md:59` use “The gloss cards put two ideas from the Massachusetts Constitution (U6R) in everyday words. The fresh cards are made up.”
- `d134.md:85` labels the strip “Made up.” The bridge and flood are invented, but the child's strip uses historical dates. Replace the line with “Draw a ruled strip with ten-year marks.”

## Refused by keyread

None. All four views opened.

## Held back

None. The reveal listed zero held-back pages.

## Not checked

No completed child strip was supplied, so R4 and R4b have grading criteria but no individual score. The other assessment items, including sibling prompts represented only by item IDs in the blind packet, were outside this run.
