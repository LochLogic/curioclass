STATUS: PASS
RIPPLE: none
Nodes read: day:english-language-arts-grade-6:140, day:english-language-arts-grade-6:148, day:english-language-arts-grade-6:149, day:english-language-arts-grade-6:150, day:english-language-arts-grade-6:151, day:english-language-arts-grade-6:152, day:english-language-arts-grade-6:153, day:english-language-arts-grade-6:155, section:english-language-arts-grade-6:6.1, section:english-language-arts-grade-6:6.3, section:english-language-arts-grade-6:6.4, unit:english-language-arts-grade-6:6

# Last small-change read, ELA grade 6 unit 6, at ec1e4f34ef

STATUS covers the unit 6 changes only. **The course scope page FAILS**, so the course node is left off. See its own heading below.

Ranges read: `git diff cdbc8e2e36 ec1e4f34ef` for section 6.1 (day 140), s06.md and section 6.4; `git diff 66472a85a7 ec1e4f34ef` for section 6.3; the CSV rows of the course in the same ranges. Nothing in the repo was changed.

## Unit 6 changes: 0 FIRM, 2 SOFT

| # | Where | Finding | Fix |
|---|---|---|---|
| SOFT 1 | d153.md, Before class | "Nothing goes back today, not even the written tasks of day 152." Day 152 says "Today's page stays in the reading folder", so the teacher never holds that page and may hunt for it. | "Nothing goes back today. The day 152 pages stay in the reading folders." |
| SOFT 2 | d153.md, Tomorrow | The talk letter: "If marks are equal, or the talk is open, write a." If two of the four marks tie for lowest and a is higher, the rule can be read as a, or as either one. | "If two marks tie for lowest, take the earlier letter. If the talk is open, write a." |

## The four points to look at hardest

**(a) Day 153, cut to fit.** It runs.
- Minutes: 9 + 11 + 9 + 3 + 7 + 11 = 50.
- After sheet 1 comes in, students write for 24 minutes. Thirty first sheets at 40 seconds take 20. The 40 seconds is no longer in the day page's clock line, but stands in the test guide.
- Seven left for tonight take about 4 minutes 40 seconds, so "five minutes more" is right.
- Tonight's 20 minutes: 60 sheets at 20 seconds.
- Six arguments are scored in class, and leftovers go three an evening on days 154 and 155. Days 154 and 155, the opener and s06 say the same.
- "Practice the script aloud" is clear. The talk letter needs SOFT 2 only.

**(b) Hand-overs.** Day 135's marked pages come back on day 140 and go behind the divider, as handbacks.csv has it. Day 152's page is never collected, and no row says it is. Talk marks go back on day 154 and argument marks on day 156 on the pages and in the rows. Only the wording in SOFT 1 is off.

**(c) "Can the graph tell us what comes next?"** The ticket, its row, u06-4.md and s06.md have the same words, and no "Can the line" is left. The teacher reads aloud "These measurements describe the past, not the next hour." The key (no; the values rise and then fall; the voice says past, not next hour) credits only what the stem asks. The starred-sheet line and the word count (65 and 68 words, "just under 70") hold.

**(d) Research and display items.** "Three or more sources" agrees in the item, argument record, argument guide and all three samples. The plans' "several sources" is the standard's wording and does not conflict. The day 152 display item has the same key as day 151's, and mark c of the talk guide matches it. The sample quotations were found in the packet.

## The course scope page: FAIL, 4 FIRM, 3 SOFT

Read whole: docs/courses/english-language-arts-grade-6/scope-and-sequence.md, against days.csv, ela-texts.csv, s01 to s06 and the unit 6 pages.

### What holds
- Day counts: 32 + 26 + 24 + 22 + 24 + 20 = 148, plus 12 course days = 160. days.csv has 160 rows, days 1 to 160, with the same counts.
- Unit titles and day spans match s01 to s06. Assessment, response, course check and discussion days match.
- Every grade 6 reading, writing, speaking and language standard I listed appears in days.csv, and the unit paragraphs place them where the plans do.

### Findings

| # | Where | Finding |
|---|---|---|
| FIRM 1 | Text records section, anchor table, unit 3 paragraph, word-list note, last "Judgments" paragraph | The page says the original texts are "to write", "Unwritten, unmeasured", and the federal ones "to choose" or "Unselected". It says it uses the statuses in ela-texts.csv. That file marks all 13 anchors "written" or "on file", with word counts. The unit 3 long work is chosen too: Severe Weather 101: Thunderstorms, 4,019 words. |
| FIRM 2 | Introduction | "No sections are prescribed at this layer, so each unit uses its `.1` placeholder." days.csv, which the page calls the day authority, has 33 sections (1.1 to 6.4). |
| FIRM 3 | Unit 6 paragraph | Talks: "two minutes plus 30 seconds", "37.5 teacher minutes per day". days.csv (day 151), s06, the talk guide and days 151 and 152 say 2.25 minutes a turn, 33.75 of 38. |
| FIRM 4 | Anchor row g6-u6-02 | Described as a "Galveston hurricane history", chronology plus explanation of causes and warning limits. The text on file is Emily Senesac's biography of Cline, which starts with the storm and shifts back to childhood and career. |
| SOFT 1 | Title line, ledger and "For the structure pass" | Process notes, including a product name, on a page a teacher may use to choose the course. The fix file changes only the title line. Moving the rest is the lead's call. |
| SOFT 2 | Weekly word lists | They differ from some unit plans. The page calls them provisional, so no contradiction, but they could now follow the plans. |
| SOFT 3 | Unit 6 paragraph; days.csv day 138 goal; ela-texts.csv title of g6-u6-02 | "Agency history" is loose for a biography. The fix file changes the scope paragraph only. |

FIRM 2 and 3 are contradictions inside the scope layer itself (page against days.csv), so they are not the lower pages' fault.

## Node name, for the lead
`course:english-language-arts-grade-6` is not a node scripts/stamp.py ties to any file: it reports "bare" and covers nothing. The scope page and days.csv are covered by `ss:english-language-arts-grade-6`, now "changed". When the scope is fixed and passes, stamp `ss:`.

## Fixes
u6-last-delta-fixes.jsonl has 25 proposed lines: 2 for day 153, 23 for the scope page. Each old text was found exactly once in its file. None applied. The new scope wording needs its own read.

<!-- read-kind delta -->
<!-- read-hashes {"day:english-language-arts-grade-6:140": {"courses/english-language-arts-grade-6/u06-1/d140.md": "845b87dc8e9cc663"}, "day:english-language-arts-grade-6:148": {"courses/english-language-arts-grade-6/u06-3/d148.md": "804f1789d2479e36"}, "day:english-language-arts-grade-6:149": {"courses/english-language-arts-grade-6/u06-3/d149.md": "371754d679635413"}, "day:english-language-arts-grade-6:150": {"courses/english-language-arts-grade-6/u06-3/d150.md": "08601615c2824c26"}, "day:english-language-arts-grade-6:151": {"courses/english-language-arts-grade-6/u06-3/d151.md": "e68b78ebb45a770a"}, "day:english-language-arts-grade-6:152": {"courses/english-language-arts-grade-6/u06-3/d152.md": "10558b266f74ca58"}, "day:english-language-arts-grade-6:153": {"courses/english-language-arts-grade-6/u06-4/d153.md": "33afc2d8171cfbf1"}, "day:english-language-arts-grade-6:155": {"courses/english-language-arts-grade-6/u06-4/d155.md": "67b0b37c8bc112de"}, "section:english-language-arts-grade-6:6.1": {"courses/english-language-arts-grade-6/u06-1/account-chart.md": "86efcf98e50851ec", "courses/english-language-arts-grade-6/u06-1/exit-137.md": "d669691da171d23b", "courses/english-language-arts-grade-6/u06-1/exit-138.md": "19cf67bb8c6e93f4", "courses/english-language-arts-grade-6/u06-1/exit-139.md": "924913f357977395", "courses/english-language-arts-grade-6/u06-1/exit-140.md": "bea45432ecadccc2", "courses/english-language-arts-grade-6/u06-1/exit-141.md": "e98492ce5702a057", "courses/english-language-arts-grade-6/u06-1/opener.md": "70284c5eb416714f", "docs/courses/english-language-arts-grade-6/u06-1.md": "b5556506789c1536"}, "section:english-language-arts-grade-6:6.3": {"courses/english-language-arts-grade-6/u06-3/argument-guide.md": "d7f6d9be1e7985f8", "courses/english-language-arts-grade-6/u06-3/argument-record.md": "b70f1b43a4c8fe7e", "courses/english-language-arts-grade-6/u06-3/argument-samples.md": "70ce056d6af0206b", "courses/english-language-arts-grade-6/u06-3/exit-148.md": "110cd0ee05838fb0", "courses/english-language-arts-grade-6/u06-3/exit-150.md": "7093cbc05a6f1e02", "courses/english-language-arts-grade-6/u06-3/exit-151.md": "5ef0b79b13c5ef0c", "courses/english-language-arts-grade-6/u06-3/exit-152.md": "138dcc5f212d977e", "courses/english-language-arts-grade-6/u06-3/opener.md": "b0e085d1d1f23235", "courses/english-language-arts-grade-6/u06-3/talk-guide.md": "c52e9d88789158c5", "courses/english-language-arts-grade-6/u06-3/talk-model.md": "ef29b7acf21a5800", "courses/english-language-arts-grade-6/u06-3/talk-record.md": "853c000ce54c6299", "courses/english-language-arts-grade-6/u06-3/turn-card.md": "80958ede1be30d50", "docs/courses/english-language-arts-grade-6/u06-3.md": "f4769de772386be6"}, "section:english-language-arts-grade-6:6.4": {"courses/english-language-arts-grade-6/u06-4/a-sheet-2.md": "6317c6b2e6ab2d1c", "courses/english-language-arts-grade-6/u06-4/a-sheet-3.md": "638efdf50d5c8bff", "courses/english-language-arts-grade-6/u06-4/a-sheet-4.md": "08b94726ced3160e", "courses/english-language-arts-grade-6/u06-4/a-texts.md": "42c629d905c790b9", "courses/english-language-arts-grade-6/u06-4/away-card.md": "fec0cf7e33c96e99", "courses/english-language-arts-grade-6/u06-4/b-script.md": "907d0c564b2a784b", "courses/english-language-arts-grade-6/u06-4/b-sheet-1.md": "180ba477a6d13d1a", "courses/english-language-arts-grade-6/u06-4/b-sheet-2.md": "3c0a79c180636311", "courses/english-language-arts-grade-6/u06-4/b-sheet-3.md": "247b20b0d8272f61", "courses/english-language-arts-grade-6/u06-4/b-sheet-4.md": "fb06bdea5e54703d", "courses/english-language-arts-grade-6/u06-4/b-texts.md": "92f410edf3216101", "courses/english-language-arts-grade-6/u06-4/end-record.md": "013c25724d6bee5b", "courses/english-language-arts-grade-6/u06-4/exit-154.md": "3f83359bf0f26e41", "courses/english-language-arts-grade-6/u06-4/exit-155.md": "c856fb4afaee87e2", "courses/english-language-arts-grade-6/u06-4/exit-156.md": "10aa41e37f5f4db7", "courses/english-language-arts-grade-6/u06-4/opener.md": "59ceee1c24e276ef", "courses/english-language-arts-grade-6/u06-4/repair-slips.md": "c3220dc69b5dcd8b", "courses/english-language-arts-grade-6/u06-4/test-guide-a.md": "bcadb44108ab55ea", "courses/english-language-arts-grade-6/u06-4/test-guide-b.md": "f54168b934e747a7", "docs/courses/english-language-arts-grade-6/u06-4.md": "c5f5d5e704ce7aff"}, "unit:english-language-arts-grade-6:6": {"docs/courses/english-language-arts-grade-6/s06.md": "8efae5b6c38177d0"}} -->
