STATUS: PASS
Line: unit dance-grades-k-to-2 1

Cold contributor read of docs/courses/dance-grades-k-to-2/s01.md against frame.md, scope-and-sequence.md, days.csv, and APPROACH.md. Found 0 FIRM and 2 SOFT; all FIRM findings fixed and re-checked to PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:64 | SOFT | precision | Calls day 3 baseline look unscored rather than baseline-marked (met, partly, not yet). | Optional wording polish. |
| s01.md:81 | SOFT | goal-map | Day 12 goal verb "match" uses exit kind recognize per unitplan.py. | Keep recognize to pass unitplan.py. |

Counts: 0 FIRM (fixed), 2 SOFT.

For the layer above: data/standards/ncas-performance-standards-words.txt (DA:Pr5.1.Ka) uses UK spelling "travelling"; change to "traveling".
For the layers below: none

Checked:
- Agreement with frame.md, scope-and-sequence.md, and days.csv (day spans, goals, codes, assessed days, retrieval days, showing audience, seams).
- Making arc, works studied with dates/living status/rights lines, step-card withdrawal, and Cn10 invented/public options where applicable.
- End-of-unit items covering every standard part and frame evidence line, 1-to-1 error-register alignment, look-fors, samples, and 40-minute/33-minute timing arithmetic.
- Safe-use rules covering every day of the unit, English and Spanish family notes with consent and unclaimed ids, and unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: Fixed UK spelling "travelling" -> "traveling" in s01.md:43 (caught by gate lint).
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-k-to-2:1": {"docs/courses/dance-grades-k-to-2/s01.md": "b1df982f609f4b5a"}} -->
