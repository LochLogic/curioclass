STATUS: PASS
Small-change read of unit:career-exploration-grades-6-to-8:1, :2, :3, :4, :5, :6, :7

## unit 1 (s01.md)
Changed: Q2, CD1.A2, Q5, D1, Q7 and D3 were reworded. Q5's miss now reads "all six". Day 6 and day 10 have new exit shapes.
Verdict: PASS. The keys are unchanged and still correct. Q5 now gives six sources and its miss says "six", which agree. The new exits fit the day 6 and day 10 goals in days.csv.

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| none | | | |

## unit 2 (s02.md)
Changed: before scoring, the folded days were added (17, 20 and 25). Q1 and Q3 were split into a and b parts. Q2 was reworded. The exit shapes for days 17 to 27 were rewritten. Error O was redefined as a supplies and waste error.
Verdict: PASS after one fix. The Q2 key still works: $4 x 17 = $68 >= $63, and the minimum is 16 sales ($64). The folded days match the shorter path, where the explore days carry the comparison.

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| s02.md:99 / :140 | FIRM | The Q5 miss "The owner controls hours, so the pay will be steady" was still tagged (O), but register O now says "Choosing supplies guarantees they all get used ... Reserve schedule and demand for Q5". The key's error tag pointed to the wrong error. | Retagged Q5's miss as (T) and added register row T, "Choosing your hours makes income steady." (u02-1 already uses R and S.) Added T to the day 30 repair group "replay a job choice". |

## unit 3 (s03.md)
Changed: the day 39 readiness prompt and the wording of item 8.
Verdict: PASS. Item 8's look-fors and key are unchanged and still fit.

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| none | | | |

## unit 4 (s04.md)
Changed: the Florida guide is now the August 2026 revision. The carried paragraph was condensed. Items 1 to 8 were reworded, with parts 2a/2b, 3a/3b/3c and 8a/8b. P1 Plant Systems now uses a carrot example. The source rows changed: Virginia gets a browser check, and the day 54 hires are now manufacturing figures.
Verdict: PASS. Item 2 still works ($18, $24, 30 kWh, $6). The P1 carrot dates check out: Jan 8 to May 28 is 140 days, which covers 70 to 120. The guide date is now the same in all four places. Day 54 still covers reading "a dated hiring table for one field in two years".

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| s04.md:178 | SOFT | The day 54 manufacturing hires (4,053,000 in 2019 and 4,819,000 in 2020) are paired with a "hypothetical order surge" as the condition. days.csv asks for "the condition that likely moved it". An invented cause beside real 2020 data could mislead. I could not check the figures because bls.gov is blocked here. | none |

## unit 5 (s05.md)
Changed: item 6 (ALL1.K4) was reworded, with a new example that meets it.
Verdict: PASS.

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| none | | | |

## unit 6 (s06.md)
Changed: item 1 and item 7 were reworded. The field-piece and open-job examples that meet the rubric changed. The day 77 exit changed. The day 71 minutes and the day 78 menu changed. The day 75 notebook limits and the folded day 71 minutes changed.
Verdict: PASS. Day 71 adds up: 5+8+15+7+5+5 = 45. Folded day 71 also adds up: 10+5+5+15+5+5 = 45. The day 78 arithmetic works: $95 / 20 = $4.75 and $89 / 20 = $4.45, against the $4.60 cap. Item 3 keeps the $58 base and the $4 cap as it says it does. Sibley 2019 matches the source row.

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| s06.md:53 / :115 | SOFT | The day 75 readiness check has students read the nursing assistants percent-women column. The notebook says to show only "more than four fifths" on day 75. | none |
| s06.md:117 | SOFT | The folded day 71 refers to "E70 return", but day 70 is folded into 69 on that path. | none |

## unit 7 (s07.md)
Changed: the day 85 card wording. The day 91 task now has counts (5, 4, 3) and a black-and-white, two-symbol limit. The S5 wording, the rubric map note, the Meets symbols and the BLS source row changed.
Verdict: PASS. The counts give 5+4 = 9 of 12, which matches the example that meets the rubric. The $43,680 and $54,240 figures match earlier reads.

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| none | | | |

RIPPLE: yes. The u02-1 section plan and the unit 2 day 29 and 30 pages should tag the Q5 schedule-and-pay miss as T, not O.

## For the lower layers
- u02-1 and the day 29/30 key pages: tag the Q5 miss as T. Keep O for the paint and supplies waste error.
- Unit 4 day 54 page: check whether the "hypothetical order surge" is presented as the likely real cause of the 2020 manufacturing hires.
- Unit 6 day 75 page: make the readiness check (the percent-women column) agree with the notebook instruction to show only "more than four fifths".

## Fixed and re-checked
- docs/courses/career-exploration-grades-6-to-8/s02.md:99: `so the pay will be steady” (O).` -> `so the pay will be steady” (T).`
- s02.md error register: added the row `| T | Choosing your hours makes income steady. | Control of the schedule is confused with control of demand. | From memory |` after row Q.
- s02.md day 30: `(B, C, D, I, J, N, Q)` -> `(B, C, D, I, J, N, Q, T)`
- `python -X utf8 scripts/unitplan.py check career-exploration-grades-6-to-8`: all PASS (s01 to s07, u01-1 to u07-1). days.csv was not edited, so plan.py was not run.

<!-- read-kind delta -->
<!-- read-hashes {"unit:career-exploration-grades-6-to-8:1": {"docs/courses/career-exploration-grades-6-to-8/s01.md": "230f0a26a3e2ea29"}, "unit:career-exploration-grades-6-to-8:3": {"docs/courses/career-exploration-grades-6-to-8/s03.md": "608a2ae07309de78"}, "unit:career-exploration-grades-6-to-8:4": {"docs/courses/career-exploration-grades-6-to-8/s04.md": "51eafe872e925d3a"}, "unit:career-exploration-grades-6-to-8:5": {"docs/courses/career-exploration-grades-6-to-8/s05.md": "9a8f7e3b4b4cab05"}, "unit:career-exploration-grades-6-to-8:6": {"docs/courses/career-exploration-grades-6-to-8/s06.md": "63fe6fe47080d1c8"}, "unit:career-exploration-grades-6-to-8:7": {"docs/courses/career-exploration-grades-6-to-8/s07.md": "fa44516d06824d3a"}} -->
