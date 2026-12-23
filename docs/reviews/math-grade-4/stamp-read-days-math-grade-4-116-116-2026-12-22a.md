STATUS: PASS

## Day 116

Confirmed 2026-12-22 by the final cold reader, after the fixes and the new key words.

## FIRM

None.

## SOFT

- **The practice key gives one count for problem 2. By the new rule of the exit, a child who shares some ones first has another true count: 21 after sharing 6 ones, or 24 after sharing 3.**
  - `courses/math-grade-4/u08-1/key-practice.md:39`
    - Old: - **Problem 2.** 87 ÷ 3 = 29; 27 ones.
    - New: - **Problem 2.** 87 ÷ 3 = 29; 27 ones. If the drawing shares 3 of the ones first, 24 is right, and if it shares 6 first, 21 is right.

## The fixes

- The FIRM is fixed as written. The sheet now says "Mark each ten you break." and "Ones to give out, once the tens were broken:", so it no longer prints the exit.
- The new key line is in, word for word, on the page, in the plan and in the row. It is right: 4 ones shared first leave 2 ones and 3 tens, so 32 ones, and 8 more to each group still makes 19. The error C line, "11, where 32 were not shared," is the same path stopped early, so the two lines do not clash.
- The slip, the item row and the plan ask the same question, word for word.
- The changed sheet and the slip were looked at again as printed pages. The minutes and preparation are the same.

## Checked

**What the exit scores, and where every student did it alone and in writing**
- (a) the drawing with the exchange marked: Together, 92 in 4 groups, step 1.
- (b) the equation: step 2. (c) how many ones: step 3. Which came from a ten and which were there: step 4. All on scrap paper, alone.
- One difference to know: 92 leaves 1 ten, and the exit leaves 3 tens. Day 116's 75 ÷ 3 leaves 1 ten too. Problem 2 leaves 2 tens, but only problem 1 is sure to be finished. The idea is the same, so this is not a fault.

**Minutes for thirty students**
- 9 + 7 + 14 + 16 + 6 + 8 = 60. Together 4 + 3 + 7. Preparation 6. Marking 15. At home 38.

**Looked at hard**
- Every quotient, remainder and check in the day, sheet, key, slip and rows was worked again by multiplying back. All answers that the teacher reads aloud are right.
- Every marking line was read against the item's answer and its wrong rows. They agree.
- The sheet and slip were looked at as printed pages. Problem 1 shows 6 tens, 5 ones and 5 groups. Problem 2 shows 8 tens, 7 ones and 3 groups. `print_check.py`: 0 failures.
- No board or practice problem uses this exit's numbers or the unit test's numbers. They stand only on the slip and in the marking lines.
- No sheet question prints the exit's own question.
- The slip, item row, plan and page ask for the same work.
- `lesson_course.py`: 0 failures in this day. The rows for shows, materials and hard-to-see are in, and they fit the day. The gate was not run, and nothing was tried with children.

## Still open that would change this page

None.

RIPPLE: the same key line in the section plan, in section-math-grade-4-8.1.md


<!-- read-hashes {"day:math-grade-4:116": {"courses/math-grade-4/u08-1/d116.md": "bed634574af3bc3e"}} -->
