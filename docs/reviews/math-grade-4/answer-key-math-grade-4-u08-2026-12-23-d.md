# Blind key read: math grade 4, unit 8, changed items (2026-12-23, d)

- Run: math-grade-4-u08-20261223-1, packed with `--changed`.
- Items: 4 (s08-E3a, s08-E3b, s08-E3c, s08-E3d). All 4 solved cold.
- Result: no blocking fault. All 4 keys match the cold answers.

## Exposure

None. Files opened before reveal: the job brief (KEY-READ.md), docs/pipeline/briefs/key-read.md, packet.md and
answers.csv. The packet showed the two pages the items print on: assessment-packet-b.md and
assessment-packet-large.md in courses/math-grade-4/u08-3/.

## Compare

- **s08-E3a:** cold answer 500, 10, 2 on top; 3,500, 70, 14 inside; 3 outside. Matches. The key takes any true split.
- **s08-E3b:** cold answer 7 x 500 = 3,500, 7 x 10 = 70, 7 x 2 = 14; 512, remainder 3. Matches. The key takes the
  child's own regions and either factor order. None of the listed wrong answers can earn credit.
- **s08-E3c:** cold answer groups of 7, with "how many in each of 7 equal groups" as a second right answer. The key
  takes both.
- **s08-E3d:** cold answer 3 is less than 7, so it cannot make a group. Matches. The key also takes the sharing reason
  and judges by the child's own remainder.
- **As one set:** each scored step is asked for in the stem, and parts b and d follow the child's own work, so an
  earlier error is not scored twice. The four parts fit 4.NBT.B.6 and the day goal.

## Faults

- Blocking: none.
- Small, s08-E3b (page): both printed forms give three equation lines. A child who splits into four or more regions,
  which the key allows, has to write two equations on one line. It is small because the work still fits and scores
  the same. Suggested change: add one more line above "Quotient and remainder".

## Errors, limits and rules

- My own errors: none in the answers. Unsolved: none.
- Rule broken: before reading the brief I listed the names of files in docs/reviews/math-grade-4/ that match u08. I
  saw four report file names (three earlier key reads and a context read) and no content or answer. I also printed the
  job brief with a shell command instead of the Read tool.
- Not checked: the printed key page, the teacher directions for day 126, and the full-read checks of step 6 (reused
  numbers, sources, day pages). The other items of the unit were not in this run.
