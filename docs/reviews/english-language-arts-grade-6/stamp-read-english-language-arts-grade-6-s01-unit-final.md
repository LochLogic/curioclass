STATUS: PASS
Line: unit english-language-arts-grade-6 01 (trusted final read)

Read docs/courses/english-language-arts-grade-6/s01.md in full against the frame's unit 1 row, seams and checks, the scope and sequence's unit 1 section, course checks, text records and word table, days.csv days 1 to 32, the ten owned progression rows (plus the e4 rows days.csv retrieves), DEFAULTS.md, the ELA rubric and lens, the CCSS codes named, and the federal pages the plan quotes (NWS Flood Related Hazards, USGS High-Water Marks and Flooding). Day span, sections, kinds and counts, codes, assessed days (6 mid, 15 mid, 30 observe, 31 end), respond days, retrieval days, sensitivity controls, cold-text labeling and check-day arithmetic (6: 8+30+5+7; 15: 10+12+18+5+5; 31: 8+38+4; all 50) match. As found, the read had two FIRMs. First, the plan scored the discussion (P7) from day 10 and day 20 records and made day 30 unscored, but days.csv makes day 30 the observe day for the second fifteen pupils, with day 20 as the first cohort. Second, the day 15 Snowmelt excerpt was called "first two paragraphs", but the quoted span is one six-sentence paragraph in the source, so the B1 key's paragraph citations were wrong. Both are fixed. Verdict as found: FAIL. After the fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:115, 125, 127, 382, 392, 402 | FIRM | contradicts days.csv (assessed days) | P7 scored SL.6.1a to d from day 10 and day 20 records and called day 30 speech unscored. days.csv day 30 (assess=observe) observes the other fifteen pupils and reuses day 20's fifteen. Day 10 is not an observation day. | Done: day 10 becomes unscored practice with written feedback. Day 20 scores the first fifteen. Day 30 observes and scores the fifteen not recorded on day 20, and the day 20 records are reused. |
| s01.md:96, 175, 179 | FIRM | wrong fact (source boundary) | "Snowmelt, first two paragraphs, from 'Snowmelt flooding occurs' through 'rivers, lakes and reservoirs'": on weather.gov that span is one paragraph of six sentences. Infiltration, runoff and exceeded storage are all in paragraph 1, so the B1 key "paragraph 2 describes..." cited a paragraph that does not hold them. | Done: the excerpt is named as the first paragraph only, split locally into part 1 (sentences 1 to 4) and part 2 (sentences 5 to 6). The B1 item, key and meets line now cite parts. |
| s01.md:31-39 | SOFT | labels | The word table's week labels drift from the calendar: day 25 is week 5, not 6; days 29 to 30 are week 6, not 7. | Relabel the rows, or drop the week numbers and keep the day spans. |
| s01.md:327 (E2) | SOFT | exit timing | E2 asks for "a developing theme" on day 2. The days.csv note says to finish the trial on day 3 before analyzing theme. | Make E2's second part "state how Eda's response changes", or label the theme part as grade 5 retrieval. |
| s01.md:86-125 | SOFT | mechanical | The Owner column reads "section 1.1" for every item, including portfolio parts first taught in sections 1.3, 1.6 and 1.7 (W.6.3, W.6.5, L.6.1, L.6.3). | Name the teaching section, or state what Owner means. |
| s01.md:272 | SOFT | source to check | The Yu source names only Legge's "Yih and Tseih", paragraph 1. The frame's "where his father's dams had failed" (Gun) comes from the Canon of Yao in the same volume. | Add the Canon of Yao passage on Gun as a second source to check. |
| s01.md:343, 345, 351 (E18, E20, E26) | SOFT | exit, one ask | Several exits stack four to seven demands (plan plus five techniques; talk plus ending sketch; explain, type, and comment). | Cut each to the day's single move. |
| s01.md:127 | SOFT | minutes | Day 27 language samples are planned as 30 x 30 s = 15 min. The days.csv note on day 27 says up to nineteen 45-second samples. Same minutes, different counts. | Align with one count. |
| s01.md:43 | SOFT | wording | "Draft days 19 to 22" includes day 20, which is the final chapter and discussion. | Write "draft days 19 and 21 to 22". |

Counts: 2 FIRM, 7 SOFT.

For the layer above: days.csv retrieves e4 rows in unit 1: e4-narrative, e4-fluency, e4-writing-tasks (day 17); e4-writing-tasks (day 18); e4-writing-process (day 21); e4-fluency, e4-writing-process (day 22); e4-grammar, e4-writing-process (day 23); e4-fluency (day 27); e4-fluency, e4-theme-summary (day 28). The frame and scope both say every assumed row is grade 5 and that no grade 4 model is assumed (a grade 4 row would need a readiness check under the grade-number rule). Suggested change: in days.csv `retrieves`, replace each e4-X on those days with its e5 successor (e5-narrative, e5-fluency, e5-writing-tasks, e5-writing-process, e5-grammar, e5-theme-response), or clear them. The unit plan follows the frame here.

For the layers below:
- data/plans/english-language-arts-grade-6/sources.csv: the Snowmelt row says "first two paragraphs". It should say the first paragraph only, split locally into two parts.
- The days.csv day 20 note's section-instrument text ("Observe the other fifteen pupils for P7") conflicts with its own first-cohort wording and with day 30. Make day 20 the first fifteen.
- The section plans for days 10, 20 and 30 (u01-3, u01-5, u01-8) should carry the corrected P7 cohorts.
- Day 27's sample count, nineteen in days.csv and thirty in the plan, needs one value.

Checked:
- Day span, sections and days, kind counts (12/2/12/3/3), weeks 1 to 7.
- Codes and assess per check day; respond days 7, 16 and 32; retrieval days and the e5 rows against days.csv.
- Check-day arithmetic for days 6, 15, 30 and 31; the U6 row totals; the day 27 sampling.
- Cold texts: complete, labeled as invented, keys consistent with the text.
- NWS Snowmelt and USGS High-Water Marks spans and dates, against the live pages.
- CCSS wording of RL/RI.6.1 to 3, RL/RI.6.10, W.6.9a/b, W.6.10.
- Sensitivity: no disclosure, no death, Yu as a living tradition, L.6.1e dialect dignity.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. P7 discussion cohorts (lines 115, 125, 127 and U6 days 10, 20, 30) now match days.csv: day 10 unscored practice, day 20 first fifteen, day 30 the other fifteen observed.
2. The day 15 Snowmelt excerpt is now the first paragraph only, split into parts 1 and 2; the B1 item, key and meets line cite parts (lines 96, 175, 179).
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-6:1": {"docs/courses/english-language-arts-grade-6/s01.md": "77bb2899b361aa85"}} -->
