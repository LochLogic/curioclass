# Blind key read: math grade 5, unit 3, changed items

Run math-grade-5-u03-20261223-2, 2026-12-23. This is a read of the unread items only, packed with `--changed`.
Items: 6 (s03-X22, s03-X26, s03-X30, s03-X34, s03-X41a, s03-E4b). Solved cold: 6. Unsolved: 0.

**Result: no blocking fault. All six solved answers match the key. Four small faults.**

## Exposure

None. Before reveal I opened only:

- _scratch/r2m/briefs/KEY-READ.md and docs/pipeline/briefs/key-read.md
- this run's packet.md, answers.csv and the seven pictures the tool named
- through `view`: u03-1/exit-22.md, u03-1/exit-22-large.md, u03-2/exit-26.md, u03-2/exit-26-large.md, u03-3/exit-30.md and
  u03-4/exit-34.md, each linked to its item. The packet itself printed u03-5/exit-41.md, unit-check-two.md and
  unit-check-two-large.md.

The two CLAUDE.md files, which only point to AGENTS.md, were loaded by the app. AGENTS.md was read after reveal.

## Item by item

| Item | My answer | Key | Result |
|---|---|---|---|
| s03-X22 | 11/6; 11 ÷ 6 = 11/6; 11 × 1/6 = 11/6 | the same | agrees, one small fault |
| s03-X26 | 14 in a row, 3 rows, 42 tiles, 1/49 each; 42/49 = 6/7 square unit; 3/7 × 2 = 6/7 | the same | agrees |
| s03-X30 | 4/9 × 7 = 28/9 = 3 1/9 square meters; the unit measures surface covered | the same | agrees, one small fault |
| s03-X34 | 3 by 2, 6 squares, 1/324 each, 6/324 = 1/54 square unit | the same | agrees |
| s03-X41a | 30/8 = 3 3/4 meters; five shares of 6 ÷ 8 | the same | agrees, one small fault |
| s03-E4b | q in b equal shares of q ÷ b, a of them taken, for any numbers | the same | agrees, one small fault |

The arithmetic in every listed wrong answer was worked again and is right. The smaller tiles a child might use in s03-X26
are allowed by its key. In s03-X34 a wrong count in (a) is not charged again in (b).

## Small faults

1. **s03-X22, part (b).** The question asks for equations that "each equal that number". It does not say they must fit
   the line. So 22 ÷ 12 = 11/6 or 1 × 11/6 = 11/6 answers the words but not the key. Small: an unlikely edge case, and
   the line and part (a) point to 11 and 6. Suggested change: add to the steps, "Another true equation that does not use
   11 and 6 is nearly and gets no letter." Stage: data (items.csv).
2. **s03-X30, part (b).** The key turns down "It measures the area" alone, and accepts "how much is covered". It does
   not settle an answer between them, such as "It measures area. Each square meter is a square 1 meter on each side."
   Small: the question does say "Explain", and the usual answers are covered. Suggested change: add to the steps, "Telling
   that the garden is measured in squares 1 meter on each side also counts." Stage: data.
3. **s03-X41a, part (b).** The last step gives credit "to take 6 meters 5 times and then share by 8". Taken alone, that
   reads 5 × 6 ÷ 8 aloud and does not tell why it matches 5/8 of 6. Small, but the closest call in this read: the
   statement is true and sits beside a scored drawing, so it is a thin reason, not a wrong answer. Suggested change: "It
   also counts to take 6 meters 5 times and share by 8, if the child tells that each of the 6-meter lengths gives one
   share of 6 ÷ 8." Stage: data.
4. **s03-E4b.** The steps describe only Ana's order (cut into b shares, take a). A child may start from Ben: a ropes of
   q meters, each cut into b shares, one share from each. That is right, and s03-X41a names that order but this item does
   not. Small: such an answer still names b equal shares and a of them, so a teacher can credit it. Suggested change:
   add to the steps, "It also counts to start from a lengths of q meters and take one of b equal shares from each."
   Stage: data.

## Other checks

- No page was held back, and no page was listed as showing an answer.
- Each item fits its day's goal and its standard, 5.NF.B.4a or 5.NF.B.4b. Each scoring step rests on something asked.
- My own errors: none found.
- Not checked: the other items of the unit; the day pages, boards and practice sheets, so I did not test whether the
  numbers each item reserves stay out of teaching; the full-read checks of step 6 (reuse, sources); how the pages print.
- The first report of this date was not opened, as the job said.
- Rules broken: none known.
