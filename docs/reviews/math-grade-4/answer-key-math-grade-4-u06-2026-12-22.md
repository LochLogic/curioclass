# Blind key read: math grade 4, unit 6

Run: math-grade-4-u06-20261222-1. Items: 34 (17 exits, 7 saved problems, 10 parts of the day 94 assessment). Solved cold: 34. Unsolved: 0.
Result: every number I found agrees with its key. 10 items have a blocking fault in what the key takes or in what the sheet asks: s06-X81, X89, X91, X92, X93, P2, P5, P6, E2a, E2b. The other 24 pass.

## Exposure

None. The packet and the sheets show no answer. Files opened before reveal: the job file, docs/pipeline/briefs/key-read.md, the directions file for unit 6, packet.md, its 11 different pictures, answers.csv, and, through `keyread.py view --for`, the student sheets exit-77 to exit-93 and exit-95. Unit C was revealed and closed before this run was packed, and nothing in it answers an item here. AGENTS.md was read in that gap. After reveal I searched scripts/lesson.py and scripts/keyread.py for the print page width.

## Blocking

1. **s06-X81, a true "no" is refused.** Part (b) says "Tell if your answer makes sense. Tell why." A student with 44 in (a) who writes "No, 44 is far from 100" is right about their own answer and has caught the error. The step takes only yes, so one error is also taken off twice. Stage: data (steps).
   - Old: `A yes, with a true reason such as 109 being close to the estimate.`
   - New: `A yes, with a true reason such as 109 being close to the estimate. If the total is wrong, judge this part by the student’s own total. A true no, such as “44 is far from 100”, counts.`
2. **s06-X89, an equal name is refused.** The stem names no form. 17/8 + 11/8 = 28/8 is a usual grade 4 way, and 28/8 is not taken. Stage: data (steps).
   - Old: `A true equation for the total, with 3 4/8 or 3 1/2 hours.`
   - New: `A true equation for the total, with 3 4/8 hours or an equal name, such as 3 1/2 or 28/8.`
   - Old: `A true equation for how much longer, with 6/8 or 3/4 hour.`
   - New: `A true equation for how much longer, with 6/8 hour or an equal name, such as 3/4.`
3. **s06-X91, an equal mixed number is refused.** The stem asks for a mixed number. 2 4/5 is one. Stage: data (steps).
   - Old: `A true multiplication equation, with the total 2 8/10 feet as a mixed number.`
   - New: `A true multiplication equation, with the total as a mixed number, 2 8/10 or 2 4/5 feet.`
4. **s06-P6, an equal name is refused.** The stem names no form, and 7/6 + 16/6 = 23/6 is right. s06-P7 lists both of its forms, so the single form here reads as closed. Stage: data (steps).
   - Old: `Equation: a true equation that gives 3 5/6.`
   - New: `Equation: a true equation that gives 3 5/6 or an equal name, such as 23/6.`
5. **s06-X92, fair words are refused.** The blank in "The perimeter of B is ____ as the perimeter of A" takes only two quoted phrases. "2 times as much" and "2 times as great" are also true. Stage: data (steps).
   - Old: `and “2 times as long” or “twice as long”, with no unit on the 2.`
   - New: `and “2 times as long”, “twice as long” or other true words, such as “2 times as much”, with no unit on the 2.`
6. **s06-X93, a number is scored that is not asked for.** Part (d) says "Mark and label the border for B on the scale." The printed scale labels the other border with the letter A, so a careful student writes B at the halfway mark. The step needs the number 144. Stage: data (stem) and page (exit-93.md).
   - Old: `(d) Mark and label the border for B on the scale.`
   - New: `(d) Mark the border for B on the scale. Label it with the number of inches.`
7. **s06-E2a, a mark for a part that is not asked for.** The stem says "Draw and label a tape." One tape of five 18s with g for the whole is a right tape for the green set. The step also needs a part for blue. s06-E2c and s06-X95 take one tape. Stage: data (steps).
   - Old: `A labeled tape with one part for blue and five parts of 18 for green.`
   - New: `A labeled tape with five parts of 18 for green. One of these parts, or a part beside them, can stand for blue. A blue label is not needed.`
8. **s06-E2b, the same fault.** Stage: data (steps).
   - Old: `A labeled tape of eight equal parts for red, one part for yellow, and 96 for the whole.`
   - New: `A labeled tape of eight equal parts for red, with 96 for the whole. One of these parts, or a part beside them, can stand for yellow. A yellow label is not needed.`
9. **s06-P2 and s06-P5, the printed line is shorter than the key says.** The key gives six spaces of 3 centimeters, with marks up to 3 millimeters off, on a line of 18 centimeters. The drawing is 7.847 inches wide with `max-width:100%`. Student pages print in a body 7.3 inches wide (scripts/lesson.py, CSS), and exit-86.md and exit-90.md carry no page style of their own. So the line prints about 16.7 centimeters long and six equal spaces are about 2.8 centimeters. Right marks drift past 3 millimeters by the second mark. Stage: page. Under the title of exit-86.md and of exit-90.md add:
   - New: `<style>@page { size: letter; margin: .3in; } body { max-width: none; }</style>`
   The width comes from the page source and the style, not from a sheet measured by hand.

## Small

1. **An error can be taken off more than once.** In s06-X84, X85, X87, X88, X91, X92, P3, P4, P5, P6 and P7 a later mark uses an earlier number, and no step says to judge by the student's own number. s06-X82 and s06-X93 do say it. A wrong number is still wrong, so no right answer is refused. Add to each row's steps: `If an earlier number is wrong, judge the later parts by the student’s own number.`
2. **s06-X90, wrong answer A.** The row says only `1,800`. It is error A when it is t (2,400 take away 600), but 1,800 milliliters in the table would be error E. New: `1,800 for t`.
3. **s06-X92, unit in (b).** Only (a) asks for a unit. The second step prints centimeters with every number. Old: `B is 6 centimeters by 10 centimeters, with a perimeter of 32 centimeters.` New: `B is 6 by 10, with a perimeter of 32. The unit is not needed in (b).`
4. **s06-E3b, the second unit is not named.** The stem gives liters only. A child can take milliliters from (c) just below, or from the unit's work, so it can be done. Old stem: `Fill in the table for 5, 7 and 11 liters.` New: `Fill in the table to change 5, 7 and 11 liters to a smaller unit.` The step would then name milliliters as the unit of this unit's work.
5. **assessment-packet.md, side 2, order.** The left column prints 2 (d), then 3 (b) and 3 (c). The right column prints 3 (a). Under 2 (d), the letters (b) and (c) look like parts of question 2. New labels in the left column: `<b>3.</b> (b)` and `<b>3.</b> (c)`. The large print is in order.
6. **exit-89.md, problem 6 scale.** It is also 7.847 inches wide and prints smaller. The ticks shrink with it, so s06-P6 is still true. The same style line would keep it at full size.
7. **s06-X87, "the number".** "Show how you break the number apart" does not say which number, and the key means 12. The key takes 12 + 12, so splitting 2 feet also passes. No change needed.

## Item by item, where I looked hardest

- s06-X78, s06-E1a: both sentences are asked for, and the stem names the words.
- s06-X79, s06-X95: division equations are taken.
- s06-X80: "a tape for both rolls" asks for both, so scoring both is fair.
- s06-X83, X90, E2c: no unit on the number of times. A child who writes no unit passes.
- s06-X84, s06-P1: the scales are 16 centimeters long and fit the page, so 2 and 4 centimeters stand for 1,000 meters. The wider tolerance for a mark is fair.
- s06-P3, s06-P4: the scales are even and carry no mark the student is told to make.
- s06-P7: 15/8 and 1 7/8 are both taken. The scale has no eighths, which the student cuts.
- s06-X91: the scale prints tenths, and the student makes only the jumps.
- s06-X93: the scale does not print the halfway mark.
- s06-X83: the ruler starts at 0 and the strip ends at 7. Ten spaces are 10 centimeters.
- s06-E3a: amounts without a unit word pass, since the row names the unit.
- Error letters: each letter is used for one kind of error across the unit, and the numbers follow from it (for example 435 is 640 take away 205, and 37 packets is 300 shared by 8).
- No sheet, slip or drawing gives its own answer or another item's.

## My own errors

None in the answers. In s06-X93 I wrote the number at the mark without seeing that the stem does not ask for it. I found that when comparing.

## Not checked

- The key page, the day pages and the course's error list: the job keeps those closed until both runs are closed.
- Whole pages as printed. I saw each drawing as a picture and each sheet as its page source.
- The full-read checks of step 6, since this is a read of named items.
