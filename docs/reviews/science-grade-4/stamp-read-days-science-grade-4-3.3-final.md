STATUS: PASS
Line: days science-grade-4 48-50

Read in full: the section plan u03-3.md, d048, d049, d050, all 15 pieces, DEFAULTS, LESSON-DAY, the unit plan s03.md, and the section's rows in days, items, wrongs, errors, handbacks, materials, parts, sources and source-map. Also read days 47 (teacher and student pages) and 51 for the hand-offs, and the engine rules in ENGINES.md. Every key was solved again by hand: 100, white-black-white, 110, white-white-black, 0100 (0010 by columns), and tap-tap-clap-tap-clap. The three outside source pages were opened. The voice, picture-grid, research, peer and testing claims hold; the NASA paragraph supports binary data becoming an image but says nothing on reading order, and no page claims it does. Minutes sum to 45 on each day and 35 at home. Student pages were built and looked at.

Verdict: the days teach the goal and the exits are right and not given away. Six FIRM faults were found; five are fixed. One remains in items.csv, a wrong fallback letter that prints on the day 48 answer key and home view. With that one word changed, nothing FIRM is left.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| data/plans/science-grade-4/items.csv s03-P48-research, steps | FIRM | Prints "Fallback Q is explicitly invented" on the generated key and home view. The record is R everywhere else; no Q exists in the unit. | No, see For the lead |
| d048.md, d049.md, d050.md student pages | FIRM | Sentence answers had a printed blank about a quarter inch wide, including the source claim first scored on day 55, the criterion, limits, endings, shared rules and suggestion. | Yes, real lines; still two sides each |
| d049.md:19, 27, 47; d048.md Tomorrow | FIRM | Day 49 returned some day 48 answers but kept the source and research originals. All of them are on one two-sided sheet. | Yes, the whole sheet goes back, then is collected for day 51 |
| d050.md:26 | FIRM | Children wrote the THREAD ending "from memory" on the back of the quilt sheet, where the THREAD rule is printed. | Yes, Side 2 up, write in the margin, then turn over to check |
| exit-d049.md:19 | FIRM | A stray "Evidence labels" line asked for something the item and key do not have. | Yes, line removed, drawing box made taller |
| d048.md and d049.md At home | FIRM | The day 49 answer to expect named a "stated duration" the quilt case does not have. The child was also asked for limits nobody at home had given (days 48 and 49). | Yes |
| d049.md:35, 39 | SOFT | "Marks" the criterion and limits means writing them from the board. | No |
| d050.md:6 | SOFT | "Flashlight and timer stay stored until day 51"; day 51 keeps the flashlight stored. | No |
| d048 to d050 | SOFT | No "Safety and set-up" heading (LESSON-DAY asks for one in science). The controls are in Before class and the parts. Many other days in the course lack it too. | No |
| teacher-key.md:33 and items s03-X50a steps | SOFT | "One point:" on an unscored exit. | No |
| generated d049 exit ticket | SOFT | Gives two lines for a drawing task. Print the exit-d049.md piece, which has the box. | No |

RIPPLE: day 51 still gets the source and research notes it returns. None beyond that.

## For the lower layers

Nothing.

## Fixed and re-checked

All changed text was read again. The student pages were rebuilt after the line changes and looked at: two sides each. chk.py on science-grade-4/u03-3/ gives 0 failures in every file of the section. The course-wide "reuses the numbers" lines for s03-X50a (0 and 1 as the fixed key) and "day 56: no exit question" are not from these edits.

## For the lead

1. FIRM. File data/plans/science-grade-4/items.csv, row s03-P48-research, column steps. Old: `Fallback Q is explicitly invented.` New: `Fallback R is explicitly invented.` Then this report can turn to PASS.
2. SOFT. File data/plans/science-grade-4/materials.csv, row "proposal tables and peer slips", column note. Old: `proposals.md uses BEND/ROLL/PRESS three-message tables; peer-response.md supplies fresh personal proposals before team assembly.` New: `proposals.md uses EDGE/CENTER/CORNER three-message tables; peer-response.md supplies fresh BEND/ROLL/PRESS proposals before team assembly.`

## Lead note, 2026-12-22

The one open FIRM was the data word above (items.csv s03-P48-research, steps). The lead applied the exact fix, Q to R, and the reader stated that the days pass once it is changed.

<!-- read-hashes {"day:science-grade-4:48": {"courses/science-grade-4/u03-3/d048.md": "56c14477a129cf30"}, "day:science-grade-4:49": {"courses/science-grade-4/u03-3/d049.md": "4ef8d2e6c8060d72"}, "day:science-grade-4:50": {"courses/science-grade-4/u03-3/d050.md": "cf505cfd6caafee0"}} -->
