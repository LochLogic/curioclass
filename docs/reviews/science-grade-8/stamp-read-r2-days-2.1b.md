STATUS: PASS
Line: days science-grade-8 27-31

Second read, after mends. No hard fault. Both earlier hard faults (day 27 dropped-Partners answers, day 29 Warm-up) are mended and hold. Ten soft points, one of them on the wording of exit X30.

## What I read and checked

The section plan, opener, five days, five slips, family page, truck drawing, model card, and the section's rows in days, items, wrongs, errors, handbacks, materials, hard-to-see and ledger. Also the unit plan, day 25 (marking), day 26, end-answers.md and the day 32 lesson. I formed my view first, and then opened the earlier reports.

- I solved every item. All keys are right except one false aside in the key of s02-P31-1 (table).
- I printed days 27 to 31, all five slips (slip 30 too, which the first read took as text), the family page, opener, model card and truck drawing, and looked at each. Every student page is two sides, every slip one.
- Drawings, from their coordinates: day 28 waves have tops at the same four places, heights 42 and 18, equal above and below still water. The day 31 grid has 120 units a time step and 55 a micrometer, and holds all ten points. The day 31 slip table has the plan's numbers.
- chk.py: 0 failures in u02-1. kit21.py: 0 failures for days written; its FAIL lines are days 37 to 46.
- Hearing: no page asks about a student's own hearing.
- Marking of new work after class: none on any day. The unit 1 jobs (12, 15, 7, 8 and 8 points) match day 25.
- Every handbacks.csv row to days 27 to 31 has a place on its day.

## Warm-ups, minute by minute (my own estimates for handing out and reading aloud)

| Day | Count | Total | Set |
|---|---|---|---|
| 27 | hand back 30 pages 0.75; read a change 0.25; mend 2; small group 5; two marks 0.5; read them 0.4 | 8.9 | 8 |
| 28 | look 0.5; question 1, 0.5; read it 0.2; collect 0.5; board drawing and question 2, 3; wave repair 7 | 11.7 | 12 |
| 29 | look 0.5; collect 0.5; read B 0.4; ask the class 0.3; mend 1; question 1, 2; read it 0.3 | 5.0 | 6 |
| 31 | look and put away 0.75; read and say 0.5; mend 2; question 1, 3 | 6.25 | 7 |

Days 28, 29 and 31 fit because the papers now wait at the seats. Day 27 is about 0.9 over. It is soft: the others' five minutes hold about two minutes of work, so the class loses nothing if the group ends early, and Share can go. With Partners dropped on day 26 the longer Warm-up needs about 12.5 minutes, and leaving out Share gives 13.

## Do the mends hold?

| Mend | Holds? |
|---|---|
| d027:43, answers to items 1 and 2 if Partners was dropped | Yes. Day 26 prints both answers, and the sheet has the graphs and second boxes. |
| d029 Warm-up, papers at seats, two minutes | Yes, 5.0 of 6. Item 3 is on the same page, and the page is collected again. |
| d028 and d031, papers at seats; preparation 8 | Yes. |
| d028, air under Gap only if a student said it | Yes, and it plants nothing. |
| d028, the others mark their wave | Yes, about four or five of the seven minutes. |
| d029, "Something light" after question 2 | Yes. The ball still shows the idea, and it is practice. |
| d029, what the plan is for tomorrow | Yes, and day 30 agrees. |
| P30-4 finger's width; X29 one tap; X31 numbers | Yes. Item, sample and plan agree. |
| d030, one minute at each table and a line for still rice | Yes. |
| d031, milliseconds; fork note; question 5 from the table; more than five on the list | Yes. |
| d027, allergy answers from day 26 | Mostly. A note from home can only arrive on day 27 (table). |

No mend made a hard fault.

## Faults

| file:line | FIRM or SOFT | issue | exact words that mend it |
|---|---|---|---|
| items.csv s02-X30 stem; u02-1.md X30 | SOFT, mend first | "Compare how the gong and the block move after the tap" tells students that both move. The key for (a) then gives credit for "both move", so (a) can be earned from the question alone, and error A (the block did not vibrate) is hinted away. Soft because "both stop" and part (b) must still be read from the notes, and nothing is scored. | Stem: "Compare what the notes show about the gong and the block." Change the plan's X30 to match. |
| items.csv s02-P31-1, answer and sample | SOFT | "There are three empty steps between 2 and 6" is false. There are four steps, and three marks with no dot. The scored steps are right. | "Three marks with no dot, 3, 4 and 5, lie between 2 and 6." |
| d027.md:38 | SOFT | The Warm-up is about 0.9 minute over. | In Before class add: "Put the day 26 page at each seat." Line 38: "Students take the day 26 page." |
| d027.md:40 | SOFT | "One more reason" is about two minutes of work for five. | "Meanwhile the others write one more reason for their design change, and one way to test it." |
| d027.md:27 | SOFT | Day 26 asks families to tell the teacher, so an answer can arrive on the morning of day 27, after the kits are made. | Add: "Before class on day 27, check for a note from home about an allergy." |
| exit-28.md, s02-X28 | SOFT | Choices A to D print as one running paragraph, and "B." is left alone at the end of a line. | Print each choice on a line of its own. |
| d028.md:26; d029.md:27; d031.md:26 | SOFT | Papers with scores lie on the seats as students come in. | "Put ... at each seat, face down." |
| d031.md:74 | SOFT | materials.csv says the question board is covered before each exit ticket. Day 31 covers only "the board". | "Cover the board and the question board" |
| d031.md:26 | SOFT | Every student needs a response board and marker, and Before class does not set them out. | "Lay out the response boards and markers." |
| d027.md:38 | SOFT | chk.py still fails u01-5/d026.md: "the exit ticket s01-X26 goes back, but day 27 never hands it back". The day does hand it back, but does not call it an exit ticket. | "the day 26 page, with the exit ticket on the design change" |

## Exits: taught where, given away where

| Exit | Taught | Given away? |
|---|---|---|
| X27 (a) | d027:49, 53 to 56, 62 | No. The board and drawing are covered. |
| X27 (b) | d027:41, and day 3 | No. |
| X28 (a), (b) | d028:48 | No. The lamp is another case, and the letter is not named until day 29. |
| X29 (a) | d029:41, 62 to 67 | No. |
| X29 (b) | d029:47 to 57, and day 27 rice | No. Nobody has timed anything before it. |
| X30 (a) | d030:49 to 55, 59 to 65 | Not by the day. Its own stem says that both move (table). |
| X30 (b) | the same lines | No. |
| X31 (a) | d031:46 to 50 | No. The key now asks for numbers on both sides of 0. |
| X31 (b) | d031:38, 46, 66 | No. |

A student who picks Y in X31 (a), or C in X28 (a), can still earn (b), so no slip is charged twice.

## Day by day

| Day | Minutes | Preparation | Marking after class | Could a substitute teach it at 7 a.m.? |
|---|---|---|---|---|
| 27 | 50; Warm-up 0.9 over, the speaker round 13 of 15 | 15, the evening before | 15 of unit 1, nothing new | Yes, if the kits were made: "This takes about 15 minutes, after class on day 26." |
| 28 | 50, fits | 8 | 15 of unit 1, nothing new | Yes: "Put item 1 and the Joined cushion page at each seat." |
| 29 | 50, fits | 13 | 15 of unit 1, nothing new | Yes: "Tables spend three minutes on each maker, and jobs move one place each time." |
| 30 | 50, fits (Groups 1 + 12 + 2 + 3 = 18) | 10 | 15 of unit 1, nothing new | Yes: "Tables spend four minutes on each maker." |
| 31 | 50, fits (On your own 11 + 4 + 5 = 20) | 8 | 15 of unit 1, nothing new | Yes: "Uncover the record on the board", and the steps after it. |

## Browser checks

The OpenSciEd unit 8.2 page in the credit lines was not opened. No other claim rests on a web page.

## For the layer above

- Whether a small speaker at a quiet talking level moves rice from beside the bowl can only be settled by a trial. The pages have a fallback.

<!-- read-hashes {"day:science-grade-8:27": {"courses/science-grade-8/u02-1/d027.md": "5e24370bc190ccde"}, "day:science-grade-8:28": {"courses/science-grade-8/u02-1/d028.md": "3cd718c8c51cfb28"}, "day:science-grade-8:29": {"courses/science-grade-8/u02-1/d029.md": "594411c96617448b"}, "day:science-grade-8:30": {"courses/science-grade-8/u02-1/d030.md": "357f90ed6fd3573e"}, "day:science-grade-8:31": {"courses/science-grade-8/u02-1/d031.md": "a45f154185c52259"}} -->
