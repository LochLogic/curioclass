STATUS: PASS
<!-- read-kind delta -->
RIPPLE: yes
# Delta fix and read: english-language-arts-grade-6 layer-above notes from the unit reads
## Changed
1. Note (s05, s06 reports; lead): days.csv codes reading standards of the wrong text type. Verdict: real fault. Every unit 5 text (g6-u5-01 to 07) is literary and every unit 6 text (g6-u6-01 to 08) is informational (ela-texts.csv kind); W.6.9a applies to literature, W.6.9b to literary nonfiction, RL to literature, RI to informational text. The frame's unit 5 and 6 rows own only RL (unit 5) and RI/SL (unit 6) codes, and s05 line 31 and s06 line 30 already say these codes reuse the other unit's records. data/plans/english-language-arts-grade-6/days.csv, codes column, removed:
   - W.6.9b from days 114, 115, 120, 122, 126, 133 (lines 115, 116, 121, 123, 127, 134). Day 122 was not in the reader's list but reads g6-u5-03 and a g6-u5-01 poem only: same fault.
   - RI.6.1 from day 119 (line 120): now "RL.6.6; RL.6.1".
   - RI.6.10 from days 113, 121, 125, 129 (lines 114, 122, 126, 130): for example day 113 now "RL.6.4; L.6.5; L.6.5a; L.6.5c; RL.6.10".
   - RL.6.1 and RL.6.10 from day 137 (line 138): now "RI.6.9; RI.6.1; RI.6.10".
   - RL.6.1 and W.6.9a from day 139 (line 140): now "RI.6.9; RI.6.1; W.6.9; W.6.9b; W.6.10". RL.6.1 on 139 was not in the reader's list: same fault.
   - RL.6.1 from day 140 (line 141): now "RI.6.7; SL.6.2; RI.6.1". Not in the reader's list: same fault.
   - W.6.9a from days 138, 141, 145 (lines 139, 142, 146).
   Copies updated word for word: Day list rows in docs/courses/english-language-arts-grade-6/s05.md:258 to 278 and s06.md:244 to 252.
2. Note (s01 report; lead): days 17 to 28 retrieve grade 4 rows, but the frame (line 21) says every assumed row has grade 5 teaching and the scope (line 44) says no grade 4 model is assumed. Verdict: real fault. days.csv retrieves column, each e4 row replaced by its grade 5 successor in data/progressions/ela.csv (e5-narrative, e5-fluency, e5-writing-tasks, e5-writing-process, e5-grammar, and e5-theme-response for e4-theme-summary, which it assumes): day 17 (line 18) "e5-narrative;e5-fluency;e5-writing-tasks;e5-conventions"; 18 (line 19) "e5-writing-tasks"; 21 (line 22) "e5-writing-process;e5-conventions"; 22 (line 23) "e5-fluency;e5-writing-process"; 23 (line 24) "e5-grammar;e5-writing-process"; 27 (line 28) "e5-fluency"; 28 (line 29) "e5-fluency;e5-theme-response". No unit plan copies the retrieves column.
3. Note (s06 report; lead): day 140 note gives math unit 8 as days 142 to 157; the frame (line 194) says about days 143 to 158. Verdict: real fault. days.csv day 140 note (line 141): "before math unit 8, about days 143 to 158." Copy updated in s06.md:247.
4. Note (s03 report; lead): the scope and the day 65 note omit the frame's sourced local 30-year average (frame line 161). Verdict: real fault (omission against the frame). docs/courses/english-language-arts-grade-6/scope-and-sequence.md:153, g6-u3-01 text-use cell, added: "Day 65 sets a sourced local 30-year average beside a storm forecast for the same location and time of year; the evidence paragraph cites both." days.csv day 65 note (line 66), appended: "The closing evidence paragraph sets a sourced local 30-year average beside a storm forecast for the same location and time of year and cites both." Copy updated in s03.md:257.
5. Note (lead; s01 to s03 reports): s01 to s03 name "section N.1" as Owner for items on days in later sections. Verdict: real fault (mechanical, against days.csv unit). Owner cells set to the section of the item's day, as s04 to s06 were: s01.md day 6 rows "section 1.2", day 15 "section 1.4", days 30 and 31 "section 1.8" (25 rows, lines 86 to 135); s02.md day 45 "section 2.4", days 56 and 57 "section 2.7" (21 rows); s03.md days 83 and 84 "section 3.6" (6 rows, lines 64 to 66 and 74 to 76; "; remaining pupils only" kept).
## Not changed
- Days 56 and 81 empty assess (s02, s03 reports). Setting both to `end` was tried: unitplan.py then fails (s02.md: day 56 has no item for L.6.3; s03.md: day 81 has no items for W.6.2, W.6.2a to f, W.6.6, W.6.7, W.6.8, SL.6.4 to 6, 13 lines). The unit plans would need new item rows, not copies, so the change was reverted. Listed below. Days 149, 151 and 152 (unit 6 end evidence per frame line 174) are also blank; same pattern, left.
- King translation 1910 vs 1915 (s02 report). Frame line 33 dates it 1910, the usual date of King's translation; sources.csv s02-text-edition cites the CDLI record dating the edition 1915 and ela-texts.csv g6-u2-06 already carries both (year 1915, edition "L. W. King translation (1910)"). Neither cdli.earth nor avalon.law.yale.edu could be opened (proxy 403), so "1915 printing" cannot be confirmed: frame left, status browser check.
- "Windy Nights" 16 lines vs 12 (s05 report): the count lives only in data/plans/ela-texts.csv (g6-u5-06), outside these layers; frame and scope give no line count. Listed below.
## For the owner
- none
## For the layers below
- s02.md and s03.md: add item rows for day 56 (an L.6.3 parent row) and day 81 (report and research-trail codes W.6.2, W.6.2a to f, W.6.6, W.6.7, W.6.8, SL.6.4 to 6, or narrow the day 81 codes), then days.csv days 56 and 81 can take assess `end`; check days 149, 151, 152 the same way against s06.
- data/plans/ela-texts.csv g6-u5-06: length "16 lines" to "12 lines" (two six-line stanzas); g6-u5-04 demands "Neighbours" to "Neighbors".
- King date: the lead checks https://cdli.earth/publications/1757760 and https://avalon.law.yale.edu/ancient/hamcode.asp in a browser; if King's translation first appeared 1910 and the cited record is a 1915 printing, the frame can read "L. W. King's translation (1910; 1915 printing)".
- data/plans/calendar.csv line 455: unit 2 title "The first written laws: Hammurabi's code" to "Laws on stone in ancient Babylon" (s02 report).
- Section plans u01-5 to u01-7: retrieval tasks on days 17 to 28 now name e5 rows (same skills, grade 5 form).
## Checks
- frame.py check: english-language-arts-grade-6 0 failures (all frames 0 failures).
- sequence.py check english-language-arts-grade-6: 0 failures.
- unitplan.py check english-language-arts-grade-6: all PASS.
- gate.py --course english-language-arts-grade-6: 0 failing findings against baseline, 1 new note line (unit 1 prose word count, present before the edits), 0 new orphans. No day files with read marks in this course, so no ripple.
## Files changed
data/plans/english-language-arts-grade-6/days.csv
docs/courses/english-language-arts-grade-6/scope-and-sequence.md
docs/courses/english-language-arts-grade-6/s01.md
docs/courses/english-language-arts-grade-6/s02.md
docs/courses/english-language-arts-grade-6/s03.md
docs/courses/english-language-arts-grade-6/s05.md
docs/courses/english-language-arts-grade-6/s06.md

<!-- read-hashes {"ss:english-language-arts-grade-6": {"docs/courses/english-language-arts-grade-6/scope-and-sequence.md": "8bd1663dcbc462d4", "data/plans/english-language-arts-grade-6/days.csv": "860d7b27da12861e"}, "unit:english-language-arts-grade-6:1": {"docs/courses/english-language-arts-grade-6/s01.md": "77bb2899b361aa85"}, "unit:english-language-arts-grade-6:2": {"docs/courses/english-language-arts-grade-6/s02.md": "2a94d0cf1662afbe"}, "unit:english-language-arts-grade-6:3": {"docs/courses/english-language-arts-grade-6/s03.md": "b148964aed05b1f4"}, "unit:english-language-arts-grade-6:4": {"docs/courses/english-language-arts-grade-6/s04.md": "55e91787b0f3a96d"}, "unit:english-language-arts-grade-6:5": {"docs/courses/english-language-arts-grade-6/s05.md": "2db46bcfd21b97f1"}, "unit:english-language-arts-grade-6:6": {"docs/courses/english-language-arts-grade-6/s06.md": "dd82d8718edf5dc9"}} -->
