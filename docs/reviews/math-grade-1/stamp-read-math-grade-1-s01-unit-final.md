STATUS: PASS
Line: unit math-grade-1 01 (trusted final read)

I read docs/courses/math-grade-1/s01.md in full, cold. I checked it against the frame's unit 1 row, seams and cross-subject lines, the scope and sequence unit 1 section and its focus and practice tables, the days.csv rows for days 1 to 16, and the progression rows m1-count-on and m1-data-three-categories with their kindergarten assumes. The plan agrees with the layers above: the day span, the sections, the kinds (8/3/4/1), the goals and codes, the observe and end days, the day 1 and day 7 retrievals, and the response on days 17 to 18. The 405/870 major-minute split matches the scope. I worked out every exit, retrieval and assessment key, and every one is correct. Every day's minutes add up to 60 and match check_min. The 30-child observation budget (15 + 15 at one minute each) fits. The safety and survey sensitivity controls match the frame. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/s01.md:18 | SOFT | alignment | MP.2 is placed on days 12 to 13. The scope's practice table gives days 12 to 15 and retains the survey questions and explanations. | Write "MP.2, days 12 to 15", naming the day 15 survey and the D1/D2 products. |
| docs/courses/math-grade-1/s01.md:53 | SOFT | marking | The judgment is two-level ("shown or not yet shown"). The course DEFAULTS scale is shown, shown with help, not yet seen. | Use the DEFAULTS three-level scale. |
| docs/courses/math-grade-1/s01.md:161 | SOFT | exit | The day 11 exit has three parts (two claims plus the Exit box), but the U3 header (line 149) says "at most two parts". The 3/7/8 and 3/4/5 options allow partial elimination. | Note the Exit box as a separate item in the U3 header, or drop it from the exit row. |
| docs/courses/math-grade-1/s01.md:49 | SOFT | time | C1 gives one minute per child for two counts with explanations. That is tight but workable. | Allow the last child of each half to finish in the first minute of Synthesis, as unit 3 does. |
| docs/courses/math-grade-1/s01.md:51 | SOFT | item | D2 bundles five asks (total, each category, more, fewer, display) into one 25-minute product. days.csv day 16 says to read the asks separately, but the plan row reads as one stem. | Number the D2 asks D2a to D2e in the row. |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none found (section plans not opened except to confirm unit 2's day 37 exit numbers).

Checked:
- Header, sections, kinds and day span against days.csv; generated day list untouched
- Every retrieval, exit (days 1 to 15), C1, D1 and D2 key and error letter, worked by hand
- check_min sums and the U6 middle-45 allocations for all 16 days; day 16's 60-minute sitting
- Focus minutes 405/870 = 46.6 percent against the scope table
- Response slots on days 17 to 18; the observe and end flags on days 14, 15 and 16
- Safety (paper pieces larger than a small-parts tube, supervision), survey sensitivity (imagined animals, anonymous slips, favorites only)
- Limits: three categories, within 20 only after day 12, no number line
- unitplan.py check

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-1:1": {"docs/courses/math-grade-1/s01.md": "ba8a59772ec64abe"}} -->
