STATUS: PASS
Line: section science-grade-7 3.2

0 FIRM, 2 SOFT. Second pass, on `S:/CurioClass/_work/push-science`. This reader also wrote the first-pass findings, so this is a check of the fixes, not a new cold read. Nothing was edited.

## What was rechecked

- **The FIRM fault is fixed.** The 75 minutes open the demonstration part of the opener, with the advice to make the starch before school and the invented record as the way out. The same time stands in u03-2.md:36, s03.md field 8 and the headers of days 46 and 47.
- **Tubing.** 20 milliliters and 1 3/4 inches wide agree in the opener, the section plan, the unit plan and materials.csv. At that width a 15 centimeter piece holds the liquid with room to tie (my calculation, about 6 milliliters a centimeter).
- **The trial** now uses the same mix as the real tube, in a cup of 200 milliliters.
- **Order.** The section plan and day 47 both read the start strips before the tubes go in.
- **Repair minutes.** 3 minutes for A, C and F, and 5 for day 53, match handbacks.csv.
- **Safety.** Goggles, apron and the boiling water warning are in the opener.
- **Card.** Unchanged, and still agrees with days 47 and 48.
- **Ledger and sources lines.** Both corrections are in.

## Findings

| file:line | FIRM or SOFT | issue | exact fix |
| --- | --- | --- | --- |
| courses/science-grade-7/u03-2/opener.md:22 | SOFT | New: "Wash the cup afterward." now comes before "Dip a strip after 30 minutes." Read in order, the cup is washed before the test. | "Dip a strip after 30 minutes, and then wash the cup." |
| data/plans/science-grade-7/materials.csv:118 | SOFT | made_day says 47, but the note and the pages say the solutions and tubes are made on day 46. | Set made_day to 46, if the materials check allows it. |

The exit table and substitute answers are in days-47-52.md.

## For the lower layers

See the four SOFT points in days-47-52.md.

## For the layer above

None.

After this read the lead made only the reader's own one-line fix here: opener.md dips the strip before washing the trial cup.

<!-- read-hashes {"section:science-grade-7:3.2": {"courses/science-grade-7/u03-2/membrane-card.md": "a9edb4cd61e9ef7f", "courses/science-grade-7/u03-2/opener.md": "dc386076bad85995", "docs/courses/science-grade-7/u03-2.md": "ae6f8bd614aba1df"}} -->
