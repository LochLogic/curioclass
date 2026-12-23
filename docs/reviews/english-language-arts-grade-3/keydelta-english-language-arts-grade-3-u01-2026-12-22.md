STATUS: FAIL
RIPPLE: yes. Four item keys (s01-A5, s01-X13v2, s01-X21, s01-X25) need CSV changes, and their copies on the exit card, day pages, section plans 1.2, 1.3 and 1.5 and the unit plan must change with them. Day 21 was not on the node list but needs an edit too.
Nodes read: day:english-language-arts-grade-3:2, day:english-language-arts-grade-3:3, day:english-language-arts-grade-3:5, day:english-language-arts-grade-3:6, day:english-language-arts-grade-3:8, day:english-language-arts-grade-3:10, day:english-language-arts-grade-3:11, day:english-language-arts-grade-3:12, day:english-language-arts-grade-3:14, day:english-language-arts-grade-3:23, day:english-language-arts-grade-3:32, day:english-language-arts-grade-3:35, day:english-language-arts-grade-3:37, day:english-language-arts-grade-3:39, section:english-language-arts-grade-3:1.1, section:english-language-arts-grade-3:1.4, section:english-language-arts-grade-3:1.6, section:english-language-arts-grade-3:1.7, section:english-language-arts-grade-3:1.8
Nodes failed: day:english-language-arts-grade-3:9, day:english-language-arts-grade-3:13, day:english-language-arts-grade-3:25, section:english-language-arts-grade-3:1.2, section:english-language-arts-grade-3:1.3, section:english-language-arts-grade-3:1.5, unit:english-language-arts-grade-3:1

The failed nodes fail only because they carry one of the four open keys. The other changed lines on them read true.

## Findings

| Place | Grade | What | Exact fix |
|---|---|---|---|
| s01-A5; day 9; section 1.2 | FIRM | The stem fixes the question to what Lia wrote, but the speaker in s01-A1 may use another detail, and there is one question slot. | Stem: "Ask the speaker one question about the detail they told." Answer and top sample: "Why did Lia write the next date on a card?" Step 2: "the question is about the speaker's detail". Middle sample: "What?" in place of "The date." |
| s01-X13v2; day 13; section 1.3 (E13); unit plan day 13 row | FIRM | Step 2 scores Grandmother's words, which the question never asks for. | Add to the stem "Use her words in your answer." Copy it to E13 in u01-3.md and the question in the day 13 row of s01.md. |
| s01-X21; day 21; section 1.5 (E21) | FIRM | A right answer, escape from danger, is marked down. | Step 2: "says how the doors help in a way that fits the strip (such as two ways in and out, or a second way out if danger comes)". Step 3: "adds no made-up part of the den (such as a stream or pups)". Add to the answer: "Also right: if danger comes to one door, the fox can leave by the other." Day 21 exit: "Not yet seen: the strip copied back, or a made-up part of the den." Match day 21's Tomorrow line for error A, and E21 in u01-5.md. |
| s01-X25; day 25; section 1.5 (E25) | FIRM | "How many cups and bowls were made" can fairly be answered with the total, eight. | End the stem: "Ask: How many cups were made? How many bowls were made? How many more cups than bowls?" Copy it to the day 25 card in cards-exits-20-25.md and E25 in u01-5.md. |
| s01-X14v2, day 14 | SOFT | The steps no longer score "no character faces a problem", though the answer, the unit plan row and the help prompt keep it. A fact alone can earn the top mark. | Step 1: "names a fact the section gives and says it is there to inform, or that no character faces a problem". Same words in the day 14 exit line. |
| Day 35 and u01-8.md, Final recordings | SOFT | The script leaves out what to do when a child makes no error, and "ask how they know it makes sense there". Both are in s01-A37, which prints on the page. | After "Does it make sense?" add: "Ask how they know it makes sense there. If there is no misread, ask the child to confirm one difficult word." It fits inside the 80 seconds for reading at 80 words a minute, with 20 to spare. |
| u01-3.md, day 13 exit | SOFT | The help prompt "What does Grandmother say they do for each other" is not on the day page and steers to one of the two right readings. | Replace with "Which of Grandmother's words tell you that?" and add the same prompt to day 13. |

## Copy slips fixed

| File | Change |
|---|---|
| docs/courses/english-language-arts-grade-3/u01-5.md, day 25 exit | "Not yet seen: four, with no unit, or the bar for two and six added." is now "Shown with help: four, without the two counts. Not yet seen: the bars for two and six added.", as on day 25 |
| docs/courses/english-language-arts-grade-3/u01-7.md, E30 | added "Also right: the part that says what the strategy means." |
| docs/courses/english-language-arts-grade-3/u01-7.md, E31 | answer now ends "is a strategy.", as in the item |
| docs/courses/english-language-arts-grade-3/u01-7.md, E34 | "full stops" and "full stop" are now "periods" and "period" |
| docs/courses/english-language-arts-grade-3/u01-8.md, E39 and day 39 | "forty-two" is now "forty-three" (twice), and "first 42" is now "first 43" |
| courses/english-language-arts-grade-3/u01-8/d039.md | "first 42 Bangladesh words" is now "first 43", as on the card and in the key |
| docs/courses/english-language-arts-grade-3/s01.md, day 13 row | the answer now allows either reading, as the item does |
| courses/english-language-arts-grade-3/u01-5/audit-card-day-24.md | heading "Teacher look-fors" is now "Look-fors (teacher)". scripts/day_pages.py did not match the old heading, so the look-fors stayed on the child's copy |

The list of items still to be read was the same four before and after these edits.

## Not checked

- No gate and no build was run, so the child's copy of the day 24 audit card was judged from the pattern in scripts/day_pages.py, not from a built page.
- Art was not judged. Day pages off the node list were opened only where a changed line pointed to them.
- Unit 2 and grades 4 and 5 were not opened or edited.
