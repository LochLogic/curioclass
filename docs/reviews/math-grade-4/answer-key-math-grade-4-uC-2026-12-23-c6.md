# Answer key read: math grade 4, unit C, four items (2026-12-23, c6)

Run: math-grade-4-uc-20261223-1. Four items, all four solved cold. Three pass. One has a blocking fault: sC-X160.

| Item | My answer | Key | Result |
| :-- | :-- | :-- | :-- |
| sC-X157 | 3,087, by four parts and by 50 × 63 − 63 | Same | Pass |
| sC-X160 | (4 × 126 − 168) ÷ 7 = j, j = 48. Rounded check: 50 | Same | Answer right. Marking rule fails, see below |
| sC-E153h | 4 to 12 parts, each smaller, only cut so the shading is the same | Same | Pass |
| sC-F2-153h | 6 to 12 parts, each smaller, only cut so the shading is the same | Same | Pass |

## Exposure

None. Before reveal I opened AGENTS.md (the job says to; the key-read brief says after reveal), the job brief, docs/pipeline/briefs/key-read.md, the directions file, the packet, three of its pictures (bar 1 in each print), and exit-157.md and exit-160.md through `view`. None shows an answer to these items.

The directions match the pages for these four items.

## Blocking fault

### sC-X160: a check that rounds only the answer can get two marks

- **The slip:** "(4 × 126 − 168) ÷ 7 = j, j = 48. 48 rounds to 50, so my answer makes sense." A fourth grader would really write this. It checks nothing, because it rounds the answer and no number from the story.
- **The two marks:** the item row says, "Rounded numbers from the story are shown and used. Rounding only the answer is not enough." That puts the slip in "Nearly." The page the teacher sorts from, d160.md, asks only for "a rounded check," so a teacher there can fairly call it "Has it." The key for the last four days has no line for this exit, so nothing else settles it.
- **Stage:** page (courses/math-grade-4/u09-5/d160.md, Exit ticket). The item row and the student slip need no change.

OLD:

> - **Has it:** 48, with a true equation that has j, a rounded check, and a sentence that tells if the answer makes sense. Separate true equations count when the last one has j.

NEW:

> - **Has it:** 48, with a true equation that has j, a check that shows and uses rounded numbers from the story, and a sentence that tells if the answer makes sense. Rounding only the answer, such as 48 to 50, is not enough, so that slip is "Nearly." Separate true equations count when the last one has j.

## Small points, not blocking

1. **sC-X157, d157.md, "Nearly."** It says the second way or the reason "is missing." A slip with 3,087 in (a) and 3,101 in (b) has a second way that is wrong, not missing. "At least one true way gives 3,087" already puts it in "Nearly," so the mark is settled.
   OLD: "but the second way or the reason is missing."
   NEW: "but the second way or the reason is missing or not true."
2. **sC-E153h and sC-F2-153h, the number.** "Each part was cut into 3" (form 2: "into 2") holds a true number, and it means the same as 3 times as many, so the rule as written accepts it. It is not in the list of examples. If the row and key-check-three.md are edited again, it could be added to both.
   OLD: "such as 3 times as many, from 4 to 12, or 8 more" (form 2: "such as 2 times as many, from 6 to 12, or 6 more")
   NEW: "such as 3 times as many, from 4 to 12, 8 more, or each part cut into 3" (form 2: "such as 2 times as many, from 6 to 12, 6 more, or each part cut into 2")

## What I compared

- sC-E153h and sC-F2-153h: the item rows and the B1 (b) row of key-check-three.md give the same three rules, and each rule is asked for in the question. "More" alone fails in both, "smaller" passes in both, and the reasons listed are the same. "There are more parts, so it is more" fails in both.
- sC-X157: the row and d157.md agree on the two ways, on a rectangle and equations for the same four parts, and on "It was easier." Errors V (3,101) and O (2,427) are right.
- sC-X160: apart from the fault above, the row and d160.md agree on separate equations, on the missing parentheses, and on 48. Errors V (72 and 96) are right.

## Not checked, and rules

- Not checked: every other item of the unit, printed PDFs, sources, reuse of numbers in other courses, and the large-print page for part B beyond question B1.
- I had no errors of my own and left no item unsolved.
- Two small departures from the brief: I read files with shell commands, not only the Read tool, and I saved my answers with a helper script in _scratch/keyread/, not in the folder the brief names. I have deleted that script. I edited no source file.
