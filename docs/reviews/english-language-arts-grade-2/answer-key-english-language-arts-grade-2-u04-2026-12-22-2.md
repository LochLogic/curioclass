# Blind key read, grade 2 ELA, unit 4, changed items (2026-12-22, second report)

Run english-language-arts-grade-2-u04-20261222-3. 51 items, all 51 solved cold from the packet and `view` pages. Unsolved: none.

**Verdict.** 49 items hold. Two have a blocking fault: s04-X131b and s04-A29. In both, a scoring step takes one wording where a right child may fairly say another.

## Exposure and order

No item was exposed: no `view` page printed an expected answer. Two rules on order were broken:

1. AGENTS.md was opened before `reveal` (the brief says after). It holds no answers for this course.
2. The first 230 lines of the page diff for the delta read were opened after `reveal` but before `close`. My answers were already locked and I had compared every item with its key. None of the faults below come from the diff.

Project files opened before `reveal`: the two job files, docs/pipeline/briefs/key-read.md, AGENTS.md, the packet, the directions file, answers.csv, and these through `view`:

- Texts g2-u4-01, 02, 05, 06, chk-f1, chk-f2, chk-m, chk-n, chk-q, chk-r, chk-v34 and oral.
- Days 122, 123, 124, 127, 128, 131, 133, 138, 142, 143, 144, 147, 148, 149, 152, 153 and 154.
- Oral cards for cycles 20 to 26.
- Picture cards for days 119-122, 131, 138-142 and 143-146.
- Response sheets M-N and Q-R, the W1 sheet, editing checklist, parts wall card, packet envelope, letter-part card, street and park name card, sound chart, group sitting record and P1 record sheet.

## Faults

| Item | Kind | What is wrong | Exact change | Made at |
|---|---|---|---|---|
| s04-X131b | blocking | The question asks for "the lesson that event shows" (Turtle covers the basket). The only scored step is "names a lesson about getting ready". A child who says "Take care of your things so they stay safe" gives a right lesson from that event and loses the step. | items.csv steps, first step: `names a lesson the event supports, such as getting ready or taking care of your things`. answer: `If you get ready before trouble, what you have stays safe. Another lesson the event supports counts, such as: take care of your things.` | data |
| s04-A29 | blocking | The question asks only for the story in order. A step demands "includes the pond running low". The card tells the harm in one sentence with two parts: the pond was low and the reeds turned brown. A child who tells everything in order and says "the reeds turned brown" loses the step. | items.csv steps, second step: `includes the harm: the pond running low or the reeds turning brown`. answer: `Duck splashes, Heron asks her to splash less, the pond runs low or the reeds turn brown, and Duck says sorry and carries water back.` The keys in docs/courses/english-language-arts-grade-2/s04.md (day 153 row and the T4 row) say only that the pond runs low; add "or the reeds turn brown" there. | data, section plan |
| s04-A2 | small | "Listen to a friend's good advice" also has an event behind it (Finch says try one hop). The step names only small steps or trying. Small, because the card's own last line states the lesson. | steps, first step: add `, or another lesson an event supports` | data |
| s04-X138b | small | A child who marked sentence A and then says "tossed" has read "that sentence" correctly, but wrong X counts the first error again. The question can still be done after either mark. | answer: add `If the child marked sentence A, tossed follows from that mark: record the error once, on the first question.` | data |
| s04-A43 | small | No rule for a packet where one reason fits and another line does not, as in the sample. | answer: add `Every reason given must fit; if one does not, mark shown with help or not yet seen and note which.` | data |
| s04-A52, A62, A72, A81, A90, A99, A108 | small | The question can be answered with a bare "No", but two steps score how the child compared letters and meaning. The question does name both, so a teacher can ask. | add to the teacher words after the question: `Say how you know.` | data |
| s04-X147 | small | UK spelling in the steps and one wrong: capitalises, capitalised. | `capitalizes`, `capitalized` | data |

## Items built on another

- X122v2 and X122bv2, X142 and X142b, X144 and X144b, X152v2 and X152bv2, A35 and A36, A37 and A38: the second can be done after any fair answer to the first.
- X131 and X131b: a child who marks the uncovered basket can still give a lesson.
- A14 to A18: a child who is against the plants, or for only one kind, can still give a reason from a card. The key for A16 allows it.
- A19 and A20: if the revision removes the circled place, the key accepts the correction beside the first draft or in the new sentence.
- X138 and X138b: can be done, but see the small fault above.

## Mismatches that were not faults

None of my answers was wrong against its key. My answer for A43 was "partly" on a made-up mixed packet; see the small fault above. A99 agrees with the key: magical could fit the sentence, so the letters decide.

## Not checked

The other items of the unit, reuse against the ledger, source rows, and how any picture looks. No page was withheld by `reveal`.
