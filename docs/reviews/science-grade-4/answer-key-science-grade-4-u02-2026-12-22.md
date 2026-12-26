# Blind answer-key read: science grade 4, unit 2 (2026-12-22)

Run science-grade-4-u02-20261222-1. Reader: Claude, fresh, all 34 items (the unit had no item marks before).

- **Cold:** yes. No key, plan, teacher page or older report was opened before reveal. The only record seen first was the
  unit's one line in reads.csv, a list of item numbers. The 2026-11-25 report was read after reveal.
- **Seen:** the packet (it prints no picture) and, through `view`, the held exit sources for days 30 to 34 and 37, the
  assessment fallback (its supplied rows answer the four stations), the circuit and design sheets, and the blank logs.
- **Result:** 32 items solved; 31 agree with their keys outright.
- **Fault fixed:** s02-X34-graph. The stem says "ordered" and the key took only greatest to least. Least to greatest
  is also ordered, so a right graph could be marked wrong. The look-for in items.csv and the line in
  u02-4/teacher-key.md now accept both. The task did not change. The unit plan's copy (s02.md, E34) still gives the
  greatest-first model answer, which stays true.
- **Not solved:** s02-X28-retest and s02-E2-portfolio. Both work from a child's or team's own record, and the blind
  packet holds no sample of one. What was missing: a failure record for the loose contact, and a filled portfolio.
- **Older open points** (E2, E2b, E18, E20, E21, E27, E28, E29, E33 in the 2026-11-26 row): that read could not certify a
  cold solve. The repaired items were solved cold here and agree with their keys.
- **Checked:** X24 costs 5 and 8 tokens against 8; X26 three sounds, two silences; X29 three light, three dark; X34
  6 + 3 + 1 = 10; X34-graph 4 + 4 + 2 = 10; day 36 to 38 parts total 28 points (8 + 4 + 2 + 4 + 10).
- **Next:** an agent other than the reader writes a directions file with a "Sample for checking keys only" for the two
  items, then a fresh reader runs `keyread.py pack science-grade-4 2 --ids s02-X28-retest,s02-E2-portfolio
  --directions <file>`.
