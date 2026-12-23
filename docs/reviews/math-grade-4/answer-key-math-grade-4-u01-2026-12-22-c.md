# Key read: math grade 4, unit 1, changed items (2026-12-22, c)

Run: math-grade-4-u01-20261222-4. Items: 10. Solved cold: 10. All ten answers agree with their keys.

## How the run was made

`pack --changed` made run math-grade-4-u01-20261222-3 with 9 items. Its packet had s01-E5b, which asks about "your list of tray sizes", but not s01-E5a, the item that sets that list. Before any reveal I packed again with `--ids`: the same 9 items plus s01-E5a. Run 3 was never answered, revealed or closed.

## Exposure

None. Files opened before reveal: the job file, the key read brief, the directions file, the packets of runs 3 and 4, the empty answers.csv of run 3, and two pages through `view` (exit-01.md and the student page of d007.md).

## Blocking

**s01-X2, s01-X8, s01-E1b, s01-E5b: a right reason to stop, taught on day 2, is not in the key.**

- What the pages ask: "Tell why you stopped."
- The key: "A right reason to stop says that the next number times itself is more than [the number], or that the next number is already in a pair, or that every number up to [the number] was tested." This reads as the full list.
- What I got: the first of these, and also "any factor 8 or more has a partner less than 8, already found."
- Why it blocks: the second reason is right, and it is the one day 2 teaches aloud (d002.md, Teach: "Any rectangle with a side of 5 or more also has a short side, and I already tested it."). A student who writes it alone after testing 1 to 7 for 54 gives none of the three listed reasons. The next number, 8, is in no pair. A teacher who follows the key would mark a right answer down.
- Exact change, in `steps` of all four items, after "or that the next number is already in a pair,": add "or that any larger factor has a smaller partner that was already tested,". Nothing else in the key changes. The full set of tests is still needed.
- Stage that made it: data (items.csv).

## Small

- **s01-X2, s01-X8, s01-E1b, s01-E5b:** a number left untested counts only with a reason, but these items do not ask for that reason and print no label for it. s01-E4a does both. It is small because each item asks the student to explain that the list is complete, and each has a spare line. Suggested: add "If you skipped a number, tell why it cannot work." and label the spare line "Why I skipped any:". Stage: data and page.
- **s01-X1:** the key does not say that 65 ÷ 5 = 13 counts as the reason in (b). s01-E2a and s01-E2b say that division counts. Suggested: add "65 ÷ 5 = 13, with none left over, also counts." Small, because that equation does show 5 times a whole number. Stage: data.
- **s01-E2a, s01-E2b:** the keys do not name counting by sixes or by fourteens to 84, though s01-X1 names counting by fives. Suggested: add it. Small, because "14 groups of 6" covers it. Stage: data.

## Checked with no fault

- s01-E1a, s01-E4a and s01-E5a: the item asks for all that is scored, and each listed wrong answer fails.
- "I was done" and "no more numbers work" cannot pass as reasons to stop. "65 ends in 5" alone is "nearly", and day 1 says the same.
- Labels on exit-01, exit-02, exit-08 and the day 7 page name the part to write and give no answer away.
- The day 1, day 2 and day 8 practice sheets do not use 54, 59, 65, 77, 84 or 93.

## Context pages

- **courses/math-grade-4/u01-2/d007.md** (s01-E1c, s01-E3a, s01-E3b, s01-E4b, s01-E4c, s01-E5a): I read the whole page and each item's row. The labels fit what each item asks, each has writing room, and nothing on the student page gives an answer away. The short answers are on teacher pages only. The page is sound for these items.
- **courses/math-grade-4/u01-2/exit-04.md** (s01-X4): I read the whole slip. The stem matches items.csv word for word. The lines ask for yes or no, the multiples of 3 and what they prove, which is all the key scores. The labels do not give the answer. The page is sound for this item.

## Not checked, my errors and rules

- Own errors: none. Unsolved: none.
- Not checked: unit-wide reuse of cases, since this is not a full read; the printed PDF; the day 3, 5 and 6 pages; the Practice Keys.
- Rules: I read the job file and directions file with `cat`, not the Read tool. I used one short Python script to save the answers.
