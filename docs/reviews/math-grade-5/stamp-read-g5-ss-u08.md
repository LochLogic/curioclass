STATUS: FAIL

Node read: `ss:math-grade-5` (scope-and-sequence.md with days.csv), small-change read of days.csv rows 108, 109 and 117. Earlier reports not opened; nothing edited.

The three rows are right. The scope page has one passage that no longer tells the truth about row 117. One edit in the scope page repairs it. days.csv does not need to change.

## FIRM

**1. docs/courses/math-grade-5/scope-and-sequence.md, line 104 (Unit 8): it treats the day 116 customary product as reused evidence.**

Row 117 now says day 114's metric product (M1) is scored evidence for 5.MD.A.1, and day 116's customary product (C1) "is improved for feedback only and is not scored". The scope page says both are retained and that "Day 117 reuses those products". Line 134 gives that wording its meaning: "Unit end records carry complete coverage, including retained products named by day and code." So a writer working from the scope page would score C1 and enter it for 5.MD.A.1. The two files of this node contradict each other. s08.md (lines 16, 52, 64, 105) agrees with row 117.

Old words:
> Days 114 and 116 retain independent multi-step metric and customary conversions, including both directions and decimal quantities. Day 117 reuses those products and takes short fresh prompts on whole-number zero patterns,

New words:
> Days 114 and 116 retain independent multi-step metric and customary conversions, including both directions and decimal quantities. The day 114 metric product is the scored multi-step evidence for 5.MD.A.1, and day 117 reuses it. The day 116 customary product is improved on day 117 for feedback only and is never scored, because customary problems are first taught on day 116. Day 117 also takes short fresh prompts on whole-number zero patterns,

The rest of the sentence stays. Its "one-step conversions in both directions and both systems" is the scored customary evidence in this unit (S1), and day 154 later samples a multi-step context in both systems, so 5.MD.A.1 keeps its coverage.

Lines 134 and 166 need no edit once line 104 is fixed: day 117 still uses a saved record (M1).

## SOFT

**2. data/plans/math-grade-5/source-map.csv, line 169 (day 117): an old copy of the replaced note.** The scope page names this file as the companion record. It is outside this node's hash.
Old: "Reuse day 114 metric and day 116 customary multi-step conversion products for 5.MD.A.1."
New: "Day 114's metric product (M1) is scored evidence for 5.MD.A.1. Day 116's customary product (C1) is improved for feedback only and is not scored."
Best changed in the same job as finding 1.

**3. days.csv row 116, note: "Assessment window: retain the independent multi-step customary conversion ...; day 117 reuses it."** Only days.csv could change this. No change is needed: day 117 does use C1 again, for feedback, and row 117 and the repaired scope line say it is not scored.

## What I checked

- **Row 108 against d108.md and items.csv.** Set-up 3, On your own 35 and 20, Clean-up 2 = 60. Assessment 35 + 20 = 55, the scope page's budget. The two planned times are the only thing on the board. `shows` names all 19 items (sC-E108a to s): a to e whole-number, f to s thousandths, b to e sharing and volume. Their codes are 5.NBT.B.5, B.6, A.1, A.3a, A.3b and A.4, the scope page's list. 5.NBT.B.7 is not scored again. 45-minute path: 3 + 32 + 8 + 2 = 45, and side 2 opens day 109 for ten minutes, as the scope page says.
- **Row 109 against d109.md.** Groups 9 + Groups 12 + On your own 18 + Partners 6 + Exit 10 = 55, plus the 5-minute warm-up = 60. `retrieves` m5-unit-fraction-division is the skill of day 45, the page's look-back. `opens` leaves out the warm-up, as rows 56 and 107 do. Board key, repair boxes and four exit items match. 45-minute path: 10 + (8 + 10 + 8 + 9) = 45, the scope page's ten plus 35.
- **Row 117 against s08.md.** M1 scored, C1 feedback only, supplied charts, lines and strips away, no answers until day 118: all agree. The section's day adds up: 8 + 5 + 10 + 12 + 16 + 6 + 3 = 60. The empty `tools` cell fits. The scope page's "Drawn charts show digits changing places" is about the unit's teaching, not day 117.
- **Frame.** Lines 138 and 147 agree with the three rows.
- **Neighbours.** Rows 107, 110 to 116, 118 and 154: no clash beyond finding 3.
- **Older changes since the anchor.** Mostly filled `retrieves` cells, plus a few `skills`, `kind` and `assess` cells: none clashes with the three rows.
- **Exit questions.** The day 108 and 109 pages were checked only against the filled cells; their exits were not judged again. Day 117 has no page yet.

## For the lower layers

None. s08.md, d108.md and d109.md agree with the three rows.

RIPPLE: yes (source-map.csv line 169 keeps the old day 117 words; no plan or page below needs a change)

<!-- read-kind delta -->
<!-- read-hashes {"ss:math-grade-5": {"data/plans/math-grade-5/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "ac425a6f792df7ee", "docs/courses/math-grade-5/scope-and-sequence.md": "e40cf253ff6f273f"}} -->
