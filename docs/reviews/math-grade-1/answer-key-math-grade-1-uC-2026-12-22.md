# Key read: math-grade-1 unit C, changed items (2026-12-22)

- Run: math-grade-1-uc-20261222-1
- Items: 7 (sC-E93-7, sC-E147-12, sC-E147-13, sC-E147-18, sC-E148-match, sC-X149-count, sC-X150-shape).
- Solved cold: 7. Unsolved: 0. Wrong keys: 0. Every answer matches its key.
- Directions file: `_scratch/keyread/directions-math-grade-1-uC.md`.

## Exposure

None. Project files opened before reveal: the job file, `docs/pipeline/briefs/key-read.md`, the directions file, this run's
packet, one picture and answers.csv, and exit-149.md and exit-150.md through `keyread.py view`. AGENTS.md and the math
kindergarten unit C pages and keys were already open from the run before this one, as was code in `scripts/lesson.py`.
None of them holds these items.

## Blocking faults

### sC-E147-18: the look-for refuses a right way to add

- The child hears "Show how you add 45 + 27. Draw tens and ones, then write the total." The look-for wants "6 tens and a
  new ten from 12 ones", and the answer wants "ten ones circled as a new ten". No words ask for a circle or a new ten.
- A child who draws all the tens and ones, says 60 and 12 make 72, and writes 72 is right but does not meet it.
- Stage: data, and the copy in u07-4/key-147-150.md under sC-E147-18.
- `answer`, old: "72; a drawing of 4 tens and 5 ones with 2 tens and 7 ones, ten ones circled as a new ten, and 72
  written." New: "72; a drawing of 4 tens and 5 ones with 2 tens and 7 ones, and 72 written. Ten ones may be circled as a
  new ten."
- `samples`, old: "Shown: 72, with a drawing or equations that show 6 tens and a new ten from 12 ones." New: "Shown: 72,
  with a drawing or equations that show 6 tens and 12 ones. The child may circle a new ten or join 60 and 12." Use the
  same words in the key page's "Look for" line.
- `steps`, old: "Child draws tens and ones, shows the new ten and writes the total." New: "Child draws tens and ones and
  writes the total."

### sC-X149-count: an earlier page prints the answer beside its spoken name

- The slip asks the child to write one hundred six. The day before, counting-148.md part 1 prints 106 in its first box
  while the teacher says "Write the numbers from 106 to 111."
- d149.md hands that marked paper back at the start of the day, and the counting group revises it just before this slip.
  A child who writes 1006 for 106 has just had 106 in front of them.
- Fix: ask for one hundred four. It is as hard, has the same zero, and is printed on none of the day 147 to 149 pages I
  searched. Day 148 only says it aloud in the count from 97 to 105.
- Stage: data and page. Change all of these:
  - items row: `stem` old "Write the number one hundred six." New "Write the number one hundred four." `answer`,
    `compute` and `value` old "106", new "104". `samples` old "Shown: 106. | Not yet seen: 1006 (X); 16." New "Shown: 104.
    | Not yet seen: 1004 (X); 14."
  - wrong answers: old "1006 (Puts the 6 after 100.)", new "1004 (Puts the 4 after 100.)". Old "16 (Drops the hundred.)",
    new "14 (Drops the hundred.)".
  - u07-4/exit-149.md, teacher_note: old "say "Write the number one hundred six."" New "say "Write the number one hundred
    four.""
  - u07-4/key-147-150.md, under sC-X149-count: the same number in the answer, the look-for and any wrong answers.
  - the ledger row for the day 149 case: old "write one hundred six", new "write one hundred four".

## Items that pass

- **sC-E93-7:** the sheet's teacher note says to circle one card. One card only fits 17 - 6.
- **sC-E147-12, sC-E147-13:** the teacher note says to write one number in the box. The bars show which is longer.
- **sC-E148-match:** eleven strips of ten and four squares. The teacher is told that each strip holds ten.
- **sC-X150-shape:** the slip says "Circle yes or no". The picture is a true square: each side runs 94 across and 94 down.
- For all seven, the picture is on a page the child holds, or the teacher's words are on a page. None depends on `steps`.

## Small points

1. sC-X150-shape (data): the row says "Is this shape a square?" and the slip says "Is this a square? Circle yes or no."
   Make the row match the slip.

## What I did not check

- Reuse in earlier courses, except one search for "one hundred six" with `ledger.py show`. It found only this day 149 case.
- The other unit C items, which are not in this run, and the built print pages.

## My errors and rules broken

- No answer was wrong.
- I used shell commands (`sed`, `grep`) to read teacher pages and item rows after reveal, where the brief says Read only.
  I sent the two `view` commands together.
