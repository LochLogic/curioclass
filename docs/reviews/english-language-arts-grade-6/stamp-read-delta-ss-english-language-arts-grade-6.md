STATUS: PASS
Line: delta ss:english-language-arts-grade-6
RIPPLE: none

What changed: one sentence in the forecasting text record (day 65 sets a sourced local 30-year average beside a storm forecast), and 32 day rows. Days 17 to 29 and 32 now describe the unit 1 days as they are written, and retrieve grade 5 skills instead of grade 4 ones. Day 65 carries the same sentence as the text record. Days 113 to 145 lose reading and writing codes that belonged to the other text type. Day 140 gives the math unit's days as about 143 to 158. No goal, kind, skill, check or day number changed. No hard fault found.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| scope-and-sequence.md:130 and days.csv day 140 | SOFT | The scope says math data displays start day 142. The day 140 note now says about days 143 to 158. The note matches the ELA frame, but math's own days.csv has unit 8 on 142 to 157. The lesson does not depend on the one day. | In the day 140 note: "about days 143 to 158" to "about days 142 to 157", once the frame says the same. |
| scope-and-sequence.md, prerequisites table, e5-writing-process row | SOFT | It still places "two-page keyboarding on 25 to 26". The day 25 and 26 notes now say the clean copy may be typed or by hand, and no longer name two pages. | "11; two-page keyboarding on 25 to 26" to "11; two-page keyboarding on 25 to 26 for writers with a device turn" |
| days.csv days 14, 16 and 20, beside day 21 | SOFT | Day 21 now says "the last 6 pupils", which is right for the written days, which hear six at a time. The older notes on 14, 16 and 20 still say 8, 7 and 8. | Set those three notes to 6 pupils when they are next edited. |

Counts: 0 FIRM, 3 SOFT.

For the layer above: frame.md lines 164 and 194 give math unit 8 as about days 143 to 158. Math's days.csv, frame and unit plan say 142 to 157.

For the lower layers: none that this change causes.

Checked:
- All 33 changed lines, old against new, field by field. The changed rows on disk match the new side of the diff.
- Day 20: chapter 16 is just under 2,000 words, inside the scope's 1,700 to 2,200 words for an installment.
- Day 21: 6 readers at 90 seconds is 9 minutes, plus 3 and 3, is 15.
- Day 25: 8 readers at 90 seconds is 12 minutes, minutes 4 to 15.
- Day 26: 15 minutes of conferences before 15 minutes of reading leaves 35 for main work.
- Day 27: 19 samples at 45 seconds is 14.25 minutes in a 15-minute part; 30 sheets at about 32 seconds is 16 minutes in a 17-minute part.
- Days 28, 29, 32, 35 and 36: five groups of six is 30 readers. Six at 75 seconds is 7.5 minutes inside the 15-minute slot.
- Days 21 and 22: 12 and 18 drafts make 30.
- The day pages for 21, 22 and 25 to 29 and 32 agree with their new notes. Day 23 uses the chapter 4 garage scene and a flat version, as the note says.
- Every new retrieval id is a grade 5 id in use, and fits the rule that nothing leans on grade 4 without grade 5 use.
- Codes on days 113 to 156: the poem, story and play days keep the literature codes, the Galveston days keep the information codes, and the end checks on 134 and 153 still have their codes taught before them.
- Day 65 agrees with the frame's unit 3 row, s03.md and u03-1.md.

<!-- read-kind delta -->
<!-- read-hashes {"ss:english-language-arts-grade-6": {"data/plans/english-language-arts-grade-6/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "04a062c0c3f85279", "docs/courses/english-language-arts-grade-6/scope-and-sequence.md": "8bd1663dcbc462d4"}} -->
