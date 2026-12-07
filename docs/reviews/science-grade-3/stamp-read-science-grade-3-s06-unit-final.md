STATUS: PASS
Line: unit science-grade-3 06 (trusted final read)

Read cold: docs/courses/science-grade-3/s06.md in full, against the frame (unit 6 row, seams, models, cross-subject, course-level check 3), the scope and sequence (unit 6 section, earlier-grade rows, checks, materials and fan controls, shorter path), days.csv days 97 to 120, and progression rows s3-weather-data, s3-climates and s3-weather-hazard with one hop to sk-weather-watch, s2-land-water-model, sk-forecast-severe and s2-erosion-solutions. As found, the storyline (class log, then many-year regional climate, then the three named hazard designs with a fan-tested roof), the assessment keys, the minutes on the budgeted days and the station sources were sound. It failed on four FIRMs. Field 4 said there was no readiness check, although the frame, scope, progression and days.csv put sk-forecast-severe readiness in day 97's last ten minutes, with targeted support on day 99. Day 108 still described the forecast link as "maintained in grade 2". The generated day list rows 99 and 108 were stale. The day 110 safety row left out the frame's ground-fault outlet, cord taped down and dry area. All four are fixed in s06.md, and the verdict after fixes is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:38 | FIRM | contradicts layer above | "Retrieval only: days.csv holds no readiness check before this unit"; frame, scope, progression and days.csv day 97 (assess = readiness) give sk-forecast-severe readiness in day 97's last ten minutes and targeted support on day 99; no item or support existed | "Given: day 97" line quoting the note, one readiness item (new warning/action picture pair, key), ten-minute administration, and a ten-minute day 99 support group inside the table work |
| s06.md:55 | FIRM | contradicts layer above | Day 108 retrieval treated sk-forecast-severe as maintained, with no link to the readiness and support | Row reads "Retrieve sk-forecast-severe after day 97 readiness and day 99 support, with s2-fast-slow-events" |
| s06.md:178, 187 | FIRM | data mismatch | Generated day list rows 99 and 108 notes stale against days.csv (no day 99 support; day 108 "maintained in grade 2 s2-fast-slow-events") | Both notes set by hand to the days.csv text (plan.py tables would also rewrite s03 and s05 rows) |
| s06.md:149 | FIRM | unsafe (control missing) | Day 110 fan row omitted the frame's ground-fault outlet, cord taped down and dry area, and said "impact" rather than impact-rated eye protection | Row now: guarded fan on a ground-fault outlet; cord taped down, rain jar emptied, area dried; adult alone places the house and runs the fan on low; impact-rated eye protection |
| s06.md:64, 79 | SOFT | realism | Both invented seasonal sets make autumn the hottest season (32 and 30 degrees Celsius against summer 26 and 24), an odd pattern for a mid-latitude town that children may use as "usual" | Make summer the warmest, or say the place is one where autumn is hottest |
| s06.md:94 | SOFT | minutes | Day 101, 106 and 113 budgets have no minutes for their days.csv exits (s06-X101, X106, X113) | Name the exit minutes inside comparison, model or consensus time |
| s06.md:144 | SOFT | cost | $25 is at the frame ceiling and above the scope's planning allocation of 10 | Trim contingency or say why |
| s06.md:140 | SOFT | logistics | Scored day 115 and 116 papers return on course respond day 120, after the unit 6 response on day 117 | Return them at day 117's opening or state the day 120 minutes |

Counts: 4 FIRM, 4 SOFT.

For the layer above: none
For the layers below: days.csv day 119 (course level, not this unit) calls the Tucson numbers "invented for practice" in its opening but "located public weather records" in its note; for the course-check read. s03.md day list row 58 is stale against days.csv, for s03's own read. Section plans not opened.

Checked:
- Day span 98 to 117, sections, kinds, goals, codes, assessed days 115 (two codes, 20 plus 20 minutes) and 116, respond day 117, weather days, day 108 candidate, against frame, scope and days.csv
- Readiness day 97 and support day 99 (after fix), retrievals 98, 103, 108, 109
- Storyline: seasonal model day 98, revisions 100, 102, 107, 109 to 111, consensus 113; three named designs; roof as the only physical model; lightning on paper
- Every exit and assessment item: one ask (at most two parts), new case, key arithmetic (bars, scales, goals, tokens), error letters
- Minutes for every budgeted day and both shorter routes (all 45)
- No below-zero graphing, averages supplied, no climate causes; sensitivity (no disaster recounting)
- Facts: station identifiers (Manaus 82331, Utqiagvik 70026, Omaha 72550, Cairo 62366), lightning-rod system wording
- Fan safety against the frame and scope controls
- unitplan.py check

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Field 4: "Retrieval only" replaced by a "Given: day 97" line, readiness item and the day 99 support paragraph.
2. Field 4 day 108 row ties the retrieval to the day 97 readiness and the day 99 support.
3. Day list rows 99 and 108 notes set to the days.csv text.
4. Field 8 day 110 row carries the frame's fan controls in full.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-3:6": {"docs/courses/science-grade-3/s06.md": "c37bcccfa2449987"}} -->
