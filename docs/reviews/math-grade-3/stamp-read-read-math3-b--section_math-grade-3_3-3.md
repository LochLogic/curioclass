STATUS: PASS
Line: delta section:math-grade-3:3.3
RIPPLE: none
Nodes read: ss:math-grade-3 unit:math-grade-3:5 day:math-grade-3:20 day:math-grade-3:50 day:math-grade-3:59 day:math-grade-3:81 day:math-grade-3:84 day:math-grade-3:85 day:math-grade-3:88 day:math-grade-3:108 section:math-grade-3:3.3 section:math-grade-3:5.1 section:math-grade-3:5.2 section:math-grade-3:5.3 section:math-grade-3:6.3

- Read at commit a0cff68f8. Each listed day was read whole, with its plan block and its days.csv row. For unit 5 the changed rows and item 5 and 7 lines were read, not the whole unit plan. No hard fault found. The day gate gives 0 failures on all eight days.
- **Scope and sequence.** One cell changed: day 81's note, ten to fourteen minutes. It matches s05.md (item 5 and the day table), u05-1.md and the day. The day's parts are unchanged: 5 + 15 + 28 + 7 + 5 = 60.
- **Unit 5.** The same two lines changed. "0 new minutes" is still true, since the time comes from inside the 28-minute practice.
- **Day 81, minutes.** First work 14 (5 for error B, then 9 for two short frames). Then 1 hand out, 6 tile and split, 5 write, 2 finish: 14 + 14 = 28. 52 tiles in six minutes is 6.9 seconds each, about 6.5 after marking the cut. That is workable (pace is my judgment). The 30 scans at 10 seconds fill the five writing minutes, and late covers have the last two. The old fault is mended.
- **Day 81, item 4.** 20 ÷ 2 + 14 ÷ 2 = 10 + 7 = 17; wrong 10 + 14 = 24. Items 3 and 4 no longer answer each other. Day, plan, key and wrongs.csv agree. The error B retry hides the class drawing.
- **Day 84.** Item 7 now has five minutes alone. 468 + 257 = 725, 802 - 476 = 326, 4 × 4 = 16, 16 ÷ 4 = 4.
- **Day 85.** The warm-up fits a child with one flag: fact 0:30, two contrasts 2:00, rework about 2:00. 331, 325, 20, 26, 18, 15, 30, 11, 20, 27 and 10 are right. For both flags see small point 1.
- **Day 88.** 48 - 40 = 8, two groups of four, fewer than five. Children sketch before the compare. 8 + 18 + 9 = 35. "Call" and "Teach" now treat "efficient" as new.
- **Day 50.** 32 and 68, 71 and 29 are right. The 500 to 600 strip is in the printed set. 5 + 5 + 10 + 5 = 25.
- **Day 59.** Side 1 of the day 58 page holds the four calculations, so waiting pairs have them.
- **Day 20.** The teacher no longer says the exit's reason. **Day 108.** 0:40 + 0:40 + 3:00 + 0:40 = 5:00, and the plan matches.
- The trims in these nodes lost nothing a teacher needs.

Small points (SOFT, none fails the read)

1. **Day 85, both calculations flagged.** The worst case is flags L and M plus errors H and K: 5 + 5 + "everyone fifteen minutes" = 25, so the second calculation (about two minutes) has no stated time. "First" also clashes with being pulled for H at once. It still runs, because the sheet is only three short lines, so this is not a hard fault. Nobody is told to check or date the late rework, which day 90's score uses. Worth fixing:
   - d085.md old: "A child with both calculations flagged finishes the second one first." New: "A child with both calculations flagged finishes the second one before the sheet, after any retry, and takes those minutes from the fifteen. Check and date it."
   - d085.md old: "Allow everyone fifteen minutes alone for" New: "Allow up to fifteen minutes alone for"
   - u05-2.md old: "A child with both flags finishes the second before the independent sheet." New: "A child with both flags finishes the second before the independent sheet, using up to two of its fifteen minutes."
2. **Day 108.** The quiet finish time has no place in the day, and the finished work should stay apart from the first marks. d108.md and u06-3.md old: "Give those children a quiet finish time the same day, without hints." New: "Give those children a quiet finish time outside math the same day, without hints, in a second color."
3. **Day 84.** The second five minutes now holds the fact pair, a review and two tray questions with a scan. It is tight, but missed tray work gets ten minutes later. No change needed.

<!-- read-kind delta -->
<!-- read-hashes {"section:math-grade-3:3.3": {"courses/math-grade-3/u03-3/flags.md": "186ef14088ac37b9", "courses/math-grade-3/u03-3/lines-50.md": "0e58d5d9eb56382f", "courses/math-grade-3/u03-3/lines-51.md": "ade64cddb40c6dbe", "courses/math-grade-3/u03-3/lines-52.md": "1a8b69257e5ebc84", "courses/math-grade-3/u03-3/mystery-line.md": "f6c9fac151b2fbfb", "courses/math-grade-3/u03-3/opener.md": "420f00972bdda2fb", "courses/math-grade-3/u03-3/zoom-line.md": "40f2524de21ced89", "docs/courses/math-grade-3/u03-3.md": "da0c603e7a5a84d6"}} -->
