# Answer key read: math grade 5, unit 5, one changed item (2026-12-24, second read)

Run math-grade-5-u05-20261224-2. Items: 1 (s05-X72, the exit for day 72). Solved cold: 1. Unsolved: none.

**Result: no blocking fault.**

## Exposure

None. Files opened before reveal: the job brief, docs/pipeline/briefs/key-read.md, the run's packet.md and answers.csv, and courses/math-grade-5/u05-4/exit-72.md through `view`. CLAUDE.md was shown by the harness.

## The item

- My answer: (a) 58 5/30 liters, or 58 1/6. (b) 5 liters are left, and each station gets 5/30, or 1/6, of a liter from them. It matches the key.
- The question asks for each of the three scored parts, and the slip has a line for each. The printed words match the stem.
- Simplified and unsimplified forms both earn credit. The listed wrong answers (63, 58 with 5 left over, 5 whole liters each, no fraction) earn no credit for the mark they belong to.
- A wrong quotient does not cost the marks in (b), because the student's own amount left is accepted there.
- It tests the day goal, a remainder as a fractional share, and fits 5.NBT.B.6. Nothing on the slip gives the answer away.

## Faults

Blocking: none.

Small:

1. The directions file does not match the slip. It says "The slip does not print 'Invented for practice.'" for day 72, but exit-72.md prints those words. No child or score is affected. Change: take that sentence out of the s05-X72 line in the directions file. Stage: the reader's directions, not the course.
2. An edge case in the scoring notes. They accept 57 35/30 in (a) as an equal number, but accept 35 liters left in (b) only "when (a) is 0". A child who writes 57 35/30 and then 35 left has a consistent record and no stated ruling. It is rare, so it is small. Change: say whether 35 earns the mark in that case. Stage: data (items.csv, steps).

## Not checked

This was a named-item read, so the full-read checks (reused cases, source rows, held passages) were not run. I did not open the key page, the day page or the teacher directions, since no difference needed them. My own errors: none. Rules broken: one. I read the two briefs with a shell command, not the Read tool. That command also listed the top level of _scratch/keyread/, which shows only directions file names and run folder names, and no answer.
