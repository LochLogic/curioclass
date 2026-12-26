# Context reads: math-grade-2 units 3, 5, 6, 8, 9 and C (2026-12-22)

These items had already passed a key read, and the page around them changed later. For each page the reader looked at the change (the whole page where no earlier text was found), solved the items again where the change touched them, and checked the key, the room and anything given away. The pages came from `keyread.py ctx list`. The reader wrote and fixed none of these pages.

Printed and looked at: all eleven exit slips, calculation-check-f, tracks-D, station-cm, station-in, recheck-m, both midyear sheets, and the day 145 and 147 sheets. All eleven exit slips fit one side. The other station and recheck pages carry the same one-label change and were read as text, not printed.

**Result: every page holds. No blocking fault.**

## Unit 3 (9 pages)
- station-cm, station-ft, station-in, station-m, recheck-cm, recheck-ft, recheck-in, recheck-m: "Known length" is now "Benchmark length". The keys score an estimate made from a checked benchmark, so the new label asks for what they score. The estimates still work: 2 spans of 10 cm, 6 feet, 3 spans of 6 inches, 2 meters; rechecks 20 cm, 4 ft, 12 in, 3 m. No number is printed.
- tracks-D: "Measure each one in centimeters." is new. It now asks for the two readings that s03-D scores (29 cm and 12 cm). 12 + □ = 29 still has its own box. Nothing gives a reading away.

## Unit 5 (2 pages)
- calculation-check-f: only "Invented for practice." was added. 77, 94, 43, 25. Still one side.
- exit-82: the same added line. 891 and three jumps of 5 give 896, 901, 906. Three flag boxes.

## Unit 6 (2 pages)
- exit-105 (whole page): the coins are a dime, a quarter's eagle side, a large nickel and a quarter's face side, so the second and fourth pay 25 cents. 10 + 25 + 5 + 25 = 65 cents. Each coin has its own line and the total has a blank. No name or value is printed.
- exit-108: "Price" is now "Total", as the teacher reads it and the key says. 84 − 13 = 71 dollars, the first choice.

## Unit 8 (1 page)
- exit-135 (whole page): nine clips and five clips. Moving two makes 7 and 7, so 7 + 7 = 14. One equation box. The 14 is not printed.

## Unit 9 (7 pages)
- exit-150: the two tools now stand apart, so one can be circled. Centimeter ruler. The estimate line and the Exit box items on the day page are untouched.
- exit-152: smaller margins only. 709; 6 hundreds, 10 tens, 9 ones; seven hundred nine; 700 + 9.
- exit-153: smaller margins, and Yes and No stand apart. Both pictures are 643. All five answers hold.
- exit-154 (whole page): 579 + 247 = 826 and 68 − 39 = 29. Each place has a column with room for quick marks, and the total has its own box.
- exit-155: three place columns and a taller box. 58 + 26 = 84, so 858 + 26 = 884.
- exit-158: smaller margins, and the tape choices stand apart. Tape I, 22 low notes, 55 in all.
- exit-159 (whole page): □ − 19 = 36 gives 55, split into 19 and 36. A bar fits the drawing box.

## Unit C (3 pages)
- midyear-labels: the full roll is now ten pieces of 100 cm in place of "one thousand cm". The eight items here are untouched: 401, 698, 637, 673, 809, four hundred six, 800 + 60 + 3, 747.
- midyear-roll-stamps: the expanded form line now has four blanks. The items here are untouched: 600, 0 and 5; 1 hundred. The labels sheet is collected before this one opens, so "1000 cm" here gives nothing away.
- year-directions (whole page): each cue matches its item word for word. All 41 items named were solved again from the cues and their sheets, and all agree with the key. Covers and collecting come before anything that could give an answer away.

## Small faults (none stops a pass)
1. **exit-105, page.** The credit starts on the same line as the "cents" blank, at nearly the size of the task. Change: put `<div style="clear:both;font-size:8pt;margin-top:.5em">` and `</div>` around the credit in place of `<small>` and `</small>`. If the builder writes that line, make the change there.
2. **exit-105, page.** The cue says to write the total "in the border", but the total blank is in its own box under the coins. The word "cents" marks it, so a child can do it. Change: move the `<div class="u6-cell">cents ...</div>` box inside the coin border, under the row of coins.
3. **exit-159, page.** The story box (s09-X159) and drawing box (s09-X159b) are .6 inch high, and about an inch of the slip is empty. Change: `min-height:2.4em` to `min-height:3.2em` in both.
4. **year-time, page (not one of the changed pages).** It prints a second side with only the footer. Change: in both clock drawings, `width="240"` to `width="215"`, then print it again.

Not checked: physical strips, tracks and routes, the private keys' print, and the text of older versions that could not be found.

## Later the same day

| Page | Change | Verdict |
| :-- | :-- | :-- |
| courses/math-grade-2/u06-5/d110.md | "Written strategies." is now "Strategies." and the last line of side 1, for adults, is gone | Holds. No item changed. The teacher page still gives the adults that job. |
| courses/math-grade-2/u08-3/year-time.md | The two clocks are a little smaller | Holds. The sheet prints one side and both clocks read clearly. No answer changed. |

No blocking fault. Unit 1 was not read: a teacher is reviewing it.
