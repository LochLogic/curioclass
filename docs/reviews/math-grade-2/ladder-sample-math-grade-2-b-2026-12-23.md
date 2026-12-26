# Grade-close sample: math grade 2, set b

Days 20, 59, 82, 122 and 152, read cold on 2026-12-23 by a fresh reader (Claude).

Result: PASS

No FIRM finding. The day pages, their plan blocks, linked pieces and items.csv rows were read, and the exits and main child sheets were printed to look at the space on them.

## Days read

- **Day 20**, `courses/math-grade-2/u02-1/d020.md`. 10 + 10 + 10 + 20 + 5 + 5 = 60 minutes. The mathematics and keys are right. The hook teaches the matching of tens and ones that the exit needs. The exit's work box is too low.
- **Day 59**, `courses/math-grade-2/u04-1/d059.md`. 5 + 5 + 5 + 5 + 10 + 20 + 5 + 5 = 60 minutes. The seven spaces and eight ticks are modeled before the covered line. Runs as written.
- **Day 82**, `courses/math-grade-2/u05-2/d082.md`. 5 + 5 + 10 + 10 + 10 + 8 + 7 + 5 = 60 minutes. Lines, labels and jumps all agree with the page. Nothing to fix.
- **Day 122**, `courses/math-grade-2/u07-3/d122.md`. 5 + 7 + 8 + 10 + 16 + 7 + 7 = 60 minutes. The trade and the two wrong answers shown (533 and 537) are right. The exit's drawing box is too low, and the key misses two retries.
- **Day 152**, `courses/math-grade-2/u09-2/d152.md`. 5 + 5 + 10 + 30 + 5 + 5 = 60 minutes. The trades of 235 are right and 804 teaches the zero the exit needs. The paper pieces need a stated number of copies.

## Findings

| Day | Severity | What is wrong | The exact fix | Stage that made it |
| --- | --- | --- | --- | --- |
| 152 | SOFT | The print line says "Per pair: u09-2/paper-units-152.md." One copy holds one grid, ten strips and ten squares. Before class asks for "two sets with extra strips and nine grids per child", which is 18 copies a pair, 270 for a class. No line states the number, and a teacher who prints one copy cannot build 804 or 235. | Let partners build 804 together, so nine copies a pair are enough. `d152.md` print: "Per pair: u09-2/paper-units-152.md." becomes "Per pair: nine copies of u09-2/paper-units-152.md." Before class: "Give each pair two sets with extra strips and nine grids per child." becomes "Give each pair nine cut copies, which hold nine grids with strips and squares to spare." Together: "Build eight grids and four squares." becomes "Partners build eight grids and four squares together." `data/plans/math-grade-2/materials.csv`, row "paper hundreds tens and ones": add "Nine copies a pair." | Day page and materials |
| 152 | SOFT | Practice says "Read 235 before uncovering the bank sheet. Say 'Build it with two grids.' Pause. 'Trade one grid for strips.'" The picture on `exchange-sheet-152.md` is already one hundred, thirteen tens and five ones. Once uncovered, it shows the result of the trade the children are about to make, and it does not match the two grids they are told to build. | `d152.md` Practice: "Read 235 before uncovering the bank sheet." becomes "Read 235 and keep the bank picture covered." After "Children sketch the groups on side 1 and connect each to its value." add "Uncover the picture to check the first trade." | Day page |
| 122 | SOFT | The exit asks for seven hundreds, seven strips and twelve ones in a box about half an inch high that also holds the label "Before removing tiles: drawing". The child has two minutes. The lower part of the half page is empty. | `courses/math-grade-2/u07-3/exit-122.md`: on the drawing box, `min-height:2.0em` becomes `min-height:5em`. On the numbers box, `min-height:1.35em` becomes `min-height:2.2em`. Print it again to check it stays on one half page. | Exit piece |
| 122 | SOFT | The Return retries "Find 456 + 238 using groups." and "Find 476 + 348 using groups." have no answer on the day page or in the private practice key. The key for day 122 lists only 334 and 249. | `courses/math-grade-2/u07-3/key-practice.md`, Day 122: add "Find 456 + 238. 694. Find 476 + 348. 824." | Practice key |
| 122 | SOFT | Before class says to set out "squared paper", and one partner draws on it in Practice, but the materials line does not list it. | `d122.md` materials: "Per pair: fitted squares, strips and hundred grids." becomes "Per pair: fitted squares, strips and hundred grids, squared paper." | Day page |
| 20 | SOFT | The exit asks how tens and ones show the open holes. Its "Tens and ones" box is about a third of an inch high and the label fills its left end. A child who draws nine rods and eight dots has to use the screen picture or the margin. | `courses/math-grade-2/u02-1/exit-20.md`: on the "Tens and ones" box, `height:26px` becomes `height:110px`. Print it again to check it stays on a half page. | Exit piece |
| 59 | SOFT | In Partners the page says "Hear six in Practice, missed names first". Practice is the name of the part before it, which is already full. The plan puts this hearing in the partner minutes. | `d059.md` Partners: "Hear six in Practice, missed names first," becomes "While pairs work, hear six, missed names first,". | Day page |
| 59 | SOFT | Each child needs a hand-drawn strip with seventeen spaces on one side and fourteen on the other. It is only in Before class, not in the materials line, and 30 are a lot to draw one at a time. | `d059.md` materials: after "Per child: student page," add "two-sided strip of seventeen and fourteen equal spaces,". Before class: "Draw a run of seventeen equal spaces per child and a fourteen-space run on the reverse." becomes "Draw a run of seventeen equal spaces and a fourteen-space run on the reverse. Copy one per child." | Day page |

## Scored questions

Each answer was worked out from the question itself and then checked with the key. The key rows came up in the same view as the questions, so this was not a blind solve. "Where I looked" covers the stem, the slip, the papers the child holds and what the teacher has just said.

| Question | My answer | Key | Taught | Where I looked for a giveaway |
| --- | --- | --- | --- | --- |
| s02-X20, day 20: 98 holes, 61 covered, how many open | 9 tens less 6 tens is 3 tens, 8 ones less 1 one is 7 ones: 37 | Matches | Day 20 hook and talk bridge, 42 and 21 | Slip, hook sheet, retrieval sheets, student page. Not there. |
| s04-X59, day 59: the covered line from 86 to 97 | 11 spaces, 12 ticks with both ends, 10 ticks drawn inside | Matches | Days 58 and 59, with 50 to 57 as the model | Slip, tabletop strip, student page. Both numbers are new. |
| s05-X82, day 82: three jumps of five from 891 | 896, 901, 906 | Matches | Day 82 model and the run 286, 291, 296, 301 | Slip prints 891 and the jump size only. Not on the counting lines. |
| s07-X122, day 122: 782 after one ten opens | 7 hundreds, 7 tens, 12 ones: 700 + 70 + 12 | Matches | Day 122 model, 846 = 800 + 30 + 16 | Slip, work mat, return cards. The day 125 card prints 782 − 347 but shows no trade. |
| s09-X152, day 152: the same amount with one fewer hundred | 6 hundreds, 10 tens, 9 ones | Matches | Day 152, 804 with one grid opened | Slip shows 7 hundreds and 9 ones only. |
| s09-X152b: the numeral | 709 | Matches | Days 77 to 80, 506, 609 and 503, and day 152, 804 | The page tells the teacher to leave the number unnamed. |
| s09-X152c: the number name | Seven hundred nine | Matches | Day 79, writing 621 and 705 in words, and day 152, 804 | Slip and Exit box. Not there. |
| s09-X152d: expanded form | 700 + 9 | Matches | Days 78 to 80, 705 = 700 + 5 on day 79, and day 152, 800 + 4 | Slip and Exit box. Not there. |

The practice, warm-up and retry rows for the five days in items.csv were worked too. Every answer matches its row.
