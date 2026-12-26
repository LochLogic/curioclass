# Blind key read, math grade 4 unit 4, changed items only (2026-12-22, c)

Run math-grade-4-u04-20261222-3, packed with `--changed`. 5 items: s04-E1c, s04-E2a, s04-E2b, s04-E3a, s04-E3b. All 5 solved cold. All 5 answers match the key.

## Result

No blocking fault. Every listed wrong answer is wrong, and every right method I tried earns credit.

| Item | My answer | Key |
| :-- | :-- | :-- |
| s04-E1c | Six rings, 6/10, 13 crossed out, 60/100 - 13/100 = 47/100 | Same |
| s04-E2a | 1 at the tenth tall mark, 1.43 three small spaces past 1.4, 143/100 | Same |
| s04-E2b | 1.7, seventh tall mark after 1 | Same |
| s04-E3a | >, =, <, with reasons in hundredths | Same |
| s04-E3b | Cannot tell, the sheets are different sizes | Same |

## Exposure

None. Files opened before reveal: the job file, docs/pipeline/briefs/key-read.md, the directions file, the packet, its nine pictures and answers.csv. I used `view` on assessment-packet-b.md and assessment-packet-large-b.md to link them to s04-E3a, because the packet did not list a printed page for that item.

## Printed pages looked at

I looked at the PDF pages that `print_check.py` made, turned into images at 100 dots an inch: all four parts of the large print and standard packets named in the job, the repair sheet and the day 45 exit slip (11 sides).

- Shading: the small squares are .23 in wide in number 1 and .18 in wide in number 3(a), with heavier lines between tenths. With one line through a full column allowed, a student can shade exactly 68, 46 or 49.
- The number line has marks .047 in apart on the standard page and .078 in apart in large print. The key allows a thin line that touches the right mark, so it can be scored.
- Each question is whole on one side with its answer space. In the large print, number 3(a) and 3(b) are on separate sheets, and each part is whole.
- No packet page gives away another question's answer.

## Small faults

1. **s04-E2a, key words and the large print (data).** The key says 1 meter is "at the middle tall mark" and "at the middle of the line". The large print line is in two rows, and row 1 runs from 0 to 1.2, so 1 is not in the middle of either row. Small, because the whole line still runs from 0 to 2 and the item asks for 1 meter by name. Change: "1 meter is at the tenth tall mark after 0 (the middle of the standard line; row 1 in large print). In large print, 1.43 and 1.7 are in row 2."
2. **s04-E1a, large print squares (page).** In assessment-packet-large.md the two squares of 1(a) print 2.3 in wide, the same as the standard page, because the half-width column shrinks them. The words are larger. Small, because the squares can still be shaded. Change: give the squares the full page width, at 2.54 in or more each.
3. **s04-E3b, large print (page).** Two lines .45 in high for the answer, with most of the page empty. Change: four lines, .55 in high.
4. **Repair and New Numbers, boxes A, B, D and G (page).** After the words "What went wrong?" less than 1 in of the line is left to write on. Change: add one blank line under it, or tell students to say it aloud. This sheet also has no large print copy. No check item prints here.

## What I did not check

A partial read, so no unit-wide checks for reuse, sources or held passages. I did not read s04-E1a or s04-E1b as items, only how their page prints. I looked at images on a screen, not at paper from a printer.

## My own errors and rule notes

No wrong answers. I read the job file and the directions file with a shell command instead of the Read tool. After reveal I ran one folder search for the printed files that was too wide and stopped it. I looked at the printed pages before `close`, not after, so that a page fault could be recorded by it.
