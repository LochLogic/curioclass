STATUS: PASS
Line: days algebra-ii 1-5

Read in full: d001.md to d005.md in courses/algebra-ii/u01-1/, every piece they use, the section plan, and all day 1 to 5 rows in items.csv and wrongs.csv, with days, handbacks and materials. Earlier reports were not opened.

Checked: all 46 items were worked from their stems first, then compared with key, steps, samples and wrong answers: all right. Part minutes sum to 50 on each day; At home totals are 40, 40, 37, 35 and 38. Each exit was checked against its goal, earlier giveaways and the next day's pickup.

Script: chk.py reports 0 failures on each page's own line, but still prints two `copied-exit` FAIL lines, both there before this read: s01-X2 against s01-K2-1 ("3 number position term") and s01-X3 against s01-P3-1 ("n 0 1 2"). I read both pairs. They share only the words position and term, or the inputs 0, 1, 2; the start, factor, context and answers differ. I judge both to be false matches, not faults, and left the items alone.

Verdict: right and teachable after the fixes below. No FIRM is open.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| d001.md:53 (with 29) | FIRM | The check said "Hand out Side 2", but the page is one two-sided sheet and the fix-it on Side 2 is used in the part before | "Students stay on Side 2"; the page is now handed out after the hook, since it prints the counts for 2 and 3 disks |
| d002.md:47 | FIRM | "The fifth row ... because a strip cannot be folded that far": the fifth row is 4 folds, which pairs do fold, and a fifth fold is possible | "The last row, 5 folds ... because a fifth fold is thick and hard to count" |
| d004.md:41 | FIRM | Students work alone on six cards, but there is one set per pair and one printed frame on cards 1 and 2 | Partners lay the cards between them; each works alone and copies the two frames |
| d005.md:49 | FIRM | The Ask about 2.5 gives the answer to the exit's v(2.5) part | Now asks about 1.5, the input the class has just met |
| d004.md:39 | SOFT | Six tables and six plots in 25 minutes is about four minutes a card; the Shorter line (cards 1, 3, 5) covers it | none |
| d004.md:27 | SOFT | The error B repair shares a five-minute warm-up with two retrieval questions | none |
| d005.md:63 | SOFT | Does not say which partner's page is collected as the pair's sheet, or to read the card aloud first | none |
| d001.md to d005.md | SOFT | Off the `explicit` engine: no Together or On your own part, no `Show:` line. Written before the kit | none; retrofit after the section plan |

RIPPLE: docs/courses/algebra-ii/u01-1.md lines 74 and 118, changed to match days 2 and 5.

## For the lower layers
None. The built pages were not rebuilt.

## Fixed and re-checked
Changed lines were re-read in place. chk.py after the edits: word caps, minutes and two-side limits all hold; no new failure.

<!-- read-hashes {"day:algebra-ii:1": {"courses/algebra-ii/u01-1/d001.md": "351b5c878b2d4672"}, "day:algebra-ii:2": {"courses/algebra-ii/u01-1/d002.md": "ac73e5687ac40090"}, "day:algebra-ii:3": {"courses/algebra-ii/u01-1/d003.md": "81b9a7c5198c5c3e"}, "day:algebra-ii:4": {"courses/algebra-ii/u01-1/d004.md": "414364a850d66d31"}, "day:algebra-ii:5": {"courses/algebra-ii/u01-1/d005.md": "334e79293f1586e8"}} -->
