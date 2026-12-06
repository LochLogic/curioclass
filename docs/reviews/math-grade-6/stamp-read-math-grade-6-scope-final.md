STATUS: PASS
Line: ss math-grade-6 (trusted final read)

Read cold: docs/courses/math-grade-6/scope-and-sequence.md in full and every row of data/plans/math-grade-6/days.csv (scope columns only), against frame.md, the frames.csv and course-list.csv rows, the 26 grade 6 rows of data/progressions/math.csv (plus m4-factors-multiples and m3-scaled-graphs, named by `assumes`), DEFAULTS.md and the CCSS math codes. Unit count, order, names, day spans, check and respond days, weeks, minutes, owned-row placement, code validity, the taught-before-assessed ladder, the focus arithmetic and the source-map counts all hold. The read found two FIRM faults. First, day 119 contradicted the frame, and the scope contradicted itself, over the m4-factors-multiples retrieval and its ten minutes. Second, the frame's and progression's scissors control was not carried into any unit 1 cutting day. Both are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:97; days.csv day 119 | FIRM | contradicts frame and itself | The frame (Readiness bullet, unit 7 text, seam table, check 2 row) puts ten minutes of m4-factors-multiples retrieval at the end of day 119, so day 119 is 40 minutes response plus 10. Scope line 97 and the day 119 note made it a full 50-minute response with nothing on factors. The note still listed 4.OA.B.4 with no activity behind it. Scope lines 114, 131 and 144 said the opposite (40 + 10, an older-row check on day 119). | Rewrote line 97 to give day 119 its ten minutes of factor-pair and multiples retrieval, with day 136 kept as the second retrieval. Rewrote the day 119 note: full path 40 response + 10 retrieval, shorter path 35 + 10. Added m4-factors-multiples to the day 119 skills. Aligned lines 114, 131, 140 and 144 to the same wording (retrieval on 119, readiness on 141). |
| scope-and-sequence.md:13, 40 | FIRM | contradicts frame and progression | Said factors "remain grade 4" for last use and were "used earlier this year". The frame says m4-factors-multiples was last used in grade 5 (m5-add-sub-unlike), and the m6-gcf-lcm row says grade 6 retrieves it for that reason. Under the scope's own g+2 rule, a last use in grade 4 would have required readiness, not retrieval. | Line 13 now says scaled graphs stay grade 3 and factors were last used in grade 5, so they get retrieval. Line 40 now reads "4; last used in grade 5 by m5-add-sub-unlike" and lists retrieval on days 119 and 136. |
| days.csv days 1, 2, 3, 6, 7, 11, 12, 13, 16; scope-and-sequence.md:47 | FIRM | safety control missing | The frame's unit 1 row and the m6-polygon-area row require these controls: demonstrate safe handling before cutting, supervise blunt scissors, and offer precut pieces or a traced rearrangement. These nine days list scissors in supplies, but neither the days nor the scope carried the control. (Math leaves the safety column empty by rule, so the control belongs in the note.) | Appended "Scissors: demonstrate safe handling before students cut, supervise blunt scissors, and offer precut pieces or a traced rearrangement." to each of the nine notes, and added one matching sentence to the unit 1 paragraph of the scope. |
| scope-and-sequence.md:124 | SOFT | spelling | "labelled" is UK spelling. This is the existing gate lint line; the line was not otherwise edited. | Change to "labeled". |
| scope-and-sequence.md:11 | SOFT | stale wording | "This corrects the frame's blanket readiness wording ... now aligned in the frame" is a leftover fix-pass remark. | Drop the sentence. |
| days.csv day 141 | SOFT | consistency | Codes list 3.MD.B.3 (the readiness sample), but skills do not list m3-scaled-graphs. | Add m3-scaled-graphs to the skills. |
| days.csv days 63, 74 | SOFT | safety wording | These unit 4 days also list scissors without the control. The frame places the control only in unit 1. | Add the same scissors sentence. |
| days.csv days 81, 118 | SOFT | precision | Day 81's codes reach beyond check 1's sample and the carried unit 4 record, and day 118's goal says "area situations", which check 2 does not sample. | Trim day 81's codes to the sampled and carried codes, and drop "area" from day 118's goal. |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none.
For the layers below:
- The unit 1 days (and the s01.md cutting tasks) should carry the scissors control word for word: demonstration, blunt scissors, precut or traced alternative.
- The unit 4 days 63 and 74 should carry the same control.
- Day 119 (a course-level day) needs a ten-minute factor-pair retrieval script after the check 2 response, on both paths.

Checked:
- Units 18+21+20+20+14+22+22+16 = 153, plus 7 course-level days = 160. Day spans match the frame. Days run 1..160 with no gaps. Stretch and unit values match the units.
- Weeks (day/5, rounded up): unit spans 1-4, 4-8, 8-12, 12-16, 17-19, 20-24, 24-29, 29-32. Checks fall on day 80 (week 16), day 81 (week 17), days 118 and 119 (week 24), and days 158 to 160 (week 32).
- Source map: 147 IM lessons, minus 9 cut = 138 kept, minus 7 merges = 131 teaching days. 160 - 131 = 29 Curio Class days, of which 22 are in units and 7 are course-level. Unit 8: 18 - 4 merges = 14 days.
- Focus: 37 assessment and respond days, so 123 teaching days × 50 = 6,150 minutes, minus 8 embedded five-minute openings (days 50, 51, 72, 73, 104, 105, 131, 132) = 6,110. The day notes sum to 4,045 major, 640 supporting and 1,425 other, so major work is 66.2%. Every day's minutes total correctly.
- 115 of 160 days list a major-cluster code (6, 21, 20, 20, 0, 22, 19, 0, plus 7 course-level days), matching the frame.
- Check timings: check 1 is 5+10+10+10+10 = 45 minutes. Check 2 is 3 × 15 = 45. Day 158 is 10+10+15+10 = 45. Day 159 is 20+15+10 = 45. The day 4 fold budget is 45. The ten folds save 500 minutes (to 7,500) on the full path and 450 (to 6,750) on the shorter path.
- Check sample codes match the frame on days 80, 118, 158 and 159.
- All 26 owned rows are placed, and every code exists in the CCSS file. No code is assessed before it is taught. The ~ partial codes (6.EE.A.2c, 6.EE.A.1, 6.NS.C.6, 6.NS.C.6c) are completed in their owning units. 6.RP.A.3 runs from day 38 and is complete on day 58.
- All 23 grade 5 retrieval days named in the ledger appear in days.csv skills. m3-scaled-graphs is checked for readiness on day 141, rebuilt on day 143 and retrieved on day 145.
- The unit-by-unit teaching-day counts and the MP placement days (2, 16, 34, 48, 76, 89, 107, 111, 126) match the rows.
- The IM lesson titles and optional statuses named in the scope match (6.1.16, 6.3.2, 6.5.2, 6.5.15, 6.6.11, 6.6.18, the 6.9 unit).
- Progression limits are carried: no percent change, tax or tip; no signed arithmetic; GCF up to 100 and LCM up to 12; one-step equations with nonnegative values; the BCE no-year-zero rule.

Not checked: unit plans, section plans, days, items.

The read found 3 FIRM. Fixed in the scope and re-checked:
1. Day 119: scope line 97 and the days.csv note, skills and both path budgets now give 40 (or 35) minutes of response plus 10 minutes of m4-factors-multiples retrieval, as the frame places it. Scope lines 114, 131, 140 and 144 now agree with it.
2. Scope lines 13 and 40: the last use of m4-factors-multiples is now grade 5, matching the frame and the m6-gcf-lcm row, so retrieval rather than readiness is consistent with the scope's own rule.
3. The scissors safety control was added to the notes of days 1, 2, 3, 6, 7, 11, 12, 13 and 16, and to the unit 1 paragraph of the scope.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; frame.py check: math-grade-6 0 failures; gate: 0 new failing lines (the two lint lines already in the baseline remain). Result after fixes: PASS.

<!-- read-hashes {"ss:math-grade-6": {"docs/courses/math-grade-6/scope-and-sequence.md": "4084046b010890e8", "data/plans/math-grade-6/days.csv": "53f6ceb5107e63c2"}} -->
