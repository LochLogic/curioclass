STATUS: PASS
Line: days science-grade-8 1-6

0 FIRM, 14 SOFT. Substitute: 6 yes, 0 no. Second read, worktree at f51840ca0.

## What was read and checked
- Read whole: days 1 to 6, opener, readiness check, day 6 exit page, bump record, phone drawing, family note, the section plan, the unit plan, DEFAULTS.md, and every data row for days 1 to 6. Rows for section 1.2 were ignored.
- Every item was solved before its key was read. Every key is right, and every exit has one right set of answers.
- Printed and looked at as PNG: student pages, exits, all pieces, and the teacher, at-home and key pages of all six days. Student pages are 2 sides each, and each half slip fits.
- Minutes: every day adds to 50. Marking for 30: 10 minutes every day. Prep is 5 to 15 minutes; the hour for building kits is stated in the opener and on day 4.
- scripts/kit21.py check: 6 days, 0 failures. scripts/printday.py check: 15 items read, all print on their own day. Lesson checks on the six days and all pieces: no failures. The whole course gate was not run.
- The first read was opened only after this judgment was made.

## The two FIRMs of the first read
| First FIRM | Now | Any new fault from the mend |
|---|---|---|
| Day 2 question 1 put the push arrow on the "after" picture | Mended. items.csv:10, the three-column table on the page, the key, d002.md:36 and u01-1.md:70 all say "while they touch". | None |
| The bump record's pictures contradicted its table | Mended. In picture 3 the cart is where it was in picture 2 (stopped), and the bag has moved on and keeps its flat side. The table says "stopped", "slid about 1 centimeter" and "dent stayed". | No contradiction. The drawn slide looks longer than 1 centimeter (SOFT row 9). |

The first read's SOFT mends that I met (three taped steps on day 6, "no change seen" said before the first roll, covered board, "none stayed changed" in the key, named pairs, one energy place in question 3) made no new fault.

## Findings
Short names are in courses/science-grade-8/u01-1/. CSV files are in data/plans/science-grade-8/.

| file:line | FIRM or SOFT | issue | exact fix |
|---|---|---|---|
| d002.md:34, 67 | SOFT | The readiness check goes back to students on day 2, and day 5 needs the drawing on its back. Only the student page is told to go in the folder. | In line 67: "Each student keeps the page and the readiness check in the folder. Day 5 uses the drawing on the back of the check." |
| d001.md:52 | SOFT | The six rules are read "after 11 minutes" and signing takes "the last two minutes" of 13, so reading and fixing have no time. | "After nine minutes, read the six rules aloud." |
| d002.md:44 | SOFT | Four and three minutes fill the 7-minute block, and an answer is then read aloud. | Give three minutes to each question, and the last minute to the answer. |
| d002.md:40 | SOFT | The second case, a box that slides past while two people push it equally, slows on an ordinary floor. | "a box that slides past on smooth ice while two people push it equally" |
| d002.md:135 | SOFT | The bent-ruler pictures use unlabeled motion arrows on the day that teaches force arrows. | Label them "moves", or add "These arrows show motion, not a push." |
| d003.md:63 | SOFT | "Begins with 'because'" describes a sentence nobody will write. | "a sentence that contains 'because.'" |
| d003.md:96 | SOFT | "New word: observe", but d001.md:85 already lists it. | Move "observe" to the review words. |
| d004.md:59 | SOFT | Two parts. Thirty students choose from sticky notes that many cannot read from their seats. And the small group is asked what to measure for "The ball wanted to stop", which has no measure. | Add: "Students may use the notes left at their table." Say of that sentence: "Nothing could measure it, so it is not an idea to test." |
| bump-record.md:18 | SOFT | The bag slides about a quarter of the cart's length in the pictures, more than the table's 1 centimeter. | Print "Not to scale." under the pictures. |
| d004.md:102; d005.md:58 | SOFT | "Nearly" (one right number and a good reason) overlaps "not yet" (chooses 2 or 4). Day 5 then says that the whole pile "chose something that had no measure", but a student who chose the price chose something with a measure. | Day 4: "Not yet" chooses 2 or 4 and gives no good reason. Day 5: add "For a student who chose the price, ask, 'Would a cheaper suitcase hit the curb any differently?'" |
| wrongs.csv:31 | SOFT | The wrong answer holds still the thing being tested. It carries letter D, which is changing mass and force together, and the key prints that meaning. | Clear the letter and write "No unit 1 letter." |
| items.csv:29 (s01-P4-5) | SOFT | The sample keeps "the same ramp height", while the sample for question 3 changes "how high the cart starts on the ramp". A parent or substitute may think they conflict. | "the same two carts, and the same floor" |
| errors.csv:3 | SOFT | Says to use "all seven minutes" of the parcel repair. Day 2 gives six. | "all six minutes" |
| items.csv:43 (s01-X6) | SOFT | Part (a) can mostly be filled by copying the stem. Part (b) carries the thinking. | No change is needed now. If it is rewritten, describe the wheel's motion in part (a) only by where it is before and after. |

## Two faults readers miss most
I searched every page and piece in the section folder for flowerpot, stone, soil, suitcase, curb, foam, wheel and rubber block, and read each page students hold. Each case turns up in the days only when the ticket is handed back the next morning, after the exit.

| Exit question | Where it is taught | Is the answer in anything students hold or see before it? |
|---|---|---|
| Day 1, first model | Not marked right or wrong. d001.md:44 says that two things push on each other. | No. Nobody draws an arrow on the phones. |
| Day 2 (a) the arrow | d002.md:36, 44 | No. No baskets before it, and the board is erased. |
| Day 2 (b) two places for the energy | d002.md:36, 44 | The method is on their page for a car and a book. The case is new. |
| Day 3 (a) same and different | d003.md:57 | No. No pots, paving stones or soil. |
| Day 3 (b) observed or an idea | d003.md:47 to 51 | No. The board is cleared at line 71. |
| Day 4 (a) which two | The three checks in Launch, d004.md:41 to 47 | No suitcases before it. The board is covered at line 69. |
| Day 4 (b) why one does not fit | d004.md:46, 47 | No. |
| Day 5 (a) the motion, and when | d005.md:42, 56 | The method is in their plan for carts. No curling stone before it. |
| Day 5 (b) the foam, during and after | d005.md:42, 56 | No foam before it. |
| Day 6 (a) four boxes | d006.md:52 | No soft wheel or rubber block before it. Records are put away. |
| Day 6 (b) the open box, and a way | d006.md:42 | The method only. The recording is off and the board is covered at line 66. |

## Could a substitute teach this at 7 a.m. from this page alone?
| Day | Answer | The sentence that decides it |
|---|---|---|
| 1 | Yes | "Read the nine rules on side 1 aloud, about one minute each." |
| 2 | Yes | "The arrow starts on the thing that is pushed, and it points the way the push goes." |
| 3 | Yes | "We call it observed only if someone saw it or measured it." |
| 4 | Yes | "If nobody did, they say what to measure." The odd sentence in that group is a SOFT row. |
| 5 | Yes | "With no carts, read bump 1 of the printed record aloud, and say that it is weaker evidence than watching." Kits must already be made. |
| 6 | Yes | "Set out the six lanes as on day 5, and roll one cart down each." With no camera, the mended pictures now serve. |

## Sources and browser checks
- Connecticut safety handbook: downloaded and its text searched. It supports each claim in sources.csv row 001A: impact-rated eye protection for projectiles, cleaned after each use; hair tied back; no tasting; hands washed; care with strong magnets; never looking at the Sun; students read and sign before lab work.
- OpenSciEd Unit 8.1, lessons 1 and 2: checked in the local copy of the storyline and handouts. The credits name the right lessons.
- **Browser check:** the CC BY 4.0 license of that unit. The saved unit page does not state it.
- Earlier grades: the ledgers support grade 5 force arrows (day 62), grade 6 kinetic energy (day 37) and the grade 7 heater.

## Faults in the layer above and in the printer (not counted)
- docs/courses/science-grade-8/s01.md:32 puts readiness in the last ten minutes of day 1. The exit follows it.
- s01.md:201 gives each exit three minutes. The days give five.
- s01.md:283 levels the ramp with folded paper. The section uses books.
- Printer: the at-home pages list a wrong answer under "Samples" with no label. On day 2 a parent reads "The arrow starts on the car and points at the box" as a sample answer. Label it "A wrong answer to expect". This affects every day page, not only this section.
- Printer: the day 1 at-home page prints no answers to the readiness check, and its Print row does not name the check or the phone drawing.
- Printer: the adapted credit on the bump record and the day 6 exit does not show in the printed foot.

<!-- read-hashes {"day:science-grade-8:1": {"courses/science-grade-8/u01-1/d001.md": "6a3f380eb2b41516"}, "day:science-grade-8:2": {"courses/science-grade-8/u01-1/d002.md": "5362a3dc0badb4f4"}, "day:science-grade-8:3": {"courses/science-grade-8/u01-1/d003.md": "e3cd69c9b660afbc"}, "day:science-grade-8:4": {"courses/science-grade-8/u01-1/d004.md": "f40d513316f391c8"}, "day:science-grade-8:5": {"courses/science-grade-8/u01-1/d005.md": "be36ccab39003c5d"}, "day:science-grade-8:6": {"courses/science-grade-8/u01-1/d006.md": "36f314c1b393475f"}} -->
