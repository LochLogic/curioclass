# Blind key read: math grade 4, unit 6, changed items, 2026-12-23

Run math-grade-4-u06-20261223-1. Three items were packed with `--changed`: s06-P1, s06-P2 and s06-P5. All three were solved cold. The reader fixed nothing.

**Result:** no blocking fault. Two small points are listed below.

## Exposure

None. Files opened before reveal: the job file (_scratch/r2m/briefs/KEY-READ.md), docs/pipeline/briefs/key-read.md, and this run's packet.md and answers.csv. No page was opened with `view`: the directions file in the packet describes each sheet, so no sheet is linked to these items in this run.

## Answers compared

| Item | Reader's answer | Key | Match |
| :-- | :-- | :-- | :-- |
| s06-P1 | 4,000 - 1,650 = 2,350 meters; marks 0 to 4,000 by 1,000; sign a little past halfway from 1,000 to 2,000; the rest marked | same | yes |
| s06-P2 | 6 x 2,000 = 12,000 milliliters; six spaces of 3 cm, 0 to 12,000 by 2,000 | same | yes |
| s06-P5 | 48 ounces; 48 / 8 = 6 packets; six spaces of 3 cm, 0 to 48 by 8 | same | yes |

After reveal, the three printed sheets (exit-84, exit-86, exit-90) were read. Their words match the stems, and their lines match the directions file.

## Would two teachers give the same marks?

The look-fors were judged with the marking rules in the two section openers, the day pages and the Unit 6 Record.

- **s06-P1: yes.** The equation must find 2,350, and the addition form is accepted. The word "meters" is printed, so the unit is a yes for any answer not written in another unit. On this line 1,000 meters is 4 centimeters, so the allowed 3 millimeters still keeps the sign past the halfway point.
- **s06-P5: yes.** The equation part needs both 48 ounces and 48 / 8 = 6. A student who writes 24 ounces and 24 / 8 = 3 gets a no for the equation, and the scale is judged by 24. Both units are printed.
- **s06-P2: yes for the usual sheets, and the same score for the unusual ones checked.** Single yes or no marks can differ in the cases below.

## Small points (logged, not blocking)

1. **s06-P2, an answer of 12 liters.** The look-fors and the record do not say the same thing.
   - Equation: the look-for wants an equation "that finds 12,000". The record and the opener say a right answer in another unit is a yes for the equation.
   - Unit: the look-for accepts milliliters "on the scale". The record and the opener say an answer in another unit is a no for the unit.
   - Why small: the opener names this exact case, 12 liters for 12,000 milliliters. The look-fors alone give a no for the equation, and the record rule alone gives a no for the unit. Each gives a score of 1. Only a teacher who mixed the two could give a 2.
   - Stage: data (the item's look-fors).
   - Old: "Equation: a true equation that finds 12,000."
   - New: "Equation: a true equation that finds 12,000 milliliters or 12 liters."
   - Old: "Unit: milliliters, with the answer or on the scale."
   - New: "Unit: milliliters, with the answer, or on the scale if the answer has no unit. An answer in liters is a no."
2. **s06-P2, a wrong answer with a scale that fits it,** such as 12 milliliters with 0 to 12 by 2, or 1,200 milliliters with 0 to 1,200 by 200. The record says to judge the scale by the student's own number. The look-for names only 12 liters, so a teacher could read it as a no for the others.
   - Why small: the equation is a no and the unit is a yes either way, so the score is 1 and the circle is on the equation either way.
   - Stage: data (the item's look-fors).
   - Old: "Accept 0 to 12 by 2 if the answer is 12 liters."
   - New: "If the answer is wrong or in liters, judge the scale by the student's own number."

## Answers in view

Judged by the rule of 2026-12-23. The day pages put pages away, turn the wall list to the wall and erase the board before each saved problem. The class examples on days 84, 86 and 90 use other numbers and other stories. No answer to these three problems is shown or said beforehand in the parts of those days that were read.

## Reader's own errors, unsolved items and limits

- Own errors: none. Unsolved: none.
- Not checked: the other items of the unit, the full reuse check and source rows (full reads only), the student practice pages, the built PDF pages and the printed form of the record.
- One ledger search each for "clay" and "jug" showed no reused saved problem. The "jug" search was cut to its first 20 lines.
- Unit facts (1 kilometer is 1,000 meters, 1 liter is 1,000 milliliters, 1 pound is 16 ounces) were judged from knowledge. No source was opened.
- Two choices beyond the brief's wording: Python and the search tool were used after reveal to find the marking lines in the unit 6 pages, and parts of scripts/lesson.py were searched to see where look-fors print.
