# Key read: science grade 8, unit 5 (section 5.1 and the readiness items), 2026-12-24, second report

Run: science-grade-8-u05-20261224-1. Items: 8. Solved cold: 2 (s05-R1, s05-R2). Answered after exposure: 6 (s05-X105 to s05-X110). Unsolved: 0.

Result in short: no blocking fault found in any key. The six exit tickets were not solved cold, so this read cannot pass them.

## Exposure

s05-X105, s05-X106, s05-X107, s05-X108, s05-X109 and s05-X110. The packet that `keyread.py pack` wrote printed the full text of these four pages, under "Pages the items print on":

- right-drawing-105.md: the model drawing and answer for X105
- right-106-107.md: the right answers for X106 and X107
- right-108-109.md: the right answers for X108 and X109
- right-110.md: the right answer for X110

I read them while reading the packet, before I had written any answer. The pack step said "0 pages held back." My saved answers for these six say that they are not cold. They show only that the keys agree with the cases, not that a new reader would reach the key alone.

Cause (tool or data, not the course content): each "right answer" page carries the item's print mark, so the tool treats it as a page the student gets with the question. In class these pages come out only after the ticket is written (days 105 to 110), so students are not given the answer.

Suggested change, for the lead: make `keyread.py pack` hold back the right-*.md pages, or take the item marks off them, then draw a new packet. Check that the new packet does not hold the words "Right answer" or "Right drawing". Then send X105 to X110 to another new reader. A new reader given the present packet would be exposed in the same way.

Files opened before reveal: docs/pipeline/briefs/key-read.md, the run's packet.md and answers.csv, and the run's three pictures (quail squares, rabbit families, alpaca model). The directions file was read only as copied into the packet. The system also showed me the text of CLAUDE.md, which holds no answers.

## Blocking faults

None found.

## Small faults

1. **s05-X110, key (data).** The limit "it could come from before birth, or from the mother's milk" is true, and a strong student may write it after day 110. The key's "one true limit" lets it count, but no list names it. Suggested change: add "or if the mother's milk or something before birth made the difference" to the limits in the key and on right-110.md. Small, because the scoring step already accepts any true limit.
2. **s05-X110, key (data).** Day 110 and the section plan say that "the same room" is already in the question and is mended to one more condition, with no circle. The wrong-answer rows do not say so. Suggested change: add a row, "(a) Keep them in the same room. (Already in the question. Mended to one more condition, with no circle. No unit 5 letter.)" Small, because the teacher page has the rule.
3. **s05-R2, wording (unit plan).** The question uses "genetically identical" and "inherited genes," while section 5.1 says not to use or ask for "gene" yet. Suggested change: "Pieces cut from one plant reach 6 centimeters with little water and 11 centimeters with enough water. All other conditions match. Explain the difference, and say if they must have inherited something different." Small, because it is ungraded and only chooses a group.
4. **s05-R1 and s05-R2, page (day 104).** The boxes "inherited" and "water" print above the questions. "Water" is a light hint for R2, but the question already names water as the difference. Suggested change: label the boxes 1 and 2. Small.

## Each item against its key

| Item | Agreement | Note |
|---|---|---|
| s05-R1 | agrees | My short-parent family is the key's "unrelated plants," in matching conditions. |
| s05-R2 | agrees | Water made the difference, and the genes are the same. |
| s05-X105 | agrees, exposed | Any inside and outside cause counts. The listed wrong answers do not earn full credit. |
| s05-X106 | agrees, exposed | "They ate more" goes against the record, so marking it wrong is fair. |
| s05-X107 | agrees, exposed | I counted 40 cells in A and 20 in B. The picture matches the key. |
| s05-X108 | agrees, exposed | Sharing by chance, with the same parents, supports the claim about warmth. |
| s05-X109 | agrees, exposed | Both the prediction and the test follow from the text. |
| s05-X110 | agrees, exposed | See small faults 1 and 2. |

No item scores another item, and nothing is scored twice. The right answers read aloud on days 105 to 110 match the keys. Each circle rule on the day pages matches its wrong-answer row.

## Full read checks

- **Reused cases.** I searched the ledger for science, before grade 8, for alpaca, lizard, quail, trout, duck, rabbit and bean. Lizards, trout, ducks, rabbits and beans appear in earlier grades, but in different cases. I found no reused whole case, picture or story. I did not search for reused numbers alone.
- **Sources.** Every item says it is invented for practice. I opened no source. I only judged that warmth can change growth in lizards and trout, that alpacas have long, soft wool, and that quail are small birds. I did not look for source rows for these.
- **Held cases.** The day pages for 105 to 110 do not use an exit case in practice before its ticket. The absent-student uses of the right-answer pages come after the ticket day. Days 107 and 109 say to print the two answer sheets on separate sheets.

## My own errors and rule slips

- I opened the brief with a shell command, not the Read tool.
- I saved answers.csv in the same step that opened the rabbit and alpaca pictures. I had read both drawings as text in the packet first, and the pictures changed nothing.
- After reveal I ran several ledger searches in one batch, not one at a time.
- No command was denied. I changed nothing except answers.csv and this report.

## Not checked

The practice items and their answers, answers-106.md, the cattle and cell sheets, the family letter, the numbers from the federal study, UNIT-PLAN.md itself, and any day after day 110.
