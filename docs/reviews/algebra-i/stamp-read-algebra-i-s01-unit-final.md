STATUS: PASS
Line: unit algebra-i 01 (trusted final read)

Read cold: docs/courses/algebra-i/s01.md in full against the frame (unit 1 row, seams, models carried, readiness, modeling, cross-subject and source-map lines), the scope and sequence (earlier-grade inventory, unit 1 section, course checks, focus method, shorter path), days.csv days 1 to 17 (and day 18 for the handoff), progression rows alg1-data-displays and alg1-center-spread with their assumes (m6-data-displays, m7-compare-populations, m8-roots), DEFAULTS.md, the math lens, the HS rubric and the AGENTS.md read rules. Every worked number was recomputed: readiness, retrieval, the day 14 to 16 records, all 15 exits, the day 17 retry and the unit 2 readiness items. All of them are correct. As found, the plan FAILED. It still ran on an older readiness design: the check in day 1's last ten minutes with a ten-minute reminder on day 2. The frame, scope and days.csv put readiness in the five-minute openings of days 2 and 3, with reminders on days 3 and 4. The generated day list for days 1 to 3 no longer matched days.csv, the retrieval rows and the focus count followed the old design, and one line contradicted the plan itself. All five FIRMs are fixed in s01.md, so the read now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:39, 43-48 | FIRM | contradicts layer above | Readiness is "day 1, the last ten minutes, after the hook; results shape day 2", with four items totaling 10 minutes and a ten-minute day 2 reminder. Frame, scope and days.csv days 1 to 3 say: no readiness on day 1; part 1 (dot plot and histogram drawn, m6) is in day 2's five-minute opening; part 2 (box plot read, populations compared, m7) is in day 3's opening; reminders fall on days 3 and 4. | Done. Given line rewritten to the two-part placement. Items regrouped into five: day 2 has a 3-min dot plot and a 2-min drawn histogram; day 3 has a 1-min box-plot read, the 2-min MAD comparison and the 2-min shelf-sample item. All keys were recomputed (histogram 0, 4, 2, 2; median 4, IQR 3). The reminder is now five minutes inside day 3's core (part 1 gaps) and five inside day 4's core (part 2 gaps), each 1 model, 3 supported, 1 independent. |
| s01.md:175-177 | FIRM | mechanical field wrong against data | The "Day list (from days.csv, do not edit)" notes for days 1 to 3 are stale: day 1 has a final-10-minutes readiness, day 2 a 10-minute targeted reminder, day 3 no readiness. | Done. Rows 1 to 3 rewritten verbatim from days.csv. There are no gen markers, so plan.py tables could not regenerate them. |
| s01.md:57-58 | FIRM | contradicts days.csv | The m8-linear-equations opening is listed for "1 to 15", but days 2 and 3 openings are readiness. An extra day 1 row retrieves m6/m7 displays inside the core, which days.csv does not name, and that contradicts day 1 being the full hook with readiness after it. | Done. Changed to "1 and 4 to 15" and deleted the day 1 m6/m7 row. |
| s01.md:25, 232-233 | FIRM | arithmetic or self-contradiction | The focus count includes "75 minutes of algebra openings" (15 days). Days 2 and 3 openings are readiness, which the same line already excludes, so the opening count is 13 x 5 = 65. The U6 column gives days 2 and 3 five minutes each. | Done. Changed to 393 of 673 minutes, 58.40 percent (393/673 = 0.5840), including 65 opening minutes (days 1 and 4 to 15). U6 days 2 and 3 now read "0 (readiness opening)". The column sums to 393. |
| s01.md:227 | FIRM | contradicts days.csv | U6 timing gives day 1 "ten readiness" and day 2 "ten targeted reminder". | Done. Day 1: 5 retrieval, 8 hook, 32 core, 5 exit. Day 2: 5 readiness, 37 core, 8 exit. Day 3: 5 readiness, 5 reminder, 35 core, 5 exit. Day 4: 5 retrieval, 5 reminder, 35 core, 5 exit. Each is 50 minutes. |
| s01.md:23 | FIRM | self-contradiction | "Day 2 rehearses table rules", but table (cell) rules are day 6. Day 2 rebuilds displays. | Done. Changed to "Day 6". |
| s01.md:206 | SOFT | exit shape | The day 8 exit has three asks: predict under a shift, predict under tripling, and test with an original set. This breaks the "at most two parts" rule. | Drop "and test one prediction with an original small set". |
| s01.md:200 | SOFT | exit or diagnostic | The day 2 exit asks for three displays plus what each hides in 8 minutes. The diagnostic "quartiles 8 and 14 show B" half-matches the correct Q1 of 8. | Make the diagnostic "upper quartile 14 (the maximum) shows B". Consider supplying the axes. |
| s01.md:203 | SOFT | diagnostic | Error F (median moves with the maximum) does not fit the day 5 shape-choice question. | Replace it with "choosing mean and MAD for the skewed set ignores the tail" (no letter). |
| s01.md:215 | SOFT | cross-unit wording | The day 17 readiness says a miss gets a reminder "inside its existing opening". s02 field 4 puts ten minutes inside day 18 after the hook. | Align to s02: "a miss gets a balance or number-line reminder inside day 18 after its hook (unit 2 field 4)". |
| s01.md:72, 245 | SOFT | time | The day 15 individual model (criterion, display, summaries, raw-value test, revision, limits) has 22 minutes. That is tight for 30 students. | Supply pre-drawn common-scale axes. |
| s01.md (whole) | SOFT | progression | alg1-data-displays says "real data sets of about 10 to 100 values, technology for the larger ones". Every set here is an invented set of 4 to 15 values. | Add one supplied published set, with a source line, on day 7 or 12. |

Counts: 6 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: none. No u01-*.md section plans exist yet. When they are written they must use the two-part readiness openings on days 2 and 3 and the reminders on days 3 and 4.

Checked:
- Day span 1 to 17, sections, kinds (5/3/7/1/1), goals and codes per day against days.csv. The day list now matches days.csv exactly.
- Readiness and retrieval placement against the frame, scope inventory and days.csv. m8-roots is retrieved on day 10. The unit 2 readiness on day 17 is in its last ten minutes.
- The end assessment fits 5 + 35 + 5 + 5 = 50 minutes. Items take 6 + 17 + 12 = 35. The day 14 record and day 15 model are scored once on day 16.
- All arithmetic was recomputed: quartiles, IQR, means, population SDs (2.45, 4.90, 8.35, 6.24, 2.12, 0.71, 3), fences, bins and the ASCII displays.
- Safety and sensitivity: anonymous or supplied data only. There are no body, health, income or family details. Tools have paper paths.
- The focus count was recomputed: 673 = 750 - 77; the column sums to 393.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:
1. s01.md field 4: readiness moved to the day 2 and day 3 openings, items regrouped and rekeyed, reminders on days 3 and 4.
2. s01.md day list rows 1 to 3 rewritten from days.csv.
3. s01.md retrieval table: "1 and 4 to 15", and the day 1 m6/m7 row removed.
4. s01.md field 2 focus line: 393, 673, 58.40 percent, 65 opening minutes. U6 days 2 and 3 set to 0.
5. s01.md U6 timing for days 1 to 4.
6. s01.md field 2: "Day 6 rehearses table rules".
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:algebra-i:1": {"docs/courses/algebra-i/s01.md": "45e05dd46cf6fc88"}} -->
