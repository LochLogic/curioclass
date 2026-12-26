# Blind key read: math grade 5, unit C, Course Check 2 and the day 109 exit

Run: math-grade-5-uc-20261224-3. Date: 2026-12-24. Reader: Claude (Opus 5.6), who did not write, read before or fix any part of this unit.

Items: 10 (a partial read, changed items only). Solved cold: 10. Unsolved: 0. Exposed: 0.

Result: no blocking fault. Two small faults, both in day 109 scoring notes.

## Exposure

None. Project files opened before reveal:

- _scratch/r2m/briefs/KEY-READ.md
- docs/pipeline/briefs/key-read.md
- the run's packet.md and answers.csv
- courses/math-grade-5/u07-3/exit-109.md, through `keyread.py view`, linked to the four X109 items

The text of the two CLAUDE.md files was also shown to the reader automatically. It holds no answers.

## Item by item

| Item | Cold answer | Against the key |
|---|---|---|
| sC-E108a | Rows 4,698 and 31,320, total 36,018 | Match |
| sC-E108c | 24 × 109 = 2,616 | Match |
| sC-E108e | 49 inches, with steps | Match |
| sC-E108h | 7 tenths is 70 hundredths, 10 times 7 hundredths | Match, one of the listed right answers |
| sC-E108j | two hundred five and seventy-four thousandths | Match |
| sC-E108l | < | Match |
| sC-X109a | Rows 5,901 (843 × 7) and 50,580 (843 × 60), total 56,481 | Match |
| sC-X109b | 36 × h = 3,816, then 106 inches, with steps | Match |
| sC-X109c | 19.088, 1/10, 8 thousandths is 1/10 of 8 hundredths | Match, a listed right reason |
| sC-X109d | < and =, 2 tenths is less than 3 tenths, 7.2 and 7.25 | Match |

Points noted while solving, and how the key settles them:

- sC-E108c: the key gives credit for 24 times the student's own wrong answer with its true product, so an error in (a) is not scored twice.
- sC-E108h: a reason using 1/10 or 10 times earns, and it earns beside a wrong (a) or (b).
- sC-X109b: h × 36 = 3,816 and h = 3,816 ÷ 36 earn.
- sC-X109c: 0.1 earns as well as 1/10.
- sC-X109d: comparing 248 thousandths with 300 thousandths earns.

## Faults

Blocking: none.

Small:

1. **sC-X109b, equation part.** The question asks for an equation with 3,816, 36 and h. The scoring notes also give the mark to 36 × 106 = 3,816 and 3,816 ÷ 36 = 106, which have no h. Small, because both equations are true and show the right link between volume, base and height, which is what the part tests. Suggested change: in the Equation line of the scoring notes, add "h is asked for, but its value in its place still shows the right link," or take these two forms out. Stage: data (items.csv scoring notes).
2. **sC-X109d, reason part.** The scoring notes give the mark to "The tenths are different." That is true and names the place that decides, but it does not tell which number is less, so it could stand beside a wrong symbol and still earn. Small, because the symbol is scored in its own part and the reason names the right place. Suggested change: replace it with "The tenths are different, and 2 is less than 3." Stage: data (items.csv scoring notes).

## My errors and rule slips

- No wrong cold answers.
- Rule slip: I first opened the job brief, the packet and the blank answers.csv with `cat`, before I had read the rule to use only the Read tool. I also joined `cd` to commands, and cut the printed output of `view` short with `head`; the packet prints that same page in full. No answer was seen.
- The course check sheets were not linked with `view --for`. The packet prints them and names them for each E108 item. The packet also lists exit-109.md for sC-E108e, only because the same words are printed there; I did not link it to that item.

## Not checked

- The other items of Course Check 2. Parts scored beside these items, such as sC-E108b, sC-E108d, sC-E108f and sC-E108g, were seen on the sheets but not solved or compared in this run.
- The full-read checks of step 6: reuse in the ledger, source rows, and whether a day page shows a held case early. This was a partial read.
- The teacher key page, day pages 108 and 109, and the built PDFs. No difference needed them.
