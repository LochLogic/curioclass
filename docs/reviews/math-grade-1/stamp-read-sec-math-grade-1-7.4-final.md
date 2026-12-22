STATUS: PASS
Line: section math-grade-1 7.4

Read cold: the section plan docs/courses/math-grade-1/u07-4.md in full, every piece in courses/math-grade-1/u07-4/, and days 141 to 150. Judged against the days, items, wrongs, handbacks, materials and errors rows for the section, DEFAULTS.md, ENGINES.md and s07.md (s07.md by the lines that name this section, not end to end). By script: every drawn clock hand on the exits, the R4 record and cards, S2 and the practice cards; the counting page (114), cards 10 and 11, the strategy double frame and the exit-150 ribbon (9). By hand: every numeric answer, the equal shares, the lengths and the error letters. The student pages were then built and printed to PDF and looked at, which found faults the source did not show. After the fixes below, the pictures and keys agree.

| file:line | FIRM or SOFT | kind | what was wrong | the exact fix |
|---|---|---|---|---|
| display-147-stories-2.md, card 12 | FIRM | key | The picture put the `?` on the part of Bo's bar before the 4, which is Jo's 11. The picture answered 11 (error E); the key says 15. | Redrawn: Bo's whole bar holds the `?`; 11 and 4 more sit above it. Fixed. |
| s1-share-supplement.md | FIRM | figures | The scored S1 page printed with no circles and no rectangles: the page builder moved the shapes out of the drawing because the drawing sat on the same line as two paragraphs. No child could do S1. | Blank lines put around each drawing. It now prints both pairs. Fixed. |
| counting-148.md | FIRM | figures | The fourth group of ten ran off the right edge, so the 114 squares could not all be counted. | Squares set at 11 point; all 114 print. Fixed. |
| display-147-numbers.md, box 9 | FIRM | key | The crayon printed longer than both rows of squares, so neither row measured it. The key says the bottom row. | Crayon redrawn with a line that prints the same length as the seven squares. Fixed. |
| display-147-numbers.md | FIRM | gate | It printed on three sides; the cap is two. | Space around the lines reduced; type size unchanged. Two sides. Fixed. |
| exit-150.md, slip 1 | FIRM | key | The turned "square" printed taller than wide, so its corners were not square. The key says yes. | A true square, drawn on its corner. Fixed. |
| exit-149.md, exit-150.md | FIRM | layout | The number of slip 4 (149) and slip 3 (150) printed on the page before its slip, so a cut slip lost its number. | The number now stays with its slip. Fixed. |
| u07-4.md field 4 | FIRM | contradiction | It gave 7:30 to the repair and 9:30 to transfer. items.csv, day 150, exit-150.md and the key do the reverse. It also named an 11:00 face that day 150 never uses. | 9:30 for repair, 7:30 for transfer; the 11:00 sentence is removed. Fixed. |
| u07-4.md, Day 141 | FIRM | contradiction | The Together, On your own and Partners tasks were not the ones in items.csv and the clock cards. | Rewritten to match: 10:00 long hand, six o'clock short hand, "12"; 1:00 and 5:00 started clocks; swapped hands fixed, then the digits. Fixed. |
| u07-4.md, Day 142 | FIRM | contradiction | Together 1, On your own and Partners named other pictures and another start than items.csv and the motion cards. | Rewritten to match: 4:30, 5:00, 3:30 in order C, A, B; start from half past three; the half turn and the strip. Fixed. |
| u07-4.md, Warm-ups 141, 143, 144, 145 and field 8 | FIRM | contradiction | Old numbers (14 take away 6; 62 on day 144). items.csv has 12 take away 4, 11 take away 3, 48, and 13 take away 7. | Numbers changed to items.csv. Fixed. |
| u07-4.md, E141c and Day 141 exit; exit-141.md note | SOFT | timing | 45 seconds for each of six oral reads does not fit beside the written parts. Day 141 gives about 20 seconds each. | Say "about 20 seconds each". |
| clock motion cards, one-hour strip | SOFT | exit | The strip already prints the midpoint line that s07-P142-o3 asks children to mark. Practice only. | Remove the printed midpoint. |
| quiet-practice.md with day 146 | SOFT | layout | "Fold the marks row under", but the marks sit beside the shapes. | Put the marks in their own row below. |
| display-147-stories.md, card 4 | SOFT | layout | The words print on side 1 and the picture on side 2. | Keep the card together. |
| exit-150.md, slip 2 | SOFT | wording | The printed words differ slightly from the item stem. | Use the stem. |

Counts: 11 FIRM (all fixed), 5 SOFT (left).
Items whose printed task or key changed: pictures only, on sC-E147-12, sC-E147-22, sC-X150-shape, the 114 squares on counting-148.md and the S1 items. No words or keys changed.

Not checked: the full course gate, and any page on real paper.

## For the lower layers

See the day report. Nothing FIRM is left open.

## For the lead

None of these blocks this section.

- **Pages in other sections lose their drawings in the same way as S1.** A read-only scan of all 2,156 pieces with drawings found 59 where the page builder moves some or all shapes out of the drawing: 34 in math-grade-1 (u01-1, u02-1 to u02-4, u05-1 to u05-4) and 25 in math-grade-2 (u04-1 to u05-3). Examples: math-grade-1 u02-1/exit-18.md keeps 0 of 19 shapes, u05-1/readiness.md 0 of 59; math-grade-2 u05-3/collection-practice-picture.md 0 of 152. I printed only S1, not these 59. Fix each by putting a blank line before and after every `<svg>`, or fix it once in scripts/lesson.py `build_piece`. scripts/lesson.py check does not catch it.

- data/plans/math-grade-1/items.csv, row sC-E147-13, `steps`: old text "a bar labeled Tia 16", new text "a bar labeled Tia 14". The stem, card and key all use 14.
- s07.md field Response says "correct two clocks"; day 150 has one clock starter.

## Fixed and re-checked

- Every changed line was read again. The new plan lines match their items.csv rows, and card 12's bar ends line up.
- The six changed student pages were printed again and looked at.
- scripts/lesson.py check, limited to this section's days and pieces: 0 failures.
- scripts/unitplan.py check math-grade-1: PASS for docs/courses/math-grade-1/u07-4.md.

<!-- read-hashes {"section:math-grade-1:7.4": {"courses/math-grade-1/u07-4/clock-motion-cards.md": "bec28419f71b9777", "courses/math-grade-1/u07-4/counting-148.md": "57dc671392ea8d84", "courses/math-grade-1/u07-4/display-147-numbers.md": "5ba9c61492418d7b", "courses/math-grade-1/u07-4/display-147-stories-2.md": "bac6178a90aa4d00", "courses/math-grade-1/u07-4/display-147-stories.md": "249b600ef180e2ac", "courses/math-grade-1/u07-4/exit-141.md": "ed44e6c70dd69a61", "courses/math-grade-1/u07-4/exit-142.md": "6205d9182919b7dd", "courses/math-grade-1/u07-4/exit-143.md": "e6a01bfaad7e0c26", "courses/math-grade-1/u07-4/exit-144.md": "23a76ea71b5a41da", "courses/math-grade-1/u07-4/exit-145-clock.md": "e66eee117ef52b9f", "courses/math-grade-1/u07-4/exit-145-copy.md": "e981cd1f9a47660e", "courses/math-grade-1/u07-4/exit-149.md": "10a8f846a974ba31", "courses/math-grade-1/u07-4/exit-150.md": "c73f8cc778aa038c", "courses/math-grade-1/u07-4/exit-box-145.md": "f6e07c10d8741c82", "courses/math-grade-1/u07-4/half-hour-practice.md": "42ef21d7c8d89a7c", "courses/math-grade-1/u07-4/key-147-150.md": "50b5bcd8972c3313", "courses/math-grade-1/u07-4/key-assessments.md": "d25e830296eba16d", "courses/math-grade-1/u07-4/key-exits.md": "aaaf977d5180bd05", "courses/math-grade-1/u07-4/key-practice.md": "8c0d41fb5b7ee4c4", "courses/math-grade-1/u07-4/opener.md": "1077c684599654d3", "courses/math-grade-1/u07-4/paper-clock.md": "f935b13843eadc72", "courses/math-grade-1/u07-4/quiet-practice.md": "dc53d18ca69545cc", "courses/math-grade-1/u07-4/r4-clock-record.md": "43635bb2c86cd029", "courses/math-grade-1/u07-4/r4-reading-cards.md": "1b35dd9c720d2a81", "courses/math-grade-1/u07-4/record-147-150.md": "fe12ded8b50cb794", "courses/math-grade-1/u07-4/s1-share-supplement.md": "e43dd9c23ba68bf5", "courses/math-grade-1/u07-4/s2-clock-supplement.md": "c32ecd711e39a422", "courses/math-grade-1/u07-4/school-event-practice.md": "075f239baa5eb615", "courses/math-grade-1/u07-4/started-clock-review.md": "71dee9c95b4f1462", "courses/math-grade-1/u07-4/station-147-148.md": "fbfe5e526627c555", "courses/math-grade-1/u07-4/strategy-148.md": "f8e23dc0d27291aa", "courses/math-grade-1/u07-4/whole-hour-practice.md": "db035e52888d4bd4", "docs/courses/math-grade-1/u07-4.md": "c3d34cc87c8a9c64"}} -->
